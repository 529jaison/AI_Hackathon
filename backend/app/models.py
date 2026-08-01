from datetime import date, datetime

from sqlalchemy import Date, DateTime, ForeignKey, Numeric, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .database import Base


class Domain(Base):
    __tablename__ = "domains"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    owner: Mapped[str | None] = mapped_column(String(100))
    description: Mapped[str | None] = mapped_column(Text)

    applications: Mapped[list["Application"]] = relationship(back_populates="domain")


class Wave(Base):
    __tablename__ = "waves"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    status: Mapped[str] = mapped_column(String(50), nullable=False)
    start_date: Mapped[date | None] = mapped_column(Date)
    target_end_date: Mapped[date | None] = mapped_column(Date)
    actual_end_date: Mapped[date | None] = mapped_column(Date)
    completion_percentage: Mapped[float] = mapped_column(Numeric(5, 2), default=0)

    applications: Mapped[list["Application"]] = relationship(back_populates="wave")
    alerts: Mapped[list["Alert"]] = relationship(back_populates="wave")
    gates: Mapped[list["WaveGate"]] = relationship(back_populates="wave")


class Application(Base):
    __tablename__ = "applications"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    app_code: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    name: Mapped[str] = mapped_column(String(150), nullable=False)
    domain_id: Mapped[int | None] = mapped_column(ForeignKey("domains.id"))
    wave_id: Mapped[int | None] = mapped_column(ForeignKey("waves.id"))
    owner: Mapped[str | None] = mapped_column(String(100))
    current_platform: Mapped[str | None] = mapped_column(String(100))
    target_platform: Mapped[str | None] = mapped_column(String(100))
    business_criticality: Mapped[str | None] = mapped_column(String(30))
    data_sensitivity: Mapped[str | None] = mapped_column(String(30))
    migration_pattern: Mapped[str | None] = mapped_column(String(100))
    target_region: Mapped[str | None] = mapped_column(String(100))
    rto_minutes: Mapped[float | None] = mapped_column(Numeric(10, 2))
    rpo_minutes: Mapped[float | None] = mapped_column(Numeric(10, 2))
    last_assessment_date: Mapped[date | None] = mapped_column(Date)
    modernization_status: Mapped[str | None] = mapped_column(String(50))
    readiness_score: Mapped[float] = mapped_column(Numeric(5, 2), default=0)
    risk_score: Mapped[float] = mapped_column(Numeric(5, 2), default=0)
    eol_date: Mapped[date | None] = mapped_column(Date)
    eos_date: Mapped[date | None] = mapped_column(Date)

    domain: Mapped[Domain | None] = relationship(back_populates="applications")
    wave: Mapped[Wave | None] = relationship(back_populates="applications")
    security_findings: Mapped[list["SecurityFinding"]] = relationship(back_populates="application")
    outgoing_dependencies: Mapped[list["Dependency"]] = relationship(
        foreign_keys="Dependency.source_application_id",
        back_populates="source_application",
    )
    incoming_dependencies: Mapped[list["Dependency"]] = relationship(
        foreign_keys="Dependency.target_application_id",
        back_populates="target_application",
    )
    external_dependencies: Mapped[list["ExternalDependency"]] = relationship(back_populates="application")
    kpi_metrics: Mapped[list["KPIMetric"]] = relationship(back_populates="application")
    alerts: Mapped[list["Alert"]] = relationship(back_populates="application")
    readiness_checks: Mapped[list["ReadinessCheck"]] = relationship(back_populates="application")
    cost_optimization_items: Mapped[list["CostOptimizationItem"]] = relationship(back_populates="application")


class SecurityFinding(Base):
    __tablename__ = "security_findings"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    application_id: Mapped[int] = mapped_column(ForeignKey("applications.id"), nullable=False)
    severity: Mapped[str] = mapped_column(String(30), nullable=False)
    finding_type: Mapped[str | None] = mapped_column(String(100))
    description: Mapped[str | None] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(50), default="open")
    identified_date: Mapped[date | None] = mapped_column(Date)
    resolved_date: Mapped[date | None] = mapped_column(Date)

    application: Mapped[Application] = relationship(back_populates="security_findings")


class Dependency(Base):
    __tablename__ = "dependencies"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    source_application_id: Mapped[int] = mapped_column(ForeignKey("applications.id"), nullable=False)
    target_application_id: Mapped[int] = mapped_column(ForeignKey("applications.id"), nullable=False)
    dependency_type: Mapped[str | None] = mapped_column(String(100))
    integration_type: Mapped[str | None] = mapped_column(String(100))
    protocol: Mapped[str | None] = mapped_column(String(50))
    data_flow: Mapped[str | None] = mapped_column(String(100))
    criticality: Mapped[str | None] = mapped_column(String(30))
    latency_sla_ms: Mapped[float | None] = mapped_column(Numeric(10, 2))
    volume_per_day: Mapped[float | None] = mapped_column(Numeric(12, 2))
    status: Mapped[str | None] = mapped_column(String(50))
    last_validated_date: Mapped[date | None] = mapped_column(Date)

    source_application: Mapped[Application] = relationship(
        foreign_keys=[source_application_id],
        back_populates="outgoing_dependencies",
    )
    target_application: Mapped[Application] = relationship(
        foreign_keys=[target_application_id],
        back_populates="incoming_dependencies",
    )


class ExternalSystem(Base):
    __tablename__ = "external_systems"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    system_code: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    name: Mapped[str] = mapped_column(String(150), nullable=False)
    owner_organization: Mapped[str | None] = mapped_column(String(150))
    provider_type: Mapped[str | None] = mapped_column(String(80))
    environment: Mapped[str | None] = mapped_column(String(50))
    status: Mapped[str | None] = mapped_column(String(50))
    business_criticality: Mapped[str | None] = mapped_column(String(30))
    data_sensitivity: Mapped[str | None] = mapped_column(String(30))
    contact_owner: Mapped[str | None] = mapped_column(String(100))
    notes: Mapped[str | None] = mapped_column(Text)

    dependencies: Mapped[list["ExternalDependency"]] = relationship(back_populates="external_system")


class ExternalDependency(Base):
    __tablename__ = "external_dependencies"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    application_id: Mapped[int] = mapped_column(ForeignKey("applications.id"), nullable=False)
    external_system_id: Mapped[int] = mapped_column(ForeignKey("external_systems.id"), nullable=False)
    direction: Mapped[str] = mapped_column(String(30), nullable=False)
    dependency_type: Mapped[str | None] = mapped_column(String(100))
    integration_type: Mapped[str | None] = mapped_column(String(100))
    protocol: Mapped[str | None] = mapped_column(String(50))
    data_flow: Mapped[str | None] = mapped_column(String(100))
    criticality: Mapped[str | None] = mapped_column(String(30))
    latency_sla_ms: Mapped[float | None] = mapped_column(Numeric(10, 2))
    volume_per_day: Mapped[float | None] = mapped_column(Numeric(12, 2))
    status: Mapped[str | None] = mapped_column(String(50))
    auth_method: Mapped[str | None] = mapped_column(String(100))
    last_validated_date: Mapped[date | None] = mapped_column(Date)
    notes: Mapped[str | None] = mapped_column(Text)

    application: Mapped[Application] = relationship(back_populates="external_dependencies")
    external_system: Mapped[ExternalSystem] = relationship(back_populates="dependencies")


class KPIMetric(Base):
    __tablename__ = "kpi_metrics"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    application_id: Mapped[int] = mapped_column(ForeignKey("applications.id"), nullable=False)
    metric_date: Mapped[date] = mapped_column(Date, nullable=False)
    deployment_frequency: Mapped[float | None] = mapped_column(Numeric(10, 2))
    change_failure_rate: Mapped[float | None] = mapped_column(Numeric(5, 2))
    mttr_hours: Mapped[float | None] = mapped_column(Numeric(10, 2))
    availability_percentage: Mapped[float | None] = mapped_column(Numeric(5, 2))
    cloud_cost: Mapped[float | None] = mapped_column(Numeric(12, 2))
    test_pass_rate: Mapped[float | None] = mapped_column(Numeric(5, 2))

    application: Mapped[Application] = relationship(back_populates="kpi_metrics")


class ReadinessCheck(Base):
    __tablename__ = "readiness_checks"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    application_id: Mapped[int] = mapped_column(ForeignKey("applications.id"), nullable=False)
    category: Mapped[str] = mapped_column(String(100), nullable=False)
    check_name: Mapped[str] = mapped_column(String(150), nullable=False)
    status: Mapped[str] = mapped_column(String(50), nullable=False)
    owner: Mapped[str | None] = mapped_column(String(100))
    due_date: Mapped[date | None] = mapped_column(Date)
    evidence_url: Mapped[str | None] = mapped_column(String(255))
    notes: Mapped[str | None] = mapped_column(Text)

    application: Mapped[Application] = relationship(back_populates="readiness_checks")


class CostOptimizationItem(Base):
    __tablename__ = "cost_optimization_items"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    application_id: Mapped[int] = mapped_column(ForeignKey("applications.id"), nullable=False)
    recommendation_type: Mapped[str] = mapped_column(String(100), nullable=False)
    current_monthly_cost: Mapped[float] = mapped_column(Numeric(12, 2), default=0)
    estimated_monthly_savings: Mapped[float] = mapped_column(Numeric(12, 2), default=0)
    effort: Mapped[str | None] = mapped_column(String(30))
    status: Mapped[str] = mapped_column(String(50), default="identified")
    description: Mapped[str | None] = mapped_column(Text)

    application: Mapped[Application] = relationship(back_populates="cost_optimization_items")


class WaveGate(Base):
    __tablename__ = "wave_gates"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    wave_id: Mapped[int] = mapped_column(ForeignKey("waves.id"), nullable=False)
    gate_name: Mapped[str] = mapped_column(String(100), nullable=False)
    status: Mapped[str] = mapped_column(String(50), nullable=False)
    owner: Mapped[str | None] = mapped_column(String(100))
    due_date: Mapped[date | None] = mapped_column(Date)
    approved_at: Mapped[datetime | None] = mapped_column(DateTime)
    notes: Mapped[str | None] = mapped_column(Text)

    wave: Mapped[Wave] = relationship(back_populates="gates")


class Alert(Base):
    __tablename__ = "alerts"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    application_id: Mapped[int | None] = mapped_column(ForeignKey("applications.id"))
    wave_id: Mapped[int | None] = mapped_column(ForeignKey("waves.id"))
    alert_type: Mapped[str] = mapped_column(String(100), nullable=False)
    severity: Mapped[str] = mapped_column(String(30), nullable=False)
    message: Mapped[str] = mapped_column(Text, nullable=False)
    status: Mapped[str] = mapped_column(String(50), default="open")
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    resolved_at: Mapped[datetime | None] = mapped_column(DateTime)

    application: Mapped[Application | None] = relationship(back_populates="alerts")
    wave: Mapped[Wave | None] = relationship(back_populates="alerts")
