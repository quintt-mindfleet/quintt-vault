---
title: "RESULTS-QA-G1-P3 — source-owner discovery"
type: results
status: mapped-source-change-required
version: v1.0
date: 2026-11-13
gate: G1
work_item: P3
execution_owner: Founder local terminal
review_owner: Arena 1
classification: internal
related:
  - "[[BUILD-QA-G1-P3-GAP-SOURCE-OWNER-DISPOSITION-v1.0]]"
  - "[[RESULTS-QA-G1-P3-IMPLEMENTED-MAIN-2026-11-13-v1.0]]"
  - "[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [results, quintuple-academy, G1, P3, analytics, source-owner, source-only]
---

# RESULTS-QA-G1-P3 — source-owner discovery

## 1. Bounded source-only evidence

At the Founder’s direction, Arena validated tracked source only; no configuration/environment file,
secret, cloud system, database, API/Tutor runtime, provider/webhook code, learner/application row,
or repository mutation was accessed.

| Repository | Clean source head | Scope measured |
|---|---|---|
| `academy-tutor` | `a62a033060961e235f5b24bd19476ca0db684674` | Tutor controller, audit client, typed contracts |
| `academy-api` | `6c84d444211e07495154bc76d26aa6f3c3f73d41` | Relay, immutable audit persistence, payment persistence, admin read routes, contracts |
| `academy-platform` | `33794c9f3984236b8e6b2ce75f5634ac81bfd44f` | Static tenant-safe aggregate contract, tests, documentation |

## 2. Mapped authoritative source boundaries

### Tutor usage and failures

`academy-api` is the durable source-system owner for **audited** Tutor usage and recognized
unavailable failures:

- `POST /v1/tutor/relay` is authenticated, RLS-scoped, and derives the tenant from the verified
  caller context.
- It passes that tenant context to Tutor and appends immutable tenant-scoped `audit_log` entries
  with action `TUTOR_RELAY` before normal response delivery.
- The audit payload carries session/turn identity, hashed query reference, latency, decision, and
  abstention/error metadata; recognized `tutor_unavailable` 503 responses are recorded as
  `decision: error`.

The current source has two gaps that prevent P3 completion:

1. the action is generic `TUTOR_RELAY`, while the analytic distinction between answer, abstain, and
   error remains in `audit_log.payload`; the existing P3 contract correctly prohibits payload
   selection or filtering; and
2. generic upstream errors return before the normal audit write, so that failure class is not
   durably attributable.

### Commerce transition history

`academy-api` is the durable source-system owner for the currently represented payment transitions:

- `PaymentRepository` appends tenant-scoped `pending` and `succeeded` payment rows; and
- it writes an immutable tenant-scoped `PAYMENT_VERIFIED` audit action atomically with payment
  settlement and enrollment activation; the admin verification path uses the same transaction.

The existing Platform contract treats `payments.status` as current state only. No source evidence
was found for additional transitions such as refund, chargeback, cancellation, or a generic failed
transition. Such states must remain absent from transition analytics unless a future owned source
emits them.

## 3. Platform-contract alignment result

The merged Platform analytics contract is tenant-safe, aggregate-only, and correctly forbids raw
payload, answer, identity, payment-reference, and secret exposure. It currently provides only:

- total `audit_log` rows, with no action predicate; and
- `payments.status` current-state counts, explicitly not transition history.

It cannot safely distinguish Tutor usage/failure events from `audit_log.payload`, nor claim commerce
transition history from current state. The source mapping therefore requires a bounded source-only
implementation across `academy-api` (durable, action-coded event emission) and `academy-platform`
(aggregate action-count contract and static tests).

## 4. Disposition

```text
P3_SOURCE_OWNER_MAPPING: PASS
TUTOR_USAGE_FAILURE_SOURCE: ACADEMY_API / PARTIAL — ACTION TAXONOMY AND GENERIC-UPSTREAM-FAILURE AUDIT REQUIRED
COMMERCE_TRANSITION_SOURCE: ACADEMY_API / PARTIAL — CURRENTLY REPRESENTED PENDING-SUCCEEDED-VERIFIED ONLY
PLATFORM_ANALYTICS_CONTRACT: ALIGNED BOUNDARY / SOURCE-ONLY DELTA REQUIRED
P3: IMPLEMENTED_MAIN — NOT PASS
G1: BLOCKED — P3, P4, P5
```

No production or source mutation is authorized by this result. The next permitted step is a
source-only implementation preflight that identifies static test commands and exact target files
for the bounded API/Platform delta.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-13 | Records source-only validation that maps Academy API as the durable source-system owner for the existing Tutor audit and payment/audit event boundaries, and identifies the action-coded analytics delta required for P3 completion. |
