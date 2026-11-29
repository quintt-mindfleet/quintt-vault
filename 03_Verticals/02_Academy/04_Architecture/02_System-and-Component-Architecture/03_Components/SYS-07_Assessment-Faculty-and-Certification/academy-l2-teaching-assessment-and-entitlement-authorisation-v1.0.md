---
title: "Academy Level 2 — Teaching, assessment and entitlement authorisation"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-teaching-assessment-and-entitlement-authorisation-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-authorization-architecture-v1.2]]", "[[academy-l2-scoped-authorisation-boundaries-v1.0]]", "[[academy-l2-formal-assessment-and-certification-v1.0]]", "[[academy-l2-organisation-seats-and-entitlements-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-07_Assessment-Faculty-and-Certification/academy-l2-teaching-assessment-and-entitlement-authorisation-v1.0.md"
tags: [academy, architecture, level-2, authorisation, locked]
---

# Teaching, assessment and entitlement authorisation

> **Founder-approved at stated scope (D-474).** Source-derived logical architecture only; existing approved permissions and locked sources remain authoritative. No implementation, tested enforcement or new approval is implied.

## Source and purpose

[[academy-authorization-architecture-v1.2|Authorization]] §§4.5–4.6 gives the authoritative teaching/assessment and entitlement matrices. The approved Level 2 assessment and entitlement documents explain workflows but do not map every action in these two tables to the logical access boundary. This draft adds the action-level design, without granting permissions or replacing the source's role cells. For every action CMP-03 must read the exact source row, conditions, separately held role, assignment and current account scope. A listed component is a proposed logical handler, not a grant or deployment decision.

## Teaching, assessment and certificates (§4.5)

| Source action | Action boundary and result |
|---|---|
| Access learning as a learner | CMP-03 checks a distinct learner grant and current programme entitlement; FA or AS status alone is not learner access. CMP-10 delivers only authorised content. |
| View teaching content and cohort roster | CMP-03 checks assigned faculty work; CMP-05/09 return only necessary roster and content. The source row does not grant this to assessor or learner through their roles. |
| Respond to learner escalation | CMP-13/CMP-18 transfer only approved escalation context to assigned faculty; CMP-03 checks recipient and purpose independently. |
| Submit learner assessment | CMP-15 accepts a learner's own work under programme rules. A faculty member or assessor who is also a learner needs the separate learner grant. |
| View submission and assess Applied Project / Professional Review | CMP-15 checks specifically assigned approved assessor authority and the applicable work. Faculty needs a separate approved assessor grant and assignment; learner has own access as stated in the source. |
| Record assessment outcome | CMP-15 requires the authorised assigned human and approved rubric; faculty only under the separate conditions in the source. Learner is not authorised to record the outcome. Preserve evidence and reason. |
| Assess own submission | Deny even if the person holds several roles; route conflict for authorised reassignment/review. |
| Correct assessment outcome | CMP-15 applies conditional authorised assessor correction or appeal, preserving original evidence. Faculty and learner are not granted correction by the source row. Detailed procedure remains open. |
| Issue or revoke certificate | CMP-17 checks a separately authorised Quintuple process, prior human assessment and all requirements. FA, AS and learner roles alone have no issuance/revocation grant. Human review, reason and notice govern correction/revocation; actual issuer and procedures remain open. |
| View/retain earned certificate | CMP-17 permits learner's own earned certificate and otherwise only a separately authorised role under the source conditions. A B2B learner can retain an earned certificate independently after departure; delivery/identity verification remain open. |

## Entitlements, payment and seats (§4.6)

| Source action | Action boundary and result |
|---|---|
| Access preview | CMP-03/10 check eligible verified learner and permitted preview; an administrative role is not a learner entitlement. First two AG/FDE lessons are text and prepared audio without teaching Tutor. |
| Start B2C purchase | CMP-22 initiates an authorised learner's own individual purchase; initiating does not confirm payment or activate access. |
| Activate paid access | CMP-06 requires trusted payment event or controlled reconciliation and authorised action under the source role cells. Client claims and purchase initiation alone do not establish entitlement. |
| Allocate available seat and entitlements | CMP-05/07 check organisation, current authority/delegation, available allocation and valid programme entitlement or credit. Platform staff require controlled authority. Allocation does not appoint a faculty member or merge accounts. |
| Accept sponsored invitation | CMP-05 checks recipient, valid reservation and separate B2B account/email; an individual's own acceptance does not transfer B2C history. |
| Grant complimentary access | CMP-06 checks source-role authority, delegated policy limits, programme, reason and validity. A complimentary grant is not a self-issued role or permanent entitlement tier. |
| Grant administrative override | CMP-03/06 apply separately authorised scope, reason, time limit and audit under source cells; no self-grant or blanket access. |
| Suspend/revoke programme access | CMP-06 distinguishes authorised platform action from organisation seat withdrawal; current scope and source role cells govern. Suspension is not formal removal and alone creates no credit. |
| Restore suspended access | CMP-06 checks authorised organisation owner/admin or Quintuple controlled support, within scope and with recorded action. Original validity is not automatically paused or extended. |
| View own entitlement status | CMP-06 returns relevant programme/access status to the learner under own scope, without granting another account's status. |

## Dependencies and unexecuted checks

SYS-01 independently enforces role and relationship; SYS-03/04 manage sponsored invitation, entitlement and credit; SYS-07 governs assessment and certificates; SYS-09 records minimised decision evidence; SYS-10 verifies payment. Candidate checks, **not executed**: faculty without separate assessor grant, assessor reviewing own work, learner recording an outcome, certificate issuance by a faculty role alone, fake payment activation, delegated coordinator allocating outside scope, suspension versus removal and restore without extended expiry. Detailed certificate issuer, payment/reconciliation mechanism, exceptions and retention remain open. Exact source role cells control; no exhaustive downstream equivalence is claimed.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted Level 2 action boundaries from the approved authorisation matrix; proposed checks remain unexecuted. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-474); open decisions and unexecuted checks remain. |
