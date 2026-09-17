---
title: Worker Execution Latency Spike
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Observability/ALERT/Distributor-OS-Alert-Worker-Execution-Latency-Spike-v1.0.md
tags: [distributor-os, alert, migrated-from-notion]
---
# Worker Execution Latency Spike

Component: Routing Gateway & Worker Pool (../../Architecture/System%20Components/Routing%20Gateway%20&%20Worker%20Pool%2031976485bdd680a8b99ee9e7e62c7c2e.md)
Created time: March 7, 2026 9:55 PM
Evaluation Window: 5m
Last edited time: March 7, 2026 10:05 PM
Runbook: Dispatch Worker Pool Backlog (../../Runbooks%20&%20Operations/Operational%20Runbooks/Dispatch%20Worker%20Pool%20Backlog%2031a76485bdd680dba25afec0c61dab73.md)
Severity: SEV2
Source Metric: job_execution_latency_ms (../Metric%20Catalog/job_execution_latency_ms%2031f39fa40bda4dcda78dfd62ff80709b.md)
Spec Reference: Job Queue & Worker Orchestration Architecture (../../Product%20Specifications/Specifications/Job%20Queue%20&%20Worker%20Orchestration%20Architecture%2031c76485bdd680638f07deb93b325749.md)
Status: Active
Subsystem: Queue
Threshold: p95 > 5s

Worker processing slow