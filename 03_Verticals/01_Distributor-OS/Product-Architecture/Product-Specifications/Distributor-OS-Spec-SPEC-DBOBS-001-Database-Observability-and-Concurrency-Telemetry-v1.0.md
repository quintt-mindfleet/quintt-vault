---
title: Database Observability & Concurrency Telemetry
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
  - "[[Distributor-OS-Master-KB-v1.0]]"
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-DBOBS-001-Database-Observability-and-Concurrency-Telemetry-v1.0.md
tags: [distributor-os, spec, migrated-from-notion]
---
# Database Observability & Concurrency Telemetry

AI summary: Canonical DB observability + concurrency telemetry model for MindFleet multi-tenant Postgres, covering metrics, alerts, dashboards, and RLS/event-journal integrity signals.
Changelog: v0.1 (2026-03-07): Initial draft from template; added dashboards/diagrams placeholders.
Created time: March 7, 2026 8:33 PM
Doc ID: SPEC-DBOBS-001
Effective Date: March 7, 2026
Last edited time: March 7, 2026 10:31 PM
Owner: Quintuple Technology
Status: Approved
Type: Product Specification
Version: 0.1

<aside>
🗄️

**Doc ID:** SPEC-DBOBS-001  

**Layer:** Database  

**Status:** Draft  

**Owner:** Platform Engineering  

**Related ADRs:** ADR-DATA-001 • ADR-EVENT-001 • ADR-RLS-001

</aside>

---

# 1. Purpose

Define the canonical observability model for the database layer.

This specification standardizes telemetry for:

- database performance 📈
- concurrency safety 🔒
- connection pool health 🧵
- locking and deadlock behavior ⛓️
- query latency ⏱️
- resource saturation 🧯
- tenant isolation enforcement 🛡️
- replication / durability health 🧬
- audit integrity 🧾

The objective is to ensure the platform can **detect, diagnose, and resolve database failures deterministically** under multi-tenant production load.

This spec directly supports SEV1 and SEV0 runbooks including:

- RB-DB-CONN-SAT-001
- RB-INV-ALLOC-CONFLICT-001
- RB-EJ-LAG-001
- RB-SEC-TENANT-ISOLATION-001

---

# 2. Scope

## In Scope

Observability for:

- PostgreSQL runtime health
- connection pool saturation
- query performance
- locking / deadlocks
- transaction conflicts
- RLS enforcement telemetry
- event journal write health
- inventory allocation contention
- background worker DB usage
- tenant-scoped query attribution

## Out of Scope

- database schema design
- migration strategy
- query optimization itself
- infrastructure provisioning
- backup strategy (covered elsewhere)

---

# 3. Observability Objectives

Database telemetry must enable detection of the following platform risks:

| Risk | Example Impact | Primary Signal |
| --- | --- | --- |
| Connection pool exhaustion | APIs fail across tenants | `db_connection_pool_usage_ratio` |
| Query latency regression | Dispatch generation slows | `db_query_latency_ms` |
| Lock contention | Inventory allocation conflicts | `db_lock_wait_latency_ms` |
| Deadlocks | Worker retries spike | `db_deadlocks_total` |
| Serialization conflicts | Deterministic execution failures | `db_serialization_failures_total` |
| Event journal lag | Audit chain delayed | `event_journal_backlog_count` |
| RLS bypass attempts | Tenant isolation breach | `cross_tenant_query_attempt_total` |
| Long-running queries | Platform-wide degradation | `db_long_running_queries_count` |
| Storage exhaustion | Write failures | `db_storage_usage_bytes` |

---

# 4. Database Architecture Context

MindFleet runs:

**Single database instance with multi-tenant schema isolation.**

Observability must therefore provide:

- **tenant attribution**
- **component attribution**
- **query class attribution**

This allows identification of which subsystem causes load.

```mermaid
graph TD
	A["Client Requests"] --> B["API Services"]
	B --> C["Connection Pool"]
	C --> D["PostgreSQL (Multi-tenant)"]
	D --> E["Event Journal (Append-only)"]
	D --> F["Inventory Allocation"]
	D --> G["RLS Policies"]
	B --> H["Telemetry: Metrics + Logs + Traces"]
	D --> H
	C --> H
	H --> I["Dashboards & Alerts"]
```

---

# 5. Canonical Database Metrics

All metrics must follow canonical naming conventions defined in:

**Canonical Observability Model & Telemetry Governance**

Metric types:

- Counter
- Gauge
- Histogram

<aside>
✅

All DB signals MUST be label-safe and include attribution labels (tenant/service/component/query_class) where applicable.

</aside>

---

# 6. Connection Pool Metrics

### Metrics

| Metric | Type | Unit | Labels |
| --- | --- | --- | --- |
| `db_connection_pool_usage_ratio` | gauge | ratio | service_name |
| `db_active_connections_count` | gauge | count | service_name |
| `db_idle_connections_count` | gauge | count | service_name |
| `db_connection_acquire_latency_ms` | histogram | ms | service_name |
| `db_connection_errors_total` | counter | count | service_name |

### Alerts

| Alert | Condition | Severity |
| --- | --- | --- |
| DB Pool Saturation | usage_ratio > 0.9 for 3 minutes | SEV1 |
| Connection Acquire Latency | p95 > 200ms | SEV2 |
| Connection Errors | > 20/min | SEV1 |

---

# 7. Query Performance Metrics

### Metrics

| Metric | Type | Unit | Labels |
| --- | --- | --- | --- |
| `db_query_latency_ms` | histogram | ms | service_name, query_class |
| `db_queries_total` | counter | count | service_name |
| `db_query_errors_total` | counter | count | service_name |
| `db_long_running_queries_count` | gauge | count | service_name |

### Query Classes

- dispatch_compute
- routing_cache
- inventory_allocation
- event_journal_append
- finance_reconciliation
- ai_budget_update
- auth_lookup
- tenant_lookup

### Alerts

| Alert | Condition | Severity |
| --- | --- | --- |
| Query Latency Spike | p95 > 500ms | SEV1 |
| Long Running Query | execution > 10s | SEV1 |
| Query Error Spike | > 5% error rate | SEV1 |

---

# 8. Locking & Concurrency Metrics

Concurrency is critical due to:

- inventory allocation
- dispatch generation
- event journal writes

### Metrics

| Metric | Type | Unit | Labels |
| --- | --- | --- | --- |
| `db_lock_wait_latency_ms` | histogram | ms | table_name |
| `db_lock_waits_total` | counter | count | table_name |
| `db_deadlocks_total` | counter | count | table_name |
| `db_serialization_failures_total` | counter | count | table_name |
| `db_row_lock_conflicts_total` | counter | count | table_name |

### Alerts

| Alert | Condition | Severity |
| --- | --- | --- |
| Deadlock Spike | > 3/min | SEV1 |
| Lock Wait Spike | p95 > 2s | SEV1 |
| Serialization Failures | > 20/min | SEV1 |

```mermaid
flowchart LR
	A["High concurrency write"] --> B["Lock wait"]
	B --> C["Timeout / Slow query"]
	C --> D["Retries"]
	D --> E["More lock wait"]
	B --> F["Deadlock"]
	F --> G["Rollback"]
```

---

# 9. Event Journal Observability

Event journal integrity is critical for:

- audit replay
- deterministic mutation tracing

### Metrics

| Metric | Type | Unit | Labels |
| --- | --- | --- | --- |
| `event_journal_appends_total` | counter | count | event_type |
| `event_journal_append_latency_ms` | histogram | ms | event_type |
| `event_journal_append_failures_total` | counter | count | event_type |
| `event_journal_backlog_count` | gauge | count | worker_id |
| `event_journal_sequence_gap_count` | counter | count | (none) |

### Alerts

| Alert | Condition | Severity |
| --- | --- | --- |
| Journal Append Failure | > 10/min | SEV1 |
| Journal Lag | backlog > 1000 | SEV1 |
| Sequence Gap | > 1 event | SEV0 |

---

# 10. Inventory Concurrency Observability

Inventory allocation uses transactional guarantees.

### Metrics

| Metric | Type | Unit | Labels |
| --- | --- | --- | --- |
| `inventory_allocations_total` | counter | count | tenant_id |
| `inventory_shortages_total` | counter | count | tenant_id |
| `inventory_allocation_latency_ms` | histogram | ms | tenant_id |
| `inventory_allocation_conflicts_total` | counter | count | tenant_id |

### Alerts

| Alert | Condition | Severity |
| --- | --- | --- |
| Allocation Conflict Spike | > 50/min | SEV1 |
| Allocation Latency Spike | p95 > 1s | SEV1 |

---

# 11. Tenant Isolation Telemetry

Database must emit signals for RLS enforcement.

### Metrics

| Metric | Type | Unit |
| --- | --- | --- |
| `rls_denied_queries_total` | counter | count |
| `tenant_context_mismatch_total` | counter | count |
| `cross_tenant_query_attempt_total` | counter | count |

### Alerts

| Alert | Condition | Severity |
| --- | --- | --- |
| RLS Violations | > 1 detected | SEV0 |
| Tenant Context Mismatch | > 3/min | SEV0 |
| Cross Tenant Access Attempt | > 1 detected | SEV0 |

<aside>
🚨

These alerts are **SEV0 security alerts**.

</aside>

---

# 12. Storage Health Metrics

### Metrics

| Metric | Type | Unit |
| --- | --- | --- |
| `db_storage_usage_bytes` | gauge | bytes |
| `db_storage_growth_rate_bytes` | gauge | bytes/sec |
| `db_write_latency_ms` | histogram | ms |

### Alerts

| Alert | Condition | Severity |
| --- | --- | --- |
| Storage Usage | > 80% | SEV1 |
| Storage Growth Spike | abnormal growth rate | SEV2 |

---

# 13. Structured Logging Requirements

Database-related logs must include:

| Field | Required |
| --- | --- |
| timestamp | yes |
| service_name | yes |
| component_id | yes |
| request_id | if request |
| trace_id | if traced |
| tenant_id | when tenant scoped |
| user_id | when applicable |
| job_id | worker jobs |
| query_class | yes |
| latency_ms | yes |
| error_code | when failure |

Sensitive SQL parameters must **never be logged in plaintext**.

---

# 14. Database Dashboards

Mandatory dashboards:

## Database Health Dashboard

Panels:

- connection pool usage
- query latency p50/p95
- query error rate
- deadlocks
- lock waits
- long queries

## Concurrency Dashboard

Panels:

- serialization failures
- lock waits
- inventory allocation conflicts

## Event Journal Dashboard

Panels:

- append rate
- append latency
- backlog
- sequence gaps

## Storage Dashboard

Panels:

- storage usage
- write latency
- growth trend

```mermaid
flowchart TB
	A["DB Health Dashboard"] --> A1["Pool usage"]
	A --> A2["Query latency p95"]
	A --> A3["Query error rate"]
	A --> A4["Deadlocks"]
	A --> A5["Lock waits"]
	A --> A6["Long queries"]
```

---

# 15. Ownership

| Artifact | Owner |
| --- | --- |
| DB metrics | Platform Engineering |
| DB alerts | SRE |
| DB dashboards | SRE |
| DB runbooks | Platform Engineering |

---

# 16. Failure Modes

## Pool Exhaustion

Symptoms:

- API latency spike
- connection errors

Detection:

`db_connection_pool_usage_ratio`

## Deadlocks

Symptoms:

- worker retries
- transaction failures

Detection:

`db_deadlocks_total`

## Long Queries

Symptoms:

- dispatch compute delays
- queue backlog

Detection:

`db_long_running_queries_count`

## Event Journal Lag

Symptoms:

- delayed audit records

Detection:

`event_journal_backlog_count`

## Tenant Isolation Breach

Symptoms:

- RLS denied query signals
- cross-tenant access attempt

Detection:

`cross_tenant_query_attempt_total`

---

# 17. Runbook Dependencies

This spec supports detection signals for:

- RB-DB-CONN-SAT-001
- RB-INV-ALLOC-CONFLICT-001
- RB-EJ-LAG-001
- RB-SEC-TENANT-ISOLATION-001

Runbooks must reference canonical metrics defined here.

---

# 18. Acceptance Criteria

This spec is considered implemented when:

- all DB metrics are emitted
- alerts configured for DB saturation
- dashboards deployed
- runbooks reference canonical signals
- RLS telemetry enabled
- event journal monitoring active

---

# Recommendation

Next artifact to create:

**Canonical Metric Catalog**

This will normalize every metric referenced across all specs.