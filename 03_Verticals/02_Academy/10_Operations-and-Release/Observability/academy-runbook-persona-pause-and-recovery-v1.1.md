---
title: "Academy — Runbook — persona denial, pause and recovery"
type: vertical-kb
status: locked
version: v1.1
supersedes: "[[academy-runbook-persona-pause-and-recovery-v1.0]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-observability-alert-catalog-v1.1]]", "[[academy-observability-alert-lifecycle-v1.1]]", "[[academy-nex-persona-charter-v1.0]]", "[[academy-lumi-persona-charter-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/10_Operations-and-Release/Observability/academy-runbook-persona-pause-and-recovery-v1.1.md"
tags: [academy, observability, operations, authoring, locked]
---

# Runbook — persona denial, pause and recovery

> **Founder-approved Academy requirements at stated scope (D-467).** No monitoring, alert, infrastructure, test, service, provider or production access is established or authorised by this file. Existing approved requirements take precedence. Values and operational choices marked open need separate decisions; examples and checks are unexecuted.

**Trigger:** A-08–09, persona outage, or an authorised safety intervention. This document does not create a kill switch or appoint additional operators.

1. Establish scope (one capability, one persona or all) and factual state from authorised sources; distinguish outage, actual denied request and a failed check. Tell affected users what is known and offer the permitted human support route; preserve authorised reading if Lumi is unavailable and technically possible.
2. Every actual denied persona request remains denied and is routed via Nex/Masterpod to Founder. Related retries may be grouped, but retain each event; unrelated denials remain distinct. A withdrawn request stops underlying work but does not erase review. Route urgent support independently without granting denied access.
3. Founder can pause; another person may do so only with separately granted authority, and none is appointed here. Prevent new affected work, stop in-flight work where safe, flag completed, unstoppable and unknown actions for human review. Do not imply an already completed action was undone.
4. If required permission or trace fails, stop affected interaction; preserve or reconcile the review obligation using an independently approved process. No auto-execution or fallback to an unassessed provider.
5. After underlying fault is corrected, inspect evidence and recheck privacy, consent, organisation, context, authorisation and trace. Founder must approve restart. Confirm paused scope cleared only after that decision and safe verification; do not replay denied/withdrawn work automatically. Record actual results and remaining uncertainty.

Candidate exercises: failed denial queue, unrelated retries, pause during action, failed trace and restart without Founder decision. No exercises have been run.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted Academy-specific operational authoring; no implementation or verification. |
| v1.0 | 2026-11-23 | Founder approved this selected authoring at stated scope (D-467); open choices and unexecuted checks remain. |
| v1.1 | 2026-11-23 | Applied Founder-approved metadata-only lineage correction (D-469); v1.0 preserved; substantive requirements and open choices unchanged. |
