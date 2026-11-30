---
title: "Academy Data Design — 05 — Removal credit, fractions and consumption"
version: "0.1"
status: draft
---

# 05 — Removal credit, fractions and consumption: record and integrity design

> **Working logical design, not DDL or implementation approval.** Builds on [[academy-cross-domain-contract-packs-approval-v1.0|D-562]] and authoritative sources. Record names/fields are candidate concepts; R means required for the stated record or state, C means conditional—not a database nullability decision. No tests have been executed.

**Source inputs:** [[academy-data-design-entitlement-payment-v1.5]], [[academy-four-programme-credit-weight-proposals-v1.2]], [[academy-build-contract-removal-credit-v0.1]].

| Candidate record | Minimum logical facts | Scope and integrity |
|---|---|---|
| Formal removal decision | removal_ref R; actor_ref R; programme/version R; allocation_ref R; paid_progress_snapshot_ref R | Authorised formal removal is distinct from suspension; standard eligible credit is automatic, not Founder approval-gated. |
| Weighted-progress snapshot | programme/version R; approved_weight_version R; completed_paid_units R; exact_fraction R; evidence_refs R | Compare exact fraction against approved bands; ≤20% full, >20%–50% half, >50% none. Display rounding is not a decision rule. |
| Credit fraction | credit_ref R; organisation_ref R; originating_removal_ref R; programme_ref R; FQP_pathway C; fraction R; original_expiry C when not yet determinable | Each unused credit retains removed learner original same-programme expiry. Half credits retain separate originating expiries; never invent an expiry when FQP has not started. |
| Credit consumption | application_ref R; credit_fraction_ref(s) R; target_scope R; consumed_fraction R; operation_ref R | Same organisation/programme and applicable offer checks; halves combine only while both valid; FQP additionally same programme and original role pathway. Prevent double use under concurrency. |

## Transaction, policy and lifecycle

An exact-fraction design needs a trustworthy approved source/version and completion evidence. Record a traceable credit determination and independently apply the resulting available fraction, never silently change an originating expiry when combining. At/after expiry use boundary, credit value, double-consumption transaction and unresolved pre-start FQP expiry require explicit decisions before implementation.

## Candidate checks and decisions

Candidate checks: 2/10 full, 3/10 half, 5/10 half, 6/10 none (illustrative denominator only); suspension yields no credit; later half survives early expiry; FQP path mismatch; two simultaneous consumers. Not executed.

Apply the [[academy-build-postgres-ownership-enforcement-v0.1|cross-domain PostgreSQL ownership and enforcement draft]] and [[academy-build-policy-resource-boundary-matrix-v0.1|policy matrix]] with locked sources. Specific types, key design, SQL/RLS, physical isolation, deployment and release require separately approved design and verification.
