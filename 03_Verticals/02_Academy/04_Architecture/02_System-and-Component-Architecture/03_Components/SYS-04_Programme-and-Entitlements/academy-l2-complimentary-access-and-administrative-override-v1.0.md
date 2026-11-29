---
title: "Academy Level 2 — Complimentary entitlement and administrative override"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-complimentary-access-and-administrative-override-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-authorization-architecture-v1.2]]", "[[academy-l2-teaching-assessment-and-entitlement-authorisation-v1.0]]", "[[academy-l2-current-context-and-revocation-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-04_Programme-and-Entitlements/academy-l2-complimentary-access-and-administrative-override-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Complimentary entitlement and administrative override

> **Founder-approved at stated scope (D-484).** Logical boundaries only; no operational controls, execution or release are authorised.

## Source and identified gap

[[academy-authorization-architecture-v1.2|Authorization]] §4.6 treats complimentary access and administrative override as distinct, with different role cells and safeguards. [[academy-l2-teaching-assessment-and-entitlement-authorisation-v1.0|Action-level architecture]] maps each to CMP-06 but leaves their lifecycle handoffs to current access and expiry implicit. This draft develops those paths without approving a grant, choosing commercial terms or creating a new entitlement tier.

## Logical boundaries

| Transition | Responsibility and outcome | Constraint |
|---|---|---|
| Identify the request | CMP-06 distinguishes programme and intended access, recipient/account, requested validity and whether the request is complimentary access or an administrative override. CMP-03 applies the matching source action and role cells. | A support ticket, purchase, human title or persona request is not an entitlement. Complimentary access is not itself a permanent entitlement tier; an override is a controlled exception, not an ordinary plan. |
| Approve and act | An independently authorised human or process applies the source action, delegated policy, reason and scope; CMP-20 records the actor, decision and action. | Complimentary grants require applicable delegated limits, reason and validity. Overrides require applicable source authority, justification, scope, time limit and audit. Approval is not automatic execution; no self-grant or inherited persona permission. Exact decision/execution roles remain source-controlled. |
| Evaluate programme access | CMP-06 exposes relevant current entitlement status to CMP-03 and the requested content boundary; independent programme prerequisites and protected-resource checks remain applicable. | A complimentary grant or override does not itself constitute AG completion, faculty qualification or certification. Do not assume any exemption from the verified AG completion gate or privacy rules. The exact scope of any authorised exception is not defined here. |
| Expire, revoke or change | Recheck relevant grant, validity, account, purpose and action at the next affected boundary; stop access that depends on the expired or withdrawn grant. | Do not stop separately authorised access or silently extend validity. Formal assessment submitted in time and independently retainable earned certificates have separate rules. A changed grant does not automatically reverse earlier actions. |
| Dispute or control failure | Communicate the known status and route a disputed grant to authorised human support; when required permission or trace is unavailable block the affected action absent an approved alternative. | Do not invent refund, reconciliation, exception duration, eligibility or policy. A denied persona request remains denied and routes via Nex to Founder. |

## Candidate verification and open matters

Not executed: complimentary versus override role cells; time-bounded override; invalid grant without self-escalation; separate role grant; expiry mid-session; AG gate independently checked; sensitive access not implied; audit failure. Exact grant terms, validity, review, corrections, privacy and operational authority remain open; no grant or database work is performed.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived Level 2 architecture for Founder review; proposed checks remain unexecuted. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-484); open decisions and unexecuted checks remain. |
