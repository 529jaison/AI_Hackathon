# AI_Hackathon - Modernization Progress Dashboard

Prototype dashboard for modernization progress, risk heatmaps, dependency insights, KPI tracking, and alerts.

## Tech Stack

- Backend: Python, FastAPI, SQLAlchemy
- Frontend: React JS, Vite, Recharts
- Database: Local MySQL

## Project Structure

```text
backend/   Python FastAPI backend
frontend/  React JS frontend
database/  MySQL schema and test data
```

## 1. Create MySQL Database and Add Test Data

Update backend database credentials:

```bash
cd backend
copy .env.example .env
```

Edit `.env` with your local MySQL username and password.

Install backend dependencies:

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Load schema and test data:

```bash
python scripts/seed_database.py
```

Alternative using MySQL CLI:

```bash
mysql -u root -p < database/schema.sql
mysql -u root -p < database/seed_data.sql
```

## 2. Run Backend

```bash
cd backend
venv\Scripts\activate
uvicorn app.main:app --reload --port 8000
```

Backend URLs:

```text
Health: http://localhost:8000/health
API docs: http://localhost:8000/docs
Dashboard API: http://localhost:8000/api/dashboard/summary
```

## 3. Run Frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend URL:

```text
http://localhost:5173
```

## Test Data Included

The seed data includes:

- 7 modernization domains
- 5 migration waves
- 24 applications
- 20 security findings
- 30 dependency relationships
- 16 out-of-scope external systems
- 34 out-of-scope dependency relationships
- 72 KPI metric rows
- 144 readiness check rows
- 19 cost optimization records
- 20 wave gate records
- 12 starting alerts

The frontend also contains fallback sample data, so the UI can be previewed even before the backend is running.

## Useful API Endpoints

```text
GET /api/dashboard/summary
GET /api/dashboard/deep-dive
GET /api/applications
GET /api/applications/{id}
GET /api/applications/{id}/risk-breakdown
GET /api/applications/{id}/kpi-history
GET /api/waves
GET /api/waves/{id}
GET /api/domains
GET /api/domains/{id}
GET /api/risks/heatmap
GET /api/risks/top
GET /api/dependencies
GET /api/dependencies/clusters
GET /api/connectivity/summary
GET /api/connectivity/graph
GET /api/connectivity/matrix
GET /api/connectivity/applications/{id}
GET /api/connectivity/critical-paths
GET /api/kpis
GET /api/kpis/trends
GET /api/alerts
GET /api/alerts/summary
GET /api/insights/portfolio
GET /api/insights/readiness-matrix
GET /api/insights/cost-opportunities
GET /api/insights/security-findings
GET /api/insights/risk-register
```
