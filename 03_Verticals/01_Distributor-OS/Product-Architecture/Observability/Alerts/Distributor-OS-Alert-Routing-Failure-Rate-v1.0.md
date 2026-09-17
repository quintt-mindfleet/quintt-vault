---
title: Routing Failure Rate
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Observability/ALERT/Distributor-OS-Alert-Routing-Failure-Rate-v1.0.md
tags: [distributor-os, alert, migrated-from-notion]
---
# Routing Failure Rate

Component: Routing Gateway & Worker Pool (../../Architecture/System%20Components/Routing%20Gateway%20&%20Worker%20Pool%2031976485bdd680a8b99ee9e7e62c7c2e.md)
Created time: March 7, 2026 9:55 PM
Evaluation Window: 5m
Last edited time: March 7, 2026 10:04 PM
Runbook: Routing Worker Failure Recovery (../../Runbooks%20&%20Operations/Operational%20Runbooks/Routing%20Worker%20Failure%20Recovery%2031b76485bdd6803e9886f8b4e8810025.md)
Severity: SEV1
Source Metric: routing_jobs_failed_total (../Metric%20Catalog/routing_jobs_failed_total%20d68d85adf62d40b099683d0c705cea5c.md)
Spec Reference: Routing Gateway & Worker Pool (../../Product%20Specifications/Specifications/Routing%20Gateway%20&%20Worker%20Pool%2031a76485bdd680acb9dad98679b016df.md)
Status: Active
Subsystem: Routing
Threshold: > 20/min

Routing computation failures increasing