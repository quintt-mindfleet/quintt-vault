---
title: "Academy — A11 Selected Authority Trace: Separate accounts and active role context"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-a11-selected-authority-trace-account-context-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-pmo-master-index-v0.1]]", "[[academy-a11-source-clause-inventory-identity-entitlement-v1.0]]", "[[academy-a11-component-flow-identity-entitlement-map-v1.0]]", "[[academy-a11-closure-work-plan-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/03_Architecture-Reviews/academy-a11-selected-authority-trace-account-context-v1.0.md"
tags: [academy, a11, source-trace, selected-review, locked]
---

# A11 selected authority trace — Separate accounts and active role context

> **Founder-approved bounded review (D-458):** compares named decision-register entries with selected current specification rows and source-stated A11 destinations. It does not audit every clause, prove implementation, execute a candidate check or establish full A11 closure. Destination IDs are source references, not evidence a component meets the requirement. See the [[academy-a11-component-flow-identity-entitlement-map-v1.0|approved selected component flow map]] and [[academy-a11-source-clause-inventory-identity-entitlement-v1.0|approved source inventory]].

| Founder authority | Selected decision direction | Current detailed clause | Source-stated destination and unexecuted candidate check |
|---|---|---|---|
| [[academy-pmo-master-index-v0.1|D-088]] | One email belongs to one Academy account; separate organisations mean separate accounts; no history transfer. | [[academy-identity-account-access-detailed-specification-v1.8|IA-01]] explicitly requires separate direct and sponsored accounts, different addresses and no implied cross-organisation transfer. | CMP-01/04/03, IA-T01/T02; selected map assigns sign-in, account and policy responsibilities. |
| [[academy-pmo-master-index-v0.1|D-056]] | Multiple authorised roles have separated areas restricted to active authorised context. | [[academy-identity-account-access-detailed-specification-v1.8|IA-03]] requires current scope, assignment and entitlement; role or organisation payment alone is insufficient. | CMP-03/04, IA-T04; policy independently checks protected operations. |

## Selected journey and exceptions

A user changing roles within one account is not a reason to merge direct and sponsored accounts. The input is an authenticated person and active account/role context; the output is only the currently authorised context, not access to all roles or histories. If the relevant permission check is unavailable, block the affected protected operation; this is distinct from an actual denial, which has its own routing when it is a persona request. No universal account shutdown is inferred.

**Open:** IA-01 flags canonicalisation, concurrent claims and reservation of pending or never-verified addresses; IA-03 flags context selection, session freshness and trusted propagation. The source rows do not define their detailed mechanism. Compare account recovery and address replacement in context before a controlled proposal. No contradiction established by this selected comparison.

## Review boundary

This is not an independent legal/security review, full source audit, runnable test, design choice or amendment. If a material conflict is later established, record exact source versions and impact and seek explicit controlled-change approval. A11-W01/AC-02 and final integrated closure remain open; A12 authoring can continue independently. The [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG learner-assessment amendment]] remains separately pending.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted selected authority-to-clause and journey trace; checks remain unexecuted. |
| v1.0 | 2026-11-23 | Founder approved the selected authority trace (D-458); outstanding review, checks and closure remain separate. |
