CREATE DATABASE IF NOT EXISTS modernization_dashboard;
USE modernization_dashboard;

SET FOREIGN_KEY_CHECKS = 0;
DROP TABLE IF EXISTS alerts;
DROP TABLE IF EXISTS kpi_metrics;
DROP TABLE IF EXISTS external_dependencies;
DROP TABLE IF EXISTS external_systems;
DROP TABLE IF EXISTS dependencies;
DROP TABLE IF EXISTS security_findings;
DROP TABLE IF EXISTS cost_optimization_items;
DROP TABLE IF EXISTS readiness_checks;
DROP TABLE IF EXISTS applications;
DROP TABLE IF EXISTS wave_gates;
DROP TABLE IF EXISTS waves;
DROP TABLE IF EXISTS domains;
SET FOREIGN_KEY_CHECKS = 1;

CREATE TABLE domains (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100) NOT NULL,
  owner VARCHAR(100),
  description TEXT
);

CREATE TABLE waves (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100) NOT NULL,
  status VARCHAR(50) NOT NULL,
  start_date DATE,
  target_end_date DATE,
  actual_end_date DATE,
  completion_percentage DECIMAL(5,2) DEFAULT 0
);

CREATE TABLE applications (
  id INT AUTO_INCREMENT PRIMARY KEY,
  app_code VARCHAR(50) UNIQUE NOT NULL,
  name VARCHAR(150) NOT NULL,
  domain_id INT,
  wave_id INT,
  owner VARCHAR(100),
  current_platform VARCHAR(100),
  target_platform VARCHAR(100),
  business_criticality VARCHAR(30),
  data_sensitivity VARCHAR(30),
  migration_pattern VARCHAR(100),
  target_region VARCHAR(100),
  rto_minutes DECIMAL(10,2),
  rpo_minutes DECIMAL(10,2),
  last_assessment_date DATE,
  modernization_status VARCHAR(50),
  readiness_score DECIMAL(5,2) DEFAULT 0,
  risk_score DECIMAL(5,2) DEFAULT 0,
  eol_date DATE,
  eos_date DATE,
  FOREIGN KEY (domain_id) REFERENCES domains(id),
  FOREIGN KEY (wave_id) REFERENCES waves(id)
);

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

CREATE TABLE dependencies (
  id INT AUTO_INCREMENT PRIMARY KEY,
  source_application_id INT NOT NULL,
  target_application_id INT NOT NULL,
  dependency_type VARCHAR(100),
  integration_type VARCHAR(100),
  protocol VARCHAR(50),
  data_flow VARCHAR(100),
  criticality VARCHAR(30),
  latency_sla_ms DECIMAL(10,2),
  volume_per_day DECIMAL(12,2),
  status VARCHAR(50),
  last_validated_date DATE,
  FOREIGN KEY (source_application_id) REFERENCES applications(id),
  FOREIGN KEY (target_application_id) REFERENCES applications(id)
);

CREATE TABLE external_systems (
  id INT AUTO_INCREMENT PRIMARY KEY,
  system_code VARCHAR(50) UNIQUE NOT NULL,
  name VARCHAR(150) NOT NULL,
  owner_organization VARCHAR(150),
  provider_type VARCHAR(80),
  environment VARCHAR(50),
  status VARCHAR(50),
  business_criticality VARCHAR(30),
  data_sensitivity VARCHAR(30),
  contact_owner VARCHAR(100),
  notes TEXT
);

CREATE TABLE external_dependencies (
  id INT AUTO_INCREMENT PRIMARY KEY,
  application_id INT NOT NULL,
  external_system_id INT NOT NULL,
  direction VARCHAR(30) NOT NULL,
  dependency_type VARCHAR(100),
  integration_type VARCHAR(100),
  protocol VARCHAR(50),
  data_flow VARCHAR(100),
  criticality VARCHAR(30),
  latency_sla_ms DECIMAL(10,2),
  volume_per_day DECIMAL(12,2),
  status VARCHAR(50),
  auth_method VARCHAR(100),
  last_validated_date DATE,
  notes TEXT,
  FOREIGN KEY (application_id) REFERENCES applications(id),
  FOREIGN KEY (external_system_id) REFERENCES external_systems(id)
);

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

CREATE TABLE readiness_checks (
  id INT AUTO_INCREMENT PRIMARY KEY,
  application_id INT NOT NULL,
  category VARCHAR(100) NOT NULL,
  check_name VARCHAR(150) NOT NULL,
  status VARCHAR(50) NOT NULL,
  owner VARCHAR(100),
  due_date DATE,
  evidence_url VARCHAR(255),
  notes TEXT,
  FOREIGN KEY (application_id) REFERENCES applications(id)
);

CREATE TABLE cost_optimization_items (
  id INT AUTO_INCREMENT PRIMARY KEY,
  application_id INT NOT NULL,
  recommendation_type VARCHAR(100) NOT NULL,
  current_monthly_cost DECIMAL(12,2) DEFAULT 0,
  estimated_monthly_savings DECIMAL(12,2) DEFAULT 0,
  effort VARCHAR(30),
  status VARCHAR(50) DEFAULT 'identified',
  description TEXT,
  FOREIGN KEY (application_id) REFERENCES applications(id)
);

CREATE TABLE wave_gates (
  id INT AUTO_INCREMENT PRIMARY KEY,
  wave_id INT NOT NULL,
  gate_name VARCHAR(100) NOT NULL,
  status VARCHAR(50) NOT NULL,
  owner VARCHAR(100),
  due_date DATE,
  approved_at TIMESTAMP NULL,
  notes TEXT,
  FOREIGN KEY (wave_id) REFERENCES waves(id)
);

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
