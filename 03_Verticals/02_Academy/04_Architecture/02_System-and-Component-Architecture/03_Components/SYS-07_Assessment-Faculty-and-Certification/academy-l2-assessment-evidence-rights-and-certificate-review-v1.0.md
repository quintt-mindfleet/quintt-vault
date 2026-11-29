---
title: "Academy Level 2 — Assessment evidence rights and certificate review"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-assessment-evidence-rights-and-certificate-review-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, chropod, ethicspod, pmopod]
related: ["[[academy-assessment-and-certification-architecture-v1.2]]", "[[academy-authorization-architecture-v1.2]]", "[[academy-l2-formal-assessment-and-certification-v1.0]]", "[[academy-l2-teaching-assessment-and-entitlement-authorisation-v1.0]]", "[[academy-l2-reviewed-learning-session-evidence-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-07_Assessment-Faculty-and-Certification/academy-l2-assessment-evidence-rights-and-certificate-review-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Assessment evidence rights and certificate review

> **Founder-approved at stated scope (D-477).** Adds source-derived logical detail without amending locked sources or authorising data access, implementation or release. Candidate checks are not test results.

## Source and identified detail

[[academy-assessment-and-certification-architecture-v1.2|Assessment and Certification]] §§8–9 requires retained decision evidence, a route for learners to obtain a copy of their submitted work, and minimum-disclosure certificate verification. The approved [[academy-l2-formal-assessment-and-certification-v1.0|formal assessment architecture]] covers decisions, challenge and issuance but does not explicitly describe those two retrieval boundaries or the post-certificate review handoff. This draft adds logical detail to CMP-15/17, using [[academy-authorization-architecture-v1.2|Authorization]] §§4.4–4.5 and existing scoped enforcement. It creates no legal rights policy, certificate authority, schema or operating service.

## Logical responsibilities

| Interaction | Inputs → responsibility → result | Boundary |
|---|---|---|
| Preserve decision basis | CMP-15 associates relevant submitted evidence, applicable programme/standard version, authorised human outcome and reasons, and relevant challenge/correction records. | Minimum evidence, lawful basis, retention/deletion, identity verification and access remain open. AI brief or score is not a replacement for the underlying evidence or human decision. Private ordinary Tutor chats do not automatically become evidence. |
| Obtain own submitted work | A learner requests a copy → CMP-03 checks identity, own account, purpose and applicable permissions → CMP-15 provides the authorised copy through a separately defined secure process. | Subject to privacy, security and third-party rights. Protected answer keys, private assessor notes, others' data and confidential third-party material are not automatically included. Delivery mechanism, response times and specific rights require policy/legal review. |
| Challenge or correction | Learner receives outcome, meaningful reasons, improvement guidance and applicable challenge/reassessment route → authorised human reviews relevant evidence and records decision and basis. | A different approved assessor should review a challenge where available; otherwise escalate to a conflict-managed process. Do not assume a second assessor exists, promise a particular outcome, universal attempts, deadline or fee. Retain original evidence and decision with controlled correction records. |
| Accommodation or suspected misconduct | Route an individual accommodation request or a misconduct concern to appropriately authorised human review with minimum necessary context; allow the learner to respond to a misconduct concern. | Preserve essential standards. A flag does not prove misconduct or trigger automatic penalty; no particular accommodation outcome or automated detection capability is assumed. The detailed process, privacy and legal review are open. |
| Verify earned certificate | CMP-17 offers a separately authorised verification route confirming only necessary certificate details with learner control or an appropriately scoped link. | Verification must not expose underlying organisation records, raw answers or private notes. Fields, link mechanism, identity proof, validity, legal basis and authority remain undecided. |
| Significant error after issuance | Refer a credible error to an authorised human → retain reason and review outcome → correct or revoke where justified through the separately authorised process and notify learner appropriately. | No automatic revocation merely from a flag; issuer, correction/revocation authority, notice, challenge and exact workflow remain open. |
| Sponsorship ends or entitlement expires | Preserve an independently retainable earned B2B certificate without retaining sponsored-record access; a valid pre-expiry submission may be reviewed and communicated later. | Secure delivery/identity verification without an organisation email remains open. Post-expiry review does not automatically extend general course access, a submission deadline or reassessment rights. |

## Dependencies and candidate checks

SYS-01 applies exact roles, scope and assignment; SYS-07 protects the evidence and certificate; SYS-08 routes human support; SYS-09 records minimised decisions and controlled corrections; SYS-10 provides independently authorised notices. Candidate checks, **not executed**: learner retrieves own submission without answer key or third-party data; another organisation is denied; conflict-managed challenge; no automatic misconduct penalty; verification discloses only approved necessary fields; post-issuance flag does not auto-revoke; certificate retained after B2B departure without account access. Human capacity, procedural fairness, legal review, technical controls and review evidence remain open.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived Level 2 boundaries; open decisions and candidate checks remain. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-477); open decisions and unexecuted checks remain. |
