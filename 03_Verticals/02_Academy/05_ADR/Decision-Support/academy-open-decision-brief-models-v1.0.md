---
title: "Academy — Open Decision Brief: Model, Provider and Fallback Assessment"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-open-decision-brief-models-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-ai-teaching-knowledge-detailed-specification-v1.5]]", "[[academy-a12-decision-and-adr-registry-v1.2]]", "[[academy-a11-closure-work-plan-v0.1]]", "[[academy-fresh-authoring-batch-backlog-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/03_Architecture-Reviews/academy-open-decision-brief-models-v1.0.md"
tags: [academy, decisions, dependencies, authoring, locked]
---

# Academy — Open Decision Brief: Model, Provider and Fallback Assessment

> **Founder-approved decision-preparation brief (D-450), not a new technical decision or operating authority.** Approved sources and applicable non-legacy canon prevail. Relative timing identifies the affected downstream action, not a deadline, appointment or immediate blocker on A12 authoring.

## Selected decisions and evidence

Read [[academy-ai-teaching-knowledge-detailed-specification-v1.5|the principal approved source]] with the linked individual requirements. The entries deliberately separate approved directions from choices that have not yet been made. An uncertainty cannot override a current safety boundary or resolve an actual authority conflict merely by being listed.

| Question and timing | Settled direction / safe interim constraint | Evidence needed before decision | Candidate choices and trade-off |
|---|---|---|---|
| Which model and provider fit each task? Before any authorised learner-data use. | TK-12 and [[academy-infrastructure-operations-detailed-specification-v1.1|IO-03/04]]: evaluate each persona/task and provider; India learner-data storage/processing target; fictional-project US/EU exception is not a general learner-data exception. | Actual endpoints, inference/log/backup and subprocessor flows, terms, location, task quality, privacy, security and cost. | Compare suitable regional/local or managed services; measured quality and operations must be weighed against location, cost and safeguards. No production provider selected. |
| What happens on model failure? Before enabling a fallback. | TK-12/14: every fallback independently assessed and approved; required permission or trace failure blocks affected interaction. | Separate fallback data flows, permissions, terms, quality, failover and recovery evidence. | Offer independently authorised reading or human route where technically possible instead of unsafe model substitution; actual availability is not guaranteed. |
| May provider train on learner data? Before any such use. | TK-12 and [[academy-support-governance-trace-safety-detailed-specification-v1.8|SG-19]]: no learner-data provider training approved. | Explicit approval, applicable legal/privacy review, provider terms, data scope and technically verified controls. | Default no training; a future proposal would need a specific purpose and safeguards, not implied consent or provider defaults. |
| How is cost monitored without full transcripts? Before operational measurement and later price decisions. | TK-11/21: planned unlimited Tutor for entitled learners; no cap or extra charge selected; aggregate cost without default chat capture. | Synthetic estimates, actual permitted metrics, attribution, privacy/retention and capacity under separately authorised evidence. | Compare coarse programme/entitlement aggregates with finer metrics only where justified; cost visibility must not become blanket monitoring. |

## Recommendation and next step

**Recommendation:** defer provider and fallback selection until a task-specific data-flow and terms comparison exists; use fictional or synthetic examples for authorised preliminary assessment. A stronger alternative to a single platform-wide model is independent selection for each persona and task, with separate fallback approval. No model/provider was accessed or selected.

Record material subsequent decisions in the master index and mirror. If a locked requirement itself must change, prepare a specific impact-assessed controlled proposal and preserve predecessor; these briefs do not silently amend it. Candidate checks remain unexecuted. The earlier [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG assessment amendment]] is separately pending.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted selected open choices, evidence and safe interim boundaries without selecting services or authorising operations. |
| v1.0 | 2026-11-23 | Founder approved selected briefs and exact link-only correction (D-450); no technical or operational decisions made. |
