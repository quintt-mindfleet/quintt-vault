---
title: Tenant Isolation Incident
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Observability/ALERT/Distributor-OS-Alert-Tenant-Isolation-Incident-v1.0.md
tags: [distributor-os, alert, migrated-from-notion]
---
# Tenant Isolation Incident

Component: Database (../../Architecture/System%20Components/Database%2088ce17a84f9a4e41a8d63c42d4c33509.md)
Created time: March 7, 2026 9:56 PM
Evaluation Window: 1m
Last edited time: March 7, 2026 10:05 PM
Runbook: Tenant Isolation Incident Response (../../Runbooks%20&%20Operations/Operational%20Runbooks/Tenant%20Isolation%20Incident%20Response%2031b76485bdd68026b499d700a79e9322.md)
Severity: SEV0
Source Metric: tenant_isolation_incidents_total (../Metric%20Catalog/tenant_isolation_incidents_total%202c3447fd512c45ba9e280e1b776142c7.md)
Spec Reference: ADR — RLS Tenant Isolation (../../Product%20Specifications/Specifications/ADR%20%E2%80%94%20RLS%20Tenant%20Isolation%2053df0398e22e493aa12c56eeff7b19b1.md)
Status: Active
Subsystem: Security
Threshold: > 0

Cross-tenant data exposure detected