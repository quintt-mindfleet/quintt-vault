---
title: Unauthorized Access Attempts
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Observability/ALERT/Distributor-OS-Alert-Unauthorized-Access-Attempts-v1.0.md
tags: [distributor-os, alert, migrated-from-notion]
---
# Unauthorized Access Attempts

Component: API Gateway & Plan Enforcement (../../Architecture/System%20Components/API%20Gateway%20&%20Plan%20Enforcement%2031976485bdd681f98374fb9a79face3e.md)
Created time: March 7, 2026 9:56 PM
Evaluation Window: 5m
Last edited time: March 7, 2026 10:05 PM
Runbook: Tenant Isolation Incident Response (../../Runbooks%20&%20Operations/Operational%20Runbooks/Tenant%20Isolation%20Incident%20Response%2031b76485bdd68026b499d700a79e9322.md)
Severity: SEV2
Source Metric: unauthorized_access_attempts_total (../Metric%20Catalog/unauthorized_access_attempts_total%2086ae3cc90ee94e2d83a5a969d8004964.md)
Spec Reference: ADR — RLS Tenant Isolation (../../Product%20Specifications/Specifications/ADR%20%E2%80%94%20RLS%20Tenant%20Isolation%2053df0398e22e493aa12c56eeff7b19b1.md)
Status: Active
Subsystem: Security
Threshold: > 50/min

Possible attack activity