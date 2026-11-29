---
title: "Academy — Persona Denial Review and Recovery Lifecycle"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-persona-denial-review-lifecycle-draft-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-persona-workforce-coordination-detailed-specification-v1.1]]", "[[academy-support-governance-trace-safety-detailed-specification-v1.8]]", "[[academy-cross-system-service-contracts-v1.2]]", "[[academy-postgresql-enforcement-policy-design-v1.2]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-persona-denial-review-lifecycle-v1.0.md"
tags: [academy, a12, personas, logical-contract, locked]
---

# Academy — Persona Denial Review and Recovery Lifecycle

> **Founder-approved initial logical authoring (D-444), not an amendment to other locked sources, API, schema or implementation.** Existing approved requirements govern. Steps describe obligations and candidate transitions, not a selected technical design or claims of a working system. Synthetic scenarios are unexecuted. Independent privacy/security/accessibility review, development and release remain separate.
## Scope and governing sources

[[academy-persona-workforce-coordination-detailed-specification-v1.1|Persona Coordination v1.1]] PW-05–10/13–15/19, [[academy-support-governance-trace-safety-detailed-specification-v1.8|Support and Safety v1.8]] SG-06–11/22/29–32/36 and [[academy-cross-system-service-contracts-v1.2|Contracts v1.2]] SC-18–20 establish the logical boundary. Nex and Founder routing describe approved responsibilities, not an implemented queue or operating persona.

| Transition | Required distinction | Proposed logical handoff and failure handling |
|---|---|---|
| Evaluate request | Identify actual persona, requester, action, resource, purpose and current organisation/vertical; read, advice, request and act each independently checked. | Deny or block protected work as appropriate; do not inherit sender or model permissions. Minimise evidence and separately scope recipient. |
| Classify outcome | An actual denied persona request differs from a missing context or unavailable check. | Every actual denial stays denied and routes via Nex/Masterpod to Founder; required check outage blocks affected work but must not be falsely labelled an actual denial. |
| Record and prioritise | Retain each actual denial event, relevant minimum purpose/context, decision and status. Related retries may group without losing individual events; unrelated requests stay distinct. | Nex may highlight urgency/backlog; priority is not access or exclusion. The design must not claim queue durability before evidenced. |
| Obtain Founder decision | Founder approves that specific request, rejects it or asks for information; Nex prepares but does not decide or impersonate. | More-information request grants nothing; human decision attributed through independently authorised process. Show safe status without internal security details. |
| Check before action | If approval is granted, independently recheck privacy, consent, organisation, context and authority for the requested action. | Approval is not standing permission. Withdrawal stops underlying work, but required denial-review/trace obligation remains. Do not auto-replay withdrawn or denied work. |
| Handle outages/recovery | Required trace or permission failure blocks affected protected work absent separately approved safe process. | Preserve obligation to recover actual denial review; tell users/human support the known state. Availability, safe capture and restoration need explicit design and evidence. |

## Candidate examples — not executed

- Three related retries and one unrelated denial: retain all four events; any grouping must not mix unrelated authority or omit Founder review.
- A request is withdrawn before Founder approves: do not perform the underlying action even after approval; retain required review, subject to separately reviewed retention rules.
- A handoff recipient lacks permission while the sender has it: no transfer of privilege; explain non-completion and offer an appropriate available route. Every actual persona denial still follows review.

Define event durability, loss detection, grouping, urgency and recovery with controlled authorisation, consent, retention and human capacity. There is no implemented queue, automatic approval, blanket transcript collection or unapproved outage bypass.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted selected current-source authoring trace and open design dependencies; no operation or test performed. |
| v1.0 | 2026-11-23 | Founder approved this selected authoring artifact at stated scope (D-444); unresolved details, unexecuted checks and separate release authority remain. |
