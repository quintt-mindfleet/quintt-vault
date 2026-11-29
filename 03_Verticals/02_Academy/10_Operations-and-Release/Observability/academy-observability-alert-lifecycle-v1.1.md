---
title: "Academy — Alert lifecycle and operational handoff"
type: vertical-kb
status: locked
version: v1.1
supersedes: "[[academy-observability-alert-lifecycle-v1.0]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-observability-operations-batch-v1.1]]", "[[academy-observability-alert-catalog-v1.1]]", "[[academy-component-spec-support-safety-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/10_Operations-and-Release/Observability/academy-observability-alert-lifecycle-v1.1.md"
tags: [academy, observability, operations, authoring, locked]
---

# Alert lifecycle and operational handoff

> **Founder-approved Academy requirements at stated scope (D-467).** No monitoring, alert, infrastructure, test, service, provider or production access is established or authorised by this file. Existing approved requirements take precedence. Values and operational choices marked open need separate decisions; examples and checks are unexecuted.

## Proposed state and flow

`observed → candidate firing → acknowledged → investigating → mitigated → resolved → reviewed` is an operational workflow, not permission to act. Each transition records factual time, authorised actor or service, affected capability, evidence reference and uncertainty. Duplicate notifications can be grouped by approved bounded incident key, but preserve distinct originating events, particularly every denied persona request. Alert records must not contain learner chats, assessment answers or payment payloads.

1. **Detect:** independently validate freshness and source health. Event is observed only if the source is trustworthy; late, missing or duplicate input is reported.
2. **Triage:** identify impact and user-facing scope using independently authorised access; severity definitions, escalation channels, on-call capacity and response windows remain open. Unavailable human support must be communicated honestly.
3. **Contain:** apply existing approved safety boundaries. A permission or mandatory trace failure blocks the affected interaction; no outage bypass. Only Founder or a separately authorised person may pause; none besides Founder appointed here. No alert automatically grants authority or closes a denial.
4. **Communicate:** give users a truthful status and permitted human route; avoid identifiers or sensitive details in broad notifications. Preserve authorised written reading where feasible when Tutor/audio is unavailable.
5. **Recover:** verify source and current permissions, controlled state and relevant data integrity. Founder approval is required to restart a paused persona/capability; do not automatically replay denied or withdrawn work.
6. **Close/review:** record actual outcomes and limitations; distinguish solved system cause from pending learner case or mandatory denial review. Apply approved correction/disposal and retention policy; never silently delete source events.

## Required design choices and checks

Choose dedupe keys, escalation/fallback, repeated-alert suppression, maintenance windows, operator authentication, delivery retry, audit/trace boundaries, provenance, testing and privacy/retention; no timing or vendor chosen here. Candidate synthetic checks: duplicate alert does not erase source events; silencing notification cannot disable safety enforcement; collector outage makes health unknown; attempted restart without Founder approval fails. No tests executed.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted Academy-specific operational authoring; no implementation or verification. |
| v1.0 | 2026-11-23 | Founder approved this selected authoring at stated scope (D-467); open choices and unexecuted checks remain. |
| v1.1 | 2026-11-23 | Applied Founder-approved metadata-only lineage correction (D-469); v1.0 preserved; substantive requirements and open choices unchanged. |
