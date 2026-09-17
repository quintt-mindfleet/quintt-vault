---
title: Database Connection Saturation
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-DB-CONN-SAT-001-Database-Connection-Saturation-v1.0.md
tags: [distributor-os, runbook, migrated-from-notion]
---
# Database Connection Saturation

Component: Event Journal (Append-only) (../../Architecture/System%20Components/Event%20Journal%20(Append-only)%2031976485bdd68079b989fab1605464aa.md), Conversation History Store (../../Architecture/System%20Components/Conversation%20History%20Store%2031976485bdd680cbb5b9d98564081eac.md), AI Budgeting & Token Metering (../../Architecture/System%20Components/AI%20Budgeting%20&%20Token%20Metering%2031976485bdd680e5ad24e668c6529284.md), AI Orchestration Control Plane (../../Architecture/System%20Components/AI%20Orchestration%20Control%20Plane%2031c76485bdd680c28d95d5ce169020cb.md)
Created time: March 6, 2026 12:58 AM
Detection: Signals: db_connection_pool_usage > 90%; query timeouts; application errors 'too many connections'; increased API error rate; rising p95 query latency; long-running queries holding connections.
Escalation: L1 Backend On-Call
L2 Infrastructure Engineer
Last Updated: March 6, 2026
Owner: Quintuple Technology
Runbook ID: RB-DB-CONN-SAT-001
Severity: SEV1
Steps: 1) Confirm pool saturation: check db_connection_pool_usage and active connections by app.
2) Identify top connection consumers (services/hosts) and long-running queries.
3) Kill runaway queries/sessions causing connection exhaustion.
4) Check pooler config (max connections, timeouts) and app connection leak symptoms.
5) Restart application connection pool / pooler (staggered) to free stuck connections.
6) Temporarily scale DB instance / increase connection limit (short-term only).
7) Apply safeguards: reduce concurrency, enable circuit breakers, backpressure expensive endpoints.
8) Verify recovery metrics (<70% utilization, latency normal, errors down).
9) Post-incident: add query optimizations, indexes, and leak fixes; set alerts for early warning.
Trigger: Metric alert

## 🚨 Trigger

Database connection pool reaches maximum capacity.

## 🔍 Detection

Indicators:

```
db_connection_pool_usage > 90%
```

Queries timing out.

Application logs show:

```
too many connections
```

## 🛠️ Resolution Steps

```mermaid
flowchart TD
	A["Traffic spike / query regression"] --> B["Pool usage > 90%"]
	B --> C["Timeouts + too many connections"]
	C --> D["Find long-running queries"]
	D --> E["Terminate runaway queries"]
	C --> F["Restart pooler/app pool"]
	F --> G["Connections freed"]
	G --> H["Utilization < 70%"]
	H --> I["Latency normal + errors drop"]
```

<aside>
📌

Fastest stabilization: kill runaway queries + recycle the app pool. Scaling the DB is a temporary escape hatch.

</aside>

1. Inspect connection pool usage.
2. Identify long-running queries.
3. Terminate runaway queries.
4. Restart application connection pool.
5. Temporarily scale DB instance if necessary.

## 📣 Escalation

Level 1 — Backend On-Call

Level 2 — Infrastructure Engineer

## ✅ Recovery Verification

<aside>
✅

Success criteria: pool utilization < 70%, query latency returns to baseline, and API error rate drops.

</aside>

1. Connection pool utilization < 70%.
2. Query latency returns to normal.
3. API error rate drops.

**Component:** Database Layer

**Severity:** SEV1