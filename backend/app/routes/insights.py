from fastapi import APIRouter, Depends, Query
from sqlalchemy import func
from sqlalchemy.orm import Session, joinedload

from ..database import get_db
from ..models import Application, CostOptimizationItem, ReadinessCheck, SecurityFinding
from ..serializers import cost_item_to_dict, readiness_check_to_dict
from ..services.insight_service import kpi_snapshot, portfolio_insights

router = APIRouter(prefix="/insights", tags=["insights"])


@router.get("/portfolio")
def get_portfolio_insights(db: Session = Depends(get_db)):
    payload = portfolio_insights(db)
    payload["kpi_snapshot"] = kpi_snapshot(db)
    return payload


@router.get("/readiness-matrix")
def readiness_matrix(db: Session = Depends(get_db)):
    rows = (
        db.query(ReadinessCheck)
        .options(joinedload(ReadinessCheck.application))
        .order_by(ReadinessCheck.category, ReadinessCheck.status, ReadinessCheck.application_id)
        .all()
    )
    return [
        {
            **readiness_check_to_dict(check),
            "application": check.application.name,
            "app_code": check.application.app_code,
            "domain": check.application.domain.name if check.application.domain else None,
            "wave": check.application.wave.name if check.application.wave else None,
        }
        for check in rows
    ]


@router.get("/cost-opportunities")
def cost_opportunities(
    status: str | None = Query(default=None),
    min_savings: float | None = Query(default=None),
    db: Session = Depends(get_db),
):
    query = db.query(CostOptimizationItem).options(joinedload(CostOptimizationItem.application))
    if status:
        query = query.filter(CostOptimizationItem.status == status)
    if min_savings is not None:
        query = query.filter(CostOptimizationItem.estimated_monthly_savings >= min_savings)

    return [
        {
            **cost_item_to_dict(item),
            "app_code": item.application.app_code,
            "domain": item.application.domain.name if item.application.domain else None,
            "wave": item.application.wave.name if item.application.wave else None,
        }
        for item in query.order_by(CostOptimizationItem.estimated_monthly_savings.desc()).all()
    ]


@router.get("/security-findings")
def security_findings(
    status: str | None = Query(default="open"),
    severity: str | None = Query(default=None),
    db: Session = Depends(get_db),
):
    query = db.query(SecurityFinding).options(joinedload(SecurityFinding.application))
    if status:
        query = query.filter(SecurityFinding.status == status)
    if severity:
        query = query.filter(SecurityFinding.severity == severity)

    return [
        {
            "id": finding.id,
            "application_id": finding.application_id,
            "application": finding.application.name,
            "app_code": finding.application.app_code,
            "domain": finding.application.domain.name if finding.application.domain else None,
            "wave": finding.application.wave.name if finding.application.wave else None,
            "severity": finding.severity,
            "finding_type": finding.finding_type,
            "description": finding.description,
            "status": finding.status,
            "identified_date": finding.identified_date.isoformat() if finding.identified_date else None,
            "resolved_date": finding.resolved_date.isoformat() if finding.resolved_date else None,
        }
        for finding in query.order_by(SecurityFinding.identified_date.desc()).all()
    ]


@router.get("/risk-register")
def risk_register(min_score: float = Query(default=0), db: Session = Depends(get_db)):
    security_counts = (
        db.query(
            SecurityFinding.application_id.label("application_id"),
            func.count(SecurityFinding.id).label("open_security_findings"),
        )
        .filter(SecurityFinding.status == "open")
        .group_by(SecurityFinding.application_id)
        .subquery()
    )
    cost_savings = (
        db.query(
            CostOptimizationItem.application_id.label("application_id"),
            func.sum(CostOptimizationItem.estimated_monthly_savings).label("potential_savings"),
        )
        .filter(CostOptimizationItem.status.in_(["identified", "approved", "in progress"]))
        .group_by(CostOptimizationItem.application_id)
        .subquery()
    )
    rows = (
        db.query(
            Application,
            security_counts.c.open_security_findings,
            cost_savings.c.potential_savings,
        )
        .outerjoin(security_counts, security_counts.c.application_id == Application.id)
        .outerjoin(cost_savings, cost_savings.c.application_id == Application.id)
        .filter(Application.risk_score >= min_score)
        .order_by(Application.risk_score.desc())
        .all()
    )
    return [
        {
            "application_id": app.id,
            "app_code": app.app_code,
            "application": app.name,
            "domain": app.domain.name if app.domain else None,
            "wave": app.wave.name if app.wave else None,
            "status": app.modernization_status,
            "readiness_score": float(app.readiness_score or 0),
            "risk_score": float(app.risk_score or 0),
            "open_security_findings": int(open_security_findings or 0),
            "potential_monthly_savings": float(potential_savings or 0),
        }
        for app, open_security_findings, potential_savings in rows
    ]
