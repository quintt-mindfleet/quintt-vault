---
title: "Academy Source-to-Design Trace T01-21 — Challenge, misconduct and fairness"
version: "0.1"
status: draft
---

# T01-21 — Challenge, misconduct and fairness

**Controlled source:** [[academy-assessment-and-certification-architecture-v1.2|Assessment architecture §8 fairness and integrity]]. **Existing design evidence:** [[academy-human-assessment-fairness-v0.1|Fairness design]]. This is a scoped clause-to-design working trace, not an exhaustive audit or permission to implement. Later controlled decisions prevail.

## Interface and owning responsibility
Create scoped records for feedback, learner challenge, accommodation request or specific misconduct concern; refer to authorised human and preserve relevant evidence/version. Provide opportunity to respond to misconduct concerns.

## Permission and data boundary
Use a different approved assessor for challenge where available; if unavailable escalate to authorised conflict-managed handling. Limit access to necessary case data.

## Failure and recovery design
AI suspicion alone cannot impose penalty, interruption is not automatic failure, and an unavailable alternate reviewer must not be portrayed as independence.

## Verification example — unexecuted
A model flags misconduct and the learner disputes it: no automatic penalty; a human considers the specific evidence and learner response.

## Remaining dependencies
Solo-Founder fallback, actual review capacity, policy deadlines/attempts and qualified legal/accessibility input remain open.

The operation name is logical, not an approved API endpoint or physical schema. This trace narrows the specified design gap; it does not claim implementation, executed tests, legal compliance or final detailed-design approval.
