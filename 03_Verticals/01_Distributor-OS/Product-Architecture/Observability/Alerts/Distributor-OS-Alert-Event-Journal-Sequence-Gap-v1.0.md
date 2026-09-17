---
title: Event Journal Sequence Gap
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Observability/ALERT/Distributor-OS-Alert-Event-Journal-Sequence-Gap-v1.0.md
tags: [distributor-os, alert, migrated-from-notion]
---
# Event Journal Sequence Gap

Component: Event Journal (Append-only) (../../Architecture/System%20Components/Event%20Journal%20(Append-only)%2031976485bdd68079b989fab1605464aa.md)
Created time: March 7, 2026 9:56 PM
Evaluation Window: 1m
Last edited time: March 7, 2026 10:05 PM
Runbook: Event Journal Lag (../../Runbooks%20&%20Operations/Operational%20Runbooks/Event%20Journal%20Lag%2031a76485bdd680b097c2e2e598a90675.md)
Severity: SEV0
Source Metric: event_journal_sequence_gap_count (../Metric%20Catalog/event_journal_sequence_gap_count%2003ab2053bf154f82ab55fbf55118a3c6.md)
Spec Reference: Event Journal Architecture (../../Product%20Specifications/Specifications/Event%20Journal%20Architecture%2031a76485bdd6801988aee360ff540fa9.md)
Status: Active
Subsystem: Event Journal
Threshold: > 1

Event journal integrity breach