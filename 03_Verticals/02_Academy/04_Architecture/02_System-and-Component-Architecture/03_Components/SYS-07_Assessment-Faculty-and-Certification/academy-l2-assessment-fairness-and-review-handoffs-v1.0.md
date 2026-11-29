---
title: "Academy Level 2 — Assessment fairness and review handoffs"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-assessment-fairness-and-review-handoffs-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-assessment-and-certification-architecture-v1.2]]", "[[academy-learning-experience-architecture-v1.2]]", "[[academy-authorization-architecture-v1.2]]", "[[academy-l2-formal-assessment-and-certification-v1.0]]", "[[academy-l2-assessment-evidence-rights-and-certificate-review-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-07_Assessment-Faculty-and-Certification/academy-l2-assessment-fairness-and-review-handoffs-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Assessment fairness and review handoffs

> **Founder-approved at stated scope (D-479).** Adds source-derived logical lifecycle and handoff details to existing components; does not amend locked sources, settle open decisions or authorise implementation. Candidate checks are not test results.

## Source and identified detail

[[academy-assessment-and-certification-architecture-v1.2|Assessment and Certification]] §§7–9 sets safeguards for assignment, accommodations, feedback, challenge, interruptions and suspected misconduct. The approved [[academy-l2-formal-assessment-and-certification-v1.0|formal assessment]] architecture describes the principal evidence-to-outcome path; this draft details the **separate review handoffs and failure outcomes** for CMP-15/16/17 and human oversight. It does not alter approved programme standards or select a challenge policy.

## Human-controlled paths

| Trigger | Logical response | Boundary |
|---|---|---|
| Assign formal assessment | CMP-16 establishes a Quintuple-approved assessor, explicitly assigned work and applicable standard/version; CMP-03 checks current authority, relationship and conflict before CMP-15 exposes relevant evidence. | Faculty role alone is not an assessor grant, and no one may assess their own submission. Organisations cannot appoint AG/FDE assessors. Capacity and additional conflict rules remain open. |
| Evidence insufficient or interrupted | Preserve usable evidence where possible; an authorised human can record pending or unable-to-assess and identify what is missing, or arrange fair continuation/rescheduling under programme rules. | Technical interruption is not automatic failure; do not manufacture a pass, a recovered recording or a live demonstration. FDE requires reviewable evidence of at least one actual relevant run/test, not mandatory live demo. |
| Assessment decision and feedback | Assigned approved human assesses relevant evidence under the programme's approved standards. CMP-15 relates outcome, meaningful reasons and applicable evidence; communicate relevant guidance and available challenge/reassessment route. | AI feedback and 0–4 FDE technical audit ratings are advisory, not independent certification or an automatic average. A material gap receives meaningful feedback and opportunity to improve under programme rules. |
| Learner challenges outcome | Route the request and minimum relevant evidence to an authorised human reviewer; a different approved assessor should review where available, otherwise use escalated conflict-managed review. Record original decision and any controlled correction. | Do not assume another assessor exists or decide the solo-Founder fallback here. Attempts, fees, deadlines, reviewer authority and precise procedure remain open. No automatic pass. |
| Accommodation request | Refer request to authorised Quintuple review with minimum necessary sensitive context; record supported decision and explain relevant next step. | Preserve essential programme standards; do not promise an accommodation outcome. Accessibility, privacy, decision process and qualified legal review are open. |
| Suspected misconduct or improper assistance | Route a concern and relevant evidence for authorised human review; give learner an opportunity to respond and handle according to approved programme process. | A flag is not a finding or automatic penalty. Do not assume automated detection or disclose protected answer keys or unrelated private chats. |
| Valid submission before entitlement expiry | Preserve eligibility and relevant evidence for authorised review and communication after expiry where applicable. | Does not automatically extend general course access, submission deadlines or reassessment. Exact validity, cutoff and secure communication remain open. |
| Outcome / credential error | Human review evaluates whether correction or revocation is justified; CMP-17 acts only under a separately authorised process, records reason and provides appropriate learner notice. | A flag alone does not revoke; issuer and post-issuance challenge/notice procedure remain open. Learner's earned B2B certificate must be independently retainable without organisation-record access. |

## Dependencies and unexecuted verification

SYS-01 enforces scope and assignment; SYS-05/06 separate approved teaching, ordinary practice and disclosed sessions; SYS-07 governs assessment; SYS-08 provides human support; SYS-09 maintains minimised trace; SYS-10 sends permitted status notices. Candidate checks, **not executed**: self-assessment denial, unassigned faculty, interrupted review without failure, unable-to-assess, challenge where no second assessor is available, accommodation request privacy, misconduct flag with learner response, valid timely submission and controlled certificate correction. Review evidence, legal/retention policy and human capacity remain open.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted Level 2 lifecycle architecture from approved foundational sources; decisions and proposed checks remain open. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-479); open decisions and unexecuted checks remain. |
