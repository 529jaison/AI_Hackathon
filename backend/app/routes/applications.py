from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session, joinedload

from ..database import get_db
from ..models import Alert, Application, CostOptimizationItem, Dependency, KPIMetric, ReadinessCheck, SecurityFinding
from ..serializers import alert_to_dict, application_to_dict, cost_item_to_dict, kpi_to_dict, readiness_check_to_dict
from ..services.insight_service import application_risk_breakdown, latest_kpi_payload, readiness_summary

router = APIRouter(prefix="/applications", tags=["applications"])


@router.get("")
def list_applications(
    status: str | None = Query(default=None),
    domain_id: int | None = Query(default=None),
    wave_id: int | None = Query(default=None),
    min_risk: float | None = Query(default=None),
    db: Session = Depends(get_db),
):
    query = db.query(Application).options(joinedload(Application.domain), joinedload(Application.wave))

    if status:
        query = query.filter(Application.modernization_status == status)
    if domain_id:
        query = query.filter(Application.domain_id == domain_id)
    if wave_id:
        query = query.filter(Application.wave_id == wave_id)
    if min_risk is not None:
        query = query.filter(Application.risk_score >= min_risk)

    return [application_to_dict(application) for application in query.order_by(Application.risk_score.desc()).all()]


@router.get("/{application_id}")
def get_application(application_id: int, db: Session = Depends(get_db)):
    application = (
        db.query(Application)
        .options(joinedload(Application.domain), joinedload(Application.wave))
        .filter(Application.id == application_id)
        .first()
    )
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")

    security_findings = (
        db.query(SecurityFinding)
        .filter(SecurityFinding.application_id == application_id)
        .order_by(SecurityFinding.identified_date.desc())
        .all()
    )
    kpis = (
        db.query(KPIMetric)
        .filter(KPIMetric.application_id == application_id)
        .order_by(KPIMetric.metric_date)
        .all()
    )
    readiness_checks = (
        db.query(ReadinessCheck)
        .filter(ReadinessCheck.application_id == application_id)
        .order_by(ReadinessCheck.category, ReadinessCheck.check_name)
        .all()
    )
    outgoing_dependencies = (
        db.query(Dependency)
        .options(joinedload(Dependency.target_application))
        .filter(Dependency.source_application_id == application_id)
        .all()
    )
    incoming_dependencies = (
        db.query(Dependency)
        .options(joinedload(Dependency.source_application))
        .filter(Dependency.target_application_id == application_id)
        .all()
    )
    alerts = (
        db.query(Alert)
        .options(joinedload(Alert.application), joinedload(Alert.wave))
        .filter(Alert.application_id == application_id)
        .order_by(Alert.created_at.desc())
        .all()
    )
    costs = (
        db.query(CostOptimizationItem)
        .filter(CostOptimizationItem.application_id == application_id)
        .order_by(CostOptimizationItem.estimated_monthly_savings.desc())
        .all()
    )

    payload = application_to_dict(application)
    payload["risk_breakdown"] = application_risk_breakdown(db, application)
    payload["latest_kpi"] = latest_kpi_payload(db, application_id)
    payload["readiness_summary"] = readiness_summary(readiness_checks)
    payload["readiness_checks"] = [readiness_check_to_dict(check) for check in readiness_checks]
    payload["security_findings"] = [
        {
            "id": finding.id,
            "severity": finding.severity,
            "finding_type": finding.finding_type,
            "description": finding.description,
            "status": finding.status,
            "identified_date": finding.identified_date.isoformat() if finding.identified_date else None,
        }
        for finding in security_findings
    ]
    payload["kpis"] = [kpi_to_dict(metric) for metric in kpis]
    payload["dependencies"] = {
        "outgoing": [
            {
                "id": dependency.id,
                "target_application_id": dependency.target_application_id,
                "target_application": dependency.target_application.name,
                "dependency_type": dependency.dependency_type,
                "criticality": dependency.criticality,
            }
            for dependency in outgoing_dependencies
        ],
        "incoming": [
            {
                "id": dependency.id,
                "source_application_id": dependency.source_application_id,
                "source_application": dependency.source_application.name,
                "dependency_type": dependency.dependency_type,
                "criticality": dependency.criticality,
            }
            for dependency in incoming_dependencies
        ],
    }
    payload["alerts"] = [alert_to_dict(alert) for alert in alerts]
    payload["cost_optimization"] = [cost_item_to_dict(item) for item in costs]
    return payload


@router.get("/{application_id}/risk-breakdown")
def get_application_risk_breakdown(application_id: int, db: Session = Depends(get_db)):
    application = db.get(Application, application_id)
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")
    return application_risk_breakdown(db, application)


@router.get("/{application_id}/kpi-history")
def get_application_kpi_history(application_id: int, db: Session = Depends(get_db)):
    application = db.get(Application, application_id)
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")
    metrics = (
        db.query(KPIMetric)
        .filter(KPIMetric.application_id == application_id)
        .order_by(KPIMetric.metric_date)
        .all()
    )
    return [
        {
            **kpi_to_dict(metric),
            "date": metric.metric_date.isoformat(),
        }
        for metric in metrics
    ]
