---
title: "Academy — Backup, recovery, geography and cost"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-infrastructure-backup-cost-location-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-infrastructure-design-batch-v1.0]]", "[[academy-infrastructure-operations-detailed-specification-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/14_Infrastructure/Design-Requirements/academy-infrastructure-backup-cost-location-v1.0.md"
tags: [academy, infrastructure, design-requirements, locked]
---

# Backup, recovery, geography and cost

> **Founder-approved design requirements at stated scope (D-469); not authority to implement.** Existing approved sources govern. Candidate checks are unexecuted. No AWS/Supabase or other external resource was inspected or changed, and no service, infrastructure, database, repository, credentials, test, migration or deployment was created.

**Sources:** [[academy-infrastructure-operations-detailed-specification-v1.1]] IO-03/06–08; [[academy-runbook-backup-restore-and-service-recovery-v1.1]]; [[academy-aws-infrastructure-and-credit-evidence-v0.1]].

## Required design outputs

| Area | Requirements | Still open |
|---|---|---|
| Data map | Identify each protected store, copies, logs, backups, provider processing and their geographic location; apply approved India learner-data target and restricted fictional-project exception. | Region/service/provider suitability and contractual evidence. |
| Recovery | Specify backup source, scope, consistency, encryption/key custody, access, retention, clean restore target, measured integrity and independently reviewed restore evidence. | RPO/RTO, schedule, owner, drill frequency and tools. Backup success alone is not recoverability. |
| Existing-user continuity | Separately authorise inventory, mapping and migration design; preserve existing learners, enrolments, payment obligations and separately retainable certificates. | Actual source inventory, migration, cutover and rollback; do not use legacy system as default requirements. |
| Cost | Model workload, storage/transfer, AI usage and support, unit and aggregate costs; review existing credit terms and spend evidence; use cost-conscious alternatives. | Current resource inventory, budget, forecast, alert thresholds, staffing; historic credit is not a spending cap. No Tutor charge/cap chosen. |

**Candidate checks:** restore synthetic snapshot to isolated target and validate access boundaries when authorised; missing restore evidence blocks recoverability claim; data/provider location mismatch blocks learner-data processing; cost alert doesn't change entitlement or impose a charge. No live inventory, restore or billing action occurred.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded infrastructure design requirements; decisions and execution remain separate. |
| v1.0 | 2026-11-23 | Founder approved the selected design requirements at stated scope (D-469); open choices and unexecuted checks remain. |
