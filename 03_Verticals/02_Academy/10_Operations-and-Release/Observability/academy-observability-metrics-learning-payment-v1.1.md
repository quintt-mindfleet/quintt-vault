---
title: "Academy — Metric catalogue — learning, assessment and payments"
type: vertical-kb
status: locked
version: v1.1
supersedes: "[[academy-observability-metrics-learning-payment-v1.0]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-observability-operations-batch-v1.1]]", "[[academy-observability-telemetry-requirements-v1.1]]", "[[academy-component-spec-content-experience-v1.0]]", "[[academy-component-spec-payments-operations-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/10_Operations-and-Release/Observability/academy-observability-metrics-learning-payment-v1.1.md"
tags: [academy, observability, operations, authoring, locked]
---

# Metric catalogue — learning, assessment and payments

> **Founder-approved Academy requirements at stated scope (D-467).** No monitoring, alert, infrastructure, test, service, provider or production access is established or authorised by this file. Existing approved requirements take precedence. Values and operational choices marked open need separate decisions; examples and checks are unexecuted.

## Semantics

Counts refer to operations, **not learner success or assessment grades**. Dimensions are bounded `env`, `component`, `operation`, `outcome`, and content type where approved; programme or lesson IDs, accounts and payment identifiers do not become metrics labels. Count at authoritative server/verification boundary. Match numerator, denominator and time window; zero denominator is unknown. See [[academy-observability-telemetry-requirements-v1.1|common rules]].

| ID / proposed metric | Type, unit and authoritative boundary | Meaning / limits |
|---|---|---|
| ML-01 `academy_content_access_outcomes` | Counter / protected written or audio access decisions; content type and allow/deny/unavailable | Separate actual denial from failed check; metadata access is not lesson access. |
| ML-02 `academy_content_delivery_outcomes` | Counter / server delivery attempts for authorised content; content type, outcome success/error/unknown | No learner reading/completion claim; written reading may continue independently during Tutor outage where authorised and feasible. |
| ML-03 `academy_progress_write_outcomes` | Counter / progress-save attempts; outcome durable/error/unknown | Successful response only after durable outcome; retries do not prove study completion. |
| ML-04 `academy_assessment_submission_outcomes` | Counter / submission attempts; durable/error/unknown | No assessment answer, grade, learner or reviewer detail. Only authorised workflow determines acceptance and human outcome. |
| ML-05 `academy_assessment_review_backlog` | Gauge / count of eligible submissions awaiting assigned human review, aggregate only | Includes aged pending counts only with approved bucket definitions; no timer or auto-fail invented. |
| ML-06 `academy_payment_verification_outcomes` | Counter / verification attempts: verified, rejected, uncertain, error | Count trusted verification, not client success; no customer or transaction ID in labels. |
| ML-07 `academy_payment_unresolved_count` | Gauge / number of unique payment cases with uncertain result at snapshot | Deduplicate by protected internal case reference in authorised source, not a metric label; unknown source is not zero. |
| ML-08 `academy_notice_delivery_outcomes` | Counter / notice attempts: queued, provider accepted, delivered if verified, failed, unknown | A queued or provider-accepted notice is not necessarily delivered. No recipient or text. |

## Candidate checks

Compare authorised synthetic written/audio decisions, submission storage and payment retry events with expected counts; test unavailable entitlement, forged payment success, duplicate provider callbacks and uncertain outcomes. Denied content is not success; no raw answers or identities enter telemetry. No test has run.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted Academy-specific operational authoring; no implementation or verification. |
| v1.0 | 2026-11-23 | Founder approved this selected authoring at stated scope (D-467); open choices and unexecuted checks remain. |
| v1.1 | 2026-11-23 | Applied Founder-approved metadata-only lineage correction (D-469); v1.0 preserved; substantive requirements and open choices unchanged. |
