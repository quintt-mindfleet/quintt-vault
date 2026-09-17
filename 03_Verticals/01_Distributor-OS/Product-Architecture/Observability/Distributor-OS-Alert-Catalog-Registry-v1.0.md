---
title: Distributor OS Alert Catalog Registry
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Observability/Distributor-OS-Alert-Catalog-Registry-v1.0.md
tags: [distributor-os, alert, registry, migrated-from-notion]
---

# Distributor OS Alert Catalog Registry

Migrated from the architecture-team Notion export on 2026-09-17 (ENG-CTOPOD-20260917-08-B).

| Alert Name | Subsystem | Threshold | Evaluation Window | Severity | Status |
| --- | --- | --- | --- | --- | --- |
| API Latency Breach | API | p95 > 500ms | 5m | SEV2 | Active |
| API Error Rate Spike | API | > 5% | 5m | SEV1 | Active |
| Auth Failure Surge | API | > 100/min | 3m | SEV2 | Active |
| Rate Limit Storm | API | > 500/min | 5m | SEV3 | Active |
| Plan Limit Violations Spike | API | > 50/min | 5m | SEV3 | Active |
| Dispatch Compute Latency Spike | Dispatch | p95 > 5s | 5m | SEV2 | Active |
| Dispatch Compute Failure Spike | Dispatch | > 10/min | 5m | SEV1 | Active |
| Dispatch Version Drift Detected | Dispatch | > 1 | 1m | SEV1 | Active |
| Routing Worker Backlog | Routing | > 500 | 5m | SEV1 | Active |
| Routing Failure Rate | Routing | > 20/min | 5m | SEV1 | Active |
| Routing Latency Spike | Routing | p95 > 10s | 5m | SEV2 | Active |
| OSRM Error Surge | Routing | > 30/min | 5m | SEV1 | Active |
| Route Cache Write Latency | Routing | p95 > 200ms | 5m | SEV3 | Active |
| Route Cache Miss Storm | Routing | < 0.5 | 10m | SEV2 | Active |
| OSRM Latency Spike | Routing | p95 > 2s | 5m | SEV2 | Active |
| DB Connection Pool Saturation | Database | > 0.9 | 3m | SEV1 | Active |
| DB Deadlock Spike | Database | > 5/min | 5m | SEV1 | Active |
| Worker Execution Latency Spike | Queue | p95 > 5s | 5m | SEV2 | Active |
| Dead Letter Queue Growth | Queue | > 50 | 5m | SEV1 | Active |
| Worker Retry Spike | Queue | > 100/min | 5m | SEV2 | Active |
| DB Lock Wait Spike | Database | p95 > 2s | 5m | SEV2 | Active |
| Event Journal Write Failure | Event Journal | > 10/min | 5m | SEV1 | Active |
| Event Journal Lag | Event Journal | > 1000 | 5m | SEV1 | Active |
| AI Budget Exhaustion | AI | > 0.9 | 5m | SEV2 | Active |
| Event Journal Sequence Gap | Event Journal | > 1 | 1m | SEV0 | Active |
| DB Long Query Detected | Database | > 10 | 5m | SEV2 | Active |
| AI Provider Failure Spike | AI | > 20/min | 5m | SEV1 | Active |
| Frontend Error Rate Spike | Frontend | > 5% | 5m | SEV1 | Active |
| Frontend Telemetry Ingestion Failure | Frontend | < 0.8 | 5m | SEV2 | Active |
| Unauthorized Access Attempts | Security | > 50/min | 5m | SEV2 | Active |
| Frontend Screen Load Latency | Frontend | p95 > 2s | 5m | SEV2 | Active |
| Tenant Isolation Incident | Security | > 0 | 1m | SEV0 | Active |
| RLS Denied Query Spike | Security | > 10/min | 5m | SEV2 | Active |

> **Migration notes**: Alert docs carry Source Metric / Runbook references as plain-text labels (parenthetical Notion paths). These are intentionally NOT wikilinks — Group 6 (Runbooks) has not migrated yet; cross-linking is reconciled after Group 6 if warranted.
