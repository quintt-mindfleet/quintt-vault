---
title: "Academy — A11 Selected Authority Trace: Denied persona request and withdrawal"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-a11-selected-authority-trace-denial-review-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-pmo-master-index-v0.1]]", "[[academy-a11-source-clause-inventory-personas-safety-v1.0]]", "[[academy-a11-component-flow-persona-support-map-v1.0]]", "[[academy-a11-closure-work-plan-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/03_Architecture-Reviews/academy-a11-selected-authority-trace-denial-review-v1.0.md"
tags: [academy, a11, source-trace, selected-review, locked]
---

# A11 selected authority trace — Denied persona request and withdrawal

> **Founder-approved bounded review (D-458):** compares named decision-register entries with selected current specification rows and source-stated A11 destinations. It does not audit every clause, prove implementation, execute a candidate check or establish full A11 closure. Destination IDs are source references, not evidence a component meets the requirement. See the [[academy-a11-component-flow-persona-support-map-v1.0|approved selected component flow map]] and [[academy-a11-source-clause-inventory-personas-safety-v1.0|approved source inventory]].

| Founder authority | Selected decision direction | Current detailed clause | Source-stated destination and unexecuted candidate check |
|---|---|---|---|
| [[academy-pmo-master-index-v0.1|D-188–190, D-200 and D-341]] | Every denied persona request goes to Masterpod/Founder, remains denied, and related retries may be grouped while preserving events. | [[academy-persona-workforce-coordination-detailed-specification-v1.1|PW-07]] carries routing, grouping and non-exclusion. | CMP-12/19/20, PW-T07; map separates handoff from governance review. |
| [[academy-pmo-master-index-v0.1|D-261, D-263–264 and D-343–344]] | Founder decides a specific request; withdrawal stops underlying action but review continues; changed context and post-approval checks are required. | PW-08/09 and [[academy-support-governance-trace-safety-detailed-specification-v1.8|SG-29/31/32]] preserve decision, withdrawal and current independent checks. | CMP-03/12/19/20, PW-T08/09 and SG-T29/31/32. |

## Selected journey and exceptions

A denied request stays denied while Nex prepares minimised evidence for Founder review. More information is not approval. On withdrawal, stop the requested work and mark it, but retain the required trace and route the actual denial for review; a later approval does not automatically execute withdrawn work. If circumstances change, present relevant updated context and independently check privacy, consent, organisation, entitlement and purpose before separately authorised execution.

**Open:** PW-07 explicitly leaves distinction between actual denial, absent context and unavailable check, queue durability and recovery for design; do not silently treat an outage as an actual denial or bypass an unavailable required check. PW-08/09 leave authenticated decision recording, cancellation and execution contracts open. Human response capacity, retention and urgency criteria are not established. No conflicting requirement found within this selection.

## Review boundary

This is not an independent legal/security review, full source audit, runnable test, design choice or amendment. If a material conflict is later established, record exact source versions and impact and seek explicit controlled-change approval. A11-W01/AC-02 and final integrated closure remain open; A12 authoring can continue independently. The [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG learner-assessment amendment]] remains separately pending.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted selected authority-to-clause and journey trace; checks remain unexecuted. |
| v1.0 | 2026-11-23 | Founder approved the selected authority trace (D-458); outstanding review, checks and closure remain separate. |
