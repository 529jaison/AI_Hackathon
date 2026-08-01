from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import func
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Alert, Application, Wave, WaveGate
from ..serializers import alert_to_dict, application_to_dict, wave_gate_to_dict

router = APIRouter(prefix="/waves", tags=["waves"])


@router.get("")
def list_waves(db: Session = Depends(get_db)):
    rows = (
        db.query(
            Wave,
            func.count(Application.id).label("application_count"),
            func.avg(Application.risk_score).label("average_risk"),
            func.avg(Application.readiness_score).label("average_readiness"),
        )
        .outerjoin(Application, Application.wave_id == Wave.id)
        .group_by(Wave.id)
        .order_by(Wave.id)
        .all()
    )
    return [
        {
            "id": wave.id,
            "name": wave.name,
            "status": wave.status,
            "start_date": wave.start_date.isoformat() if wave.start_date else None,
            "target_end_date": wave.target_end_date.isoformat() if wave.target_end_date else None,
            "actual_end_date": wave.actual_end_date.isoformat() if wave.actual_end_date else None,
            "completion_percentage": float(wave.completion_percentage or 0),
            "application_count": application_count,
            "average_risk": float(round(average_risk or 0, 2)),
            "average_readiness": float(round(average_readiness or 0, 2)),
        }
        for wave, application_count, average_risk, average_readiness in rows
    ]


@router.get("/{wave_id}")
def get_wave_detail(wave_id: int, db: Session = Depends(get_db)):
    wave = db.get(Wave, wave_id)
    if not wave:
        raise HTTPException(status_code=404, detail="Wave not found")

    applications = (
        db.query(Application)
        .filter(Application.wave_id == wave_id)
        .order_by(Application.risk_score.desc())
        .all()
    )
    status_rows = (
        db.query(Application.modernization_status, func.count(Application.id))
        .filter(Application.wave_id == wave_id)
        .group_by(Application.modernization_status)
        .all()
    )
    gates = db.query(WaveGate).filter(WaveGate.wave_id == wave_id).order_by(WaveGate.due_date).all()
    alerts = (
        db.query(Alert)
        .filter(Alert.wave_id == wave_id)
        .order_by(Alert.created_at.desc())
        .all()
    )

    blockers = [
        application_to_dict(app)
        for app in applications
        if app.modernization_status == "Blocked" or float(app.risk_score or 0) >= 80 or float(app.readiness_score or 0) < 50
    ]

    return {
        "id": wave.id,
        "name": wave.name,
        "status": wave.status,
        "start_date": wave.start_date.isoformat() if wave.start_date else None,
        "target_end_date": wave.target_end_date.isoformat() if wave.target_end_date else None,
        "actual_end_date": wave.actual_end_date.isoformat() if wave.actual_end_date else None,
        "completion_percentage": float(wave.completion_percentage or 0),
        "application_count": len(applications),
        "average_risk": round(sum(float(app.risk_score or 0) for app in applications) / len(applications), 2) if applications else 0,
        "average_readiness": round(sum(float(app.readiness_score or 0) for app in applications) / len(applications), 2) if applications else 0,
        "status_distribution": [{"status": status or "Unknown", "count": count} for status, count in status_rows],
        "gates": [wave_gate_to_dict(gate) for gate in gates],
        "blockers": blockers,
        "alerts": [alert_to_dict(alert) for alert in alerts],
        "applications": [application_to_dict(app) for app in applications],
    }
