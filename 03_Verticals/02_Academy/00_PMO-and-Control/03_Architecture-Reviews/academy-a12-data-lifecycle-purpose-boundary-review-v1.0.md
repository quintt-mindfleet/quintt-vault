---
title: "Academy — A12 Data Lifecycle and Purpose Boundary Review"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-a12-data-lifecycle-purpose-boundary-review-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-logical-data-lifecycle-specification-v1.1]]", "[[academy-postgresql-enforcement-policy-design-v1.1]]", "[[academy-cross-system-service-contracts-v1.1]]", "[[academy-infrastructure-operations-detailed-specification-v1.1]]", "[[academy-a11-fresh-source-exception-review-batch-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/03_Architecture-Reviews/academy-a12-data-lifecycle-purpose-boundary-review-v1.0.md"
tags: [academy, a12, fresh-build, source-review, locked]
---

# Academy — A12 Data Lifecycle and Purpose Boundary Review

> **Founder-approved selected current-source review (D-442), not a requirement change or implementation decision.** It follows D-441 and uses fresh Academy sources; legacy Academy material is historical by default under D-435. Candidate scenarios are not executed tests. Wider trace and independent legal/privacy/security review remain open. Development, real data, deployment and release require separate authority.

Use [[academy-logical-data-lifecycle-specification-v1.1|Data Lifecycle v1.1]] (LD), [[academy-postgresql-enforcement-policy-design-v1.1|Policy v1.1]] (EP), and [[academy-cross-system-service-contracts-v1.1|Contracts v1.1]] (SC). These are logical families, not tables or permission to collect data.

| Selected record transition | Approved boundary and source | Authoring question and candidate check — unexecuted |
|---|---|---|
| Account and address (LD-01/02; EP-01; SC-01/02) | One human may have distinct direct and sponsored accounts; address association, verification and active status differ. Identity correlation is not permission to share records. | Test forged/reused scope across accounts and expired secondary; define trusted current context and recovery independently. |
| Seat and programme (LD-04–06; EP-02/03; SC-03–06) | Reservation, paid entitlement, programme start and verified AG completion differ; credits follow the programme-specific approved bands, suspension is not removal. | Model concurrent expiry and acceptance and source of trustworthy completion; do not invent credit value, weights or atomic mechanism. |
| Content and optional memory (LD-07/08; EP-04/06; SC-07) | Approved source/script/audio lineage differs from publication; progress, memory, chat and formal evidence have different purposes and access. | An opted-out learner retains required progress; a restricted key stays unavailable to an otherwise entitled Tutor. Define source and rights evidence. |
| Assessment and FQP (LD-09/10/15–17; EP-05/10/11; SC-08/13–17) | Candidate evidence, learner evidence, human decisions, qualification, certificate and assignment are distinct; access is independently scoped. | An FQP candidate cannot use learner evidence without the role/case/supervisor safeguards. Design retention, legitimate access and separate challenge records. |
| Trace and support (LD-11–14/18; EP-07–09/12; SC-18–20) | Minimal participants, purpose, permission and outcome are linked; every actual denial remains reviewable, no persona self-edits events. | Distinguish required trace from optional transcript capture, lawful corrections and disposal. Define queue failure and retention with qualified review, not indefinite storage. |

The selected families support the logical direction, not a physical schema, migration, privacy classification or legal determination. The stale legacy dependency in LD's opening is included in the separate exact correction proposal.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted selected A12 current-source boundaries and outstanding authoring work; no tests executed. |
| v1.0 | 2026-11-23 | Founder approved this selected review at its stated scope (D-442); unresolved work and unexecuted checks remain. |
