---
title: Frontend Telemetry Ingestion Failure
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Observability/ALERT/Distributor-OS-Alert-Frontend-Telemetry-Ingestion-Failure-v1.0.md
tags: [distributor-os, alert, migrated-from-notion]
---
# Frontend Telemetry Ingestion Failure

Component: Frontend Observability (../../Architecture/System%20Components/Frontend%20Observability%2031b76485bdd6803090aaedd65beae4b8.md)
Created time: March 7, 2026 9:56 PM
Evaluation Window: 5m
Last edited time: March 7, 2026 10:05 PM
Runbook: Frontend Observability Incident Recovery (../../Runbooks%20&%20Operations/Operational%20Runbooks/Frontend%20Observability%20Incident%20Recovery%2031b76485bdd68072af47d820ca75c23c.md)
Severity: SEV2
Source Metric: frontend_telemetry_ingestion_health_ratio (../Metric%20Catalog/frontend_telemetry_ingestion_health_ratio%206d0d28157e9a453e96ae19621911089f.md)
Spec Reference: Frontend Observability Specification (../../Product%20Specifications/Specifications/Frontend%20Observability%20Specification%20d0b4c5d033f84820ae49f0ef6d6dde23.md)
Status: Active
Subsystem: Frontend
Threshold: < 0.8

Telemetry pipeline degraded