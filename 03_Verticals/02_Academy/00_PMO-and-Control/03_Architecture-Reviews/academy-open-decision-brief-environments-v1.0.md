---
title: "Academy — Open Decision Brief: Environments, Infrastructure and Continuity"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-open-decision-brief-environments-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-infrastructure-operations-detailed-specification-v1.1]]", "[[academy-a12-decision-and-adr-registry-v1.2]]", "[[academy-a11-closure-work-plan-v0.1]]", "[[academy-fresh-authoring-batch-backlog-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/03_Architecture-Reviews/academy-open-decision-brief-environments-v1.0.md"
tags: [academy, decisions, dependencies, authoring, locked]
---

# Academy — Open Decision Brief: Environments, Infrastructure and Continuity

> **Founder-approved decision-preparation brief (D-450), not a new technical decision or operating authority.** Approved sources and applicable non-legacy canon prevail. Relative timing identifies the affected downstream action, not a deadline, appointment or immediate blocker on A12 authoring.

## Selected decisions and evidence

Read [[academy-infrastructure-operations-detailed-specification-v1.1|the principal approved source]] with the linked individual requirements. The entries deliberately separate approved directions from choices that have not yet been made. An uncertainty cannot override a current safety boundary or resolve an actual authority conflict merely by being listed.

| Question and timing | Settled direction / safe interim constraint | Evidence needed before decision | Candidate choices and trade-off |
|---|---|---|---|
| Which production data/service topology? Before an authorised build selects production dependencies. | IO-01–02: AWS-first, fresh local PostgreSQL direction and independent enforcement; no RDS/Aurora choice, one-database mandate or inherited deployment. | Actual data/resource flows, isolation, supported services, security, regions, costs, limits and appropriate review. | Compare suitable managed and self-managed options; operational burden versus managed cost/control. Do not select from historical spend. |
| Can existing AWS resources or credits be reused? Before any proposed reuse or financial commitment. | IO-06: billing/credit snapshot is cost evidence, not proof of a live resource, eligibility or spending cap. | Separately authorised read-only inventory, ownership, geography, credit terms, current costs, limits and risk. | Reuse only if verified and approved; fresh resources may simplify isolation but increase setup/cost. No account access here. |
| How will existing users and enrolments be preserved? Before any migration, cutover or changes to existing records. | IO-07: preserve obligations; three paid AG learners are reported, not independently verified by billing. Legacy code is not a fresh blueprint. | Authorised inventory, minimal data mapping, rights, reconciliation, stakeholder impact, rollback and continuity. | Assess carefully scoped migration vs later manual reconciliation; actual quantities and method unknown. Never overwrite existing data based on assumptions. |
| What recovery is adequate? Before production release. | IO-08/14: an existing backup does not prove recoverability; new production recovery requires authorised restore test and evidence. | Measured impact, recovery targets, backup/restore design, independent review and actual test results. | Compare recovery cost and achievable restoration; no objective, operator or test is selected now. |

## Recommendation and next step

**Recommendation:** keep the safe interim boundary of no infrastructure action, and obtain a separately scoped inventory only when authoring is ready for it. A stronger evidence-based alternative to choosing by brand is to compare a small set of feasible options after validating actual data flows and credit eligibility. Founder decides consequential choices; specialists advise within their authority. No live inventory or financial commitment occurred.

Record material subsequent decisions in the master index and mirror. If a locked requirement itself must change, prepare a specific impact-assessed controlled proposal and preserve predecessor; these briefs do not silently amend it. Candidate checks remain unexecuted. The earlier [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG assessment amendment]] is separately pending.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted selected open choices, evidence and safe interim boundaries without selecting services or authorising operations. |
| v1.0 | 2026-11-23 | Founder approved selected briefs and exact link-only correction (D-450); no technical or operational decisions made. |
