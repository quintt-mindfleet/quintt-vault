---
title: Route Cache Miss Storm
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Observability/ALERT/Distributor-OS-Alert-Route-Cache-Miss-Storm-v1.0.md
tags: [distributor-os, alert, migrated-from-notion]
---
# Route Cache Miss Storm

Component: Routing Cache (../../Architecture/System%20Components/Routing%20Cache%2042cb241703824879b81a95e909a22835.md)
Created time: March 7, 2026 9:55 PM
Evaluation Window: 10m
Last edited time: March 7, 2026 10:05 PM
Runbook: Routing Cache Miss Storm (../../Runbooks%20&%20Operations/Operational%20Runbooks/Routing%20Cache%20Miss%20Storm%2031a76485bdd6800ba122e2a62a118f81.md)
Severity: SEV2
Source Metric: dispatch_route_cache_hit_ratio (../Metric%20Catalog/dispatch_route_cache_hit_ratio%20dd16ec145a584511ba9d3dfd048a7820.md)
Spec Reference: Routing Cache Strategy (../../Product%20Specifications/Specifications/Routing%20Cache%20Strategy%2031a76485bdd680e7a3adc05242ac53e7.md)
Status: Active
Subsystem: Routing
Threshold: < 0.5

Routing cache efficiency degraded