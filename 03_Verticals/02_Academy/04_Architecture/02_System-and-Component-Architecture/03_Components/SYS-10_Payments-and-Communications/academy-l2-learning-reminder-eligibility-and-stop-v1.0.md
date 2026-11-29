---
title: "Academy Level 2 — Optional learning reminder eligibility and stop boundary"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-learning-reminder-eligibility-and-stop-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-tutor-architecture-v1.2]]", "[[academy-authorization-architecture-v1.2]]", "[[academy-l2-payment-status-and-learner-communications-v1.0]]", "[[academy-l2-current-context-and-revocation-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-10_Payments-and-Communications/academy-l2-learning-reminder-eligibility-and-stop-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Optional learning reminder eligibility and stop boundary

> **Founder-approved at stated scope (D-483).** This is source-derived logical architecture, not an implementation or approval of open choices.

## Source-derived gap and scope

[[academy-tutor-architecture-v1.2|Tutor]] §10 distinguishes Tutor preparation from Academy's decision to send optional re-engagement; [[academy-authorization-architecture-v1.2|Authorization]] §§2.3–2.5 constrains normal delivery. [[academy-l2-payment-status-and-learner-communications-v1.0|Payment and communications]] identifies the optional reminder as one interaction but does not describe the independent eligibility, stop and delayed-send handoffs. This draft adds those responsibilities without choosing a messaging policy or implementing a service.

## Logical lifecycle

| Stage | Responsibility and handoff | Constraint |
|---|---|---|
| Establish eligibility | CMP-23 considers an approved optional-reminder policy, relevant programme/account, current access and learner-manageable preference. | Frequency, inactivity threshold, legal basis, templates, notice, opt-out handling and category boundaries remain open. A draft suggestion of one reminder plus one further reminder is not an approved schedule. |
| Prepare content | CMP-13 may suggest an approved-context recap or next step; CMP-23 governs any subsequent communication. | A Tutor suggestion is not permission to send. Do not infer difficulty from inactivity, use guilt, disclose private chat, assessment answers or sensitive inferred circumstances, or imply faculty authored AI text. |
| Check before sending | CMP-03 checks current identity, organisation, purpose, permission and applicable entitlement; CMP-23 rechecks preference and applicable stop conditions and resolves the account's active verified address. | Stop optional reminders as applicable when the learner returns, completes, loses access or opts out. Normal email goes to the active address, not an inactive secondary. Approved verification/renewal/recovery exceptions are separate and cannot be repurposed for reminders. |
| Delivery and outcome | CMP-23 sends only through a separately authorised mechanism and records an appropriately minimised outcome through CMP-20; offer a link back to the protected Academy experience rather than private content. | No delivery, live SES, fixed response time or reliable suppression mechanism is asserted. A sent message is not proof of reading, learning or verification. B2B sponsor does not receive private Tutor information. |
| Change or failure | If context, preference, address or access changes before sending, re-evaluate and stop the affected reminder when required. If required permission or trace is unavailable, block the affected action absent an approved safe alternative. | Essential account, programme, assessment and service communications are distinct from optional reminders; this document does not decide which notices may be suppressed. Actual schedule, delivery-failure handling and retention remain open. |

## Verification and open decisions

SYS-01 decides current scope and address, SYS-04 supplies applicable access, SYS-06 prepares permitted context, SYS-10 controls messaging and SYS-09 records minimised evidence. Candidate checks, **not executed**: opt-out or return before delayed send; active-address switch; expired secondary; lost entitlement; no sensitive content; essential notices treated separately; required trace failure. India learner-data processing and provider review apply; no model call, external message or service configuration is authorised.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived Level 2 boundary for review; checks remain unexecuted. |
| v1.0 | 2026-11-23 | Founder approved at stated scope (D-483); open decisions and unexecuted checks remain. |
