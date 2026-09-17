---
title: Frontend Screen Load Latency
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Observability/ALERT/Distributor-OS-Alert-Frontend-Screen-Load-Latency-v1.0.md
tags: [distributor-os, alert, migrated-from-notion]
---
# Frontend Screen Load Latency

Component: Frontend Performance Architecture (../../Architecture/System%20Components/Frontend%20Performance%20Architecture%2031b76485bdd680c7ab50d3890a0988f8.md)
Created time: March 7, 2026 9:56 PM
Evaluation Window: 5m
Last edited time: March 7, 2026 10:05 PM
Runbook: Frontend Performance Degradation Investigation (../../Runbooks%20&%20Operations/Operational%20Runbooks/Frontend%20Performance%20Degradation%20Investigation%2031b76485bdd68092b783ebac18a3287c.md)
Severity: SEV2
Source Metric: frontend_screen_load_latency_ms (../Metric%20Catalog/frontend_screen_load_latency_ms%2083e0fd71221c46038d39ea9b7d72d29a.md)
Spec Reference: Frontend Observability Specification (../../Product%20Specifications/Specifications/Frontend%20Observability%20Specification%20d0b4c5d033f84820ae49f0ef6d6dde23.md)
Status: Active
Subsystem: Frontend
Threshold: p95 > 2s

Slow screen rendering