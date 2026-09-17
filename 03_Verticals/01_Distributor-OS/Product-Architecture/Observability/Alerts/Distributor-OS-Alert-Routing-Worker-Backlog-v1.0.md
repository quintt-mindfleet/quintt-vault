---
title: Routing Worker Backlog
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Observability/ALERT/Distributor-OS-Alert-Routing-Worker-Backlog-v1.0.md
tags: [distributor-os, alert, migrated-from-notion]
---
# Routing Worker Backlog

Component: Routing Gateway & Worker Pool (../../Architecture/System%20Components/Routing%20Gateway%20&%20Worker%20Pool%2031976485bdd680a8b99ee9e7e62c7c2e.md)
Created time: March 7, 2026 9:55 PM
Evaluation Window: 5m
Last edited time: March 7, 2026 10:04 PM
Runbook: Dispatch Worker Pool Backlog (../../Runbooks%20&%20Operations/Operational%20Runbooks/Dispatch%20Worker%20Pool%20Backlog%2031a76485bdd680dba25afec0c61dab73.md)
Severity: SEV1
Source Metric: routing_queue_depth_count (../Metric%20Catalog/routing_queue_depth_count%2045c9b2f60f5c498c81f2721261cc4e36.md)
Spec Reference: Routing Gateway & Worker Pool (../../Product%20Specifications/Specifications/Routing%20Gateway%20&%20Worker%20Pool%2031a76485bdd680acb9dad98679b016df.md)
Status: Active
Subsystem: Routing
Threshold: > 500

Routing worker backlog growing