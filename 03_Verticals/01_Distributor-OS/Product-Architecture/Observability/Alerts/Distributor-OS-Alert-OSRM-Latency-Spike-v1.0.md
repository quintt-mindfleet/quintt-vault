---
title: OSRM Latency Spike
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Observability/ALERT/Distributor-OS-Alert-OSRM-Latency-Spike-v1.0.md
tags: [distributor-os, alert, migrated-from-notion]
---
# OSRM Latency Spike

Component: OSRM Service (../../Architecture/System%20Components/OSRM%20Service%2031976485bdd68096b6e9cd410398edb0.md)
Created time: March 7, 2026 9:55 PM
Evaluation Window: 5m
Last edited time: March 7, 2026 10:05 PM
Runbook: Routing Engine Failure (../../Runbooks%20&%20Operations/Operational%20Runbooks/Routing%20Engine%20Failure%2031a76485bdd680d69175d5eb500d5a0f.md)
Severity: SEV2
Source Metric: osrm_request_latency_ms (../Metric%20Catalog/osrm_request_latency_ms%209521933c6c7141e99c07c6f8873b49bd.md)
Spec Reference: OSRM Routing Infrastructure (../../Product%20Specifications/Specifications/OSRM%20Routing%20Infrastructure%2031a76485bdd680fea6ace23d55ae2d19.md)
Status: Active
Subsystem: Routing
Threshold: p95 > 2s

External routing engine slow