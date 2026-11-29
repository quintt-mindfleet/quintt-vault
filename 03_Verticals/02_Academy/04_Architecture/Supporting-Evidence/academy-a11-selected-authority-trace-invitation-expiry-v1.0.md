---
title: "Academy — A11 Selected Authority Trace: Invitation reservation and expiry"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-a11-selected-authority-trace-invitation-expiry-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-pmo-master-index-v0.1]]", "[[academy-a11-source-clause-inventory-identity-entitlement-v1.0]]", "[[academy-a11-component-flow-identity-entitlement-map-v1.0]]", "[[academy-a11-closure-work-plan-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/03_Architecture-Reviews/academy-a11-selected-authority-trace-invitation-expiry-v1.0.md"
tags: [academy, a11, source-trace, selected-review, locked]
---

# A11 selected authority trace — Invitation reservation and expiry

> **Founder-approved bounded review (D-458):** compares named decision-register entries with selected current specification rows and source-stated A11 destinations. It does not audit every clause, prove implementation, execute a candidate check or establish full A11 closure. Destination IDs are source references, not evidence a component meets the requirement. See the [[academy-a11-component-flow-identity-entitlement-map-v1.0|approved selected component flow map]] and [[academy-a11-source-clause-inventory-identity-entitlement-v1.0|approved source inventory]].

| Founder authority | Selected decision direction | Current detailed clause | Source-stated destination and unexecuted candidate check |
|---|---|---|---|
| [[academy-pmo-master-index-v0.1|D-009 and D-050]] | One invitation reserves one seat, may contain AG/FDE entitlements and expires in seven days; sponsored onboarding uses a separate account. | [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-04]] requires verified organisation, appropriate inviter authority, payment, seat and entitlement checks. | CMP-05/07, OE-T04; map distinguishes invitation from seat/credit responsibility. |
| [[academy-pmo-master-index-v0.1|D-058 and D-112]] | Expiry directs the learner to the organisation; resend creates a fresh reservation after availability, entitlement and email checks. | [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-05]] also releases an unaccepted reservation on expiry or cancellation. | CMP-05/07, OE-T05; fresh invitation is not a reactivated reservation. |

## Selected journey and exceptions

The issuing representative is subject to current authority and organisation/seat checks; an invitation is neither programme completion nor an unrestricted access grant. If an invitation expires, the old reservation is released and the learner is directed to the representative; any resend has a fresh seven-day interval and checks. Cancellation before acceptance likewise releases the reservation. D-109 and OE-04 require specific delegation for an inviting coordinator.

**Open:** OE-04/05 identify atomic reservation, timestamp/timezone, competing acceptance/expiry, delivery failure and reconciliation. Do not invent the winner of a race or claim double reservation prevention works. A design proposal must demonstrate how the approved reservation outcome is preserved and expose uncertainty without granting access. This limited comparison found no contradiction; credit calculation is outside this trace.

## Review boundary

This is not an independent legal/security review, full source audit, runnable test, design choice or amendment. If a material conflict is later established, record exact source versions and impact and seek explicit controlled-change approval. A11-W01/AC-02 and final integrated closure remain open; A12 authoring can continue independently. The [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG learner-assessment amendment]] remains separately pending.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted selected authority-to-clause and journey trace; checks remain unexecuted. |
| v1.0 | 2026-11-23 | Founder approved the selected authority trace (D-458); outstanding review, checks and closure remain separate. |
