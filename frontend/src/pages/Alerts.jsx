import { useEffect, useState } from "react";

import { api } from "../api/client.js";
import PageHeader from "../components/PageHeader.jsx";
import StatusBadge from "../components/StatusBadge.jsx";
import { fallbackAlerts } from "../sampleData.js";

function Alerts() {
  const [alerts, setAlerts] = useState(fallbackAlerts);
  const [isSaving, setIsSaving] = useState(false);

  function loadAlerts() {
    api.alerts().then(setAlerts).catch(() => setAlerts(fallbackAlerts));
  }

  useEffect(() => {
    loadAlerts();
  }, []);

  function generateAlerts() {
    setIsSaving(true);
    api.generateAlerts()
      .then(loadAlerts)
      .catch(() => setAlerts(fallbackAlerts))
      .finally(() => setIsSaving(false));
  }

  function resolveAlert(id) {
    setIsSaving(true);
    api.resolveAlert(id)
      .then(loadAlerts)
      .catch(() => setAlerts((current) => current.map((alert) => (alert.id === id ? { ...alert, status: "resolved" } : alert))))
      .finally(() => setIsSaving(false));
  }

  return (
    <>
      <PageHeader eyebrow="Notifications" title="Alerts">
        <button className="primary-button" type="button" onClick={generateAlerts} disabled={isSaving}>
          Generate Alerts
        </button>
      </PageHeader>

      <section className="panel">
        <div className="table-wrap">
          <table>
            <thead>
              <tr>
                <th>Type</th>
                <th>Severity</th>
                <th>Application</th>
                <th>Wave</th>
                <th>Message</th>
                <th>Status</th>
                <th>Action</th>
              </tr>
            </thead>
            <tbody>
              {alerts.map((alert) => (
                <tr key={alert.id}>
                  <td>{alert.alert_type}</td>
                  <td><StatusBadge value={alert.severity} /></td>
                  <td>{alert.application}</td>
                  <td>{alert.wave}</td>
                  <td className="message-cell">{alert.message}</td>
                  <td><StatusBadge value={alert.status} /></td>
                  <td>
                    {alert.status === "open" ? (
                      <button className="secondary-button" type="button" onClick={() => resolveAlert(alert.id)} disabled={isSaving}>
                        Resolve
                      </button>
                    ) : (
                      <span className="muted">Done</span>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>
    </>
  );
}

export default Alerts;
