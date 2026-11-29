---
title: "Academy — Open Decision Brief: Privacy, Retention and Independent Enforcement"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-open-decision-brief-privacy-data-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-logical-data-lifecycle-specification-v1.2]]", "[[academy-a12-decision-and-adr-registry-v1.2]]", "[[academy-a11-closure-work-plan-v0.1]]", "[[academy-fresh-authoring-batch-backlog-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/03_Architecture-Reviews/academy-open-decision-brief-privacy-data-v1.0.md"
tags: [academy, decisions, dependencies, authoring, locked]
---

# Academy — Open Decision Brief: Privacy, Retention and Independent Enforcement

> **Founder-approved decision-preparation brief (D-450), not a new technical decision or operating authority.** Approved sources and applicable non-legacy canon prevail. Relative timing identifies the affected downstream action, not a deadline, appointment or immediate blocker on A12 authoring.

## Selected decisions and evidence

Read [[academy-logical-data-lifecycle-specification-v1.2|the principal approved source]] with the linked individual requirements. The entries deliberately separate approved directions from choices that have not yet been made. An uncertainty cannot override a current safety boundary or resolve an actual authority conflict merely by being listed.

| Question and timing | Settled direction / safe interim constraint | Evidence needed before decision | Candidate choices and trade-off |
|---|---|---|---|
| What is retained, for what purpose and for how long? Before collecting/processing each relevant category. | LD §4 and [[academy-support-governance-trace-safety-detailed-specification-v1.8|SG-08/09/17]]: minimise collection; no blanket chat logging, indefinite retention or automatic deletion. | Category/purpose inventory, lawful basis and rights assessment, applicable obligations, protected access, disposal and qualified review. | Different schedules for optional preferences, submissions, decision records and minimal trace; privacy benefit vs continuity/legal needs, assessed per category. |
| How are policy decisions enforced at each boundary? Before implementing affected protected flows. | [[academy-postgresql-enforcement-policy-design-v1.2|EP v1.2]] and IO-02: PostgreSQL enforces applicable policies for its protected data; files, tools, APIs and actions require independent enforcement. No prompt or persona charter grants access. | Threat model, trusted actor/context, enforcement locations, administrative controls and independently reviewed allow/deny/cross-org tests. | Compare mechanisms only after mapping data and actions; centralised decisions may aid consistency but must not eliminate independent enforcement. |
| How are correction, access and disposal requests handled? Before operational handling or collection. | LD-01/02/12 and SG-09: verify identity and scope; preserve traceable correction and lawful disposal, with sponsored separation and earned-certificate rights. | Appropriate legal review, subject/record inventory, notice, responsible human, exceptions and secure recovery. | Design per-category workflows rather than one universal deletion button; do not promise immediate erasure or indefinite storage. |
| How is exceptional access controlled? Before privileged access or incident handling. | IA-17/24 and SG-18: scope and independently authorise sensitive access; exception does not waive obligations or alter locked requirements. | Legitimate purpose, qualifying authority, recorded reason, scope, expiry/review and lawful basis. | Narrow, reviewed emergency process versus routine access; no general bypass, approved alternative or extra operator is appointed here. |

## Recommendation and next step

**Recommendation:** keep disputed or missing-context protected access blocked, and prepare a category-by-category evidence package for qualified privacy and security review. A stronger alternative to guessing universal retention is a purpose-specific schedule with explicit challenge and disposal controls. Founder and relevant qualified authorities make decisions; no legal conclusion is asserted.

Record material subsequent decisions in the master index and mirror. If a locked requirement itself must change, prepare a specific impact-assessed controlled proposal and preserve predecessor; these briefs do not silently amend it. Candidate checks remain unexecuted. The earlier [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG assessment amendment]] is separately pending.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted selected open choices, evidence and safe interim boundaries without selecting services or authorising operations. |
| v1.0 | 2026-11-23 | Founder approved selected briefs and exact link-only correction (D-450); no technical or operational decisions made. |
