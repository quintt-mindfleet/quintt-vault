---
title: AI Provider Failure Spike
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Observability/ALERT/Distributor-OS-Alert-AI-Provider-Failure-Spike-v1.0.md
tags: [distributor-os, alert, migrated-from-notion]
---
# AI Provider Failure Spike

Component: AI Orchestration Control Plane (../../Architecture/System%20Components/AI%20Orchestration%20Control%20Plane%2031c76485bdd680c28d95d5ce169020cb.md)
Created time: March 7, 2026 9:56 PM
Evaluation Window: 5m
Last edited time: March 7, 2026 10:05 PM
Runbook: AI Budget Exhaustion (../../Runbooks%20&%20Operations/Operational%20Runbooks/AI%20Budget%20Exhaustion%2031a76485bdd680b39febf9d4d6597d24.md)
Severity: SEV1
Source Metric: ai_provider_failures_total (../Metric%20Catalog/ai_provider_failures_total%203f401534f1144329824bbae16de274e1.md)
Spec Reference: AI Orchestration Control Plane (../../Product%20Specifications/Specifications/AI%20Orchestration%20Control%20Plane%2031a76485bdd680a4b059fb5c51efae75.md)
Status: Active
Subsystem: AI
Threshold: > 20/min

AI provider failing frequently