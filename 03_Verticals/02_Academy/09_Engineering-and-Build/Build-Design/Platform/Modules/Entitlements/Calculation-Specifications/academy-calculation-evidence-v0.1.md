---
title: "Academy Calculation Specification — Evidence, correction and reconciliation"
version: "0.1"
status: draft
---

# Evidence, correction and reconciliation

**Working calculation/operation specification.** Controlled sources: [[academy-transaction-boundaries-batch-v0.1]]; [[academy-record-contract-batch-v0.1]]. Later controlled amendments prevail. Examples are synthetic and unexecuted; this document does not settle marked open decisions, select technology, authorise implementation or define frontend interactions.

## Evidence structure
Each calculated outcome should reference the originating account/organisation scope, programme and applicable version/pathway, source event and source owner, authoritative event time when established, rule/weight version, authorised actor where relevant, calculation basis and outcome. Keep source evidence under its own protection; a reference or event does not authorise an unrelated reader. A communication dispatch intent is not delivered-message evidence and cannot reset a clock.

## Proposed discrepancy handling
A payment fact without a matching entitlement, accepted invitation without allocation/start evidence, removal without a corresponding determination or an apparently double-consumed fraction creates an actionable reconciliation case, not an automatic repair. An authorised reviewer examines minimum facts, rechecks source authority, current state and prior effects, and records either a bounded correction through the owning module or continued uncertainty. Distinguish original business event time from receipt, correction and reconciliation times. Do not rewrite previously recorded human review, bank/provider outcome or credit expiry to make systems appear consistent.

## Reviewable future evidence — unexecuted
For each case capture setup, source decision/version, synthetic fixture, actor/purpose, concurrency ordering or injected fault, expected state, actual state, evidence locations and reviewer. Verify direct database/worker privileged paths as well as API behavior after mechanisms are selected. No test plan result or trace reference is proof of a completed test. Retention, access to reconciliation, exact correction authority and evidence lifetime need further policy/legal/operational input.
