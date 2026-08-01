import { Fragment, useEffect, useMemo, useState } from "react";
import {
  Bar,
  BarChart,
  CartesianGrid,
  Cell,
  Pie,
  PieChart,
  ResponsiveContainer,
  Scatter,
  ScatterChart,
  Tooltip,
  XAxis,
  YAxis,
  ZAxis,
} from "recharts";

import { api } from "../api/client.js";
import PageHeader from "../components/PageHeader.jsx";
import StatCard from "../components/StatCard.jsx";
import StatusBadge from "../components/StatusBadge.jsx";
import { fallbackConnectivity } from "../sampleData.js";

const criticalityColors = {
  Critical: "#c92a2a",
  High: "#e67700",
  Medium: "#f59f00",
  Low: "#2f9e44",
  Unknown: "#6b7280",
};

const directionColors = ["#2f80ed", "#0ca678", "#e67700", "#7048e8"];

function compactNumber(value) {
  return Intl.NumberFormat("en", { notation: "compact", maximumFractionDigits: 1 }).format(value || 0);
}

function heatLevel(value) {
  if (value >= 4) return "max";
  if (value >= 2) return "high";
  if (value === 1) return "medium";
  return "empty";
}

function Connectivity() {
  const [summary, setSummary] = useState(fallbackConnectivity.summary);
  const [matrix, setMatrix] = useState(fallbackConnectivity.matrix);
  const [criticalPaths, setCriticalPaths] = useState(fallbackConnectivity.criticalPaths);
  const [graph, setGraph] = useState({ nodes: [], edges: [] });
  const [selectedScope, setSelectedScope] = useState("all");
  const [matrixMode, setMatrixMode] = useState("internal");
  const [selectedCell, setSelectedCell] = useState(null);
  const [selectedEdge, setSelectedEdge] = useState(fallbackConnectivity.criticalPaths[0]);
  const [selectedAppId, setSelectedAppId] = useState(fallbackConnectivity.summary.top_connected_applications[0]?.application_id || 1);
  const [selectedApplication, setSelectedApplication] = useState(fallbackConnectivity.selectedApplication);

  useEffect(() => {
    Promise.all([
      api.connectivitySummary(),
      api.connectivityMatrix(),
      api.connectivityCriticalPaths(25),
    ])
      .then(([summaryData, matrixData, criticalPathData]) => {
        setSummary(summaryData);
        setMatrix(matrixData);
        setCriticalPaths(criticalPathData);
        setSelectedEdge(criticalPathData[0] || null);
        setSelectedAppId(summaryData.top_connected_applications[0]?.application_id || 1);
      })
      .catch(() => {
        setSummary(fallbackConnectivity.summary);
        setMatrix(fallbackConnectivity.matrix);
        setCriticalPaths(fallbackConnectivity.criticalPaths);
      });
  }, []);

  useEffect(() => {
    api.connectivityGraph(selectedScope)
      .then(setGraph)
      .catch(() => setGraph({
        nodes: [],
        edges: fallbackConnectivity.criticalPaths.map((path) => ({
          ...path,
          relationship_scope: path.scope,
          source_label: path.source,
          target_label: path.target,
        })),
      }));
  }, [selectedScope]);

  useEffect(() => {
    api.connectivityApplication(selectedAppId)
      .then(setSelectedApplication)
      .catch(() => setSelectedApplication(fallbackConnectivity.selectedApplication));
  }, [selectedAppId]);

  const scatterData = summary.top_connected_applications.map((item) => ({
    ...item,
    connections: item.in_scope_connections + item.out_scope_connections,
  }));

  const internalCellMap = useMemo(() => {
    return new Map(matrix.domain_to_domain.map((item) => [`${item.source_domain}::${item.target_domain}`, item]));
  }, [matrix.domain_to_domain]);

  const externalCellMap = useMemo(() => {
    const cellMap = new Map();
    matrix.domain_to_external.forEach((item) => {
      const key = `${item.domain}::${item.provider_type}`;
      const existing = cellMap.get(key) || {
        domain: item.domain,
        provider_type: item.provider_type,
        connections: 0,
        critical: 0,
        volume_per_day: 0,
        directions: {},
      };
      existing.connections += item.connections;
      existing.critical += item.critical;
      existing.volume_per_day += item.volume_per_day;
      existing.directions[item.direction] = item.connections;
      cellMap.set(key, existing);
    });
    return cellMap;
  }, [matrix.domain_to_external]);

  const selectedApp = selectedApplication?.application;
  const graphEdges = graph.edges || [];

  return (
    <>
      <PageHeader eyebrow="Architecture" title="Connectivity Command Center">
        <div className="segmented-control">
          {["all", "in-scope", "out-of-scope"].map((scope) => (
            <button
              key={scope}
              className={selectedScope === scope ? "active" : ""}
              type="button"
              onClick={() => setSelectedScope(scope)}
            >
              {scope === "all" ? "All" : scope === "in-scope" ? "In Scope" : "Out of Scope"}
            </button>
          ))}
        </div>
      </PageHeader>

      <section className="stat-grid">
        <StatCard label="In-Scope Apps" value={summary.cards.in_scope_applications} helper={`${summary.cards.in_scope_connections} internal links`} tone="blue" />
        <StatCard label="Out-Scope Systems" value={summary.cards.out_scope_systems} helper={`${summary.cards.out_scope_connections} boundary links`} tone="purple" />
        <StatCard label="Critical Links" value={summary.cards.critical_in_scope_connections + summary.cards.critical_out_scope_connections} helper="High impact paths" tone="red" />
        <StatCard label="Boundary Risk" value={summary.cards.boundary_risk_connections} helper="Sensitive external paths" tone="orange" />
        <StatCard label="Daily Volume" value={compactNumber(summary.cards.total_daily_transaction_volume)} helper="Across connections" tone="teal" />
        <StatCard label="Graph Edges" value={graphEdges.length || summary.cards.in_scope_connections + summary.cards.out_scope_connections} helper="Current scope filter" tone="green" />
      </section>

      <section className="dashboard-grid">
        <div className="panel">
          <div className="panel-header">
            <h2>Scope Coverage</h2>
            <span>Connections by boundary</span>
          </div>
          <ResponsiveContainer width="100%" height={240}>
            <BarChart data={summary.scope_breakdown}>
              <CartesianGrid strokeDasharray="3 3" vertical={false} />
              <XAxis dataKey="scope" />
              <YAxis />
              <Tooltip />
              <Bar dataKey="connections" fill="#2f80ed" radius={[4, 4, 0, 0]} />
              <Bar dataKey="critical" fill="#c92a2a" radius={[4, 4, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>

        <div className="panel">
          <div className="panel-header">
            <h2>Boundary Direction</h2>
            <span>Out-of-scope flow</span>
          </div>
          <ResponsiveContainer width="100%" height={240}>
            <PieChart>
              <Pie data={summary.direction_distribution} dataKey="connections" nameKey="direction" innerRadius={52} outerRadius={88}>
                {summary.direction_distribution.map((entry, index) => (
                  <Cell key={entry.direction} fill={directionColors[index % directionColors.length]} />
                ))}
              </Pie>
              <Tooltip />
            </PieChart>
          </ResponsiveContainer>
        </div>

        <div className="panel">
          <div className="panel-header">
            <h2>Protocol Mix</h2>
            <span>Integration surface</span>
          </div>
          <ResponsiveContainer width="100%" height={240}>
            <BarChart data={summary.protocol_distribution.slice(0, 6)} layout="vertical" margin={{ left: 18 }}>
              <CartesianGrid strokeDasharray="3 3" horizontal={false} />
              <XAxis type="number" />
              <YAxis dataKey="protocol" type="category" width={74} tick={{ fontSize: 11 }} />
              <Tooltip />
              <Bar dataKey="connections" fill="#0ca678" radius={[0, 4, 4, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </section>

      <section className="dashboard-grid">
        <div className="panel wide">
          <div className="panel-header">
            <h2>Risk vs Connectivity</h2>
            <span>Bubble size by critical links</span>
          </div>
          <ResponsiveContainer width="100%" height={300}>
            <ScatterChart margin={{ top: 16, right: 24, bottom: 20, left: 12 }}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="connections" name="connections" label={{ value: "Connections", position: "insideBottom", offset: -8 }} />
              <YAxis dataKey="risk_score" name="risk" label={{ value: "Risk", angle: -90, position: "insideLeft" }} />
              <ZAxis dataKey="critical_connections" range={[80, 420]} />
              <Tooltip cursor={{ strokeDasharray: "3 3" }} />
              <Scatter data={scatterData} fill="#2f80ed" onClick={(point) => setSelectedAppId(point?.payload?.application_id || selectedAppId)} />
            </ScatterChart>
          </ResponsiveContainer>
        </div>

        <div className="panel">
          <div className="panel-header">
            <h2>Most Connected Apps</h2>
            <span>Risk weighted</span>
          </div>
          <div className="ranked-list">
            {summary.top_connected_applications.slice(0, 8).map((item, index) => (
              <button
                key={item.application_id}
                className={selectedAppId === item.application_id ? "ranked-row active" : "ranked-row"}
                type="button"
                onClick={() => setSelectedAppId(item.application_id)}
              >
                <span>{index + 1}</span>
                <strong>{item.application}</strong>
                <small>{item.domain}</small>
                <b>{item.critical_connections}</b>
              </button>
            ))}
          </div>
        </div>
      </section>

      <section className="connectivity-layout">
        <div className="panel wide">
          <div className="panel-header">
            <h2>{matrixMode === "internal" ? "In-Scope Domain Matrix" : "Out-of-Scope Boundary Matrix"}</h2>
            <div className="segmented-control compact">
              <button className={matrixMode === "internal" ? "active" : ""} type="button" onClick={() => setMatrixMode("internal")}>In Scope</button>
              <button className={matrixMode === "external" ? "active" : ""} type="button" onClick={() => setMatrixMode("external")}>Out Scope</button>
            </div>
          </div>

          {matrixMode === "internal" ? (
            <div className="heatmap-scroll">
              <div className="heatmap-grid" style={{ gridTemplateColumns: `150px repeat(${matrix.domains.length}, minmax(92px, 1fr))` }}>
                <span className="heatmap-label">Source</span>
                {matrix.domains.map((domain) => <span key={domain} className="heatmap-label">{domain}</span>)}
                {matrix.domains.map((source) => (
                  <Fragment key={`${source}-row`}>
                    <span key={`${source}-label`} className="heatmap-row-label">{source}</span>
                    {matrix.domains.map((target) => {
                      const cell = internalCellMap.get(`${source}::${target}`) || { source_domain: source, target_domain: target, connections: 0, critical: 0, volume_per_day: 0 };
                      return (
                        <button
                          key={`${source}-${target}`}
                          type="button"
                          className={`heat-cell ${heatLevel(cell.connections)}`}
                          onClick={() => setSelectedCell({ mode: "internal", ...cell })}
                        >
                          <strong>{cell.connections}</strong>
                          <small>{cell.critical} critical</small>
                        </button>
                      );
                    })}
                  </Fragment>
                ))}
              </div>
            </div>
          ) : (
            <div className="heatmap-scroll">
              <div className="heatmap-grid" style={{ gridTemplateColumns: `150px repeat(${matrix.external_provider_types.length}, minmax(110px, 1fr))` }}>
                <span className="heatmap-label">Domain</span>
                {matrix.external_provider_types.map((provider) => <span key={provider} className="heatmap-label">{provider}</span>)}
                {matrix.domains.map((domain) => (
                  <Fragment key={`${domain}-external-row`}>
                    <span key={`${domain}-external-label`} className="heatmap-row-label">{domain}</span>
                    {matrix.external_provider_types.map((provider) => {
                      const cell = externalCellMap.get(`${domain}::${provider}`) || { domain, provider_type: provider, connections: 0, critical: 0, volume_per_day: 0, directions: {} };
                      return (
                        <button
                          key={`${domain}-${provider}`}
                          type="button"
                          className={`heat-cell ${heatLevel(cell.connections)}`}
                          onClick={() => setSelectedCell({ mode: "external", ...cell })}
                        >
                          <strong>{cell.connections}</strong>
                          <small>{cell.critical} critical</small>
                        </button>
                      );
                    })}
                  </Fragment>
                ))}
              </div>
            </div>
          )}
        </div>

        <aside className="panel">
          <div className="panel-header">
            <h2>Cell Detail</h2>
            <span>{selectedCell?.mode === "external" ? "Boundary" : "Internal"}</span>
          </div>
          {selectedCell ? (
            <div className="detail-stack">
              <div>
                <small>{selectedCell.mode === "external" ? selectedCell.domain : selectedCell.source_domain}</small>
                <strong>{selectedCell.mode === "external" ? selectedCell.provider_type : selectedCell.target_domain}</strong>
              </div>
              <div className="mini-metrics">
                <span><b>{selectedCell.connections}</b> links</span>
                <span><b>{selectedCell.critical}</b> critical</span>
                <span><b>{compactNumber(selectedCell.volume_per_day)}</b> daily</span>
              </div>
            </div>
          ) : (
            <p className="muted">Select a matrix cell.</p>
          )}
        </aside>
      </section>

      <section className="connectivity-layout">
        <div className="panel">
          <div className="panel-header">
            <h2>{selectedApp?.name || "Application"}</h2>
            <span>{selectedApp?.app_code}</span>
          </div>
          <div className="detail-stack">
            <div className="mini-metrics">
              <span><b>{selectedApplication.blast_radius.direct_connection_count}</b> direct</span>
              <span><b>{selectedApplication.blast_radius.critical_connection_count}</b> critical</span>
              <span><b>{compactNumber(selectedApplication.blast_radius.total_daily_volume)}</b> daily</span>
            </div>
            <div className="metadata-grid">
              <span>Domain</span><strong>{selectedApp?.domain}</strong>
              <span>Risk</span><strong>{selectedApp?.risk_score}</strong>
              <span>Inbound</span><strong>{selectedApplication.blast_radius.in_scope_inbound_count}</strong>
              <span>Outbound</span><strong>{selectedApplication.blast_radius.in_scope_outbound_count}</strong>
              <span>Boundary</span><strong>{selectedApplication.blast_radius.out_scope_connection_count}</strong>
            </div>
            <div className="tag-row">
              {selectedApplication.connected_domains.map((item) => <StatusBadge key={item} value={item} />)}
            </div>
          </div>
        </div>

        <div className="panel wide">
          <div className="panel-header">
            <h2>Critical Paths</h2>
            <span>{criticalPaths.length} prioritized</span>
          </div>
          <div className="table-wrap fixed-table">
            <table>
              <thead>
                <tr>
                  <th>Scope</th>
                  <th>Source</th>
                  <th>Target</th>
                  <th>Type</th>
                  <th>Protocol</th>
                  <th>Criticality</th>
                  <th>Volume</th>
                </tr>
              </thead>
              <tbody>
                {criticalPaths.slice(0, 10).map((path) => (
                  <tr key={path.id} className={selectedEdge?.id === path.id ? "clickable-row selected" : "clickable-row"} onClick={() => setSelectedEdge(path)}>
                    <td>{path.scope}</td>
                    <td>{path.source}</td>
                    <td>{path.target}</td>
                    <td>{path.integration_type}</td>
                    <td>{path.protocol}</td>
                    <td><StatusBadge value={path.criticality} /></td>
                    <td>{compactNumber(path.volume_per_day)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </section>

      <section className="connectivity-layout">
        <div className="panel">
          <div className="panel-header">
            <h2>Selected Edge</h2>
            <span>{selectedEdge?.scope}</span>
          </div>
          {selectedEdge ? (
            <div className="detail-stack">
              <div>
                <small>{selectedEdge.source}</small>
                <strong>{selectedEdge.target}</strong>
              </div>
              <div className="metadata-grid">
                <span>Data Flow</span><strong>{selectedEdge.data_flow}</strong>
                <span>Protocol</span><strong>{selectedEdge.protocol}</strong>
                <span>Status</span><strong>{selectedEdge.status}</strong>
                <span>SLA</span><strong>{selectedEdge.latency_sla_ms} ms</strong>
              </div>
            </div>
          ) : null}
        </div>

        <div className="panel wide">
          <div className="panel-header">
            <h2>Graph Edge Inventory</h2>
            <span>{selectedScope === "all" ? "All scopes" : selectedScope}</span>
          </div>
          <div className="edge-grid">
            {graphEdges.slice(0, 18).map((edge) => (
              <button key={edge.id} className="edge-card" type="button" onClick={() => setSelectedEdge(edge)}>
                <span>{edge.relationship_scope}</span>
                <strong>{edge.source_label}</strong>
                <small>{edge.target_label}</small>
                <StatusBadge value={edge.criticality} />
              </button>
            ))}
          </div>
        </div>
      </section>
    </>
  );
}

export default Connectivity;
