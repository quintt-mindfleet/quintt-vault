---
title: "Academy — Metric catalogue — platform and protection"
type: vertical-kb
status: locked
version: v1.1
supersedes: "[[academy-observability-metrics-platform-v1.0]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-observability-operations-batch-v1.1]]", "[[academy-observability-telemetry-requirements-v1.1]]", "[[academy-postgresql-enforcement-policy-design-v1.2]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/10_Operations-and-Release/Observability/academy-observability-metrics-platform-v1.1.md"
tags: [academy, observability, operations, authoring, locked]
---

# Metric catalogue — platform and protection

> **Founder-approved Academy requirements at stated scope (D-467).** No monitoring, alert, infrastructure, test, service, provider or production access is established or authorised by this file. Existing approved requirements take precedence. Values and operational choices marked open need separate decisions; examples and checks are unexecuted.

## Conventions

All entries are candidate aggregates; units and semantics below are requirements proposals, not an instrumentation implementation. `env`, `component`, `operation` and `outcome` are **bounded approved enums**, not arbitrary URLs or identifiers. No user, email, organisation, request/case ID, raw IP, payment ID or sensitive content as metric labels. Exact allowed value lists and permitted aggregate dimensions require privacy review. Measure at the named boundary. Ratios use consistent window and population; missing telemetry is unknown. [[academy-observability-telemetry-requirements-v1.1|Common semantics]].

| ID / proposed metric | Type / unit and population | Bounded dimensions and source | Intended use |
|---|---|---|---|
| MP-01 `academy_request_attempts` | Counter / attempts: one accepted request attempt, including retries | env, component, operation; server request boundary | Denominator for service failure rates; not unique learners. |
| MP-02 `academy_request_outcomes` | Counter / attempts: one terminal success, error or unknown per attempt | env, component, operation, outcome; server boundary | Failure/unknown counts; do not infer final success from queued. |
| MP-03 `academy_request_duration` | Histogram / milliseconds per terminal attempt, monotonic start to terminal outcome | env, component, operation, outcome; server boundary | Latency distribution; timeouts are outcome events, not omitted success. |
| MP-04 `academy_policy_checks` | Counter / checks: explicit allow, actual deny, unavailable or invalid-context | env, component, operation, outcome; independent policy boundary | Separate denial from failure; investigate deny patterns without assuming breach. |
| MP-05 `academy_trace_write_outcomes` | Counter / required trace write attempts: durable accepted, failed or unknown | env, component, outcome; trace boundary | Detect required trace failure; a metric is not the trace record. |
| MP-06 `academy_telemetry_freshness` | Gauge / seconds since last successfully observed heartbeat per configured source | env, component; independent collector heartbeat | Missing source/heartbeat is unknown and separately alerted. |
| MP-07 `academy_telemetry_dropped` | Counter / discarded operational measurement events | env, component, bounded reason; collector | Evidence of observability gaps; cannot reconstruct omitted data. |
| MP-08 `academy_db_pool_usage` | Gauge / active checked-out connections and configured available capacity as separate series | env, component; pool instrumentation | Utilisation is active / capacity if capacity > 0; not access-policy correctness. |
| MP-09 `academy_db_transaction_outcomes` | Counter / completed or failed transactions; bounded outcome including deadlock/conflict | env, component, outcome; database integration boundary | Diagnose contention; does not expose SQL or tenant data. |

## Candidate checks

Use synthetic requests to compare boundary facts with counters; test duplicates, timeout, collector outage, zero denominator, no personal labels and independent access. Verify that protected policy/trace failures block relevant actions separately from alerting. No checks have run.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted Academy-specific operational authoring; no implementation or verification. |
| v1.0 | 2026-11-23 | Founder approved this selected authoring at stated scope (D-467); open choices and unexecuted checks remain. |
| v1.1 | 2026-11-23 | Applied Founder-approved metadata-only lineage correction (D-469); v1.0 preserved; substantive requirements and open choices unchanged. |
