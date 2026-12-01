---
title: "Academy Source-to-Design Trace T01-17 — Learning preview and FDE eligibility"
version: "0.1"
status: draft
---

# T01-17 — Learning preview and FDE eligibility

**Controlled source:** [[academy-learning-experience-architecture-v1.2|Learning experience architecture]]; [[academy-fde-bundle-deliberate-start-controlled-amendment-v1.0|D-546]]. **Existing design evidence:** [[academy-learning-assessment-connected-design-v0.1|Learning integration]]. This is a scoped clause-to-design working trace, not an exhaustive audit or permission to implement. Later controlled decisions prevail.

## Interface and owning responsibility
`GetLesson` resolves a specific approved version, authenticated account, verified email, programme entitlement and lesson sequence. The first two AG and FDE lessons have written/prepared-audio preview for email-verified learners, without teaching persona.

## Permission and data boundary
Beyond FDE preview require independently verified full AG completion including formal requirements; certificate issuance pending is not itself absence of verified completion.

## Failure and recovery design
Unverified email, unapproved source, missing entitlement or unavailable policy returns no protected lesson/asset. A database record, link or retrieval hit is not permission.

## Verification example — unexecuted
An email-verified learner may access the eligible second FDE preview lesson without starting paid FDE; the third lesson cannot bypass the AG completion gate.

## Remaining dependencies
Asset enforcement, content-version transition and eligibility mechanism require selection and later verification.

The operation name is logical, not an approved API endpoint or physical schema. This trace narrows the specified design gap; it does not claim implementation, executed tests, legal compliance or final detailed-design approval.
