import { useEffect, useMemo, useState } from "react";
import { useSearchParams } from "react-router-dom";

import { api } from "../api/client.js";
import PageHeader from "../components/PageHeader.jsx";
import ProgressBar from "../components/ProgressBar.jsx";
import StatusBadge from "../components/StatusBadge.jsx";
import { fallbackApplications } from "../sampleData.js";

function Applications() {
  const [searchParams, setSearchParams] = useSearchParams();
  const [applications, setApplications] = useState(fallbackApplications);
  const [selectedDetail, setSelectedDetail] = useState(null);
  const [query, setQuery] = useState("");
  const [status, setStatus] = useState("All");
  const selectedAppId = searchParams.get("app");

  useEffect(() => {
    api.applications().then(setApplications).catch(() => setApplications(fallbackApplications));
  }, []);

  useEffect(() => {
    if (!selectedAppId) {
      setSelectedDetail(null);
      return;
    }

    api.application(selectedAppId)
      .then(setSelectedDetail)
      .catch(() => {
        const fallbackApp = applications.find((app) => String(app.id) === String(selectedAppId));
        setSelectedDetail(fallbackApp ? { ...fallbackApp, risk_breakdown: null, readiness_checks: [], kpis: [], dependencies: { incoming: [], outgoing: [] }, cost_optimization: [] } : null);
      });
  }, [applications, selectedAppId]);

  const statuses = useMemo(() => ["All", ...new Set(applications.map((app) => app.modernization_status))], [applications]);
  const visibleApplications = applications.filter((app) => {
    const matchesQuery = `${app.name} ${app.app_code} ${app.domain} ${app.owner}`.toLowerCase().includes(query.toLowerCase());
    const matchesStatus = status === "All" || app.modernization_status === status;
    return matchesQuery && matchesStatus;
  });

  return (
    <>
      <PageHeader eyebrow="Portfolio" title="Applications">
        <div className="filters">
          <input value={query} onChange={(event) => setQuery(event.target.value)} placeholder="Search applications" />
          <select value={status} onChange={(event) => setStatus(event.target.value)}>
            {statuses.map((item) => (
              <option key={item}>{item}</option>
            ))}
          </select>
        </div>
      </PageHeader>

      <section className="panel">
        <div className="table-wrap">
          <table>
            <thead>
              <tr>
                <th>Application</th>
                <th>Domain</th>
                <th>Wave</th>
                <th>Owner</th>
                <th>Status</th>
                <th>Risk</th>
                <th>Readiness</th>
                <th>EOL</th>
                <th>EOS</th>
              </tr>
            </thead>
            <tbody>
              {visibleApplications.map((app) => (
                <tr
                  key={app.id}
                  className={String(app.id) === String(selectedAppId) ? "clickable-row selected" : "clickable-row"}
                  onClick={() => setSearchParams({ app: app.id })}
                >
                  <td>
                    <strong>{app.name}</strong>
                    <small>{app.app_code}</small>
                  </td>
                  <td>{app.domain}</td>
                  <td>{app.wave}</td>
                  <td>{app.owner}</td>
                  <td><StatusBadge value={app.modernization_status} /></td>
                  <td><span className={`risk risk-${app.risk_level?.toLowerCase()}`}>{app.risk_score}</span></td>
                  <td>
                    <ProgressBar value={app.readiness_score} />
                    <small>{app.readiness_score}%</small>
                  </td>
                  <td>{app.eol_date}</td>
                  <td>{app.eos_date}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>

      {selectedDetail ? (
        <section className="detail-dashboard">
          <div className="panel">
            <div className="panel-header">
              <h2>{selectedDetail.name}</h2>
              <StatusBadge value={selectedDetail.risk_level} />
            </div>
            <div className="metadata-grid">
              <span>Code</span><strong>{selectedDetail.app_code}</strong>
              <span>Owner</span><strong>{selectedDetail.owner}</strong>
              <span>Domain</span><strong>{selectedDetail.domain}</strong>
              <span>Wave</span><strong>{selectedDetail.wave}</strong>
              <span>Pattern</span><strong>{selectedDetail.migration_pattern || "Pending"}</strong>
              <span>Criticality</span><strong>{selectedDetail.business_criticality || "Pending"}</strong>
              <span>RTO</span><strong>{selectedDetail.rto_minutes || 0} min</strong>
              <span>RPO</span><strong>{selectedDetail.rpo_minutes || 0} min</strong>
            </div>
          </div>

          <div className="panel">
            <div className="panel-header">
              <h2>Risk Breakdown</h2>
              <span>{selectedDetail.risk_breakdown?.calculated_risk_score || selectedDetail.risk_score}</span>
            </div>
            <div className="risk-component-list">
              {Object.entries(selectedDetail.risk_breakdown?.components || {}).map(([key, value]) => (
                <div key={key}>
                  <span>{key.replaceAll("_", " ")}</span>
                  <strong>{value}</strong>
                  <ProgressBar value={value} />
                </div>
              ))}
            </div>
            <div className="tag-row">
              {(selectedDetail.risk_breakdown?.drivers || []).map((driver) => <StatusBadge key={driver} value={driver} />)}
            </div>
          </div>

          <div className="panel">
            <div className="panel-header">
              <h2>Latest KPI</h2>
              <span>{selectedDetail.latest_kpi?.metric_date || "N/A"}</span>
            </div>
            <div className="mini-metrics">
              <span><b>{selectedDetail.latest_kpi?.deployment_frequency || 0}</b> deploys</span>
              <span><b>{selectedDetail.latest_kpi?.change_failure_rate || 0}%</b> failure</span>
              <span><b>{selectedDetail.latest_kpi?.availability_percentage || 0}%</b> avail</span>
              <span><b>{selectedDetail.latest_kpi?.test_pass_rate || 0}%</b> tests</span>
            </div>
          </div>

          <div className="panel wide">
            <div className="panel-header">
              <h2>Readiness and Dependencies</h2>
              <span>{selectedDetail.readiness_summary?.completion_percentage || selectedDetail.readiness_score}% ready</span>
            </div>
            <div className="detail-columns">
              <div>
                <h3>Blocked Checks</h3>
                <div className="compact-list">
                  {(selectedDetail.readiness_summary?.blocked_checks || selectedDetail.readiness_checks || []).slice(0, 6).map((check) => (
                    <article key={check.id}>
                      <strong>{check.check_name}</strong>
                      <small>{check.category} - {check.owner}</small>
                    </article>
                  ))}
                </div>
              </div>
              <div>
                <h3>Connectivity</h3>
                <div className="mini-metrics">
                  <span><b>{selectedDetail.dependencies?.incoming?.length || 0}</b> inbound</span>
                  <span><b>{selectedDetail.dependencies?.outgoing?.length || 0}</b> outbound</span>
                  <span><b>{selectedDetail.security_findings?.length || 0}</b> findings</span>
                </div>
                <div className="compact-list">
                  {(selectedDetail.cost_optimization || []).slice(0, 4).map((item) => (
                    <article key={item.id}>
                      <strong>{item.recommendation_type}</strong>
                      <small>Save {Intl.NumberFormat("en", { style: "currency", currency: "USD", maximumFractionDigits: 0 }).format(item.estimated_monthly_savings)} monthly</small>
                    </article>
                  ))}
                </div>
              </div>
            </div>
          </div>
        </section>
      ) : null}
    </>
  );
}

export default Applications;
