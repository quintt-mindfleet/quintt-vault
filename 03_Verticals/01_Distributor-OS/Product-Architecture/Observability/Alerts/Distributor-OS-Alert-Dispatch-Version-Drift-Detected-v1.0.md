---
title: Dispatch Version Drift Detected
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Observability/ALERT/Distributor-OS-Alert-Dispatch-Version-Drift-Detected-v1.0.md
tags: [distributor-os, alert, migrated-from-notion]
---
# Dispatch Version Drift Detected

Component: Dispatch Planning Engine (../../Architecture/System%20Components/Dispatch%20Planning%20Engine%2031976485bdd6809c950fda798cb2ffa1.md)
Created time: March 7, 2026 9:55 PM
Evaluation Window: 1m
Last edited time: March 7, 2026 10:04 PM
Runbook: Dispatch Version Drift (../../Runbooks%20&%20Operations/Operational%20Runbooks/Dispatch%20Version%20Drift%2031a76485bdd680dfbc2cefee69d3bbf1.md)
Severity: SEV1
Source Metric: dispatch_version_mismatch_count (../Metric%20Catalog/dispatch_version_mismatch_count%20aeb38a06c3084b3b894780e8e1ce7465.md)
Spec Reference: Dispatch Versioning & Artifact Integrity (../../Product%20Specifications/Specifications/Dispatch%20Versioning%20&%20Artifact%20Integrity%2031a76485bdd6803da19eccc9f570eb87.md)
Status: Active
Subsystem: Dispatch
Threshold: > 1

Dispatch payload version mismatch detected