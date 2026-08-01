from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from ..database import get_db
from ..services.connectivity_service import (
    get_application_connectivity,
    get_connectivity_graph,
    get_connectivity_matrix,
    get_connectivity_summary,
    get_critical_paths,
)

router = APIRouter(prefix="/connectivity", tags=["connectivity"])


@router.get("/summary")
def connectivity_summary(db: Session = Depends(get_db)):
    return get_connectivity_summary(db)


@router.get("/graph")
def connectivity_graph(
    scope: str = Query(default="all", pattern="^(all|in-scope|out-of-scope)$"),
    db: Session = Depends(get_db),
):
    return get_connectivity_graph(db, scope)


@router.get("/matrix")
def connectivity_matrix(db: Session = Depends(get_db)):
    return get_connectivity_matrix(db)


@router.get("/applications/{application_id}")
def application_connectivity(application_id: int, db: Session = Depends(get_db)):
    payload = get_application_connectivity(db, application_id)
    if not payload:
        raise HTTPException(status_code=404, detail="Application not found")
    return payload


@router.get("/critical-paths")
def critical_paths(limit: int = Query(default=20, ge=1, le=100), db: Session = Depends(get_db)):
    return get_critical_paths(db, limit)
