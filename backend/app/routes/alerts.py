from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import func
from sqlalchemy.orm import Session, joinedload

from ..database import get_db
from ..models import Alert
from ..serializers import alert_to_dict
from ..services.alert_service import generate_alerts, resolve_alert

router = APIRouter(prefix="/alerts", tags=["alerts"])


@router.get("")
def list_alerts(
    status: str | None = Query(default=None),
    severity: str | None = Query(default=None),
    alert_type: str | None = Query(default=None),
    db: Session = Depends(get_db),
):
    query = db.query(Alert).options(joinedload(Alert.application), joinedload(Alert.wave))
    if status:
        query = query.filter(Alert.status == status)
    if severity:
        query = query.filter(Alert.severity == severity)
    if alert_type:
        query = query.filter(Alert.alert_type == alert_type)
    alerts = query.order_by(Alert.created_at.desc()).all()
    return [alert_to_dict(alert) for alert in alerts]


@router.get("/summary")
def alert_summary(db: Session = Depends(get_db)):
    by_severity = (
        db.query(Alert.severity, Alert.status, func.count(Alert.id))
        .group_by(Alert.severity, Alert.status)
        .all()
    )
    by_type = (
        db.query(Alert.alert_type, func.count(Alert.id))
        .filter(Alert.status == "open")
        .group_by(Alert.alert_type)
        .order_by(func.count(Alert.id).desc())
        .all()
    )
    return {
        "by_severity_and_status": [
            {"severity": severity, "status": status, "count": count}
            for severity, status, count in by_severity
        ],
        "open_by_type": [{"alert_type": alert_type, "count": count} for alert_type, count in by_type],
    }


@router.post("/generate")
def generate(db: Session = Depends(get_db)):
    alerts = generate_alerts(db)
    return {"generated": len(alerts), "alerts": [alert_to_dict(alert) for alert in alerts]}


@router.put("/{alert_id}/resolve")
def resolve(alert_id: int, db: Session = Depends(get_db)):
    alert = resolve_alert(db, alert_id)
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")
    return alert_to_dict(alert)
