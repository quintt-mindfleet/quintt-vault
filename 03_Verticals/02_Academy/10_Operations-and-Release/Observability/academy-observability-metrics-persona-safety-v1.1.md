---
title: "Academy — Metric catalogue — persona, support and safety"
type: vertical-kb
status: locked
version: v1.1
supersedes: "[[academy-observability-metrics-persona-safety-v1.0]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-observability-operations-batch-v1.1]]", "[[academy-observability-telemetry-requirements-v1.1]]", "[[academy-component-spec-persona-coordination-v1.0]]", "[[academy-component-spec-support-safety-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/10_Operations-and-Release/Observability/academy-observability-metrics-persona-safety-v1.1.md"
tags: [academy, observability, operations, authoring, locked]
---

# Metric catalogue — persona, support and safety

> **Founder-approved Academy requirements at stated scope (D-467).** No monitoring, alert, infrastructure, test, service, provider or production access is established or authorised by this file. Existing approved requirements take precedence. Values and operational choices marked open need separate decisions; examples and checks are unexecuted.

## Semantics

Bounded persona/capability classes may be used only if approved and safe; never label metrics by learner, organisation, request, case, chat, prompt, response or credential. Count each attempt separately from deduplicated case backlog. The protected trace and denial records remain authoritative; a metric cannot replace them.

| ID / proposed metric | Type, unit and source | Interpretation / restriction |
|---|---|---|
| MS-01 `academy_persona_interaction_outcomes` | Counter / attempts, success/denied/unavailable/unknown from independently enforced interaction boundary | Distinguish actual denial from failed permission check; no claim of teaching quality. |
| MS-02 `academy_persona_denial_events` | Counter / actual denial events at protected denial record | Every denied event counts, including related retry; no automatic approval or suppressing unrelated requests. |
| MS-03 `academy_denial_review_pending` | Gauge / distinct denial review groups awaiting Founder, with separately counted underlying events | Group only related retries; withdrawal does not erase review obligation. No request IDs as labels. |
| MS-04 `academy_denial_route_outcomes` | Counter / routing attempts to Nex/Masterpod review, accepted/failed/unknown | Attempt not proof of human review; reconcile source denial records. |
| MS-05 `academy_persona_action_outcomes` | Counter / authorised routine action attempts, completed/failed/unknown/stopped | Distinguish action from advice; never count proposed action as completed. |
| MS-06 `academy_safety_pause_state` | Gauge / current paused state by approved bounded scope category, independently read from control authority | No false normal when control authority unavailable; never infer restart approval. |
| MS-07 `academy_safety_stop_outcomes` | Counter / affected in-flight actions stopped/completed/unstoppable/unknown | Flag completed/unstoppable actions for review; no implied undo. |
| MS-08 `academy_support_handoff_outcomes` | Counter / authorised support handoff attempts, accepted/failed/unknown | Preserve direct human route; acceptance is not completed human help. |
| MS-09 `academy_ai_usage_aggregate` | Counters / permitted request count and units/cost if actual provider supplies attributable aggregates | No full chat; do not set Tutor cap, charge or provider. Currency/precision and data handling remain open. |

Candidate checks: synthetic unrelated and related denied requests, routing outage, withdrawal, scoped pause with running action, failure of trace, unapproved provider fallback, and no personal labels. Neither metrics nor alerts grant access, decide assessments or release paused capability. No test has run.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted Academy-specific operational authoring; no implementation or verification. |
| v1.0 | 2026-11-23 | Founder approved this selected authoring at stated scope (D-467); open choices and unexecuted checks remain. |
| v1.1 | 2026-11-23 | Applied Founder-approved metadata-only lineage correction (D-469); v1.0 preserved; substantive requirements and open choices unchanged. |
