from datetime import date, timedelta

from sqlalchemy import case, func, or_
from sqlalchemy.orm import Session

from ..models import Alert, Application, CostOptimizationItem, KPIMetric, SecurityFinding, Wave, WaveGate


def get_summary(db: Session) -> dict:
    total_apps = db.query(func.count(Application.id)).scalar() or 0
    migrated_apps = (
        db.query(func.count(Application.id))
        .filter(Application.modernization_status == "Completed")
        .scalar()
        or 0
    )
    in_progress_apps = (
        db.query(func.count(Application.id))
        .filter(Application.modernization_status == "In Progress")
        .scalar()
        or 0
    )
    blocked_apps = (
        db.query(func.count(Application.id))
        .filter(Application.modernization_status == "Blocked")
        .scalar()
        or 0
    )
    high_risk_apps = db.query(func.count(Application.id)).filter(Application.risk_score >= 61).scalar() or 0
    active_alerts = db.query(func.count(Alert.id)).filter(Alert.status == "open").scalar() or 0
    support_events_90_days = (
        db.query(func.count(Application.id))
        .filter(or_(Application.eol_date.between(date.today(), date.today() + timedelta(days=90)), Application.eos_date.between(date.today(), date.today() + timedelta(days=90))))
        .scalar()
        or 0
    )
    critical_security_findings = (
        db.query(func.count(SecurityFinding.id))
        .filter(SecurityFinding.severity == "Critical", SecurityFinding.status == "open")
        .scalar()
        or 0
    )
    pending_wave_gates = (
        db.query(func.count(WaveGate.id))
        .filter(WaveGate.status.in_(["Pending", "At Risk", "Blocked"]))
        .scalar()
        or 0
    )
    potential_monthly_savings = (
        db.query(func.sum(CostOptimizationItem.estimated_monthly_savings))
        .filter(CostOptimizationItem.status.in_(["identified", "approved", "in progress"]))
        .scalar()
        or 0
    )

    averages = db.query(
        func.avg(Application.readiness_score),
        func.avg(Application.risk_score),
        func.avg(KPIMetric.availability_percentage),
        func.avg(KPIMetric.cloud_cost),
    ).outerjoin(KPIMetric, KPIMetric.application_id == Application.id).one()

    status_rows = (
        db.query(Application.modernization_status, func.count(Application.id))
        .group_by(Application.modernization_status)
        .all()
    )

    wave_rows = (
        db.query(Wave.name, Wave.status, Wave.completion_percentage)
        .order_by(Wave.id)
        .all()
    )

    risk_bucket = case(
        (Application.risk_score >= 81, "Critical"),
        (Application.risk_score >= 61, "High"),
        (Application.risk_score >= 31, "Medium"),
        else_="Low",
    ).label("risk_level")
    risk_distribution = db.query(
        risk_bucket,
        func.count(Application.id),
    ).group_by(risk_bucket).all()

    return {
        "cards": {
            "total_applications": total_apps,
            "completed": migrated_apps,
            "in_progress": in_progress_apps,
            "blocked": blocked_apps,
            "completion_percentage": round((migrated_apps / total_apps) * 100, 2) if total_apps else 0,
            "high_risk_applications": high_risk_apps,
            "active_alerts": active_alerts,
            "average_readiness": float(round(averages[0] or 0, 2)),
            "average_risk": float(round(averages[1] or 0, 2)),
            "average_availability": float(round(averages[2] or 0, 2)),
            "average_cloud_cost": float(round(averages[3] or 0, 2)),
            "support_events_90_days": support_events_90_days,
            "critical_security_findings": critical_security_findings,
            "pending_wave_gates": pending_wave_gates,
            "potential_monthly_savings": float(round(potential_monthly_savings or 0, 2)),
        },
        "status_distribution": [
            {"status": status or "Unknown", "count": count} for status, count in status_rows
        ],
        "wave_progress": [
            {"name": name, "status": status, "completion_percentage": float(completion)}
            for name, status, completion in wave_rows
        ],
        "risk_distribution": [
            {"risk_level": level, "count": count} for level, count in risk_distribution
        ],
    }
