import { NavLink, Route, Routes } from "react-router-dom";

import Alerts from "./pages/Alerts.jsx";
import Applications from "./pages/Applications.jsx";
import Connectivity from "./pages/Connectivity.jsx";
import Dashboard from "./pages/Dashboard.jsx";
import Dependencies from "./pages/Dependencies.jsx";

const navItems = [
  { to: "/", label: "Dashboard" },
  { to: "/applications", label: "Applications" },
  { to: "/connectivity", label: "Connectivity" },
  { to: "/dependencies", label: "Dependencies" },
  { to: "/alerts", label: "Alerts" },
];

function App() {
  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand">
          <span className="brand-mark">M</span>
          <div>
            <strong>Modernization</strong>
            <small>Risk Command Center</small>
          </div>
        </div>
        <nav className="nav-list" aria-label="Primary navigation">
          {navItems.map((item) => (
            <NavLink key={item.to} to={item.to} className={({ isActive }) => (isActive ? "nav-link active" : "nav-link")}>
              {item.label}
            </NavLink>
          ))}
        </nav>
      </aside>

      <main className="main-content">
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/applications" element={<Applications />} />
          <Route path="/connectivity" element={<Connectivity />} />
          <Route path="/dependencies" element={<Dependencies />} />
          <Route path="/alerts" element={<Alerts />} />
        </Routes>
      </main>
    </div>
  );
}

export default App;
