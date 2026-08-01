USE modernization_dashboard;

INSERT INTO domains (id, name, owner, description) VALUES
  (1, 'Payments', 'Priya Shah', 'Payment authorization, settlement, card processing, and reconciliation systems.'),
  (2, 'Customer Onboarding', 'Amit Verma', 'Digital onboarding, KYC, document intake, and profile activation journeys.'),
  (3, 'Risk and Compliance', 'Neha Rao', 'Fraud controls, compliance screening, consent, and audit applications.'),
  (4, 'Data Platform', 'Karan Mehta', 'Data ingestion, reporting, lakehouse, and analytics workloads.'),
  (5, 'Infrastructure', 'Sneha Iyer', 'Shared infrastructure, release, configuration, and observability services.'),
  (6, 'Channels and Experience', 'Elena Martin', 'Mobile, web, content, and customer experience platforms.'),
  (7, 'Core Systems', 'Rahul Nambiar', 'Legacy ledger, lending, and core transaction interfaces.');

INSERT INTO waves (id, name, status, start_date, target_end_date, actual_end_date, completion_percentage) VALUES
  (1, 'Wave 1 - Quick Wins', 'Completed', '2026-01-01', '2026-03-31', '2026-03-25', 100.00),
  (2, 'Wave 2 - Core Services', 'In Progress', '2026-04-01', '2026-08-31', NULL, 68.00),
  (3, 'Wave 3 - High Risk Apps', 'Gate Review', '2026-07-01', '2026-11-30', NULL, 42.00),
  (4, 'Wave 4 - Data Modernization', 'Planned', '2026-10-01', '2027-02-28', NULL, 18.00),
  (5, 'Wave 5 - Decommission and Archive', 'Planned', '2027-01-01', '2027-04-30', NULL, 5.00);

INSERT INTO applications (
  id, app_code, name, domain_id, wave_id, owner, current_platform, target_platform,
  business_criticality, data_sensitivity, migration_pattern, target_region,
  rto_minutes, rpo_minutes, last_assessment_date, modernization_status,
  readiness_score, risk_score, eol_date, eos_date
) VALUES
  (1, 'PAY-AUTH', 'Payment Authorization Service', 1, 2, 'Ravi Kumar', 'VMware / Java 8', 'AKS / Java 21', 'Critical', 'Restricted', 'Replatform', 'Central India', 30, 5, '2026-07-20', 'In Progress', 72.00, 68.00, '2026-10-15', '2026-12-31'),
  (2, 'PAY-REC', 'Payment Reconciliation Portal', 1, 1, 'Maya Nair', 'Tomcat / Oracle', 'Azure App Service / MySQL', 'High', 'Confidential', 'Rehost', 'Central India', 120, 30, '2026-03-12', 'Completed', 94.00, 24.00, '2027-06-30', '2027-12-31'),
  (3, 'KYC-API', 'KYC Verification API', 2, 2, 'Arjun Singh', 'Bare Metal / Python 3.8', 'EKS / Python 3.12', 'Critical', 'Restricted', 'Replatform', 'South India', 45, 15, '2026-07-15', 'In Progress', 66.00, 58.00, '2026-11-30', '2027-01-31'),
  (4, 'CUST-PORTAL', 'Customer Onboarding Portal', 2, 3, 'Leena Das', 'WebLogic / AngularJS', 'Cloud Run / React', 'Critical', 'Restricted', 'Refactor', 'Central India', 30, 10, '2026-07-18', 'Blocked', 42.00, 86.00, '2026-09-30', '2026-10-31'),
  (5, 'FRAUD-RULES', 'Fraud Rules Engine', 3, 3, 'Ishan Patel', 'Java 7 / DB2', 'OpenShift / Java 21', 'Critical', 'Restricted', 'Refactor', 'Central India', 15, 5, '2026-07-22', 'Gate Review', 48.00, 91.00, '2026-08-25', '2026-09-30'),
  (6, 'AML-SCREEN', 'AML Screening Batch', 3, 4, 'Farah Khan', 'Mainframe Batch', 'Databricks Workflow', 'High', 'Restricted', 'Rebuild', 'Central India', 240, 60, '2026-07-11', 'Planned', 36.00, 77.00, '2027-03-31', '2027-05-31'),
  (7, 'DATA-LAKE', 'Enterprise Data Lake', 4, 4, 'Manav Joshi', 'Hadoop 2.x', 'Lakehouse Platform', 'High', 'Restricted', 'Replatform', 'West India', 240, 60, '2026-07-09', 'Planned', 51.00, 72.00, '2026-12-15', '2027-02-28'),
  (8, 'REPORT-HUB', 'Regulatory Reporting Hub', 4, 2, 'Nisha Menon', 'Windows Server / SSRS', 'Power BI Embedded', 'High', 'Confidential', 'Rehost', 'Central India', 180, 60, '2026-07-05', 'In Progress', 74.00, 54.00, '2027-04-30', '2027-07-31'),
  (9, 'DEPLOY-HUB', 'Deployment Orchestrator', 5, 1, 'Dev Sharma', 'Jenkins Legacy', 'GitHub Actions', 'Medium', 'Internal', 'Replace', 'Central India', 60, 15, '2026-03-01', 'Completed', 89.00, 33.00, '2027-08-31', '2028-01-31'),
  (10, 'OBS-CORE', 'Observability Core', 5, 2, 'Meera Bose', 'Nagios / Scripts', 'Grafana Cloud', 'High', 'Internal', 'Replace', 'Central India', 60, 15, '2026-07-08', 'In Progress', 69.00, 63.00, '2026-10-05', '2026-12-05'),
  (11, 'CARD-CORE', 'Card Core Processor', 1, 3, 'Sonia Thomas', 'AIX / COBOL Bridge', 'OpenShift / Java 21', 'Critical', 'Restricted', 'Refactor', 'Central India', 15, 5, '2026-07-26', 'Blocked', 39.00, 88.00, '2026-08-20', '2026-09-15'),
  (12, 'SETTLE-BATCH', 'Settlement Batch Processor', 1, 4, 'Tarun Kapoor', 'Oracle Forms / PL SQL', 'Cloud Scheduler / Python', 'High', 'Confidential', 'Replatform', 'Central India', 240, 60, '2026-07-18', 'Planned', 44.00, 75.00, '2027-01-31', '2027-05-31'),
  (13, 'PROFILE-SVC', 'Customer Profile Service', 2, 1, 'Grace Dsouza', 'Spring Boot / MySQL', 'AKS / MySQL Flexible Server', 'High', 'Confidential', 'Rehost', 'South India', 60, 15, '2026-03-17', 'Completed', 92.00, 28.00, '2027-09-30', '2028-02-28'),
  (14, 'DOC-CAPTURE', 'Document Capture Service', 2, 2, 'Varun Reddy', 'Windows Server / .NET Framework', 'Azure App Service / .NET 8', 'High', 'Restricted', 'Replatform', 'Central India', 120, 30, '2026-07-13', 'In Progress', 64.00, 61.00, '2026-12-20', '2027-03-31'),
  (15, 'CONSENT-HUB', 'Consent Management Hub', 3, 2, 'Rhea George', 'Node 14 / MongoDB', 'Container Apps / Cosmos DB', 'High', 'Confidential', 'Replatform', 'Central India', 60, 15, '2026-07-12', 'In Progress', 71.00, 57.00, '2026-11-15', '2027-02-15'),
  (16, 'AUDIT-VAULT', 'Audit Evidence Vault', 3, 4, 'Omar Ali', 'NAS / Legacy ETL', 'Object Storage / Data Factory', 'Medium', 'Restricted', 'Rebuild', 'West India', 480, 120, '2026-07-14', 'Planned', 45.00, 74.00, '2027-02-28', '2027-06-30'),
  (17, 'STREAM-INGEST', 'Streaming Ingestion Service', 4, 3, 'Anika Sen', 'Kafka 1.x / Java 8', 'Managed Kafka / Java 21', 'Critical', 'Confidential', 'Replatform', 'Central India', 30, 5, '2026-07-21', 'In Progress', 59.00, 79.00, '2026-10-30', '2026-12-30'),
  (18, 'BI-MART', 'Business Intelligence Mart', 4, 1, 'Kabir Malik', 'SQL Server 2016', 'Synapse Serverless', 'Medium', 'Internal', 'Rehost', 'Central India', 240, 60, '2026-02-20', 'Completed', 90.00, 26.00, '2027-07-31', '2027-11-30'),
  (19, 'CMDB-SYNC', 'CMDB Sync Adapter', 5, 3, 'Divya Narayan', 'Perl Scripts / Cron', 'Container Apps / Python', 'Medium', 'Internal', 'Rewrite', 'Central India', 120, 60, '2026-07-16', 'Gate Review', 55.00, 66.00, '2026-11-01', '2027-01-15'),
  (20, 'CONFIG-CENTER', 'Configuration Center', 5, 2, 'Joel Mathew', 'Spring Boot / Java 8', 'AKS / Java 21', 'High', 'Internal', 'Replatform', 'Central India', 60, 15, '2026-07-06', 'In Progress', 70.00, 52.00, '2027-02-15', '2027-06-30'),
  (21, 'MOBILE-GW', 'Mobile Gateway', 6, 2, 'Alisha Roy', 'Node 16 / VM Scale Set', 'Container Apps / Node 22', 'Critical', 'Restricted', 'Replatform', 'South India', 30, 5, '2026-07-17', 'In Progress', 76.00, 59.00, '2026-12-31', '2027-03-31'),
  (22, 'WEB-CMS', 'Web Content Platform', 6, 5, 'Peter John', 'Drupal 7 / PHP 7', 'Headless CMS / Static Web Apps', 'Medium', 'Public', 'Replace', 'Central India', 240, 120, '2026-07-19', 'Planned', 33.00, 71.00, '2026-09-10', '2026-12-10'),
  (23, 'LOAN-ORIG', 'Loan Origination Legacy', 7, 3, 'Mohan Krishnan', 'WebSphere / Java 6', 'AKS / Java 21', 'Critical', 'Restricted', 'Refactor', 'Central India', 15, 5, '2026-07-25', 'Blocked', 37.00, 93.00, '2026-08-18', '2026-09-18'),
  (24, 'CORE-LEDGER', 'Ledger Extract Service', 7, 5, 'Natasha Fernandes', 'Mainframe / Flat Files', 'Event Grid / Functions', 'Critical', 'Restricted', 'Rebuild', 'Central India', 60, 15, '2026-07-24', 'Planned', 31.00, 82.00, '2026-10-01', '2026-11-01');

INSERT INTO security_findings (
  application_id, severity, finding_type, description, status, identified_date, resolved_date
) VALUES
  (1, 'High', 'Outdated runtime', 'Java 8 runtime must be upgraded before production cutover.', 'open', '2026-07-05', NULL),
  (3, 'Medium', 'Dependency vulnerability', 'Two medium CVEs found in identity SDK packages.', 'open', '2026-07-10', NULL),
  (4, 'Critical', 'Unsupported framework', 'AngularJS dependency is unsupported and fails security policy.', 'open', '2026-07-18', NULL),
  (5, 'Critical', 'Weak cipher suite', 'Legacy endpoint still allows weak TLS ciphers.', 'open', '2026-07-20', NULL),
  (7, 'High', 'Data encryption gap', 'At-rest encryption coverage is incomplete for archived zones.', 'open', '2026-07-22', NULL),
  (9, 'Low', 'Secret rotation', 'Legacy tokens need rotation after migration.', 'resolved', '2026-02-01', '2026-02-12'),
  (11, 'Critical', 'Unsupported operating system', 'AIX image is outside current patch policy.', 'open', '2026-07-27', NULL),
  (12, 'High', 'Privileged database account', 'Batch job still uses a shared privileged account.', 'open', '2026-07-19', NULL),
  (14, 'Medium', 'TLS baseline gap', 'Legacy .NET endpoint needs TLS baseline remediation.', 'open', '2026-07-16', NULL),
  (15, 'Medium', 'Library CVE', 'Node package audit found outdated middleware.', 'open', '2026-07-15', NULL),
  (16, 'High', 'Storage access gap', 'Evidence archive requires scoped service identities.', 'open', '2026-07-15', NULL),
  (17, 'High', 'Kafka ACL drift', 'Topic ACLs differ between source and target environments.', 'open', '2026-07-23', NULL),
  (19, 'Medium', 'Credential rotation', 'Scripted CMDB credentials are older than policy limit.', 'open', '2026-07-16', NULL),
  (20, 'Low', 'Header hardening', 'Security headers need alignment with platform standard.', 'open', '2026-07-07', NULL),
  (21, 'High', 'API throttling gap', 'Mobile gateway lacks target-side burst controls.', 'open', '2026-07-21', NULL),
  (22, 'Critical', 'Unsupported CMS', 'Drupal 7 dependency is unsupported and internet-facing.', 'open', '2026-07-20', NULL),
  (23, 'Critical', 'Unsupported application server', 'WebSphere runtime is beyond support and has open critical CVEs.', 'open', '2026-07-28', NULL),
  (24, 'High', 'Unencrypted transfer', 'Ledger extract files are transferred without target encryption controls.', 'open', '2026-07-25', NULL),
  (2, 'Low', 'Audit logging', 'Additional reconciliation audit attributes requested.', 'resolved', '2026-02-10', '2026-02-28'),
  (18, 'Low', 'Dashboard permissions', 'Legacy reporting group membership cleaned up.', 'resolved', '2026-03-11', '2026-03-15');

INSERT INTO dependencies (
  source_application_id, target_application_id, dependency_type, integration_type, protocol, data_flow,
  criticality, latency_sla_ms, volume_per_day, status, last_validated_date
) VALUES
  (4, 3, 'API', 'Synchronous API', 'REST', 'KYC profile verification', 'High', 450, 185000, 'Active', '2026-07-28'),
  (4, 1, 'Payment callback', 'Synchronous API', 'REST', 'Payment setup confirmation', 'Critical', 300, 92000, 'Active', '2026-07-27'),
  (1, 10, 'Monitoring', 'Telemetry', 'OTLP', 'Authorization metrics and traces', 'Medium', 1000, 420000, 'Active', '2026-07-25'),
  (5, 7, 'Data feed', 'Streaming', 'Kafka', 'Fraud decisions and scored events', 'High', 750, 260000, 'Active', '2026-07-26'),
  (6, 7, 'Batch input', 'Batch', 'SFTP', 'AML screening extracts', 'Critical', 14400000, 42000, 'At Risk', '2026-07-22'),
  (8, 7, 'Reporting dataset', 'Batch', 'JDBC', 'Regulatory facts and summaries', 'High', 7200000, 88000, 'Active', '2026-07-21'),
  (2, 9, 'Deployment pipeline', 'CI/CD', 'Webhook', 'Release status and promotion events', 'Medium', 2000, 3200, 'Active', '2026-07-19'),
  (3, 10, 'Alerting', 'Telemetry', 'Webhook', 'Identity alert events', 'Medium', 1500, 76000, 'Active', '2026-07-24'),
  (5, 10, 'Operational telemetry', 'Telemetry', 'OTLP', 'Fraud engine service telemetry', 'High', 1000, 190000, 'Active', '2026-07-24'),
  (11, 1, 'Authorization handoff', 'Synchronous API', 'MQ', 'Card authorization request', 'Critical', 250, 310000, 'At Risk', '2026-07-27'),
  (11, 5, 'Fraud decision call', 'Synchronous API', 'REST', 'Fraud score lookup', 'Critical', 275, 305000, 'At Risk', '2026-07-27'),
  (12, 2, 'Settlement export', 'Batch', 'SFTP', 'Settlement result handoff', 'High', 14400000, 68000, 'Active', '2026-07-20'),
  (12, 9, 'Release pipeline', 'CI/CD', 'Webhook', 'Batch release promotion', 'Medium', 2000, 1800, 'Active', '2026-07-18'),
  (14, 3, 'KYC document verification', 'Synchronous API', 'REST', 'Document identity verification', 'High', 650, 115000, 'Active', '2026-07-26'),
  (14, 21, 'Mobile upload API', 'Synchronous API', 'REST', 'Document upload metadata', 'High', 500, 98000, 'Active', '2026-07-26'),
  (15, 3, 'Identity consent validation', 'Synchronous API', 'REST', 'Consent verification during KYC', 'Medium', 600, 82000, 'Active', '2026-07-21'),
  (16, 18, 'Audit report export', 'Batch', 'JDBC', 'Audit evidence extracts', 'High', 7200000, 27000, 'Planned', '2026-07-17'),
  (17, 7, 'Stream sink', 'Streaming', 'Kafka', 'Customer and transaction events', 'Critical', 500, 580000, 'Active', '2026-07-28'),
  (17, 10, 'Telemetry sink', 'Telemetry', 'OTLP', 'Stream processor telemetry', 'High', 1000, 230000, 'Active', '2026-07-23'),
  (19, 9, 'Deployment inventory sync', 'Batch', 'REST', 'Deployment metadata reconciliation', 'Medium', 5000, 9200, 'Active', '2026-07-16'),
  (20, 9, 'Environment configuration', 'Synchronous API', 'REST', 'Deployment configuration lookup', 'Medium', 400, 68000, 'Active', '2026-07-23'),
  (21, 1, 'Payment initiation', 'Synchronous API', 'REST', 'Mobile payment initiation', 'Critical', 300, 240000, 'Active', '2026-07-28'),
  (22, 21, 'Content delivery API', 'Synchronous API', 'GraphQL', 'Mobile content metadata', 'Medium', 700, 142000, 'Planned', '2026-07-19'),
  (23, 11, 'Card eligibility lookup', 'Synchronous API', 'MQ', 'Loan card eligibility request', 'Critical', 250, 87000, 'Blocked', '2026-07-28'),
  (23, 3, 'Applicant verification', 'Synchronous API', 'SOAP', 'Applicant KYC verification', 'Critical', 800, 72000, 'Blocked', '2026-07-28'),
  (23, 24, 'Ledger status extract', 'Batch', 'SFTP', 'Loan ledger status file', 'High', 14400000, 51000, 'At Risk', '2026-07-25'),
  (24, 7, 'Ledger event feed', 'Streaming', 'Kafka', 'Ledger event deltas', 'Critical', 500, 340000, 'Planned', '2026-07-25'),
  (6, 16, 'Compliance evidence archive', 'Batch', 'SFTP', 'AML evidence payload archive', 'High', 14400000, 22000, 'Planned', '2026-07-17'),
  (8, 18, 'BI semantic model', 'Batch', 'JDBC', 'Regulatory semantic model refresh', 'Medium', 3600000, 36000, 'Active', '2026-07-20'),
  (10, 20, 'Configuration telemetry', 'Telemetry', 'REST', 'Config and observability metadata', 'Medium', 1200, 47000, 'Active', '2026-07-23');

INSERT INTO external_systems (
  id, system_code, name, owner_organization, provider_type, environment, status,
  business_criticality, data_sensitivity, contact_owner, notes
) VALUES
  (1, 'VISA-NET', 'VisaNet Clearing Gateway', 'Visa', 'Payment Network', 'Production', 'Active', 'Critical', 'Restricted', 'payments-network@vendor.example', 'Out-of-scope certified payment network.'),
  (2, 'MC-GATEWAY', 'Mastercard Gateway', 'Mastercard', 'Payment Network', 'Production', 'Active', 'Critical', 'Restricted', 'payments-network@vendor.example', 'Out-of-scope card network gateway.'),
  (3, 'NPCI-UPI', 'NPCI UPI Switch', 'NPCI', 'Payment Network', 'Production', 'Active', 'Critical', 'Restricted', 'upi-ops@vendor.example', 'External UPI switch integration.'),
  (4, 'CREDIT-BUREAU', 'Credit Bureau API', 'Experian', 'Third Party API', 'Production', 'Active', 'High', 'Restricted', 'bureau-support@vendor.example', 'External credit profile and bureau decision data.'),
  (5, 'PAN-VERIFY', 'Government PAN Verification', 'Government Agency', 'Government API', 'Production', 'Active', 'High', 'Restricted', 'gov-api@agency.example', 'Identity verification integration outside modernization scope.'),
  (6, 'AAD-IDP', 'Enterprise Identity Provider', 'Corporate IAM', 'Identity Platform', 'Production', 'Active', 'Critical', 'Confidential', 'iam-ops@example.com', 'Enterprise SSO and token authority.'),
  (7, 'SENDGRID', 'Email Notification Service', 'SendGrid', 'SaaS', 'Production', 'Active', 'Medium', 'Confidential', 'notify-ops@vendor.example', 'Email delivery provider.'),
  (8, 'TWILIO-SMS', 'SMS Notification Gateway', 'Twilio', 'SaaS', 'Production', 'Active', 'Medium', 'Confidential', 'notify-ops@vendor.example', 'SMS delivery provider.'),
  (9, 'APNS', 'Apple Push Notification Service', 'Apple', 'Mobile Platform', 'Production', 'Active', 'Medium', 'Public', 'mobile-platform@vendor.example', 'Push notification provider.'),
  (10, 'FCM', 'Firebase Cloud Messaging', 'Google', 'Mobile Platform', 'Production', 'Active', 'Medium', 'Public', 'mobile-platform@vendor.example', 'Android push notification provider.'),
  (11, 'SALESFORCE-CRM', 'Salesforce CRM', 'Salesforce', 'SaaS', 'Production', 'Active', 'High', 'Confidential', 'crm-admin@example.com', 'Customer profile and servicing platform.'),
  (12, 'SNOW-ITSM', 'ServiceNow ITSM', 'ServiceNow', 'SaaS', 'Production', 'Active', 'High', 'Internal', 'itsm-admin@example.com', 'Incident and change management platform.'),
  (13, 'SWIFT-NET', 'SWIFT Network', 'SWIFT', 'Financial Network', 'Production', 'Active', 'Critical', 'Restricted', 'swift-ops@vendor.example', 'External financial messaging network.'),
  (14, 'RBI-REPORTING', 'RBI Reporting Gateway', 'Reserve Bank', 'Regulator', 'Production', 'Active', 'Critical', 'Restricted', 'reg-reporting@example.com', 'Regulatory reporting endpoint.'),
  (15, 'CDN-EDGE', 'Global CDN Edge', 'Akamai', 'CDN', 'Production', 'Active', 'High', 'Public', 'cdn-ops@vendor.example', 'Public web and mobile edge delivery.'),
  (16, 'ARCHIVE-VENDOR', 'Archive Retention Vault', 'Iron Mountain', 'Third Party Storage', 'Production', 'Active', 'High', 'Restricted', 'archive-ops@vendor.example', 'Long-retention archive provider.');

INSERT INTO external_dependencies (
  application_id, external_system_id, direction, dependency_type, integration_type, protocol, data_flow,
  criticality, latency_sla_ms, volume_per_day, status, auth_method, last_validated_date, notes
) VALUES
  (1, 1, 'Outbound', 'Card authorization', 'Synchronous API', 'ISO8583', 'Authorization request and response', 'Critical', 200, 210000, 'Active', 'Mutual TLS', '2026-07-29', 'Certification window must be preserved during cutover.'),
  (1, 2, 'Outbound', 'Card authorization', 'Synchronous API', 'ISO8583', 'Authorization request and response', 'Critical', 200, 165000, 'Active', 'Mutual TLS', '2026-07-29', 'Dual-run required before production switch.'),
  (1, 3, 'Outbound', 'UPI payment', 'Synchronous API', 'REST', 'UPI collect and intent transactions', 'Critical', 300, 280000, 'Active', 'Mutual TLS', '2026-07-28', 'Peak festival traffic drives burst testing.'),
  (2, 13, 'Outbound', 'Settlement advice', 'Batch', 'SFTP', 'Financial settlement instructions', 'High', 14400000, 22000, 'Active', 'SSH Key', '2026-07-22', 'Batch handoff remains out of modernization scope.'),
  (3, 5, 'Outbound', 'Identity verification', 'Synchronous API', 'REST', 'PAN validation request', 'High', 900, 135000, 'Active', 'OAuth2 Client Credentials', '2026-07-25', 'Government API has fixed throttling limits.'),
  (3, 6, 'Inbound', 'Token validation', 'Synchronous API', 'OIDC', 'Access token introspection', 'Critical', 250, 310000, 'Active', 'OIDC', '2026-07-26', 'SSO path must be validated before runtime upgrade.'),
  (4, 7, 'Outbound', 'Email notification', 'Event', 'REST', 'Onboarding email events', 'Medium', 1200, 78000, 'Active', 'API Key', '2026-07-19', 'Template ownership remains with customer communications.'),
  (4, 8, 'Outbound', 'SMS notification', 'Event', 'REST', 'OTP and status SMS messages', 'High', 900, 125000, 'Active', 'API Key', '2026-07-19', 'OTP traffic has strict delivery SLA.'),
  (4, 11, 'Bidirectional', 'Customer profile sync', 'Event', 'REST', 'Lead and profile updates', 'High', 2000, 62000, 'At Risk', 'OAuth2', '2026-07-21', 'CRM schema mapping requires signoff.'),
  (5, 12, 'Outbound', 'Incident event', 'Event', 'Webhook', 'Fraud alert and incident creation', 'High', 1500, 42000, 'Active', 'OAuth2', '2026-07-24', 'Incident payload needs new severity mapping.'),
  (5, 14, 'Outbound', 'Regulatory submission', 'Batch', 'SFTP', 'Fraud control evidence', 'Critical', 14400000, 9000, 'At Risk', 'SSH Key', '2026-07-24', 'Regulatory batch certification pending.'),
  (6, 14, 'Outbound', 'AML regulatory extract', 'Batch', 'SFTP', 'AML screening report', 'Critical', 14400000, 12000, 'Planned', 'SSH Key', '2026-07-18', 'Dependency gates Wave 4 readiness.'),
  (7, 16, 'Outbound', 'Archive export', 'Batch', 'SFTP', 'Historical archive payloads', 'High', 14400000, 26000, 'Planned', 'SSH Key', '2026-07-15', 'Retention classification still open.'),
  (8, 14, 'Outbound', 'Regulatory report', 'Batch', 'SFTP', 'Regulatory reporting facts', 'Critical', 14400000, 18000, 'Active', 'SSH Key', '2026-07-25', 'Report file naming must remain stable.'),
  (9, 12, 'Bidirectional', 'Change management', 'Event', 'REST', 'Change tickets and deployment status', 'High', 2500, 9500, 'Active', 'OAuth2', '2026-07-20', 'Deployment approval workflow integration.'),
  (10, 12, 'Outbound', 'Incident management', 'Event', 'Webhook', 'Availability and alert incidents', 'High', 1200, 41000, 'Active', 'OAuth2', '2026-07-27', 'Shared incident routing path.'),
  (11, 1, 'Outbound', 'Card clearing', 'Synchronous API', 'ISO8583', 'Card processing exchange', 'Critical', 220, 190000, 'At Risk', 'Mutual TLS', '2026-07-28', 'AIX runtime issue affects gateway certificate handling.'),
  (11, 2, 'Outbound', 'Card clearing', 'Synchronous API', 'ISO8583', 'Card processing exchange', 'Critical', 220, 150000, 'At Risk', 'Mutual TLS', '2026-07-28', 'Requires certified adapter before migration.'),
  (12, 13, 'Outbound', 'Settlement file', 'Batch', 'SFTP', 'Settlement and cash movement file', 'Critical', 14400000, 31000, 'Planned', 'SSH Key', '2026-07-22', 'Settlement dependency extends batch window.'),
  (13, 6, 'Inbound', 'Profile access authorization', 'Synchronous API', 'OIDC', 'Profile token validation', 'High', 250, 240000, 'Active', 'OIDC', '2026-07-21', 'Stable production path.'),
  (14, 15, 'Inbound', 'Document upload edge', 'Synchronous API', 'HTTPS', 'Document upload traffic', 'High', 450, 86000, 'Active', 'WAF Token', '2026-07-22', 'CDN route needs canary rule.'),
  (15, 11, 'Bidirectional', 'Consent sync', 'Event', 'REST', 'Consent preference events', 'High', 2000, 54000, 'Active', 'OAuth2', '2026-07-23', 'Customer servicing relies on consent propagation.'),
  (16, 16, 'Outbound', 'Evidence archive', 'Batch', 'SFTP', 'Audit evidence payloads', 'High', 14400000, 19000, 'Planned', 'SSH Key', '2026-07-20', 'Archive retention policy review needed.'),
  (17, 15, 'Inbound', 'Event edge ingestion', 'Streaming', 'HTTPS', 'Edge activity stream', 'High', 500, 410000, 'Active', 'Mutual TLS', '2026-07-27', 'High-volume boundary integration.'),
  (19, 12, 'Bidirectional', 'CMDB sync', 'Batch', 'REST', 'Configuration item records', 'Medium', 5000, 14000, 'Active', 'OAuth2', '2026-07-18', 'Field mapping clean-up underway.'),
  (20, 6, 'Inbound', 'Config portal authorization', 'Synchronous API', 'OIDC', 'Operator identity tokens', 'High', 250, 52000, 'Active', 'OIDC', '2026-07-23', 'Shared IAM boundary.'),
  (21, 9, 'Outbound', 'iOS push notification', 'Event', 'HTTPS', 'Push notification messages', 'Medium', 2000, 180000, 'Active', 'Token', '2026-07-19', 'Notification payload must avoid restricted data.'),
  (21, 10, 'Outbound', 'Android push notification', 'Event', 'HTTPS', 'Push notification messages', 'Medium', 2000, 210000, 'Active', 'Token', '2026-07-19', 'Notification payload must avoid restricted data.'),
  (21, 15, 'Inbound', 'Mobile edge traffic', 'Synchronous API', 'HTTPS', 'Mobile API requests', 'Critical', 350, 520000, 'Active', 'WAF Token', '2026-07-27', 'Primary customer traffic boundary.'),
  (22, 15, 'Inbound', 'Web edge traffic', 'Synchronous API', 'HTTPS', 'Public web content traffic', 'High', 500, 260000, 'Planned', 'WAF Token', '2026-07-20', 'Legacy CMS decommission depends on edge routing.'),
  (23, 4, 'Outbound', 'Credit bureau check', 'Synchronous API', 'REST', 'Credit score and bureau history', 'Critical', 900, 74000, 'Blocked', 'OAuth2 Client Credentials', '2026-07-28', 'Bureau payload schema blocks modernization gate.'),
  (23, 6, 'Inbound', 'Loan officer authorization', 'Synchronous API', 'OIDC', 'Loan officer tokens', 'Critical', 250, 82000, 'Active', 'OIDC', '2026-07-28', 'High-risk user journey.'),
  (24, 13, 'Outbound', 'Ledger settlement extract', 'Batch', 'SFTP', 'Ledger settlement file', 'Critical', 14400000, 28000, 'Planned', 'SSH Key', '2026-07-24', 'Mainframe extract replacement path.'),
  (24, 16, 'Outbound', 'Ledger archive', 'Batch', 'SFTP', 'Ledger retention file', 'High', 14400000, 17000, 'Planned', 'SSH Key', '2026-07-24', 'Retention boundary must be validated.');

INSERT INTO kpi_metrics (
  application_id, metric_date, deployment_frequency, change_failure_rate,
  mttr_hours, availability_percentage, cloud_cost, test_pass_rate
)
SELECT
  id,
  '2026-05-01',
  CASE modernization_status
    WHEN 'Completed' THEN 10
    WHEN 'In Progress' THEN 5
    WHEN 'Gate Review' THEN 3
    WHEN 'Blocked' THEN 1
    ELSE 2
  END + MOD(id, 3),
  GREATEST(3, ROUND((risk_score / 4.0) - MOD(id, 2), 2)),
  GREATEST(1.2, ROUND((risk_score / 12.0) + (MOD(id, 3) * 0.20), 2)),
  LEAST(99.95, ROUND(100 - (risk_score / 100.0) - IF(modernization_status = 'Blocked', 1.20, 0), 2)),
  ROUND(9000 + (risk_score * 420) + (id * 650), 2),
  LEAST(99, ROUND(readiness_score + 11 - MOD(id, 5), 2))
FROM applications;

INSERT INTO kpi_metrics (
  application_id, metric_date, deployment_frequency, change_failure_rate,
  mttr_hours, availability_percentage, cloud_cost, test_pass_rate
)
SELECT
  id,
  '2026-06-01',
  CASE modernization_status
    WHEN 'Completed' THEN 12
    WHEN 'In Progress' THEN 6
    WHEN 'Gate Review' THEN 3
    WHEN 'Blocked' THEN 2
    ELSE 2
  END + MOD(id, 4),
  GREATEST(2.5, ROUND((risk_score / 4.2) - MOD(id, 3), 2)),
  GREATEST(1.0, ROUND((risk_score / 13.0) + (MOD(id, 2) * 0.25), 2)),
  LEAST(99.95, ROUND(100 - (risk_score / 115.0) - IF(modernization_status = 'Blocked', 1.00, 0), 2)),
  ROUND(8800 + (risk_score * 405) + (id * 610), 2),
  LEAST(99, ROUND(readiness_score + 13 - MOD(id, 4), 2))
FROM applications;

INSERT INTO kpi_metrics (
  application_id, metric_date, deployment_frequency, change_failure_rate,
  mttr_hours, availability_percentage, cloud_cost, test_pass_rate
)
SELECT
  id,
  '2026-07-01',
  CASE modernization_status
    WHEN 'Completed' THEN 14
    WHEN 'In Progress' THEN 7
    WHEN 'Gate Review' THEN 4
    WHEN 'Blocked' THEN 1
    ELSE 3
  END + MOD(id, 5),
  GREATEST(2, ROUND((risk_score / 4.5) - MOD(id, 3), 2)),
  GREATEST(0.8, ROUND((risk_score / 14.0) + (MOD(id, 2) * 0.15), 2)),
  LEAST(99.97, ROUND(100 - (risk_score / 125.0) - IF(modernization_status = 'Blocked', 1.10, 0), 2)),
  ROUND(8600 + (risk_score * 390) + (id * 575), 2),
  LEAST(99, ROUND(readiness_score + 15 - MOD(id, 4), 2))
FROM applications;

INSERT INTO readiness_checks (application_id, category, check_name, status, owner, due_date, evidence_url, notes)
SELECT id, 'Architecture', 'Target architecture signed off',
  CASE WHEN readiness_score >= 80 THEN 'Complete' WHEN readiness_score >= 55 THEN 'In Progress' ELSE 'Blocked' END,
  owner, DATE_ADD('2026-08-01', INTERVAL MOD(id, 15) DAY), NULL, 'Architecture decision record review'
FROM applications;

INSERT INTO readiness_checks (application_id, category, check_name, status, owner, due_date, evidence_url, notes)
SELECT id, 'Security', 'Security review completed',
  CASE WHEN risk_score >= 85 THEN 'Blocked' WHEN risk_score >= 60 THEN 'In Progress' ELSE 'Complete' END,
  owner, DATE_ADD('2026-08-05', INTERVAL MOD(id, 18) DAY), NULL, 'Security assessment and exception handling'
FROM applications;

INSERT INTO readiness_checks (application_id, category, check_name, status, owner, due_date, evidence_url, notes)
SELECT id, 'Delivery', 'CI/CD pipeline ready',
  CASE WHEN modernization_status = 'Completed' THEN 'Complete' WHEN modernization_status = 'Blocked' THEN 'Blocked' ELSE 'In Progress' END,
  owner, DATE_ADD('2026-08-10', INTERVAL MOD(id, 20) DAY), NULL, 'Build, scan, deploy, and rollback workflow'
FROM applications;

INSERT INTO readiness_checks (application_id, category, check_name, status, owner, due_date, evidence_url, notes)
SELECT id, 'Testing', 'Regression suite validated',
  CASE WHEN readiness_score >= 75 THEN 'Complete' WHEN readiness_score >= 50 THEN 'In Progress' ELSE 'Blocked' END,
  owner, DATE_ADD('2026-08-12', INTERVAL MOD(id, 22) DAY), NULL, 'Automated smoke and regression coverage'
FROM applications;

INSERT INTO readiness_checks (application_id, category, check_name, status, owner, due_date, evidence_url, notes)
SELECT id, 'Data', 'Data migration plan approved',
  CASE WHEN migration_pattern IN ('Replace', 'Rehost') OR modernization_status = 'Completed' THEN 'Complete'
       WHEN readiness_score >= 50 THEN 'In Progress'
       ELSE 'Not Started'
  END,
  owner, DATE_ADD('2026-08-14', INTERVAL MOD(id, 24) DAY), NULL, 'Data movement, reconciliation, and retention plan'
FROM applications;

INSERT INTO readiness_checks (application_id, category, check_name, status, owner, due_date, evidence_url, notes)
SELECT id, 'Operations', 'Runbook and support model ready',
  CASE WHEN modernization_status = 'Completed' THEN 'Complete' WHEN readiness_score >= 65 THEN 'In Progress' ELSE 'Not Started' END,
  owner, DATE_ADD('2026-08-16', INTERVAL MOD(id, 26) DAY), NULL, 'Monitoring, alert routing, and support ownership'
FROM applications;

INSERT INTO cost_optimization_items (
  application_id, recommendation_type, current_monthly_cost, estimated_monthly_savings, effort, status, description
) VALUES
  (1, 'Rightsize compute', 27200.00, 5400.00, 'Medium', 'in progress', 'Reduce always-on worker node allocation after autoscaling baseline.'),
  (2, 'Reserved capacity', 15400.00, 3100.00, 'Low', 'approved', 'Commit stable reconciliation workload to one-year reserved capacity.'),
  (3, 'Container autoscaling', 20400.00, 4200.00, 'Medium', 'identified', 'Tune HPA targets for verification API traffic shape.'),
  (4, 'Legacy license retirement', 36100.00, 12200.00, 'High', 'identified', 'Retire WebLogic licenses after customer portal refactor.'),
  (5, 'Database modernization', 43900.00, 15800.00, 'High', 'identified', 'Move DB2 workload to managed relational service and archive old rules history.'),
  (6, 'Batch window consolidation', 30450.00, 7600.00, 'Medium', 'identified', 'Consolidate screening batch windows and use job clusters.'),
  (7, 'Storage lifecycle policy', 54800.00, 18400.00, 'Low', 'approved', 'Tier cold Hadoop archive data to object storage lifecycle classes.'),
  (8, 'Report cache tuning', 18700.00, 2900.00, 'Low', 'implemented', 'Tune embedded report cache refresh windows.'),
  (9, 'Runner cleanup', 12600.00, 2100.00, 'Low', 'implemented', 'Remove idle runners and stale Jenkins agents.'),
  (10, 'Log retention policy', 21800.00, 6200.00, 'Low', 'in progress', 'Reduce verbose log retention after Grafana Cloud migration.'),
  (11, 'AIX capacity retirement', 48100.00, 17100.00, 'High', 'identified', 'Retire card core AIX partition after service extraction.'),
  (12, 'Database storage tiering', 40500.00, 9800.00, 'Medium', 'identified', 'Move old settlement batches to lower-cost storage.'),
  (14, 'Image processing scale rules', 32800.00, 6900.00, 'Medium', 'identified', 'Autoscale OCR workers by queue depth instead of fixed capacity.'),
  (16, 'Archive compression', 37900.00, 8400.00, 'Low', 'approved', 'Compress audit evidence payloads before object storage.'),
  (17, 'Kafka partition tuning', 44900.00, 9300.00, 'Medium', 'in progress', 'Right-size partitions and broker storage for target ingestion volumes.'),
  (21, 'API gateway cache', 29100.00, 5100.00, 'Medium', 'identified', 'Cache non-sensitive metadata responses for mobile gateway traffic.'),
  (22, 'CMS replacement', 31500.00, 13500.00, 'Medium', 'identified', 'Replace legacy CMS hosting with static delivery and headless authoring.'),
  (23, 'Application server retirement', 50200.00, 19200.00, 'High', 'identified', 'Retire WebSphere nodes after loan origination refactor.'),
  (24, 'Mainframe extract reduction', 46300.00, 14600.00, 'High', 'identified', 'Replace nightly full extracts with event-driven ledger deltas.');

INSERT INTO wave_gates (wave_id, gate_name, status, owner, due_date, approved_at, notes) VALUES
  (1, 'Architecture Review', 'Approved', 'Enterprise Architecture', '2026-01-20', '2026-01-18 10:00:00', 'Reference architecture approved.'),
  (1, 'Security Review', 'Approved', 'Security Office', '2026-02-10', '2026-02-09 14:30:00', 'No open critical findings.'),
  (1, 'Operational Readiness', 'Approved', 'Operations', '2026-03-10', '2026-03-09 12:00:00', 'Runbooks and monitoring complete.'),
  (1, 'Business Signoff', 'Approved', 'Program Office', '2026-03-25', '2026-03-25 16:00:00', 'Wave closed.'),
  (2, 'Architecture Review', 'Approved', 'Enterprise Architecture', '2026-04-20', '2026-04-19 11:00:00', 'Core service patterns approved.'),
  (2, 'Security Review', 'At Risk', 'Security Office', '2026-08-12', NULL, 'Runtime and throttling exceptions remain open.'),
  (2, 'Operational Readiness', 'Pending', 'Operations', '2026-08-20', NULL, 'Alert routing validation is pending.'),
  (2, 'Business Signoff', 'Pending', 'Program Office', '2026-08-31', NULL, 'Depends on security and operations gates.'),
  (3, 'Architecture Review', 'At Risk', 'Enterprise Architecture', '2026-08-18', NULL, 'Refactor scope requires sequencing decision.'),
  (3, 'Security Review', 'Blocked', 'Security Office', '2026-09-05', NULL, 'Unsupported platform findings require remediation plan.'),
  (3, 'Operational Readiness', 'Pending', 'Operations', '2026-10-10', NULL, 'Dependency monitoring baseline not complete.'),
  (3, 'Business Signoff', 'Pending', 'Program Office', '2026-11-30', NULL, 'Blocked by architecture and security gates.'),
  (4, 'Architecture Review', 'Pending', 'Enterprise Architecture', '2026-10-20', NULL, 'Data modernization architecture pack in draft.'),
  (4, 'Security Review', 'Pending', 'Security Office', '2026-11-15', NULL, 'Data classification review pending.'),
  (4, 'Operational Readiness', 'Pending', 'Operations', '2027-01-15', NULL, 'Runbook template to be created.'),
  (4, 'Business Signoff', 'Pending', 'Program Office', '2027-02-28', NULL, 'No signoff requested yet.'),
  (5, 'Architecture Review', 'Pending', 'Enterprise Architecture', '2027-01-25', NULL, 'Decommission pattern review not started.'),
  (5, 'Security Review', 'Pending', 'Security Office', '2027-02-20', NULL, 'Archive controls not assessed.'),
  (5, 'Operational Readiness', 'Pending', 'Operations', '2027-03-20', NULL, 'Support transition model pending.'),
  (5, 'Business Signoff', 'Pending', 'Program Office', '2027-04-30', NULL, 'Target signoff at wave close.');

INSERT INTO alerts (
  application_id, wave_id, alert_type, severity, message, status, created_at, resolved_at
) VALUES
  (5, 3, 'EOL', 'Critical', 'Fraud Rules Engine reaches EOL within 30 days and is still in gate review.', 'open', '2026-08-01 09:00:00', NULL),
  (4, 3, 'Test Failure', 'High', 'Customer Onboarding Portal regression test pass rate dropped below target.', 'open', '2026-08-01 09:15:00', NULL),
  (7, 4, 'Budget', 'High', 'Enterprise Data Lake cloud cost exceeded the monthly budget threshold.', 'open', '2026-08-01 09:30:00', NULL),
  (1, 2, 'Wave Gate', 'Medium', 'Payment Authorization Service requires architecture gate approval follow-up.', 'open', '2026-08-01 10:00:00', NULL),
  (11, 3, 'EOS', 'Critical', 'Card Core Processor reaches EOS soon and has critical downstream dependencies.', 'open', '2026-08-01 10:10:00', NULL),
  (23, 3, 'Security', 'Critical', 'Loan Origination Legacy has unsupported application server findings.', 'open', '2026-08-01 10:20:00', NULL),
  (22, 5, 'EOL', 'High', 'Web Content Platform reaches EOL during decommission planning.', 'open', '2026-08-01 10:30:00', NULL),
  (17, 3, 'Dependency', 'High', 'Streaming Ingestion Service has a critical dependency on Enterprise Data Lake.', 'open', '2026-08-01 10:40:00', NULL),
  (24, 5, 'Readiness', 'High', 'Ledger Extract Service readiness score is below required migration threshold.', 'open', '2026-08-01 10:50:00', NULL),
  (10, 2, 'Availability', 'Medium', 'Observability Core availability is trending below target for shared services.', 'open', '2026-08-01 11:00:00', NULL),
  (9, 1, 'Migration', 'Low', 'Deployment Orchestrator migration completed and monitoring is stable.', 'resolved', '2026-03-25 16:00:00', '2026-03-27 11:00:00'),
  (18, 1, 'Migration', 'Low', 'Business Intelligence Mart cutover completed with no active blockers.', 'resolved', '2026-03-20 13:00:00', '2026-03-23 09:00:00');
