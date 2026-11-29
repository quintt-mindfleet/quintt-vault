---
title: "Academy — A12 Evidence and Gate Separation Review"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-a12-evidence-gate-separation-review-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-logical-data-lifecycle-specification-v1.1]]", "[[academy-postgresql-enforcement-policy-design-v1.1]]", "[[academy-cross-system-service-contracts-v1.1]]", "[[academy-infrastructure-operations-detailed-specification-v1.1]]", "[[academy-a11-fresh-source-exception-review-batch-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/03_Architecture-Reviews/academy-a12-evidence-gate-separation-review-v1.0.md"
tags: [academy, a12, fresh-build, source-review, locked]
---

# Academy — A12 Evidence and Gate Separation Review

> **Founder-approved selected current-source review (D-442), not a requirement change or implementation decision.** It follows D-441 and uses fresh Academy sources; legacy Academy material is historical by default under D-435. Candidate scenarios are not executed tests. Wider trace and independent legal/privacy/security review remain open. Development, real data, deployment and release require separate authority.

The initial [[academy-test-and-readiness-gate-plan-v1.0|Gate Plan v1.0]] distinguishes authoring, development, implementation, production and release. Its historical assumptions about legacy P003 and mandatory reconciliation were corrected in applicability by [[academy-fresh-build-legacy-applicability-decision-v1.0|D-435]]; they are identified for controlled source correction, not treated as gates for fresh authoring. See [[academy-infrastructure-operations-detailed-specification-v1.1|Infrastructure v1.1]] IO-08/13/14 and [[academy-support-governance-trace-safety-detailed-specification-v1.8|Support and Safety v1.8]] SG-08–13.

| Gate/evidence purpose | Current independent obligation | Authoring work and synthetic example — not executed |
|---|---|---|
| A11/A12 authoring | Approved decisions and current source requirements need trace and human review; drafting A12 does not require running systems. | Record selected coverage and remaining source gaps without converting a count into a readiness percentage or requiring legacy-only amendments. |
| Later development authorisation | A logical design and documented checks are not permission to build, operate a DB, inspect resources or migrate. | For a future proposed slice, identify applicable approval, actor, boundaries, tests and capacity for human decision; do not schedule or code now. |
| Actual implementation verification | Required permission, cross-organisation, protected assessment, trace and pause/recovery safety checks need actual expected/observed results and human review. | A failed required check blocks affected capability until fixed, retested and separately approved. A candidate test row alone is not a pass. |
| Production and release | Verify provider, data geography, rights, audio QC, lawful handling, staffing, operational recovery and separately authorised release. | A claimed backup or audio file is not proof of successful restore or approved release; record actual version, reviewer and scoped evidence. |
| Proportionate evidence | SG-08/09: trace purpose, participants, permission and outcome; retain content only where separately justified; data retention needs qualified review. | Avoid full chat collection merely for test evidence and do not infer a universal numeric RAG threshold solely from old P003. |

No gate is declared passed; historical Gate Plan remains locked pending separately approved controlled change. This review neither waives any independently adopted fresh requirement nor changes assessment standards.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted selected A12 current-source boundaries and outstanding authoring work; no tests executed. |
| v1.0 | 2026-11-23 | Founder approved this selected review at its stated scope (D-442); unresolved work and unexecuted checks remain. |
