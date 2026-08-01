from collections import Counter, defaultdict
from datetime import date, timedelta

from sqlalchemy import func
from sqlalchemy.orm import Session

from ..models import (
    Alert,
    Application,
    CostOptimizationItem,
    Dependency,
    KPIMetric,
    ReadinessCheck,
    SecurityFinding,
    WaveGate,
)
from ..serializers import cost_item_to_dict, date_value, kpi_to_dict, readiness_check_to_dict, risk_level


def get_latest_kpi(db: Session, application_id: int) -> KPIMetric | None:
    return (
        db.query(KPIMetric)
        .filter(KPIMetric.application_id == application_id)
        .order_by(KPIMetric.metric_date.desc())
        .first()
    )


def application_risk_breakdown(db: Session, application: Application) -> dict:
    today = date.today()
    dates = [item for item in [application.eol_date, application.eos_date] if item]
    days_to_support_event = min((item - today).days for item in dates) if dates else None
    if days_to_support_event is None:
        support_score = 10
    elif days_to_support_event < 0:
        support_score = 100
    elif days_to_support_event <= 30:
        support_score = 95
    elif days_to_support_event <= 90:
        support_score = 80
    elif days_to_support_event <= 180:
        support_score = 55
    else:
        support_score = 20

    open_findings = (
        db.query(SecurityFinding)
        .filter(SecurityFinding.application_id == application.id, SecurityFinding.status == "open")
        .all()
    )
    severity_weights = {"Critical": 100, "High": 75, "Medium": 45, "Low": 20}
    security_score = max([severity_weights.get(finding.severity, 10) for finding in open_findings] or [10])

    dependencies = (
        db.query(Dependency)
        .filter(
            (Dependency.source_application_id == application.id)
            | (Dependency.target_application_id == application.id)
        )
        .all()
    )
    critical_dependencies = sum(1 for item in dependencies if item.criticality == "Critical")
    high_dependencies = sum(1 for item in dependencies if item.criticality == "High")
    dependency_score = min(100, critical_dependencies * 35 + high_dependencies * 20 + len(dependencies) * 6)

    latest_kpi = get_latest_kpi(db, application.id)
    if latest_kpi:
        operational_score = max(
            100 - float(latest_kpi.availability_percentage or 100),
            float(latest_kpi.change_failure_rate or 0) * 2,
            float(latest_kpi.mttr_hours or 0) * 7,
            max(0, 100 - float(latest_kpi.test_pass_rate or 100)) * 1.5,
        )
        operational_score = min(100, round(operational_score, 2))
    else:
        operational_score = 20

    monthly_savings = (
        db.query(func.sum(CostOptimizationItem.estimated_monthly_savings))
        .filter(
            CostOptimizationItem.application_id == application.id,
            CostOptimizationItem.status.in_(["identified", "approved", "in progress"]),
        )
        .scalar()
        or 0
    )
    monthly_savings = float(monthly_savings)
    if monthly_savings >= 15000:
        cost_score = 80
    elif monthly_savings >= 8000:
        cost_score = 60
    elif monthly_savings >= 3000:
        cost_score = 35
    else:
        cost_score = 15

    weighted_score = round(
        support_score * 0.25
        + security_score * 0.25
        + dependency_score * 0.20
        + operational_score * 0.20
        + cost_score * 0.10,
        2,
    )

    drivers = []
    if support_score >= 80:
        drivers.append("EOL/EOS deadline is near or overdue")
    if security_score >= 75:
        drivers.append("Open high or critical security findings")
    if dependency_score >= 60:
        drivers.append("Critical dependency concentration")
    if operational_score >= 60:
        drivers.append("Operational KPI instability")
    if cost_score >= 60:
        drivers.append("Large unclaimed cost optimization opportunity")

    return {
        "stored_risk_score": float(application.risk_score or 0),
        "calculated_risk_score": weighted_score,
        "risk_level": risk_level(weighted_score),
        "drivers": drivers,
        "components": {
            "eol_eos": support_score,
            "security": security_score,
            "dependency": dependency_score,
            "operational": operational_score,
            "cost": cost_score,
        },
        "days_to_next_support_event": days_to_support_event,
    }


def readiness_summary(checks: list[ReadinessCheck]) -> dict:
    counts = Counter(check.status for check in checks)
    total = len(checks)
    completed = counts.get("Complete", 0)
    return {
        "total_checks": total,
        "completed_checks": completed,
        "completion_percentage": round((completed / total) * 100, 2) if total else 0,
        "by_status": dict(counts),
        "blocked_checks": [readiness_check_to_dict(check) for check in checks if check.status == "Blocked"],
    }


def portfolio_insights(db: Session) -> dict:
    today = date.today()
    support_window = today + timedelta(days=180)
    applications = db.query(Application).all()

    eol_eos_timeline = []
    for app in applications:
        for event_type, event_date in [("EOL", app.eol_date), ("EOS", app.eos_date)]:
            if event_date and event_date <= support_window:
                eol_eos_timeline.append(
                    {
                        "application_id": app.id,
                        "application": app.name,
                        "app_code": app.app_code,
                        "domain": app.domain.name if app.domain else None,
                        "wave": app.wave.name if app.wave else None,
                        "event_type": event_type,
                        "event_date": date_value(event_date),
                        "days_remaining": (event_date - today).days,
                        "risk_score": float(app.risk_score or 0),
                    }
                )

    readiness_rows = (
        db.query(ReadinessCheck.category, ReadinessCheck.status, func.count(ReadinessCheck.id))
        .group_by(ReadinessCheck.category, ReadinessCheck.status)
        .order_by(ReadinessCheck.category, ReadinessCheck.status)
        .all()
    )
    readiness_matrix: dict[str, dict[str, int]] = defaultdict(dict)
    for category, status, count in readiness_rows:
        readiness_matrix[category][status] = count

    gate_rows = (
        db.query(WaveGate.status, func.count(WaveGate.id))
        .group_by(WaveGate.status)
        .all()
    )
    gate_summary = {status: count for status, count in gate_rows}

    top_cost_items = (
        db.query(CostOptimizationItem)
        .join(Application)
        .filter(CostOptimizationItem.status.in_(["identified", "approved", "in progress"]))
        .order_by(CostOptimizationItem.estimated_monthly_savings.desc())
        .limit(10)
        .all()
    )

    open_alert_rows = (
        db.query(Alert.severity, func.count(Alert.id))
        .filter(Alert.status == "open")
        .group_by(Alert.severity)
        .all()
    )

    return {
        "support_timeline": sorted(eol_eos_timeline, key=lambda item: item["event_date"]),
        "readiness_matrix": dict(readiness_matrix),
        "wave_gate_summary": gate_summary,
        "top_cost_opportunities": [cost_item_to_dict(item) for item in top_cost_items],
        "open_alerts_by_severity": {severity: count for severity, count in open_alert_rows},
    }


def kpi_snapshot(db: Session) -> dict:
    latest_date = db.query(func.max(KPIMetric.metric_date)).scalar()
    if not latest_date:
        return {"metric_date": None, "metrics": {}}

    row = (
        db.query(
            func.avg(KPIMetric.deployment_frequency),
            func.avg(KPIMetric.change_failure_rate),
            func.avg(KPIMetric.mttr_hours),
            func.avg(KPIMetric.availability_percentage),
            func.avg(KPIMetric.cloud_cost),
            func.avg(KPIMetric.test_pass_rate),
        )
        .filter(KPIMetric.metric_date == latest_date)
        .one()
    )
    return {
        "metric_date": date_value(latest_date),
        "metrics": {
            "deployment_frequency": float(round(row[0] or 0, 2)),
            "change_failure_rate": float(round(row[1] or 0, 2)),
            "mttr_hours": float(round(row[2] or 0, 2)),
            "availability_percentage": float(round(row[3] or 0, 2)),
            "average_cloud_cost": float(round(row[4] or 0, 2)),
            "test_pass_rate": float(round(row[5] or 0, 2)),
        },
    }


def latest_kpi_payload(db: Session, application_id: int) -> dict | None:
    metric = get_latest_kpi(db, application_id)
    return kpi_to_dict(metric) if metric else None
