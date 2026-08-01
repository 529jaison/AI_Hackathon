import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import {
  Bar,
  BarChart,
  CartesianGrid,
  Cell,
  Line,
  LineChart,
  Pie,
  PieChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";

import { api } from "../api/client.js";
import PageHeader from "../components/PageHeader.jsx";
import ProgressBar from "../components/ProgressBar.jsx";
import StatCard from "../components/StatCard.jsx";
import StatusBadge from "../components/StatusBadge.jsx";
import { fallbackAlerts, fallbackApplications, fallbackKpis, fallbackSummary } from "../sampleData.js";

const riskColors = {
  Low: "#2f9e44",
  Medium: "#f59f00",
  High: "#e67700",
  Critical: "#c92a2a",
};

function Dashboard() {
  const navigate = useNavigate();
  const [summary, setSummary] = useState(fallbackSummary);
  const [topRisks, setTopRisks] = useState(fallbackApplications);
  const [alerts, setAlerts] = useState(fallbackAlerts);
  const [kpis, setKpis] = useState(fallbackKpis);
  const [apiState, setApiState] = useState("sample");

  useEffect(() => {
    Promise.all([api.summary(), api.topRisks(), api.alerts(), api.kpis()])
      .then(([summaryData, riskData, alertData, kpiData]) => {
        setSummary(summaryData);
        setTopRisks(riskData);
        setAlerts(alertData.slice(0, 5));
        setKpis(kpiData.slice(-8));
        setApiState("live");
      })
      .catch(() => setApiState("sample"));
  }, []);

  const cards = summary.cards;

  return (
    <>
      <PageHeader eyebrow="AI Friday Season 2" title="Modernization Progress Dashboard">
        <span className={`api-pill ${apiState}`}>{apiState === "live" ? "Live API" : "Sample data"}</span>
      </PageHeader>

      <section className="stat-grid">
        <StatCard label="Applications" value={cards.total_applications} helper={`${cards.completion_percentage}% complete`} tone="blue" />
        <StatCard label="Completed" value={cards.completed} helper={`${cards.in_progress} in progress`} tone="green" />
        <StatCard label="Blocked" value={cards.blocked} helper="Needs intervention" tone="red" />
        <StatCard label="High Risk" value={cards.high_risk_applications} helper={`${cards.active_alerts} active alerts`} tone="orange" />
        <StatCard label="Avg Readiness" value={`${cards.average_readiness}%`} helper="Across portfolio" tone="teal" />
        <StatCard label="Avg Availability" value={`${cards.average_availability}%`} helper="Latest KPI period" tone="purple" />
      </section>

      <section className="dashboard-grid">
        <div className="panel wide">
          <div className="panel-header">
            <h2>Wave Progress</h2>
            <span>Portfolio sequencing</span>
          </div>
          <ResponsiveContainer width="100%" height={260}>
            <BarChart data={summary.wave_progress}>
              <CartesianGrid strokeDasharray="3 3" vertical={false} />
              <XAxis dataKey="name" tick={{ fontSize: 11 }} />
              <YAxis domain={[0, 100]} />
              <Tooltip />
              <Bar dataKey="completion_percentage" fill="#2f80ed" radius={[4, 4, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>

        <div className="panel">
          <div className="panel-header">
            <h2>Risk Distribution</h2>
            <span>Application count</span>
          </div>
          <ResponsiveContainer width="100%" height={260}>
            <PieChart>
              <Pie data={summary.risk_distribution} dataKey="count" nameKey="risk_level" innerRadius={58} outerRadius={94} paddingAngle={3}>
                {summary.risk_distribution.map((entry) => (
                  <Cell key={entry.risk_level} fill={riskColors[entry.risk_level] || "#495057"} />
                ))}
              </Pie>
              <Tooltip />
            </PieChart>
          </ResponsiveContainer>
        </div>
      </section>

      <section className="dashboard-grid">
        <div className="panel">
          <div className="panel-header">
            <h2>KPI Trend</h2>
            <span>Change failure rate</span>
          </div>
          <ResponsiveContainer width="100%" height={250}>
            <LineChart data={kpis}>
              <CartesianGrid strokeDasharray="3 3" vertical={false} />
              <XAxis dataKey="metric_date" tick={{ fontSize: 11 }} />
              <YAxis />
              <Tooltip />
              <Line type="monotone" dataKey="change_failure_rate" stroke="#c92a2a" strokeWidth={2} dot={false} />
              <Line type="monotone" dataKey="test_pass_rate" stroke="#2f9e44" strokeWidth={2} dot={false} />
            </LineChart>
          </ResponsiveContainer>
        </div>

        <div className="panel wide">
          <div className="panel-header">
            <h2>Highest Risk Applications</h2>
            <span>Prioritized by risk score</span>
          </div>
          <div className="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>Application</th>
                  <th>Domain</th>
                  <th>Status</th>
                  <th>Risk</th>
                  <th>Readiness</th>
                </tr>
              </thead>
              <tbody>
                {topRisks.map((app) => (
                  <tr key={app.id} className="clickable-row" onClick={() => navigate(`/applications?app=${app.id}`)}>
                    <td>
                      <strong>{app.name}</strong>
                      <small>{app.app_code}</small>
                    </td>
                    <td>{app.domain}</td>
                    <td><StatusBadge value={app.modernization_status} /></td>
                    <td><span className={`risk risk-${app.risk_level?.toLowerCase()}`}>{app.risk_score}</span></td>
                    <td>
                      <ProgressBar value={app.readiness_score} />
                      <small>{app.readiness_score}%</small>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </section>

      <section className="panel">
        <div className="panel-header">
          <h2>Active Alerts</h2>
          <span>Critical events</span>
        </div>
        <div className="alert-list">
          {alerts.map((alert) => (
            <article key={alert.id} className={`alert-row severity-${alert.severity.toLowerCase()}`}>
              <div>
                <strong>{alert.alert_type}</strong>
                <p>{alert.message}</p>
              </div>
              <StatusBadge value={alert.severity} />
            </article>
          ))}
        </div>
      </section>
    </>
  );
}

export default Dashboard;
