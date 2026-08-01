# AI Friday Season 2 - Qualifiers

## Modernization Progress Dashboard with Risk and Dependency Insights

## 1. Problem Statement

Tracking modernization progress across waves and domains is complicated by dispersed data sources and lack of unified visualization.

Risk factors such as end-of-life (EOL), end-of-support (EOS), security gaps, and operational instability are not aggregated effectively, which limits proactive mitigation.

Dependency clusters and migration readiness views are often unavailable, which makes sequencing and prioritization difficult.

Key technical KPIs such as deployment frequency, change failure rate, mean time to recovery (MTTR), availability, and cloud cost optimization remain siloed.

Notification and alert mechanisms for critical events like EOL alerts, wave gate approvals, test failures, and budget thresholds are inconsistent.

Without a comprehensive real-time dashboard integrating these elements, modernization initiatives risk delays, cost overruns, and operational impacts.

## 2. Objective

Build a prototype dashboard that provides a unified view of modernization progress, application risk, dependencies, readiness, technical KPIs, alerts, and cost optimization insights.

The solution should help teams:

- Track modernization waves and domain-level progress.
- Identify high-risk applications and infrastructure components.
- Visualize dependency clusters.
- Monitor migration readiness.
- Track operational and delivery KPIs.
- Receive alerts for critical events.
- Drill down from executive summary views into detailed application, domain, and wave-level insights.

## 3. Proposed Tech Stack

### Frontend

- React JS
- Vite or Create React App
- Tailwind CSS or Material UI
- Recharts, Chart.js, or Apache ECharts for charts
- React Router for navigation
- Axios for API calls

### Backend

- Python
- FastAPI or Flask
- SQLAlchemy ORM
- Pydantic for request and response validation
- Uvicorn server for FastAPI

### Database

- MySQL local database
- MySQL Workbench or command-line client for database management

### Optional Tools

- Docker for local setup
- JWT authentication for secure access
- Celery or APScheduler for scheduled alert checks
- Pandas for data preprocessing

## 4. Main Users

- Modernization program managers
- Engineering leads
- Application owners
- Enterprise architects
- Cloud migration teams
- Risk and compliance teams
- Operations teams

## 5. Core Features

## 5.1 Executive Dashboard

Displays high-level modernization health across the organization.

Key widgets:

- Total applications in modernization scope
- Applications migrated
- Applications in progress
- Applications blocked
- Overall completion percentage
- High-risk application count
- Upcoming EOL/EOS count
- Open security findings
- Budget utilization
- Average migration readiness score

## 5.2 Wave Progress Tracking

Tracks modernization progress by migration wave.

Example statuses:

- Planned
- In progress
- Gate review
- Blocked
- Completed

Visualizations:

- Wave completion bar chart
- Timeline or roadmap view
- Domain-wise wave progress
- Delayed wave indicators

## 5.3 Domain View

Displays progress grouped by business or technology domain.

Example domains:

- Payments
- Customer onboarding
- Risk and compliance
- Data platform
- Core banking
- Infrastructure

Metrics:

- Total apps per domain
- Migration completion percentage
- Risk score
- Dependency count
- Cloud cost trend
- Availability percentage

## 5.4 Risk Heatmap

Aggregates risk factors into a single visual view.

Risk factors:

- EOL/EOS date proximity
- Security vulnerabilities
- Operational instability
- High dependency complexity
- Low migration readiness
- High cloud cost
- Frequent test failures

Risk levels:

- Low
- Medium
- High
- Critical

## 5.5 Dependency Insights

Shows application dependency clusters and migration blockers.

Possible views:

- Application dependency graph
- Upstream and downstream dependencies
- Cluster risk score
- Migration sequencing recommendation
- Blocked-by relationships

## 5.6 Migration Readiness

Provides readiness scoring for each application.

Readiness criteria:

- Codebase assessment completed
- Infrastructure assessment completed
- Security review completed
- Test coverage available
- Deployment pipeline ready
- Target cloud platform selected
- Data migration plan available
- Owner approval completed

Readiness score example:

```text
Readiness Score = completed readiness checks / total readiness checks * 100
```

## 5.7 Technical KPI Monitoring

Tracks engineering and operational KPIs.

KPIs:

- Deployment frequency
- Change failure rate
- Mean time to recovery
- Availability
- Lead time for changes
- Incident count
- Test pass rate
- Cloud cost optimization percentage

## 5.8 Alerts and Notifications

Alerts should be generated for:

- EOL or EOS within the next 90 days
- Critical security finding
- Wave gate approval pending
- Test failure above threshold
- Budget threshold exceeded
- Availability below target
- Migration readiness below required score

Alert attributes:

- Alert type
- Severity
- Related application
- Related wave
- Description
- Owner
- Status
- Created date
- Resolved date

## 5.9 Drill-Down UI

Users should be able to click from summary metrics into detailed views.

Drill-down examples:

- Click high-risk count to view all high-risk applications.
- Click wave progress to view applications in that wave.
- Click a domain to view domain-specific KPIs.
- Click an alert to view root cause and owner.
- Click a dependency cluster to view impacted applications.

## 6. Data Considerations

The dashboard can use synthetic or anonymized data.

Suggested data sources:

- Modernization wave metadata
- Domain metadata
- Application inventory
- EOL/EOS schedules
- Security gap findings
- Dependency graph data
- Migration readiness checklist
- Deployment telemetry
- Failure rate metrics
- MTTR metrics
- Availability metrics
- Cloud cost data
- Right-sizing recommendations
- Alert and notification logs

Data quality requirements:

- Use consistent application IDs across tables.
- Normalize wave, domain, and owner information.
- Aggregate operational metrics at daily or weekly level.
- Avoid storing personally identifiable information unless required.
- Use anonymized or synthetic data where appropriate.

## 7. High-Level Architecture

```text
React Frontend
      |
      | REST API calls
      v
Python Backend API
      |
      | SQLAlchemy / MySQL Connector
      v
Local MySQL Database
```

## 8. Suggested Folder Structure

```text
modernization-dashboard/
  backend/
    app/
      main.py
      database.py
      models.py
      schemas.py
      routes/
        applications.py
        waves.py
        domains.py
        risks.py
        dependencies.py
        kpis.py
        alerts.py
      services/
        risk_service.py
        alert_service.py
        dashboard_service.py
    requirements.txt
    .env.example
  frontend/
    src/
      api/
        client.js
      components/
        charts/
        layout/
        tables/
      pages/
        Dashboard.jsx
        Applications.jsx
        Waves.jsx
        Domains.jsx
        Risks.jsx
        Dependencies.jsx
        Alerts.jsx
      App.jsx
      main.jsx
    package.json
  database/
    schema.sql
    seed_data.sql
  README.md
```

## 9. Database Design

## 9.1 Tables

### domains

Stores business or technical domains.

```sql
CREATE TABLE domains (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100) NOT NULL,
  owner VARCHAR(100),
  description TEXT
);
```

### waves

Stores modernization wave information.

```sql
CREATE TABLE waves (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100) NOT NULL,
  status VARCHAR(50) NOT NULL,
  start_date DATE,
  target_end_date DATE,
  actual_end_date DATE,
  completion_percentage DECIMAL(5,2) DEFAULT 0
);
```

### applications

Stores application inventory and modernization metadata.

```sql
CREATE TABLE applications (
  id INT AUTO_INCREMENT PRIMARY KEY,
  app_code VARCHAR(50) UNIQUE NOT NULL,
  name VARCHAR(150) NOT NULL,
  domain_id INT,
  wave_id INT,
  owner VARCHAR(100),
  current_platform VARCHAR(100),
  target_platform VARCHAR(100),
  modernization_status VARCHAR(50),
  readiness_score DECIMAL(5,2) DEFAULT 0,
  risk_score DECIMAL(5,2) DEFAULT 0,
  eol_date DATE,
  eos_date DATE,
  FOREIGN KEY (domain_id) REFERENCES domains(id),
  FOREIGN KEY (wave_id) REFERENCES waves(id)
);
```

### security_findings

Stores security issues for applications.

```sql
CREATE TABLE security_findings (
  id INT AUTO_INCREMENT PRIMARY KEY,
  application_id INT NOT NULL,
  severity VARCHAR(30) NOT NULL,
  finding_type VARCHAR(100),
  description TEXT,
  status VARCHAR(50) DEFAULT 'open',
  identified_date DATE,
  resolved_date DATE,
  FOREIGN KEY (application_id) REFERENCES applications(id)
);
```

### dependencies

Stores application dependency relationships.

```sql
CREATE TABLE dependencies (
  id INT AUTO_INCREMENT PRIMARY KEY,
  source_application_id INT NOT NULL,
  target_application_id INT NOT NULL,
  dependency_type VARCHAR(100),
  criticality VARCHAR(30),
  FOREIGN KEY (source_application_id) REFERENCES applications(id),
  FOREIGN KEY (target_application_id) REFERENCES applications(id)
);
```

### kpi_metrics

Stores operational and delivery KPIs.

```sql
CREATE TABLE kpi_metrics (
  id INT AUTO_INCREMENT PRIMARY KEY,
  application_id INT NOT NULL,
  metric_date DATE NOT NULL,
  deployment_frequency DECIMAL(10,2),
  change_failure_rate DECIMAL(5,2),
  mttr_hours DECIMAL(10,2),
  availability_percentage DECIMAL(5,2),
  cloud_cost DECIMAL(12,2),
  test_pass_rate DECIMAL(5,2),
  FOREIGN KEY (application_id) REFERENCES applications(id)
);
```

### alerts

Stores generated alerts and notification events.

```sql
CREATE TABLE alerts (
  id INT AUTO_INCREMENT PRIMARY KEY,
  application_id INT,
  wave_id INT,
  alert_type VARCHAR(100) NOT NULL,
  severity VARCHAR(30) NOT NULL,
  message TEXT NOT NULL,
  status VARCHAR(50) DEFAULT 'open',
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  resolved_at TIMESTAMP NULL,
  FOREIGN KEY (application_id) REFERENCES applications(id),
  FOREIGN KEY (wave_id) REFERENCES waves(id)
);
```

## 10. Backend API Design

Base URL:

```text
http://localhost:8000/api
```

Suggested endpoints:

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | /dashboard/summary | Returns executive summary metrics |
| GET | /applications | Returns application inventory |
| GET | /applications/{id} | Returns application details |
| GET | /waves | Returns wave progress |
| GET | /domains | Returns domain-level metrics |
| GET | /risks/heatmap | Returns risk heatmap data |
| GET | /dependencies | Returns dependency graph data |
| GET | /kpis | Returns KPI trends |
| GET | /alerts | Returns active and historical alerts |
| POST | /alerts/generate | Generates alerts from current data |
| PUT | /alerts/{id}/resolve | Marks an alert as resolved |

## 11. Risk Score Logic

Risk score can be calculated using weighted factors.

Example:

```text
Risk Score =
  EOL/EOS Risk * 0.25 +
  Security Risk * 0.25 +
  Dependency Risk * 0.20 +
  Operational Risk * 0.20 +
  Cost Risk * 0.10
```

Example risk classification:

| Score Range | Risk Level |
| --- | --- |
| 0-30 | Low |
| 31-60 | Medium |
| 61-80 | High |
| 81-100 | Critical |

## 12. Frontend Pages

### Dashboard Page

Purpose:

- Show executive summary.
- Display wave progress.
- Display risk heatmap.
- Display top alerts.
- Display KPI trends.

Suggested components:

- Summary cards
- Progress charts
- Risk heatmap
- Alert list
- KPI trend charts

### Applications Page

Purpose:

- Show searchable and filterable application inventory.
- Allow filtering by wave, domain, status, owner, and risk level.

Suggested columns:

- Application name
- Domain
- Wave
- Owner
- Status
- Readiness score
- Risk score
- EOL date
- EOS date

### Waves Page

Purpose:

- Track modernization progress by wave.
- Show wave status, delays, and gate approval state.

### Risks Page

Purpose:

- Display heatmap and ranked risk list.
- Allow users to drill into risk reasons.

### Dependencies Page

Purpose:

- Show dependency graph.
- Highlight high-risk dependency clusters.

### Alerts Page

Purpose:

- Show open, resolved, and critical alerts.
- Allow users to filter by severity and alert type.

## 13. Sample Backend Setup

Create a Python virtual environment:

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install fastapi uvicorn sqlalchemy pymysql python-dotenv pydantic
```

Run the backend:

```bash
uvicorn app.main:app --reload --port 8000
```

Example `.env` file:

```env
DB_HOST=localhost
DB_PORT=3306
DB_NAME=modernization_dashboard
DB_USER=root
DB_PASSWORD=your_password
```

## 14. Sample Frontend Setup

Create the React app:

```bash
npm create vite@latest frontend -- --template react
cd frontend
npm install
npm install axios react-router-dom recharts
```

Run the frontend:

```bash
npm run dev
```

Frontend URL:

```text
http://localhost:5173
```

## 15. Sample MySQL Setup

Create local database:

```sql
CREATE DATABASE modernization_dashboard;
USE modernization_dashboard;
```

Then execute:

```text
database/schema.sql
database/seed_data.sql
```

## 16. Dashboard Visualizations

Recommended visual elements:

- Donut chart for modernization status distribution
- Bar chart for wave-wise completion
- Heatmap for risk by domain and wave
- Line chart for KPI trends
- Table for high-risk applications
- Network graph for dependencies
- Alert panel for critical notifications
- Gauge or progress indicator for readiness score

## 17. Success Criteria

The prototype should demonstrate:

- Unified dashboard experience
- Accurate aggregation of modernization data
- Risk scoring and heatmap visualization
- Dependency insights
- KPI tracking
- Alert generation
- Drill-down navigation
- Responsive UI
- Clean documentation for data sources and visualization design

## 18. Suggested Implementation Milestones

### Milestone 1: Foundation

- Create backend FastAPI project.
- Create React frontend project.
- Configure MySQL database connection.
- Create database schema.
- Add seed data.

### Milestone 2: Core APIs

- Build dashboard summary API.
- Build application inventory API.
- Build wave and domain APIs.
- Build KPI and alert APIs.

### Milestone 3: Frontend Dashboard

- Build layout and navigation.
- Add summary widgets.
- Add charts and tables.
- Add filters.

### Milestone 4: Risk and Dependency Insights

- Implement risk score calculation.
- Build risk heatmap.
- Build dependency graph data API.
- Display dependency insights in frontend.

### Milestone 5: Alerts and Drill-Down

- Implement alert generation.
- Add alert filters.
- Add drill-down views.
- Validate dashboard responsiveness and data accuracy.

## 19. Final Deliverables

- React frontend application
- Python backend API
- Local MySQL schema and seed data
- Dashboard pages and visualizations
- Risk scoring logic
- Alert generation logic
- Project documentation
- Demo-ready synthetic dataset

## 20. Demo Story

The demo can follow this flow:

1. Open the executive dashboard.
2. Show overall modernization progress.
3. Highlight high-risk applications.
4. Open the risk heatmap.
5. Drill into a critical application.
6. Show its EOL/EOS, security, KPI, and dependency issues.
7. Open dependency graph to identify blockers.
8. Open alerts page to show generated notifications.
9. Resolve or acknowledge an alert.
10. Show how the dashboard helps prioritize modernization decisions.
