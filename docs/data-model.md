# Data Model

The baseline schema is expressed as SQL migration placeholders and JSON
fixtures. Tables:

- `hazard_sources`
- `sensor_observations`
- `areas`
- `alert_templates`
- `alerts`
- `alert_approvals`
- `simulated_deliveries`
- `drills`
- `drill_events`
- `audit_logs`

Seed fixture keys:

- `scenario`
- `hazard_sources`
- `observations`
- `areas`
- `templates`

Every future ingestion path must record source permission, provenance,
timestamp, synthetic/public/private classification, and retention rules.
