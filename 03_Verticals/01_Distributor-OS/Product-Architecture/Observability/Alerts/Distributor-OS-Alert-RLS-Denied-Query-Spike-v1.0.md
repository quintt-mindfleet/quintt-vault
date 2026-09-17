---
title: RLS Denied Query Spike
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Observability/ALERT/Distributor-OS-Alert-RLS-Denied-Query-Spike-v1.0.md
tags: [distributor-os, alert, migrated-from-notion]
---
# RLS Denied Query Spike

Component: Database (../../Architecture/System%20Components/Database%2088ce17a84f9a4e41a8d63c42d4c33509.md)
Created time: March 7, 2026 9:56 PM
Evaluation Window: 5m
Last edited time: March 7, 2026 10:16 PM
Owner: Quintuple Technology
Runbook: Tenant Isolation Incident Response (../../Runbooks%20&%20Operations/Operational%20Runbooks/Tenant%20Isolation%20Incident%20Response%2031b76485bdd68026b499d700a79e9322.md)
Severity: SEV2
Source Metric: rls_denied_queries_total (../Metric%20Catalog/rls_denied_queries_total%205d78decb12b9454caa9c1c1be11f3c1a.md)
Spec Reference: ADR — RLS Tenant Isolation (../../Product%20Specifications/Specifications/ADR%20%E2%80%94%20RLS%20Tenant%20Isolation%2053df0398e22e493aa12c56eeff7b19b1.md)
Status: Active
Subsystem: Security
Threshold: > 10/min

Policy enforcement anomalies