const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || "http://localhost:8000/api";

async function request(path, options = {}) {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    headers: {
      "Content-Type": "application/json",
      ...options.headers,
    },
    ...options,
  });

  if (!response.ok) {
    throw new Error(`API request failed: ${response.status}`);
  }

  return response.json();
}

export const api = {
  summary: () => request("/dashboard/summary"),
  applications: () => request("/applications"),
  topRisks: () => request("/risks/top?limit=6"),
  riskHeatmap: () => request("/risks/heatmap"),
  waves: () => request("/waves"),
  domains: () => request("/domains"),
  dependencies: () => request("/dependencies"),
  connectivitySummary: () => request("/connectivity/summary"),
  connectivityGraph: (scope = "all") => request(`/connectivity/graph?scope=${scope}`),
  connectivityMatrix: () => request("/connectivity/matrix"),
  connectivityApplication: (id) => request(`/connectivity/applications/${id}`),
  connectivityCriticalPaths: (limit = 20) => request(`/connectivity/critical-paths?limit=${limit}`),
  application: (id) => request(`/applications/${id}`),
  kpis: () => request("/kpis"),
  alerts: () => request("/alerts"),
  generateAlerts: () => request("/alerts/generate", { method: "POST" }),
  resolveAlert: (id) => request(`/alerts/${id}/resolve`, { method: "PUT" }),
};
