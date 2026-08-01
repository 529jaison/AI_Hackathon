from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session, joinedload

from ..database import get_db
from ..models import Application, Dependency

router = APIRouter(prefix="/dependencies", tags=["dependencies"])


@router.get("")
def dependency_graph(db: Session = Depends(get_db)):
    applications = db.query(Application).all()
    dependencies = (
        db.query(Dependency)
        .options(joinedload(Dependency.source_application), joinedload(Dependency.target_application))
        .all()
    )

    return {
        "nodes": [
            {
                "id": app.id,
                "label": app.name,
                "app_code": app.app_code,
                "risk_score": float(app.risk_score or 0),
                "readiness_score": float(app.readiness_score or 0),
            }
            for app in applications
        ],
        "edges": [
            {
                "id": dependency.id,
                "source": dependency.source_application_id,
                "target": dependency.target_application_id,
                "source_label": dependency.source_application.name,
                "target_label": dependency.target_application.name,
                "dependency_type": dependency.dependency_type,
                "integration_type": dependency.integration_type,
                "protocol": dependency.protocol,
                "data_flow": dependency.data_flow,
                "criticality": dependency.criticality,
                "latency_sla_ms": float(dependency.latency_sla_ms or 0),
                "volume_per_day": float(dependency.volume_per_day or 0),
                "status": dependency.status,
                "last_validated_date": dependency.last_validated_date.isoformat() if dependency.last_validated_date else None,
            }
            for dependency in dependencies
        ],
    }


@router.get("/clusters")
def dependency_clusters(db: Session = Depends(get_db)):
    applications = {app.id: app for app in db.query(Application).all()}
    dependencies = db.query(Dependency).all()
    adjacency: dict[int, set[int]] = {app_id: set() for app_id in applications}

    for dependency in dependencies:
        adjacency.setdefault(dependency.source_application_id, set()).add(dependency.target_application_id)
        adjacency.setdefault(dependency.target_application_id, set()).add(dependency.source_application_id)

    rows = []
    for app_id, related_ids in adjacency.items():
        app = applications[app_id]
        related_apps = [applications[item] for item in related_ids if item in applications]
        related_risk = sum(float(item.risk_score or 0) for item in related_apps)
        cluster_size = len(related_apps) + 1
        cluster_risk = round((float(app.risk_score or 0) + related_risk) / cluster_size, 2)
        critical_edges = sum(
            1
            for dependency in dependencies
            if dependency.criticality == "Critical"
            and (dependency.source_application_id == app_id or dependency.target_application_id == app_id)
        )
        rows.append(
            {
                "application_id": app.id,
                "application": app.name,
                "app_code": app.app_code,
                "domain": app.domain.name if app.domain else None,
                "wave": app.wave.name if app.wave else None,
                "direct_dependency_count": len(related_apps),
                "critical_dependency_count": critical_edges,
                "cluster_risk_score": cluster_risk,
                "connected_applications": [
                    {
                        "application_id": item.id,
                        "application": item.name,
                        "risk_score": float(item.risk_score or 0),
                    }
                    for item in sorted(related_apps, key=lambda related: related.name)
                ],
            }
        )

    return sorted(rows, key=lambda item: (item["cluster_risk_score"], item["critical_dependency_count"]), reverse=True)
