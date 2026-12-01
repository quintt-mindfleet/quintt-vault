---
title: "Academy Data Design — 04 — Programme entitlement and clocks"
version: "0.1"
status: draft
---

# 04 — Programme entitlement and clocks: record and integrity design

> **Decision update:** [[academy-programme-calendar-boundary-decision-v1.0|D-603]], [[academy-prestart-sponsored-credit-decision-v1.0|D-604]], [[academy-credit-redemption-boundary-decision-v1.0|D-605]] and [[academy-api-platform-repository-decision-v1.0|D-606]] supersede any earlier open statements below only within their stated scopes. Other unresolved cases and implementation details remain open.

> **Working logical design, not DDL or implementation approval.** Builds on [[academy-cross-domain-contract-packs-approval-v1.0|D-562]] and authoritative sources. Record names/fields are candidate concepts; R means required for the stated record or state, C means conditional—not a database nullability decision. No tests have been executed.

**Source inputs:** [[academy-data-design-entitlement-payment-v1.5]], [[academy-build-contract-programme-clock-v0.1]], [[academy-fqp-start-and-credit-pathway-controlled-amendment-v1.0]].

| Candidate record | Minimum logical facts | Scope and integrity |
|---|---|---|
| Programme entitlement | entitlement_ref R; account_ref R; programme_ref R; programme_version_ref R; organisation_ref C; state R | Access is independently checked for account, programme, purpose and conditions; a verified payment or invitation alone is not a complete access decision. |
| Programme start evidence | entitlement_ref R; start_type R; start_instant C; source_evidence_ref C; eligibility_ref C | Direct AG anchors to evidenced actual purchase; sponsored AG to learner acceptance; bundled FDE and paid FQP to deliberate eligible start. No preview starts FDE. |
| Validity period | entitlement_ref R; start_instant R once started; expiry_instant R once determinable; anniversary_rule_ref R | One year = same date/time next year; Feb 29 maps to Feb 28 if non-leap. Maintain distinct AG/FDE/FQP clocks; timezone/display and exact programme-expiry inclusivity remain open. |
| Exceptional access extension | entitlement_ref R; requester_ref R; decision_actor_ref C; decision_ref C; outcome R | Exceptional extension requires Founder or Platform Super Admin case-by-case approval; it is not a prerequisite for normal removal credit. |

## Transaction, policy and lifecycle

Treat unverified direct purchase time as pending/review; do not insert a guessed start. For FDE eligibility verify full AG completion including formal requirements; certificate can be pending. FQP qualification and role assignment are independent of FQP entitlement. Candidate transaction must prevent duplicated start effects while keeping evidence for retries; exact event identity and correction policy require design.

## Candidate checks and decisions

Test direct vs sponsored AG, free preview vs deliberate FDE, certificate pending, FQP eligible start, Feb 29 anniversary and denied extension. Unexecuted. Open: trustworthy event capture, pre-start FQP removal credit expiry and display/edge semantics.

Apply the [[academy-build-postgres-ownership-enforcement-v0.1|cross-domain PostgreSQL ownership and enforcement draft]] and [[academy-build-policy-resource-boundary-matrix-v0.1|policy matrix]] with locked sources. Specific types, key design, SQL/RLS, physical isolation, deployment and release require separately approved design and verification.
