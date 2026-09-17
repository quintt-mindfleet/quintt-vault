---
title: DB Connection Pool Saturation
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Observability/ALERT/Distributor-OS-Alert-DB-Connection-Pool-Saturation-v1.0.md
tags: [distributor-os, alert, migrated-from-notion]
---
# DB Connection Pool Saturation

Component: Database (../../Architecture/System%20Components/Database%2088ce17a84f9a4e41a8d63c42d4c33509.md)
Created time: March 7, 2026 9:55 PM
Evaluation Window: 3m
Last edited time: March 7, 2026 10:05 PM
Runbook: Database Connection Saturation (../../Runbooks%20&%20Operations/Operational%20Runbooks/Database%20Connection%20Saturation%2031a76485bdd680b8be5ce164c6e8c2bf.md)
Severity: SEV1
Source Metric: db_connection_pool_usage_ratio (../Metric%20Catalog/db_connection_pool_usage_ratio%20c05bee5bf06a4c6ab5d27d2d471ddec1.md)
Spec Reference: Database Observability & Concurrency Telemetry (../../Product%20Specifications/Specifications/Database%20Observability%20&%20Concurrency%20Telemetry%2031c76485bdd680dd8106eba436592761.md)
Status: Active
Subsystem: Database
Threshold: > 0.9

Database connection pool exhaustion risk