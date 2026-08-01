from collections import Counter, defaultdict

from sqlalchemy.orm import Session, joinedload

from ..models import Application, Dependency, ExternalDependency, ExternalSystem
from ..serializers import application_to_dict, dependency_to_dict, external_dependency_to_dict, external_system_to_dict


CRITICALITY_ORDER = {"Critical": 4, "High": 3, "Medium": 2, "Low": 1}


def _connection_weight(criticality: str | None) -> int:
    return CRITICALITY_ORDER.get(criticality or "", 0)


def get_connectivity_summary(db: Session) -> dict:
    applications = db.query(Application).all()
    internal_dependencies = db.query(Dependency).all()
    external_dependencies = db.query(ExternalDependency).options(joinedload(ExternalDependency.external_system)).all()
    external_systems = db.query(ExternalSystem).all()

    critical_internal = sum(1 for item in internal_dependencies if item.criticality in ["Critical", "High"])
    critical_external = sum(1 for item in external_dependencies if item.criticality in ["Critical", "High"])

    direction_counts = Counter(item.direction for item in external_dependencies)
    criticality_counts = Counter([item.criticality or "Unknown" for item in internal_dependencies])
    criticality_counts.update([item.criticality or "Unknown" for item in external_dependencies])
    protocol_counts = Counter([item.protocol or "Unknown" for item in internal_dependencies])
    protocol_counts.update([item.protocol or "Unknown" for item in external_dependencies])

    app_connection_counts: dict[int, dict] = {
        app.id: {
            "application_id": app.id,
            "app_code": app.app_code,
            "application": app.name,
            "domain": app.domain.name if app.domain else None,
            "risk_score": float(app.risk_score or 0),
            "in_scope_connections": 0,
            "out_scope_connections": 0,
            "critical_connections": 0,
            "total_daily_volume": 0,
        }
        for app in applications
    }

    for dependency in internal_dependencies:
        for app_id in [dependency.source_application_id, dependency.target_application_id]:
            app_connection_counts[app_id]["in_scope_connections"] += 1
            app_connection_counts[app_id]["total_daily_volume"] += float(dependency.volume_per_day or 0)
            if dependency.criticality in ["Critical", "High"]:
                app_connection_counts[app_id]["critical_connections"] += 1

    for dependency in external_dependencies:
        item = app_connection_counts[dependency.application_id]
        item["out_scope_connections"] += 1
        item["total_daily_volume"] += float(dependency.volume_per_day or 0)
        if dependency.criticality in ["Critical", "High"]:
            item["critical_connections"] += 1

    ranked_apps = sorted(
        app_connection_counts.values(),
        key=lambda item: (item["critical_connections"], item["in_scope_connections"] + item["out_scope_connections"], item["risk_score"]),
        reverse=True,
    )

    return {
        "cards": {
            "in_scope_applications": len(applications),
            "out_scope_systems": len(external_systems),
            "in_scope_connections": len(internal_dependencies),
            "out_scope_connections": len(external_dependencies),
            "critical_in_scope_connections": critical_internal,
            "critical_out_scope_connections": critical_external,
            "boundary_risk_connections": sum(
                1
                for item in external_dependencies
                if item.criticality in ["Critical", "High"]
                and item.external_system
                and item.external_system.data_sensitivity in ["Restricted", "Confidential"]
            ),
            "total_daily_transaction_volume": round(
                sum(float(item.volume_per_day or 0) for item in internal_dependencies)
                + sum(float(item.volume_per_day or 0) for item in external_dependencies),
                2,
            ),
        },
        "scope_breakdown": [
            {"scope": "In Scope", "connections": len(internal_dependencies), "critical": critical_internal},
            {"scope": "Out of Scope", "connections": len(external_dependencies), "critical": critical_external},
        ],
        "direction_distribution": [
            {"direction": direction, "connections": count}
            for direction, count in sorted(direction_counts.items())
        ],
        "criticality_distribution": [
            {"criticality": criticality, "connections": count}
            for criticality, count in sorted(criticality_counts.items(), key=lambda item: _connection_weight(item[0]), reverse=True)
        ],
        "protocol_distribution": [
            {"protocol": protocol, "connections": count}
            for protocol, count in sorted(protocol_counts.items(), key=lambda item: item[1], reverse=True)
        ],
        "top_connected_applications": ranked_apps[:10],
    }


def get_connectivity_graph(db: Session, scope: str = "all") -> dict:
    include_internal = scope in ["all", "in-scope"]
    include_external = scope in ["all", "out-of-scope"]

    nodes = []
    edges = []

    if include_internal or include_external:
        applications = db.query(Application).all()
        nodes.extend(
            {
                "id": f"app-{app.id}",
                "entity_id": app.id,
                "label": app.name,
                "code": app.app_code,
                "scope": "In Scope",
                "node_type": "Application",
                "domain": app.domain.name if app.domain else None,
                "risk_score": float(app.risk_score or 0),
                "readiness_score": float(app.readiness_score or 0),
                "criticality": app.business_criticality,
                "data_sensitivity": app.data_sensitivity,
            }
            for app in applications
        )

    if include_internal:
        internal_dependencies = (
            db.query(Dependency)
            .options(joinedload(Dependency.source_application), joinedload(Dependency.target_application))
            .all()
        )
        edges.extend(
            {
                "id": f"dep-{dependency.id}",
                "source": f"app-{dependency.source_application_id}",
                "target": f"app-{dependency.target_application_id}",
                "source_label": dependency.source_application.name,
                "target_label": dependency.target_application.name,
                "relationship_scope": "In Scope",
                "direction": "Internal",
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
            for dependency in internal_dependencies
        )

    if include_external:
        external_systems = db.query(ExternalSystem).all()
        nodes.extend(
            {
                "id": f"ext-{system.id}",
                "entity_id": system.id,
                "label": system.name,
                "code": system.system_code,
                "scope": "Out of Scope",
                "node_type": system.provider_type,
                "domain": system.owner_organization,
                "risk_score": None,
                "readiness_score": None,
                "criticality": system.business_criticality,
                "data_sensitivity": system.data_sensitivity,
            }
            for system in external_systems
        )

        external_dependencies = (
            db.query(ExternalDependency)
            .options(joinedload(ExternalDependency.application), joinedload(ExternalDependency.external_system))
            .all()
        )
        for dependency in external_dependencies:
            source = f"ext-{dependency.external_system_id}" if dependency.direction == "Inbound" else f"app-{dependency.application_id}"
            target = f"app-{dependency.application_id}" if dependency.direction == "Inbound" else f"ext-{dependency.external_system_id}"
            edges.append(
                {
                    "id": f"extdep-{dependency.id}",
                    "source": source,
                    "target": target,
                    "source_label": dependency.external_system.name if dependency.direction == "Inbound" else dependency.application.name,
                    "target_label": dependency.application.name if dependency.direction == "Inbound" else dependency.external_system.name,
                    "relationship_scope": "Out of Scope",
                    "direction": dependency.direction,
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
            )

    return {"nodes": nodes, "edges": edges}


def get_connectivity_matrix(db: Session) -> dict:
    domain_to_domain: dict[tuple[str, str], dict] = defaultdict(lambda: {"connections": 0, "critical": 0, "volume_per_day": 0})
    domain_to_external: dict[tuple[str, str, str], dict] = defaultdict(lambda: {"connections": 0, "critical": 0, "volume_per_day": 0})

    internal_dependencies = (
        db.query(Dependency)
        .options(
            joinedload(Dependency.source_application),
            joinedload(Dependency.target_application),
        )
        .all()
    )
    for dependency in internal_dependencies:
        source_domain = dependency.source_application.domain.name if dependency.source_application.domain else "Unknown"
        target_domain = dependency.target_application.domain.name if dependency.target_application.domain else "Unknown"
        key = (source_domain, target_domain)
        domain_to_domain[key]["connections"] += 1
        domain_to_domain[key]["volume_per_day"] += float(dependency.volume_per_day or 0)
        if dependency.criticality in ["Critical", "High"]:
            domain_to_domain[key]["critical"] += 1

    external_dependencies = (
        db.query(ExternalDependency)
        .options(joinedload(ExternalDependency.application), joinedload(ExternalDependency.external_system))
        .all()
    )
    for dependency in external_dependencies:
        domain = dependency.application.domain.name if dependency.application.domain else "Unknown"
        provider_type = dependency.external_system.provider_type or "Unknown"
        key = (domain, provider_type, dependency.direction)
        domain_to_external[key]["connections"] += 1
        domain_to_external[key]["volume_per_day"] += float(dependency.volume_per_day or 0)
        if dependency.criticality in ["Critical", "High"]:
            domain_to_external[key]["critical"] += 1

    domains = sorted({item for key in domain_to_domain for item in key})
    provider_types = sorted({key[1] for key in domain_to_external})

    return {
        "domains": domains,
        "external_provider_types": provider_types,
        "domain_to_domain": [
            {
                "source_domain": source,
                "target_domain": target,
                "connections": values["connections"],
                "critical": values["critical"],
                "volume_per_day": round(values["volume_per_day"], 2),
            }
            for (source, target), values in sorted(domain_to_domain.items())
        ],
        "domain_to_external": [
            {
                "domain": domain,
                "provider_type": provider_type,
                "direction": direction,
                "connections": values["connections"],
                "critical": values["critical"],
                "volume_per_day": round(values["volume_per_day"], 2),
            }
            for (domain, provider_type, direction), values in sorted(domain_to_external.items())
        ],
    }


def get_application_connectivity(db: Session, application_id: int) -> dict | None:
    application = db.get(Application, application_id)
    if not application:
        return None

    outgoing = (
        db.query(Dependency)
        .options(joinedload(Dependency.target_application))
        .filter(Dependency.source_application_id == application_id)
        .all()
    )
    incoming = (
        db.query(Dependency)
        .options(joinedload(Dependency.source_application))
        .filter(Dependency.target_application_id == application_id)
        .all()
    )
    external = (
        db.query(ExternalDependency)
        .options(joinedload(ExternalDependency.external_system), joinedload(ExternalDependency.application))
        .filter(ExternalDependency.application_id == application_id)
        .all()
    )

    connected_domains = {
        dependency.target_application.domain.name
        for dependency in outgoing
        if dependency.target_application and dependency.target_application.domain
    }
    connected_domains.update(
        dependency.source_application.domain.name
        for dependency in incoming
        if dependency.source_application and dependency.source_application.domain
    )
    provider_types = {
        dependency.external_system.provider_type
        for dependency in external
        if dependency.external_system and dependency.external_system.provider_type
    }
    all_connections = [*outgoing, *incoming, *external]

    return {
        "application": application_to_dict(application),
        "blast_radius": {
            "direct_connection_count": len(all_connections),
            "in_scope_inbound_count": len(incoming),
            "in_scope_outbound_count": len(outgoing),
            "out_scope_connection_count": len(external),
            "critical_connection_count": sum(1 for item in all_connections if item.criticality in ["Critical", "High"]),
            "connected_domain_count": len(connected_domains),
            "external_provider_type_count": len(provider_types),
            "total_daily_volume": round(sum(float(item.volume_per_day or 0) for item in all_connections), 2),
        },
        "in_scope": {
            "outgoing": [dependency_to_dict(item) for item in outgoing],
            "incoming": [dependency_to_dict(item) for item in incoming],
        },
        "out_of_scope": [external_dependency_to_dict(item) for item in external],
        "connected_domains": sorted(connected_domains),
        "external_provider_types": sorted(provider_types),
    }


def get_critical_paths(db: Session, limit: int = 20) -> list[dict]:
    internal = (
        db.query(Dependency)
        .options(joinedload(Dependency.source_application), joinedload(Dependency.target_application))
        .filter(Dependency.criticality.in_(["Critical", "High"]))
        .all()
    )
    external = (
        db.query(ExternalDependency)
        .options(joinedload(ExternalDependency.application), joinedload(ExternalDependency.external_system))
        .filter(ExternalDependency.criticality.in_(["Critical", "High"]))
        .all()
    )

    paths = [
        {
            "id": f"dep-{dependency.id}",
            "scope": "In Scope",
            "source": dependency.source_application.name,
            "target": dependency.target_application.name,
            "source_domain": dependency.source_application.domain.name if dependency.source_application.domain else None,
            "target_domain": dependency.target_application.domain.name if dependency.target_application.domain else None,
            "criticality": dependency.criticality,
            "protocol": dependency.protocol,
            "integration_type": dependency.integration_type,
            "data_flow": dependency.data_flow,
            "volume_per_day": float(dependency.volume_per_day or 0),
            "latency_sla_ms": float(dependency.latency_sla_ms or 0),
            "status": dependency.status,
            "risk_score": max(float(dependency.source_application.risk_score or 0), float(dependency.target_application.risk_score or 0)),
        }
        for dependency in internal
    ]
    paths.extend(
        {
            "id": f"extdep-{dependency.id}",
            "scope": "Out of Scope",
            "source": dependency.external_system.name if dependency.direction == "Inbound" else dependency.application.name,
            "target": dependency.application.name if dependency.direction == "Inbound" else dependency.external_system.name,
            "source_domain": dependency.external_system.provider_type if dependency.direction == "Inbound" else dependency.application.domain.name,
            "target_domain": dependency.application.domain.name if dependency.direction == "Inbound" else dependency.external_system.provider_type,
            "criticality": dependency.criticality,
            "protocol": dependency.protocol,
            "integration_type": dependency.integration_type,
            "data_flow": dependency.data_flow,
            "volume_per_day": float(dependency.volume_per_day or 0),
            "latency_sla_ms": float(dependency.latency_sla_ms or 0),
            "status": dependency.status,
            "risk_score": float(dependency.application.risk_score or 0),
        }
        for dependency in external
    )

    return sorted(
        paths,
        key=lambda item: (_connection_weight(item["criticality"]), item["risk_score"], item["volume_per_day"]),
        reverse=True,
    )[:limit]
