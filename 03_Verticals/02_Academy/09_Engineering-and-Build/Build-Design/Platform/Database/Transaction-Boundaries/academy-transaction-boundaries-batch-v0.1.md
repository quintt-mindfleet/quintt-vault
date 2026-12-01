---
title: "Academy — Logical Transaction Boundaries Batch"
version: "0.1"
status: draft
---

# Logical transaction and recovery boundaries — eight drafts

Following [[academy-cross-domain-walkthrough-batch-approval-v1.0|D-571]], these designs, approved at working scope under [[academy-transaction-boundaries-batch-approval-v1.0|D-572]], turn selected walkthroughs into logical invariants, candidate local commit boundaries, concurrency and recovery considerations. They do not select schema, SQL, isolation level, queue, provider or infrastructure and are not permission to implement. Existing decisions remain authoritative.

| Design | Provisional tasks |
|---|---|
| [[academy-transaction-invitation-seat-v0.1|Invitation acceptance and seat contention]] | DT-05, DT-07, DT-08 |
| [[academy-transaction-payment-reconcile-v0.1|Payment evidence and reconciliation]] | DT-06, DT-07, DT-16 |
| [[academy-transaction-programme-start-v0.1|Programme clock start and source evidence]] | DT-07, DT-10, DT-19 |
| [[academy-transaction-removal-credit-v0.1|Removal calculation and credit redemption]] | DT-05, DT-10, DT-11 |
| [[academy-transaction-content-publication-v0.1|Content publication and withdrawal propagation]] | DT-09, DT-10, DT-12 |
| [[academy-transaction-persona-denial-v0.1|Persona request denial and human review]] | DT-03, DT-04, DT-12, DT-15 |
| [[academy-transaction-assessment-decision-v0.1|Submission, human decision and certificate]] | DT-13, DT-14 |
| [[academy-transaction-dispatch-recovery-v0.1|Communication intent, remote dispatch and recovery]] | DT-06, DT-08, DT-15, DT-16 |

These are selected high-risk transitions, not exhaustive atomic coverage. They do not change the [[academy-tech-pmo-authoring-and-delivery-register-v0.1|single provisional task sequence]]. All candidate checks remain unexecuted; Founder approval of the completed Tech PMO precedes development and release is separately decided.

**Further working detail:** [[academy-commit-boundary-specifications-batch-v0.1|25 commit boundary specifications]] are approved at working scope (D-633) and detail local cuts, independent effects, guards, races and recovery; no SQL, isolation level or execution is approved.
