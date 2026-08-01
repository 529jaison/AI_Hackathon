from datetime import date

from fastapi import APIRouter, Depends, Query
from sqlalchemy import func
from sqlalchemy.orm import Session, joinedload

from ..database import get_db
from ..models import Application, KPIMetric
from ..serializers import kpi_to_dict

router = APIRouter(prefix="/kpis", tags=["kpis"])


@router.get("/trends")
def kpi_trends(
    domain_id: int | None = Query(default=None),
    wave_id: int | None = Query(default=None),
    start_date: date | None = Query(default=None),
    end_date: date | None = Query(default=None),
    db: Session = Depends(get_db),
):
    query = db.query(
        KPIMetric.metric_date,
        func.avg(KPIMetric.deployment_frequency),
        func.avg(KPIMetric.change_failure_rate),
        func.avg(KPIMetric.mttr_hours),
        func.avg(KPIMetric.availability_percentage),
        func.avg(KPIMetric.cloud_cost),
        func.avg(KPIMetric.test_pass_rate),
    ).join(Application, Application.id == KPIMetric.application_id)

    if domain_id:
        query = query.filter(Application.domain_id == domain_id)
    if wave_id:
        query = query.filter(Application.wave_id == wave_id)
    if start_date:
        query = query.filter(KPIMetric.metric_date >= start_date)
    if end_date:
        query = query.filter(KPIMetric.metric_date <= end_date)

    rows = query.group_by(KPIMetric.metric_date).order_by(KPIMetric.metric_date).all()
    return [
        {
            "metric_date": metric_date.isoformat(),
            "deployment_frequency": float(round(deployment_frequency or 0, 2)),
            "change_failure_rate": float(round(change_failure_rate or 0, 2)),
            "mttr_hours": float(round(mttr_hours or 0, 2)),
            "availability_percentage": float(round(availability_percentage or 0, 2)),
            "average_cloud_cost": float(round(cloud_cost or 0, 2)),
            "test_pass_rate": float(round(test_pass_rate or 0, 2)),
        }
        for (
            metric_date,
            deployment_frequency,
            change_failure_rate,
            mttr_hours,
            availability_percentage,
            cloud_cost,
            test_pass_rate,
        ) in rows
    ]


@router.get("")
def list_kpis(
    application_id: int | None = Query(default=None),
    start_date: date | None = Query(default=None),
    end_date: date | None = Query(default=None),
    db: Session = Depends(get_db),
):
    query = db.query(KPIMetric).options(joinedload(KPIMetric.application))
    if application_id:
        query = query.filter(KPIMetric.application_id == application_id)
    if start_date:
        query = query.filter(KPIMetric.metric_date >= start_date)
    if end_date:
        query = query.filter(KPIMetric.metric_date <= end_date)

    return [kpi_to_dict(metric) for metric in query.order_by(KPIMetric.metric_date).all()]
