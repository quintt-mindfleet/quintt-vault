---
title: "Academy Source-to-Design Trace T01-08 — Denied persona request and Founder review"
version: "0.1"
status: draft
---

# T01-08 — Denied persona request and Founder review

**Controlled source:** [[academy-corpus-and-persona-knowledge-boundary-v1.2|Corpus v1.2 §2 denied requests and Masterpod]]. **Existing design evidence:** [[academy-integration-denial-oversight-v0.1|Oversight integration]]. This is a scoped clause-to-design working trace, not an exhaustive audit or permission to implement. Later controlled decisions prevail.

## Interface and owning responsibility
`RecordPersonaDenial` preserves each actual denial with actor, request/purpose, scoped references and a safe reason category; route minimised evidence via Nex/Masterpod for Founder decision. Related retries may group for presentation while retaining each event.

## Permission and data boundary
The denied action stays blocked; Founder review is request-specific, and any later action separately rechecks learner approval, privacy, organisation, tool and execution authority.

## Failure and recovery design
Review delivery failure retains a pending queue/escalation; user withdrawal stops underlying action as required but does not erase the required denial review.

## Verification example — unexecuted
Three related denied retries and one unrelated request result in four attributable records and distinguishable review groups; none executes automatically.

## Remaining dependencies
Queue capacity, emergency routing, retention and lawful processing require operational/legal review.

The operation name is logical, not an approved API endpoint or physical schema. This trace narrows the specified design gap; it does not claim implementation, executed tests, legal compliance or final detailed-design approval.
