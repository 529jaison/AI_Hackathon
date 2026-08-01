from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import func
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Alert, Application, CostOptimizationItem, Domain, KPIMetric, SecurityFinding
from ..serializers import alert_to_dict, application_to_dict, cost_item_to_dict

router = APIRouter(prefix="/domains", tags=["domains"])


@router.get("")
def list_domains(db: Session = Depends(get_db)):
    rows = (
        db.query(
            Domain,
            func.count(Application.id).label("application_count"),
            func.avg(Application.risk_score).label("average_risk"),
            func.avg(Application.readiness_score).label("average_readiness"),
            func.avg(KPIMetric.availability_percentage).label("average_availability"),
            func.sum(KPIMetric.cloud_cost).label("cloud_cost"),
        )
        .outerjoin(Application, Application.domain_id == Domain.id)
        .outerjoin(KPIMetric, KPIMetric.application_id == Application.id)
        .group_by(Domain.id)
        .order_by(Domain.name)
        .all()
    )
    return [
        {
            "id": domain.id,
            "name": domain.name,
            "owner": domain.owner,
            "description": domain.description,
            "application_count": application_count,
            "average_risk": float(round(average_risk or 0, 2)),
            "average_readiness": float(round(average_readiness or 0, 2)),
            "average_availability": float(round(average_availability or 0, 2)),
            "cloud_cost": float(round(cloud_cost or 0, 2)),
        }
        for domain, application_count, average_risk, average_readiness, average_availability, cloud_cost in rows
    ]


@router.get("/{domain_id}")
def get_domain_detail(domain_id: int, db: Session = Depends(get_db)):
    domain = db.get(Domain, domain_id)
    if not domain:
        raise HTTPException(status_code=404, detail="Domain not found")

    applications = (
        db.query(Application)
        .filter(Application.domain_id == domain_id)
        .order_by(Application.risk_score.desc())
        .all()
    )
    app_ids = [app.id for app in applications]
    security_findings = (
        db.query(SecurityFinding)
        .filter(SecurityFinding.application_id.in_(app_ids), SecurityFinding.status == "open")
        .order_by(SecurityFinding.severity, SecurityFinding.identified_date.desc())
        .all()
        if app_ids
        else []
    )
    cost_items = (
        db.query(CostOptimizationItem)
        .filter(CostOptimizationItem.application_id.in_(app_ids))
        .order_by(CostOptimizationItem.estimated_monthly_savings.desc())
        .all()
        if app_ids
        else []
    )
    alerts = (
        db.query(Alert)
        .filter(Alert.application_id.in_(app_ids))
        .order_by(Alert.created_at.desc())
        .all()
        if app_ids
        else []
    )

    return {
        "id": domain.id,
        "name": domain.name,
        "owner": domain.owner,
        "description": domain.description,
        "application_count": len(applications),
        "average_risk": round(sum(float(app.risk_score or 0) for app in applications) / len(applications), 2) if applications else 0,
        "average_readiness": round(sum(float(app.readiness_score or 0) for app in applications) / len(applications), 2) if applications else 0,
        "high_risk_applications": [application_to_dict(app) for app in applications if float(app.risk_score or 0) >= 61],
        "applications": [application_to_dict(app) for app in applications],
        "open_security_findings": [
            {
                "id": finding.id,
                "application_id": finding.application_id,
                "severity": finding.severity,
                "finding_type": finding.finding_type,
                "description": finding.description,
                "identified_date": finding.identified_date.isoformat() if finding.identified_date else None,
            }
            for finding in security_findings
        ],
        "cost_opportunities": [cost_item_to_dict(item) for item in cost_items],
        "alerts": [alert_to_dict(alert) for alert in alerts],
    }
