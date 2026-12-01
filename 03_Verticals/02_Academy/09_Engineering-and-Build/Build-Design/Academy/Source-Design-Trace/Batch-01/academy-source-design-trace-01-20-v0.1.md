---
title: "Academy Source-to-Design Trace T01-20 — FDE evidence and independent decision"
version: "0.1"
status: draft
---

# T01-20 — FDE evidence and independent decision

**Controlled source:** [[fde-independent-human-decision-standards-v1.0|D-526 FDE human decision standard §1 and §3 FC1–FC8]]. **Existing design evidence:** [[academy-human-assessment-decision-v0.1|Human decision contract]]. This is a scoped clause-to-design working trace, not an exhaustive audit or permission to implement. Later controlled decisions prevail.

## Interface and owning responsibility
Assigned approved human reviews the project ZIP and recorded Professional Review together against FC1–FC8 and considers evidence of an actual relevant run/test; record exact evidence/standard versions and human rationale.

## Permission and data boundary
Access is scoped to the assigned human and relevant evidence. AI audit ratings are advisory; a run or failed run alone does not decide the outcome.

## Failure and recovery design
Missing required evidence or human authority stays pending/unable-to-assess; no automatic average, unsupported pass or mandatory live demonstration.

## Verification example — unexecuted
ZIP and recording with no actual relevant run/test cannot support a completed FDE formal decision; a failed run is reviewed by the human rather than auto-failed.

## Remaining dependencies
Safe run environment, submission validity, reviewer capacity and evidence retention remain open.

The operation name is logical, not an approved API endpoint or physical schema. This trace narrows the specified design gap; it does not claim implementation, executed tests, legal compliance or final detailed-design approval.
