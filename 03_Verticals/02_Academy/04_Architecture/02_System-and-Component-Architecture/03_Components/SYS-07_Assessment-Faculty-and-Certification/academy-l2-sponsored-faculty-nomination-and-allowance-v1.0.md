---
title: "Academy Level 2 — Sponsored faculty nomination and allowance"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-sponsored-faculty-nomination-and-allowance-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-assessment-and-certification-architecture-v1.2]]", "[[academy-product-scope-and-first-release-boundary-v0.4]]", "[[academy-organisation-programme-entitlement-detailed-specification-v1.3]]", "[[academy-l2-faculty-qualification-and-assignment-v1.0]]", "[[academy-l2-complimentary-access-and-administrative-override-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-07_Assessment-Faculty-and-Certification/academy-l2-sponsored-faculty-nomination-and-allowance-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Sponsored faculty nomination and allowance

> **Founder-approved at stated scope (D-489).** Source-derived logical handoffs only; no implementation, processing, operational action or release is authorised.

## Source and identified Level 2 handoff

[[academy-assessment-and-certification-architecture-v1.2|Assessment Foundation]] §7 reserves qualification and assignment to Quintuple. [[academy-l2-faculty-qualification-and-assignment-v1.0|Faculty architecture]] states that nomination is not appointment, and [[academy-l2-complimentary-access-and-administrative-override-v1.0|complimentary access architecture]] covers generic grants; neither relates the eligible paid-seat allowance to nomination acceptance, access and later qualification. Approved [[academy-product-scope-and-first-release-boundary-v0.4|product scope]] §6 and [[academy-organisation-programme-entitlement-detailed-specification-v1.3|entitlement specification]] OE-18 and D-012/D-052 provide that source direction. This architecture does not appoint a person or award access.

## Logical transitions

| Stage | Responsibility and outcome | Constraint |
|---|---|---|
| Establish allowance | CMP-07 derives the applicable nominated-faculty allowance from the organisation's **total eligible paid learner seats**, including unassigned seats; CMP-03 scopes the action and CMP-04/26 shows appropriately authorised status. | Below 10 → 0; 10–24 → 1; 25–49 → 2; 50–74 → 3; 75–99 → 4; 100–124 → 5; one additional place at each subsequent 25-seat boundary. Complimentary faculty seats do not count as paid learner seats. Eligible-seat lifecycle, accounting and calculation mechanics remain open. |
| Nominate | An authorised organisation member nominates experienced staff for an applicable pathway; CMP-05/16 relate the request to the organisation, candidate and intended role. | Nomination itself is not acceptance, access, faculty/assessor appointment or qualification. Relevant exact organisation roles and privacy of candidate evidence follow their source permissions and approved policy. |
| Review and grant | Quintuple reviews the nomination and relevant selection/FQP pathway. Only after acceptance for the relevant pathway does the approved complimentary access direction cover AG, FDE and both FQPs; CMP-06 and CMP-03 independently check scope and access. | AG FQP study still requires verified full AG completion including formal requirements; the experienced-entry FDE FQP has its own practical pre-check. Access does not bypass programme gates, supervision, human qualification or later assignment. |
| Report status | SYS-03/10 provides authorised organisation representatives faculty allowance, nominations and high-level pathway status. | Share only approved fields within current role and organisation scope; no raw candidate work, private Tutor chats, learner evidence or faculty notes by default. Reporting does not appoint a reviewer or assessor. |
| Allowance reduces | If eligible paid-seat count decreases, refer to Quintuple for review before changing faculty access; record the supported decision and communicate appropriate status. | Do not automatically revoke active access or assignments solely from a recalculation. Reduction notice, eligible-seat lifecycle, expiry and handling active assignments remain open; independently enforce any authorised change. |
| Qualification and assignment | CMP-16 manages distinct training, evidence, human qualification, role approval and individual assignment; CMP-03 checks the actual work and scope. | The organisation cannot appoint Quintuple AG/FDE faculty or assessors. No self-assessment; supervised real-learner demonstrations require independently approved safeguards. |

## Candidate checks

Not executed: 9/10, 24/25 and later threshold boundaries; unassigned paid seats included, complimentary seats excluded; nomination without acceptance; accepted nomination without AG prerequisite; FDE FQP separate pre-check; allowance reduction reviewed before access change; sponsor cannot see raw evidence. Privacy, capacity and operational policy remain open.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived Level 2 boundary for Founder review; candidate checks remain unexecuted. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-489); open decisions and unexecuted checks remain. |
