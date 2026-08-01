from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .database import Base, engine
from . import models
from .routes import alerts, applications, connectivity, dashboard, dependencies, domains, insights, kpis, risks, waves

app = FastAPI(
    title="Modernization Progress Dashboard API",
    description="Backend API for modernization progress, risk, dependency, KPI, and alert insights.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def startup() -> None:
    Base.metadata.create_all(bind=engine)


@app.get("/health")
def health_check():
    return {"status": "ok"}


app.include_router(dashboard.router, prefix="/api")
app.include_router(applications.router, prefix="/api")
app.include_router(waves.router, prefix="/api")
app.include_router(domains.router, prefix="/api")
app.include_router(risks.router, prefix="/api")
app.include_router(dependencies.router, prefix="/api")
app.include_router(kpis.router, prefix="/api")
app.include_router(alerts.router, prefix="/api")
app.include_router(insights.router, prefix="/api")
app.include_router(connectivity.router, prefix="/api")
