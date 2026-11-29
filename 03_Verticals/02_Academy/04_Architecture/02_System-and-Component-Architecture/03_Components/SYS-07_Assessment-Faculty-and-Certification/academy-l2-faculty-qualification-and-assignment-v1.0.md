---
title: "Academy Level 2 — Faculty qualification and assignment"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-faculty-qualification-and-assignment-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-assessment-and-certification-architecture-v1.2]]", "[[academy-operating-architecture-v1.1]]", "[[academy-programme-and-content-architecture-v1.3]]", "[[academy-sys-07-assessment-faculty-architecture-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-07_Assessment-Faculty-and-Certification/academy-l2-faculty-qualification-and-assignment-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Faculty qualification and assignment

> **Founder-approved at stated scope (D-473).** Logical responsibilities supplement the approved initial system architecture and named foundations; they do not amend or supersede locked sources or authorise implementation. Open decisions remain open.

## Purpose and scope

CMP-16 handles faculty qualification and assignment under [[academy-assessment-and-certification-architecture-v1.2|Assessment and Certification]] §§7–9 and [[academy-operating-architecture-v1.1|Operating Architecture]] §§3–4. The initial SYS-07 document names the separate gates but does not set out their handoffs and access boundaries. This draft does so without changing FQP programme content or defining recruitment, staffing or human review capacity.

## Logical lifecycle

| Stage | Responsible outcome | Not implied |
|---|---|---|
| Application or nomination | Quintuple receives and reviews an application or nomination for a defined programme role, with suitable identity and purpose. | Organisation nomination does not appoint faculty or an assessor; account ownership or purchase is not eligibility. |
| Entry eligibility | For AG FQP study, verify full AG completion, including applicable formal requirements; certificate can be pending. For experienced-entry FDE FQP apply its distinct application and fictional practical pre-check under its programme sources. | An external AG credential is not an approved substitute. FDE FQP's experienced-entry pre-check is not a requirement for every FDE learner and does not imply mandatory FDE programme completion for that route. Verification evidence and process remain open. |
| Qualification study and evidence | Provide appropriately entitled access to the relevant approved qualification learning, preserve submitted evidence and route applicable formal assessment. | Access to study, completed content or AI feedback is not qualification. Do not invent eligibility thresholds, a faculty cohort or automatic assignment. |
| Human qualification decision | Quintuple-approved, assigned human independently assesses the required evidence under the applicable FQP standard; record reason and relevant decision/evidence. | AI advice does not qualify a person. Separate role conflict and self-assessment checks apply. |
| Role approval and assignment | Quintuple authorises an appropriately scoped role and then explicitly assigns a person to specific teaching or assessment work. CMP-03 checks current role, assignment, purpose and work before evidence access. | A qualified person is not automatically appointed to every role or assigned every learner; faculty and assessor are separate authorities. Certificate issuing authority is also separate. |
| Changes or unavailability | Recheck assignment and authority when work changes, expires or is revoked; reassign only through an authorised human process and preserve justified decision evidence. | Do not imply a replacement is always available. Conflict resolution, reviewer capacity, access retention and specific reassignment workflow need design. |

## Cross-boundary dependencies

SYS-04 verifies programme entry and relevant entitlement, SYS-01 independently enforces learner, faculty and assessor permissions, SYS-05/06 provide approved learning material and SYS-07 protects formal evidence. SYS-08 handles human support escalation; SYS-09 provides scoped event trace. Sponsor reporting is limited to approved outcomes and does not expose raw answers, private faculty notes or private chats by default. A role or credential never merges personal and sponsored accounts.

Candidate unexecuted checks: full AG requirements met with certificate pending; incomplete AG blocks AG FQP study; experienced FDE FQP route handles its own pre-check; FQP purchase is not qualification; qualified but unassigned reviewer cannot access a submission; faculty cannot assess without separate authorisation; assessor cannot assess own work; revocation stops further assigned access. Decision authority, operational evidence, privacy and evaluation remain to be specified and reviewed.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted Level 2 logical architecture from the named Level 1 sources; checks are proposals, not results. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-473); open decisions and unexecuted checks remain. |
