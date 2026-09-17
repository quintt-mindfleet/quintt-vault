---
title: Auth Failure Surge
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Observability/ALERT/Distributor-OS-Alert-Auth-Failure-Surge-v1.0.md
tags: [distributor-os, alert, migrated-from-notion]
---
# Auth Failure Surge

Created time: March 7, 2026 9:54 PM
Evaluation Window: 3m
Last edited time: March 7, 2026 10:04 PM
Runbook: Authentication & Session Failure Recovery (../../Runbooks%20&%20Operations/Operational%20Runbooks/Authentication%20&%20Session%20Failure%20Recovery%2031b76485bdd680139cf6e13114c84047.md)
Severity: SEV2
Source Metric: auth_failures_total (../Metric%20Catalog/auth_failures_total%208a984fcd27754a2e923154811879bf6d.md)
Spec Reference: API Gateway & Plan Enforcement (../../Product%20Specifications/Specifications/API%20Gateway%20&%20Plan%20Enforcement%2031976485bdd680edb93efe000d094918.md)
Status: Active
Subsystem: API
Threshold: > 100/min

Possible auth system failure or attack