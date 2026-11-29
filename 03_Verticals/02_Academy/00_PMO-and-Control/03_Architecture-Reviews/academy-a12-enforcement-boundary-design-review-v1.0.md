---
title: "Academy — A12 Independent Enforcement Boundary Design Review"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-a12-enforcement-boundary-design-review-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-logical-data-lifecycle-specification-v1.1]]", "[[academy-postgresql-enforcement-policy-design-v1.1]]", "[[academy-cross-system-service-contracts-v1.1]]", "[[academy-infrastructure-operations-detailed-specification-v1.1]]", "[[academy-a11-fresh-source-exception-review-batch-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/03_Architecture-Reviews/academy-a12-enforcement-boundary-design-review-v1.0.md"
tags: [academy, a12, fresh-build, source-review, locked]
---

# Academy — A12 Independent Enforcement Boundary Design Review

> **Founder-approved selected current-source review (D-442), not a requirement change or implementation decision.** It follows D-441 and uses fresh Academy sources; legacy Academy material is historical by default under D-435. Candidate scenarios are not executed tests. Wider trace and independent legal/privacy/security review remain open. Development, real data, deployment and release require separate authority.

Use [[academy-postgresql-enforcement-policy-design-v1.1|Policy v1.1]] (EP), [[academy-infrastructure-operations-detailed-specification-v1.1|Infrastructure v1.1]] IO-02/09/10, and [[academy-cross-system-service-contracts-v1.1|Contracts v1.1]] SC-01/02/09/18. Approved PostgreSQL-enforced policy applies where PostgreSQL holds protected data; files, tools, APIs and actions need independent protections. No physical design or SQL is selected here.

| Boundary | Existing logical direction | Candidate negative check and unresolved design — not executed |
|---|---|---|
| Trusted actor and context | EP-01–03: independently check actual actor, account, organisation, action and current relationship. | Forged tenant or stale pooled context must not access protected data; design trusted source, scope revocation and administrative bypass controls. |
| Content/file retrieval | EP-04/05 and IO-02: metadata is not lesson or key access; actual files and tool paths need checks beyond a database row policy. | An authorised metadata reader requests unpublished content or assessment key; deny absent separately authorised scope. Define object-level operations and evidence. |
| Persona and tools | EP-07/12 and SC-09/18: sender authority does not transfer to recipient; reads, advice and writes are distinct; no persona self-grants. | A permitted reader asks a tool to write or hand off to an unpermitted recipient. Deny affected action; preserve any actual persona-denial review. |
| Human assessment and candidate | EP-05/10/11: current assignment and purpose govern assessment; FQP candidacy or supervisor role alone does not permit unrelated learner information. | Nomination or both-role candidacy cannot confer access or formal decision authority. Design separately scoped assignments and revocation. |
| Trace, outage and privilege | EP-08/09/12 and IO-09/10: privileged support and traces remain independently scoped; a required failed check blocks affected protected work. | Test direct DB, object and tool paths as well as normal API; no unapproved outage bypass or persona deletion of its own trace. |

Exact role design, administrative access, independent review and test fixtures remain open. Several legacy-dependent passages in the policy source require controlled correction under D-435; removing a legacy prerequisite must not remove any fresh control.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted selected A12 current-source boundaries and outstanding authoring work; no tests executed. |
| v1.0 | 2026-11-23 | Founder approved this selected review at its stated scope (D-442); unresolved work and unexecuted checks remain. |
