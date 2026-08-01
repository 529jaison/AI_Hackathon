from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from ..services.dashboard_service import get_summary
from ..services.insight_service import kpi_snapshot, portfolio_insights

router = APIRouter(prefix="/dashboard", tags=["dashboard"])


@router.get("/summary")
def dashboard_summary(db: Session = Depends(get_db)):
    return get_summary(db)


@router.get("/deep-dive")
def dashboard_deep_dive(db: Session = Depends(get_db)):
    summary = get_summary(db)
    insights = portfolio_insights(db)
    insights["kpi_snapshot"] = kpi_snapshot(db)
    return {
        "summary": summary,
        "insights": insights,
    }
