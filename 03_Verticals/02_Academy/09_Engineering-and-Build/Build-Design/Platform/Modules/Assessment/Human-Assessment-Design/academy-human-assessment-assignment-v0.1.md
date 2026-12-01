---
title: "Academy Human Assessment — Reviewer assignment and protected evidence access"
version: "0.1"
status: draft
---

# Reviewer assignment and protected evidence access

**Working design, not implementation or release authority.** [[academy-assessment-and-certification-architecture-v1.2|Locked assessment architecture]], [[ag-assessment-complete-content-proposal-v0.1|AG standard]], [[fde-independent-human-decision-standards-v1.0|FDE human standard]] and later decisions prevail. This design proposes operations and evidence, not new assessment rules, privileged access, physical schema, a chosen tool, legal compliance or finished detailed design. Scenarios are synthetic and unexecuted.

## Assignment operation
An authorised assignment actor proposes a specific approved human assessor for a specific learner, programme, assessment, evidence version and purpose. The Assessment owner verifies current role/qualification and any programme requirements, independence and relevant conflict rules. Record the assigning actor, reviewer, scope, evidence versions, standard and actual assignment state; operational qualifications, FQP enrolment and automatic role templates do not by themselves assign the person to this work. Quintuple assigns the assessor, not the sponsor.

A reviewer cannot assess their own work or proceed despite an unresolved conflict. Where an eligibility or independence fact is unknown, hold or escalate; do not declare a human independent solely because a role label matches. Exact conflict criteria, evidence and authorised solo-Founder fallback remain open. Assignment access is limited to relevant material, with independent checks at database, file, tool and any persona handoff; a sponsor, manager or other reviewer cannot inherit access through relationship alone.

## Lifecycle and race handling
`Assign` uses an operation identity and the current assessment/evidence scope; concurrent changes or superseded versions require a current check. `AccessEvidence` checks current assignment, purpose and source/file permissions at the relevant boundary. `RevokeOrReassign` records a reason category and effective authority; it does not silently delete the historical reviewer decision or evidence. A revocation must prevent later protected use where enforceable, but cannot recall content already downloaded. If the reviewer or evidence is unavailable, preserve a pending/exception state and route to an authorised human; no AI verdict or automatic learner failure.

A challenge should use a different approved assessor where available; when not, escalate for conflict-managed handling under authorised procedure without pretending another independent person exists. Assignment and appeal rules, capacity, time window and exact access revocation mechanism remain open.

**Unexecuted probes:** reviewer attempts another organisation's evidence; assignment withdrawn before decision; assessor reviews own work; evidence changes during review; original assessor is only available challenge reviewer. No protected evidence is exposed based only on possession of an object reference.
