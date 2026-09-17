---
title: DB Deadlock Spike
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Observability/ALERT/Distributor-OS-Alert-DB-Deadlock-Spike-v1.0.md
tags: [distributor-os, alert, migrated-from-notion]
---
# DB Deadlock Spike

Component: Database (../../Architecture/System%20Components/Database%2088ce17a84f9a4e41a8d63c42d4c33509.md)
Created time: March 7, 2026 9:55 PM
Evaluation Window: 5m
Last edited time: March 7, 2026 10:05 PM
Runbook: Inventory Allocation Conflict (../../Runbooks%20&%20Operations/Operational%20Runbooks/Inventory%20Allocation%20Conflict%2031a76485bdd680d29923fa4e9915223a.md)
Severity: SEV1
Source Metric: db_deadlocks_total (../Metric%20Catalog/db_deadlocks_total%209c702f6f09b44a89a4bdc35dbcf09b33.md)
Spec Reference: Database Observability & Concurrency Telemetry (../../Product%20Specifications/Specifications/Database%20Observability%20&%20Concurrency%20Telemetry%2031c76485bdd680dd8106eba436592761.md)
Status: Active
Subsystem: Database
Threshold: > 5/min

Database deadlocks detected