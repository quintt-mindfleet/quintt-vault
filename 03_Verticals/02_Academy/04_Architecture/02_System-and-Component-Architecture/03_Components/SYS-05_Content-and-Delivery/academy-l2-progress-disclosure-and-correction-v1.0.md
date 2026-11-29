---
title: "Academy Level 2 — Progress disclosure, correction and credit handoff"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-progress-disclosure-and-correction-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-authorization-architecture-v1.2]]", "[[academy-assessment-and-certification-architecture-v1.2]]", "[[academy-l2-sponsored-seat-reservation-and-credit-v1.0]]", "[[academy-l2-platform-administration-and-sensitive-access-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-05_Content-and-Delivery/academy-l2-progress-disclosure-and-correction-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Progress disclosure, correction and credit handoff

> **Founder-approved at stated scope (D-483).** This is source-derived logical architecture, not an implementation or approval of open choices.

## Source-derived gap and scope

[[academy-authorization-architecture-v1.2|Authorization]] §§4.2, 4.4 and 5 and [[academy-assessment-and-certification-architecture-v1.2|Assessment]] §6 require a pre-purchase weighting breakdown, evidence-based progress correction and credit calculation. [[academy-l2-sponsored-seat-reservation-and-credit-v1.0|Seat and credit lifecycle]] describes credit bands; [[academy-l2-platform-administration-and-sensitive-access-v1.0|platform authorisation]] identifies correction authority. Neither connects the buyer's weighting disclosure, recorded learning progress, human correction and removal-credit handoff as one logical path. This draft fills that integration detail in existing components; it creates no scoring rule or entitlement.

## Logical architecture

| Stage | Responsibility and handoff | Limits |
|---|---|---|
| Prepare disclosed structure | CMP-09 relates the programme/version, lesson or module descriptions and approved paid-content weights; CMP-26 makes programme weighting and a clear module- or lesson-level breakdown available to verified learners and buyers before purchase. | Weights must be set before seat sale; exact weights, detail and presentation are open. Programme information requires email verification; metadata does not authorise lesson access. Do not expose unpublished plans or prices. |
| Record learning progress | CMP-10 relates the learner's recorded progress to the applicable account, programme and version; CMP-03 checks the requesting actor and purpose before CMP-26 exposes status. | Progress is not mastery, assessment outcome or certification. The approved programme determines what counts; do not treat opening a page, playing audio or Continue as formal assessment. B2C and B2B account histories are not merged. |
| Correct disputed progress | Route an evidence-backed correction request to specifically authorised Quintuple personnel. CMP-03 applies the exact [[academy-authorization-architecture-v1.2|source role cells]]; CMP-10 records the corrected result and CMP-20 records the reason and appropriate evidence. | Learners and organisations cannot directly change completion by default. Founder role alone is not a grant under the source progress-correction row. Avoid exposing private answers or notes in correction notices. Scope and retention require review. |
| Removal and credit | When an authorised formal B2B programme removal occurs, CMP-07 uses the applicable paid-content weighting and recorded completion for that programme to determine the approved credit band. Show the organisation programme, progress band and credit returned. | At ≤20% one full programme credit, >20–50% half, >50% none; two halves combine only in the same programme. No B2B credit follows from B2C progress. Suspension alone is not removal. Correction is not itself a refund or an automatically authorised retrospective credit adjustment. |
| Uncertain or conflicting progress | If eligible evidence or applicable weighting is missing or inconsistent, present uncertainty and route to an authorised human for investigation. | Do not fabricate a percentage, band or financial outcome; applicable remedy, retroactive effects, concurrency, version transitions and financial terms remain open. Keep other independently authorised work available. |

## Dependencies and verification

CMP-03 independently enforces action and account/organisation scope; CMP-09/10/26 govern teaching data and display; CMP-07 calculates eligible programme credit; CMP-20 protects minimised trace. Required permission or trace failure blocks the affected protected operation absent an approved safe alternative. Candidate checks, **not executed**: verified buyer sees approved weighting but not paid lessons; distinct B2C/B2B progress; unauthorised correction denied; correction with reason/evidence; 20% and 50% boundaries; suspension is not removal; unknown weight yields no invented credit. Weight values, display granularity, correction procedure, appeal and legal retention remain open. No database, production or release action is authorised.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived Level 2 boundary for review; checks remain unexecuted. |
| v1.0 | 2026-11-23 | Founder approved at stated scope (D-483); open decisions and unexecuted checks remain. |
