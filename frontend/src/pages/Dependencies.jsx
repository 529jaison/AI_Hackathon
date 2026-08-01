import { useEffect, useState } from "react";

import { api } from "../api/client.js";
import PageHeader from "../components/PageHeader.jsx";
import ProgressBar from "../components/ProgressBar.jsx";
import StatusBadge from "../components/StatusBadge.jsx";
import { fallbackDependencies } from "../sampleData.js";

function Dependencies() {
  const [graph, setGraph] = useState(fallbackDependencies);

  useEffect(() => {
    api.dependencies().then(setGraph).catch(() => setGraph(fallbackDependencies));
  }, []);

  const criticalEdges = graph.edges.filter((edge) => ["High", "Critical"].includes(edge.criticality));

  return (
    <>
      <PageHeader eyebrow="Architecture" title="Dependency Insights" />

      <section className="dependency-layout">
        <div className="panel">
          <div className="panel-header">
            <h2>Applications</h2>
            <span>{graph.nodes.length} nodes</span>
          </div>
          <div className="node-list">
            {graph.nodes.map((node) => (
              <article key={node.id} className="node-row">
                <div>
                  <strong>{node.label}</strong>
                  <small>Risk score {node.risk_score}</small>
                </div>
                <ProgressBar value={node.readiness_score} />
              </article>
            ))}
          </div>
        </div>

        <div className="panel">
          <div className="panel-header">
            <h2>Critical Dependency Paths</h2>
            <span>{criticalEdges.length} relationships</span>
          </div>
          <div className="dependency-list">
            {criticalEdges.map((edge) => (
              <article key={edge.id} className="dependency-row">
                <div>
                  <strong>{edge.source_label}</strong>
                  <span>{edge.dependency_type}</span>
                  <strong>{edge.target_label}</strong>
                </div>
                <StatusBadge value={edge.criticality} />
              </article>
            ))}
          </div>
        </div>
      </section>
    </>
  );
}

export default Dependencies;
