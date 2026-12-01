---
title: "Academy Source-to-Design Trace T01-19 — Assessment activity and advance disclosure"
version: "0.1"
status: draft
---

# T01-19 — Assessment activity and advance disclosure

**Controlled source:** [[academy-assessment-and-certification-architecture-v1.2|Assessment architecture §3–4]]. **Existing design evidence:** [[academy-human-assessment-rules-v0.1|Assessment rules]]. This is a scoped clause-to-design working trace, not an exhaustive audit or permission to implement. Later controlled decisions prevail.

## Interface and owning responsibility
A designated Tutor-led session may count as formal evidence only when the learner is informed beforehand, the programme defines evidence and standards, an approved assessor is explicitly assigned, and a feedback/challenge route exists.

## Permission and data boundary
Assessment owner validates programme and assignment; AI cannot independently determine certification. Ordinary practice and private tutoring do not automatically become formal assessment.

## Failure and recovery design
Missing prior disclosure, unknown programme rule or absent required assignment prevents treating the session as formal evidence; do not retroactively label it formal by replay.

## Verification example — unexecuted
A practice interaction with no advance formal disclosure cannot later become formal assessment evidence just because a sponsor requests a result.

## Remaining dependencies
Exact activity disclosure, feedback/challenge operations, privacy basis and reviewer capacity require further design.

The operation name is logical, not an approved API endpoint or physical schema. This trace narrows the specified design gap; it does not claim implementation, executed tests, legal compliance or final detailed-design approval.
