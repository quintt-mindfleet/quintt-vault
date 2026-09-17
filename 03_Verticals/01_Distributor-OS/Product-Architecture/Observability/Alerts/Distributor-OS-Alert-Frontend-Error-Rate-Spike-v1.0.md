---
title: Frontend Error Rate Spike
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Observability/ALERT/Distributor-OS-Alert-Frontend-Error-Rate-Spike-v1.0.md
tags: [distributor-os, alert, migrated-from-notion]
---
# Frontend Error Rate Spike

Component: Frontend API Integration Layer (../../Architecture/System%20Components/Frontend%20API%20Integration%20Layer%2031b76485bdd680c98169d81085737b2f.md)
Created time: March 7, 2026 9:56 PM
Evaluation Window: 5m
Last edited time: March 7, 2026 10:05 PM
Runbook: API Connectivity Failure Recovery (../../Runbooks%20&%20Operations/Operational%20Runbooks/API%20Connectivity%20Failure%20Recovery%2031b76485bdd680f59852d9448a1490f3.md)
Severity: SEV1
Source Metric: frontend_error_rate_ratio (../Metric%20Catalog/frontend_error_rate_ratio%20e93666ff44974ad3bf30c2c42be85971.md)
Spec Reference: Frontend Observability Specification (../../Product%20Specifications/Specifications/Frontend%20Observability%20Specification%20d0b4c5d033f84820ae49f0ef6d6dde23.md)
Status: Active
Subsystem: Frontend
Threshold: > 5%

UI errors affecting users