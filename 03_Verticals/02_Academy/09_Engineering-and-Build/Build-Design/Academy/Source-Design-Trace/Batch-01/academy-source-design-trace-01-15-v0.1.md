---
title: "Academy Source-to-Design Trace T01-15 — Sponsored pre-start credit exception"
version: "0.1"
status: draft
---

# T01-15 — Sponsored pre-start credit exception

**Controlled source:** [[academy-prestart-sponsored-credit-decision-v1.0|D-604 sponsored pre-start exception]]. **Existing design evidence:** [[academy-calculation-removal-v0.1|Removal calculation]]. This is a scoped clause-to-design working trace, not an exhaustive audit or permission to implement. Later controlled decisions prevail.

## Interface and owning responsibility
For a paid sponsored FDE bundle programme or paid sponsored FQP formally removed before that programme starts, with no paid unit completed, create full same-programme credit expiring one year after formal removal; preserve same FQP and original pathway.

## Permission and data boundary
Entitlements checks sponsorship, paid offer, no-start/no-paid-unit evidence and removal authority; the exception does not apply by assumption to direct purchase, complimentary FQP or suspension.

## Failure and recovery design
Never fabricate an original programme start/expiry or grant an indefinite credit; conflicting evidence is reviewed and duplicate removal cannot duplicate the result.

## Verification example — unexecuted
An eligible FQP faculty-only sponsored learner formally removed before start with zero paid units receives same-FQP faculty-only full credit; a suspended learner does not.

## Remaining dependencies
Exact calendar/leap handling of this specific new duration, paid offer/terms and reliable removal evidence remain unresolved; do not apply a programme-year calendar without a controlled decision.

The operation name is logical, not an approved API endpoint or physical schema. This trace narrows the specified design gap; it does not claim implementation, executed tests, legal compliance or final detailed-design approval.
