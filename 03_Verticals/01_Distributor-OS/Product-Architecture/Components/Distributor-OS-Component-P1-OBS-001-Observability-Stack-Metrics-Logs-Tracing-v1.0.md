---
title: Observability Stack (Metrics/Logs/Tracing)
type: vertical-kb
status: living
version: v1.0
canon_version: v1.0
last_updated: 2026-09-17
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod]
related:
  - "[[Distributor-OS-System-Architecture-v1.0]]"
  - "[[Distributor-OS-Master-KB-v1.0]]"
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-P1-OBS-001-Observability-Stack-Metrics-Logs-Tracing-v1.0.md
tags: [distributor-os, component, migrated-from-notion]
---
# Observability Stack (Metrics/Logs/Tracing)

AI summary: The observability stack for MindFleet includes metrics, logs, and tracing to ensure system reliability and incident readiness. It aims to detect anomalies, monitor service health, and support incident response. Key responsibilities include collecting metrics, aggregating logs, and providing request tracing. The architecture consists of Prometheus for metrics, Loki for logs, and a tracing system for request flows. Security measures ensure sensitive data is excluded from logs, and scalability considerations are in place for high-throughput event streams.
Component ID: P1-OBS-001
Created time: March 5, 2026 2:09 AM
Criticality: Tier 2 — Platform
Last edited time: March 7, 2026 6:06 PM
Layer: Backend
Owner: Quintuple Technology
Risk Category: Availability, Incident Response, Operational Risk
Runbooks: Frontend Observability Incident Recovery, Database Connection Saturation, Routing Engine Failure, Dispatch Worker Pool Backlog, Dispatch Engine Failure Recovery, Routing Worker Failure Recovery, AI Budget Exhaustion, Event Journal Lag
SLO: 99.9% telemetry ingestion availability; metrics query p95 < 2s
Spec Registry: Observability & Telemetry Framework, Job Queue & Worker Orchestration Architecture

<aside>
📡

**Role:** Platform-wide observability layer for MindFleet: **metrics + logs + tracing + alerting** to keep the system debuggable, reliable, and incident-ready.

</aside>

## 🎯 Intent

This component provides **system-wide telemetry, monitoring, and diagnostics** for the MindFleet platform.

It exists to:

- 🚨 Detect operational anomalies early
- ❤️ Monitor service health and performance
- 🧵 Trace request flows across services
- 🧯 Support incident response and root cause analysis
- 📊 Expose system-level metrics for operational governance

**Outcome:** the platform remains **observable, debuggable, and reliable** during pilot and production.

---

## 📦 Scope

### ✅ Responsibilities

- 📈 Collect application metrics across services
- 🧾 Aggregate structured logs from all components
- 🧵 Provide request tracing across distributed services
- 📊 Expose operational dashboards for health monitoring
- 🔔 Support alerting for critical infrastructure failures
- ⚙️ Provide telemetry insights for performance optimization

### 🚫 Out of Scope

- 📊 Business analytics dashboards (handled separately)
- 🤖 AI usage analytics (handled by AI Budgeting component)
- 🧑‍💼 Tenant-facing operational dashboards
- 💳 Billing analytics

---

## 🏗️ Architecture

The observability stack is composed of three primary subsystems.

### 🧭 High-level Signal Flow (Diagram)

```mermaid
flowchart LR
	S["MindFleet Services<br>(Gateway, Backend, Workers, AI, Routing)"] --> M["Metrics<br>Prometheus"]
	S --> L["Logs<br>Loki"]
	S --> T["Traces<br>Collector"]

	M --> G["Grafana Dashboards"]
	L --> G
	T --> G

	M --> A["Alerting Rules"]
	A --> I["Incident Response"]

	G --> I
```

### 📈 Metrics (Prometheus)

Prometheus scrapes `/metrics` endpoints across:

- API Gateway
- Backend services
- Routing workers
- OSRM instances
- Redis

**Storage model:** time-series metrics, scraped periodically and retained per policy.

### 🧾 Logs (Loki)

Application logs are structured JSON and aggregated using Loki.

Logs include consistent correlation metadata:

- `tenant_id`
- `request_id`
- `service_name`
- `timestamp`

### 🧵 Tracing (Distributed Traces)

Distributed tracing tracks request flow across services using trace identifiers propagated via headers.

Tracing captures:

- end-to-end request latency
- service call relationships
- bottleneck detection

---

## 🔗 Correlation & Context

### 🧩 Correlation Contract (Template)

| Field | Where it originates | Propagation rule |
| --- | --- | --- |
| `request_id` | API Gateway | Required in logs, metrics labels (when safe), and trace spans |
| `tenant_id` | Gateway tenant context | Required in logs; never exposed to public telemetry endpoints |
| `trace_id` | Tracing middleware | Propagate across HTTP + job payloads |
| `service_name` | Service config | Required in all logs and metrics |

<aside>
🧷

**Principle:** every incident should be traceable from **alert → dashboard → logs → traces → root cause**.

</aside>

---

## 🔌 Interfaces

Telemetry ingestion endpoints are internal to monitoring tools.

Typical endpoints include:

- `/metrics` (Prometheus scrape endpoint)
- log ingestion (Loki agents)
- trace ingestion (trace collectors)

These endpoints are not exposed to tenants.

---

## 🚨 Failure Modes

- 📉 Metrics ingestion failure
- 🐢 Log aggregation delays
- 🧵 Tracing propagation failure
- 🗄️ Telemetry storage saturation
- 🧾 Missing correlation IDs

### 🧯 Mitigations

- fallback logging to local stdout
- buffering and retries for shippers/agents
- strict logging schema validation
- health checks on telemetry pipeline

<aside>
⛔

**Hard rule:** observability failure must **never block application logic**.

</aside>

---

## 📈 Observability (What we monitor)

### 📊 Key Metrics (Examples)

- `api_request_latency_ms`
- `dispatch_compute_time_ms`
- `routing_job_latency_ms`
- `routing_queue_depth`
- `osrm_request_latency_ms`
- `ai_request_latency_ms`
- `db_connection_usage`

### 🧾 Log Events (Examples)

- `APIRequestReceived`
- `DispatchPlanned`
- `DispatchApproved`
- `RouteCacheGenerated`
- `AIRequestCompleted`
- `AdminTenantSuspended`

All log entries include:

- `tenant_id`
- `request_id`
- `component_name`
- `timestamp`
- `severity`

### 📉 SLO Snapshot (Template)

| SLI | Definition | Target (SLO) | Alert Threshold |
| --- | --- | --- | --- |
| Telemetry ingestion availability | successful ingestions / total attempts | 99.9% (30d) | page at 99.7% |
| Metrics query latency | p95 dashboard query latency | p95 < 2s | ticket at p95 > 4s |
| Log freshness | p95 ingestion delay | p95 < 60s | page at p95 > 180s |
| Trace coverage | % requests with trace spans | > 95% | ticket at < 90% |

---

## 🔐 Security & Governance

- telemetry endpoints are internal-only
- sensitive tenant data excluded from logs
- admin-only access to observability dashboards
- log retention policies enforced to control storage growth

### ✅ Governance Checklist

- [ ]  No PII in logs (linted + reviewed)
- [ ]  All services emit `request_id` + `service_name`
- [ ]  `tenant_id` only appears where permitted (logs, not public endpoints)
- [ ]  Dashboards and alert rules are reviewed during incident postmortems

---

## ⚙️ Scalability Considerations

- telemetry ingestion designed for high-throughput event streams
- metrics aggregation optimized for time-series workloads
- logs compressed and indexed for efficient queries
- dashboards use aggregated metrics to avoid expensive queries

The observability stack must scale independently from application services.

---

## 🔗 Related Specifications

(Relation → Spec Registry)

---

## 🧰 Operational Runbooks

(Relation → Runbooks)

---

## 📝 Change History

- v1.0 Initial observability stack deployment
- v1.1 Added distributed tracing support
- v1.2 Expanded dashboards for routing and dispatch performance monitoring