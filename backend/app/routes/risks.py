from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Application, Domain, Wave
from ..serializers import application_to_dict, risk_level

router = APIRouter(prefix="/risks", tags=["risks"])


@router.get("/heatmap")
def risk_heatmap(db: Session = Depends(get_db)):
    rows = (
        db.query(
            Domain.name.label("domain"),
            Wave.name.label("wave"),
            func.avg(Application.risk_score).label("risk_score"),
            func.count(Application.id).label("application_count"),
        )
        .join(Domain, Application.domain_id == Domain.id)
        .join(Wave, Application.wave_id == Wave.id)
        .group_by(Domain.name, Wave.name)
        .order_by(Domain.name, Wave.name)
        .all()
    )
    return [
        {
            "domain": domain,
            "wave": wave,
            "risk_score": float(round(score or 0, 2)),
            "risk_level": risk_level(float(score or 0)),
            "application_count": application_count,
        }
        for domain, wave, score, application_count in rows
    ]


@router.get("/top")
def top_risks(limit: int = 5, db: Session = Depends(get_db)):
    apps = db.query(Application).order_by(Application.risk_score.desc()).limit(limit).all()
    return [application_to_dict(app) for app in apps]
