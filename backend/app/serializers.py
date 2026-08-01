from decimal import Decimal


def number(value):
    if isinstance(value, Decimal):
        return float(value)
    return value


def date_value(value):
    return value.isoformat() if value else None


def application_to_dict(application):
    return {
        "id": application.id,
        "app_code": application.app_code,
        "name": application.name,
        "owner": application.owner,
        "domain": application.domain.name if application.domain else None,
        "domain_id": application.domain_id,
        "wave": application.wave.name if application.wave else None,
        "wave_id": application.wave_id,
        "current_platform": application.current_platform,
        "target_platform": application.target_platform,
        "business_criticality": application.business_criticality,
        "data_sensitivity": application.data_sensitivity,
        "migration_pattern": application.migration_pattern,
        "target_region": application.target_region,
        "rto_minutes": number(application.rto_minutes),
        "rpo_minutes": number(application.rpo_minutes),
        "last_assessment_date": date_value(application.last_assessment_date),
        "modernization_status": application.modernization_status,
        "readiness_score": number(application.readiness_score),
        "risk_score": number(application.risk_score),
        "risk_level": risk_level(number(application.risk_score) or 0),
        "eol_date": date_value(application.eol_date),
        "eos_date": date_value(application.eos_date),
    }


def alert_to_dict(alert):
    return {
        "id": alert.id,
        "application_id": alert.application_id,
        "application": alert.application.name if alert.application else None,
        "wave_id": alert.wave_id,
        "wave": alert.wave.name if alert.wave else None,
        "alert_type": alert.alert_type,
        "severity": alert.severity,
        "message": alert.message,
        "status": alert.status,
        "created_at": date_value(alert.created_at),
        "resolved_at": date_value(alert.resolved_at),
    }


def kpi_to_dict(metric):
    return {
        "id": metric.id,
        "application_id": metric.application_id,
        "application": metric.application.name if getattr(metric, "application", None) else None,
        "metric_date": date_value(metric.metric_date),
        "deployment_frequency": number(metric.deployment_frequency) or 0,
        "change_failure_rate": number(metric.change_failure_rate) or 0,
        "mttr_hours": number(metric.mttr_hours) or 0,
        "availability_percentage": number(metric.availability_percentage) or 0,
        "cloud_cost": number(metric.cloud_cost) or 0,
        "test_pass_rate": number(metric.test_pass_rate) or 0,
    }


def readiness_check_to_dict(check):
    return {
        "id": check.id,
        "application_id": check.application_id,
        "category": check.category,
        "check_name": check.check_name,
        "status": check.status,
        "owner": check.owner,
        "due_date": date_value(check.due_date),
        "evidence_url": check.evidence_url,
        "notes": check.notes,
    }


def cost_item_to_dict(item):
    return {
        "id": item.id,
        "application_id": item.application_id,
        "application": item.application.name if getattr(item, "application", None) else None,
        "recommendation_type": item.recommendation_type,
        "current_monthly_cost": number(item.current_monthly_cost) or 0,
        "estimated_monthly_savings": number(item.estimated_monthly_savings) or 0,
        "effort": item.effort,
        "status": item.status,
        "description": item.description,
    }


def dependency_to_dict(dependency):
    return {
        "id": dependency.id,
        "source_application_id": dependency.source_application_id,
        "target_application_id": dependency.target_application_id,
        "source_application": dependency.source_application.name if getattr(dependency, "source_application", None) else None,
        "target_application": dependency.target_application.name if getattr(dependency, "target_application", None) else None,
        "dependency_type": dependency.dependency_type,
        "integration_type": dependency.integration_type,
        "protocol": dependency.protocol,
        "data_flow": dependency.data_flow,
        "criticality": dependency.criticality,
        "latency_sla_ms": number(dependency.latency_sla_ms),
        "volume_per_day": number(dependency.volume_per_day),
        "status": dependency.status,
        "last_validated_date": date_value(dependency.last_validated_date),
    }


def external_system_to_dict(system):
    return {
        "id": system.id,
        "system_code": system.system_code,
        "name": system.name,
        "owner_organization": system.owner_organization,
        "provider_type": system.provider_type,
        "environment": system.environment,
        "status": system.status,
        "business_criticality": system.business_criticality,
        "data_sensitivity": system.data_sensitivity,
        "contact_owner": system.contact_owner,
        "notes": system.notes,
    }


def external_dependency_to_dict(dependency):
    return {
        "id": dependency.id,
        "application_id": dependency.application_id,
        "application": dependency.application.name if getattr(dependency, "application", None) else None,
        "app_code": dependency.application.app_code if getattr(dependency, "application", None) else None,
        "external_system_id": dependency.external_system_id,
        "external_system": dependency.external_system.name if getattr(dependency, "external_system", None) else None,
        "external_system_code": dependency.external_system.system_code if getattr(dependency, "external_system", None) else None,
        "provider_type": dependency.external_system.provider_type if getattr(dependency, "external_system", None) else None,
        "direction": dependency.direction,
        "dependency_type": dependency.dependency_type,
        "integration_type": dependency.integration_type,
        "protocol": dependency.protocol,
        "data_flow": dependency.data_flow,
        "criticality": dependency.criticality,
        "latency_sla_ms": number(dependency.latency_sla_ms),
        "volume_per_day": number(dependency.volume_per_day),
        "status": dependency.status,
        "auth_method": dependency.auth_method,
        "last_validated_date": date_value(dependency.last_validated_date),
        "notes": dependency.notes,
    }


def wave_gate_to_dict(gate):
    return {
        "id": gate.id,
        "wave_id": gate.wave_id,
        "gate_name": gate.gate_name,
        "status": gate.status,
        "owner": gate.owner,
        "due_date": date_value(gate.due_date),
        "approved_at": date_value(gate.approved_at),
        "notes": gate.notes,
    }


def risk_level(score: float) -> str:
    if score >= 81:
        return "Critical"
    if score >= 61:
        return "High"
    if score >= 31:
        return "Medium"
    return "Low"
