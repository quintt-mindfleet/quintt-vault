---
title: "Academy Level 2 — Self-funded faculty entry and bundle boundary"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-self-funded-faculty-entry-and-bundle-boundary-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-programme-and-content-architecture-v1.3]]", "[[academy-product-scope-and-first-release-boundary-v0.4]]", "[[academy-organisation-programme-entitlement-detailed-specification-v1.3]]", "[[academy-l2-ag-completion-and-fde-study-gates-v1.0]]", "[[academy-l2-faculty-qualification-and-assignment-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-07_Assessment-Faculty-and-Certification/academy-l2-self-funded-faculty-entry-and-bundle-boundary-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Self-funded faculty entry and bundle boundary

> **Founder-approved at stated scope (D-489).** Source-derived logical handoffs only; no implementation, processing, operational action or release is authorised.

## Source and identified Level 2 handoff

[[academy-programme-and-content-architecture-v1.3|Programme Foundation]] §2 distinguishes the verified AG completion gate for AG FQP study from the separate FDE FQP experienced-entry route. [[academy-l2-ag-completion-and-fde-study-gates-v1.0|Programme-gate architecture]] gives study prerequisites and [[academy-l2-faculty-qualification-and-assignment-v1.0|faculty architecture]] separates qualification and assignment, but neither connects a self-funded faculty applicant's pre-payment pathway and possible bundle purchase to those independent gates. Approved [[academy-product-scope-and-first-release-boundary-v0.4|product scope]] §6 and [[academy-organisation-programme-entitlement-detailed-specification-v1.3|entitlement specification]] OE-19 provide that direction. No price, discount, selection result or live admission is authorised.

## Entry and access path

| Stage | Logical responsibility | Boundary |
|---|---|---|
| Identify applicant and pathway | SYS-07/04 identify the actual applicant's account, requested AG or FDE faculty pathway, relevant eligibility and required verification, with SYS-01 controlling access. | Self-funded faculty entry is not a learner's FDE purchase. Account, application, fee, study, qualification and assignment are distinct. Suitable evidence and applicable privacy and legal handling require review. |
| Review before self-funded payment | Quintuple confirms applicable pathway eligibility and any claimed experience category using suitable evidence before payment. | Regular applicants may receive a discounted bundle rate; a verified certified or practising teacher with at least seven years' teaching experience, regardless of discipline, may receive a higher discount. No prescribed single certificate, guaranteed discount, percentage or price is selected. Experience does not confer qualification. |
| AG bundle or completed-AG route | SYS-07 may provisionally accept a candidate to purchase the AG + AG FQP bundle before AG completion; an AG FQP-only route for someone who has completed AG may be considered. SYS-10/04 treat confirmed payment and applicable entitlement separately. | Provisional acceptance or purchase does not permit AG FQP study until verified full AG completion including formal requirements; certificate issuance may be pending. No external credential substitute or automatic faculty appointment is introduced. Exact FQP-only commercial terms and verification mechanics remain open. |
| FDE experienced-entry route | Apply the approved FDE FQP application, questionnaire and fictional practical pre-check under SYS-07, independent of the AG learner-bundle gate. | Experienced technical entrants need not complete or purchase FDE for this route; teaching experience or a discount does not replace technical selection or FQP qualification. Recommendation to study FDE is not a mandatory prerequisite. |
| Progress to work | After separately approved study and evidence, Quintuple evaluates role-specific qualification, safeguards, conflicts and individual assignment before protected learner work. | A paid bundle, provisional admission or favourable experience category does not grant a role or real-learner access. Human assessment, supervision and assignment remain independently governed. |
| Uncertain payment or evidence | Route unresolved proof, payment or eligibility to authorised human review; convey supported status without inventing an approval. | Failed required permission/trace blocks affected protected work. No automatic charge, refund, rejection or response-time promise; relevant support and payment controls apply. |

## Candidate checks

Not executed: bundle payment before AG completion but no FQP study; fully completed AG with certificate pending; unverified seven-year claim; teaching experience in a different discipline; FDE FQP experienced route without FDE purchase; provisional acceptance without role; missing trace or uncertain payment. Prices, discount rules, evidence, qualified review and release remain open.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived Level 2 boundary for Founder review; candidate checks remain unexecuted. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-489); open decisions and unexecuted checks remain. |
