from datetime import date, datetime, timedelta

from sqlalchemy.orm import Session

from ..models import Alert, Application, SecurityFinding


def generate_alerts(db: Session) -> list[Alert]:
    generated: list[Alert] = []
    today = date.today()
    soon = today + timedelta(days=90)

    for app in db.query(Application).all():
        if app.eol_date and today <= app.eol_date <= soon:
            generated.append(
                Alert(
                    application_id=app.id,
                    wave_id=app.wave_id,
                    alert_type="EOL",
                    severity="High",
                    message=f"{app.name} reaches end-of-life on {app.eol_date.isoformat()}.",
                )
            )

        if app.eos_date and today <= app.eos_date <= soon:
            generated.append(
                Alert(
                    application_id=app.id,
                    wave_id=app.wave_id,
                    alert_type="EOS",
                    severity="High",
                    message=f"{app.name} reaches end-of-support on {app.eos_date.isoformat()}.",
                )
            )

        if float(app.readiness_score or 0) < 50:
            generated.append(
                Alert(
                    application_id=app.id,
                    wave_id=app.wave_id,
                    alert_type="Readiness",
                    severity="Medium",
                    message=f"{app.name} readiness score is below threshold.",
                )
            )

    critical_findings = (
        db.query(SecurityFinding)
        .filter(SecurityFinding.severity == "Critical", SecurityFinding.status == "open")
        .all()
    )
    for finding in critical_findings:
        generated.append(
            Alert(
                application_id=finding.application_id,
                wave_id=finding.application.wave_id,
                alert_type="Security",
                severity="Critical",
                message=f"Critical security finding for {finding.application.name}: {finding.finding_type}.",
            )
        )

    db.add_all(generated)
    db.commit()
    for alert in generated:
        db.refresh(alert)

    return generated


def resolve_alert(db: Session, alert_id: int) -> Alert | None:
    alert = db.get(Alert, alert_id)
    if not alert:
        return None

    alert.status = "resolved"
    alert.resolved_at = datetime.utcnow()
    db.commit()
    db.refresh(alert)
    return alert
