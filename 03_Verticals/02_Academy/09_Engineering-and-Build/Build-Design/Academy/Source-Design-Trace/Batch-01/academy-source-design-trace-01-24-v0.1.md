---
title: "Academy Source-to-Design Trace T01-24 — Withdraw source, derived data and restore"
version: "0.1"
status: draft
---

# T01-24 — Withdraw source, derived data and restore

**Controlled source:** [[academy-corpus-and-persona-knowledge-boundary-v1.2|Corpus v1.2 §2 corrections and withdrawals]]; [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0|L2 retrieval lifecycle]]. **Existing design evidence:** [[academy-retrieval-design-propagation-v0.1|Withdrawal and recovery]]. This is a scoped clause-to-design working trace, not an exhaustive audit or permission to implement. Later controlled decisions prevail.

## Interface and owning responsibility
Source owner records an authorised version withdrawal, blocks affected use through current source/permission checks, then tracks propagation to derived fragments, caches, indexes and approved external destinations. Restore starts quarantined and reconciles current source status before activation.

## Permission and data boundary
Withdrawal and lifecycle controls are scoped to the authorised source and purpose; data owner, privacy and retention/hold policy control disposal.

## Failure and recovery design
An unavailable source-status check cannot be treated as permission; deletion of a primary record is not proof of deletion from backups or provider copies, and already disclosed data cannot be recalled.

## Verification example — unexecuted
Withdraw a lesson while an old index still returns it, then restore an earlier backup: neither stale result becomes available for new protected use.

## Remaining dependencies
Deletion time, legal hold/retention, provider guarantees, recovery targets and ownership remain to be decided.

The operation name is logical, not an approved API endpoint or physical schema. This trace narrows the specified design gap; it does not claim implementation, executed tests, legal compliance or final detailed-design approval.
