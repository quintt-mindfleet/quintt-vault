---
title: API Error Rate Spike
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Observability/ALERT/Distributor-OS-Alert-API-Error-Rate-Spike-v1.0.md
tags: [distributor-os, alert, migrated-from-notion]
---
# API Error Rate Spike

Component: API Gateway & Plan Enforcement (../../Architecture/System%20Components/API%20Gateway%20&%20Plan%20Enforcement%2031976485bdd681f98374fb9a79face3e.md)
Created time: March 7, 2026 9:54 PM
Evaluation Window: 5m
Last edited time: March 7, 2026 10:04 PM
Runbook: API Gateway Incident Response (../../Runbooks%20&%20Operations/Operational%20Runbooks/API%20Gateway%20Incident%20Response%202bc3218aa18f4882b3c1dcd7defa5956.md)
Severity: SEV1
Source Metric: api_error_rate_ratio (../Metric%20Catalog/api_error_rate_ratio%203291b628650845b49339794d43f65bb8.md)
Spec Reference: API Gateway & Plan Enforcement (../../Product%20Specifications/Specifications/API%20Gateway%20&%20Plan%20Enforcement%2031976485bdd680edb93efe000d094918.md)
Status: Active
Subsystem: API
Threshold: > 5%

API error rate exceeds safe threshold