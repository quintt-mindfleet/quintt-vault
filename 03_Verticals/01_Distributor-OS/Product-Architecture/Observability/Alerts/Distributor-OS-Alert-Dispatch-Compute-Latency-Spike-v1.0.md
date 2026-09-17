---
title: Dispatch Compute Latency Spike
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Observability/ALERT/Distributor-OS-Alert-Dispatch-Compute-Latency-Spike-v1.0.md
tags: [distributor-os, alert, migrated-from-notion]
---
# Dispatch Compute Latency Spike

Component: Dispatch Planning Engine (../../Architecture/System%20Components/Dispatch%20Planning%20Engine%2031976485bdd6809c950fda798cb2ffa1.md)
Created time: March 7, 2026 9:55 PM
Evaluation Window: 5m
Last edited time: March 7, 2026 10:04 PM
Runbook: Dispatch Engine Failure Recovery (../../Runbooks%20&%20Operations/Operational%20Runbooks/Dispatch%20Engine%20Failure%20Recovery%2031b76485bdd68014b7becc112e23d35c.md)
Severity: SEV2
Source Metric: dispatch_compute_latency_ms (../Metric%20Catalog/dispatch_compute_latency_ms%20070a09be44614fe5ade4f8873eb2267f.md)
Spec Reference: Dispatch Planning Engine` (../../Product%20Specifications/Specifications/Dispatch%20Planning%20Engine%60%2031976485bdd68067a47ed70baa0ec520.md)
Status: Active
Subsystem: Dispatch
Threshold: p95 > 5s

Dispatch computation slower than expected