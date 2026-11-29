---
title: "Academy Level 2 — Payment status and learner communications"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-payment-status-and-learner-communications-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-authorization-architecture-v1.2]]", "[[academy-tutor-architecture-v1.2]]", "[[academy-operating-architecture-v1.1]]", "[[academy-sys-10-payments-communications-architecture-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-10_Payments-and-Communications/academy-l2-payment-status-and-learner-communications-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Payment status and learner communications

> **Founder-approved at stated scope (D-474).** Extends existing logical responsibilities without amending locked sources, approving open decisions or authorising implementation. Candidate checks are not test results.

## Purpose and source

The approved SYS-10 architecture assigns payment confirmation and notices to CMP-22/23. The Level 1 [[academy-authorization-architecture-v1.2|Authorization]] §§2.3–2.5, 4.6 and 5 and [[academy-tutor-architecture-v1.2|Tutor]] §10 require different payment, transactional and optional reminder boundaries. This draft describes how those responsibilities connect without selecting prices, provider integration, message templates or operating policy.

## Logical interactions

| Flow | Required responsibility | Constraint |
|---|---|---|
| Purchase / activation | CMP-22 receives independently trusted payment confirmation or an authorised reconciliation decision and makes confirmed state available to SYS-04, which separately determines programme entitlement and access. | Razorpay is the direction, not an implemented integration. A client claim, payment initiation or unconfirmed status is not a verified payment or access grant. Duplicates and conflicting confirmations require controlled handling. |
| Payment succeeds; activation uncertain | Present the known state without claiming entitlement activated; preserve a reference for authorised human investigation and correlate subsequent permitted updates. | Do not ask for another payment merely because activation is delayed; no automatic refund or promise of a resolution time. Financial terms and reconciliation authority remain open. |
| Routine account and programme messages | CMP-23 addresses normal Academy communications to the account's active verified email after checking purpose and current account context. | A verified inactive secondary is not a routine delivery target. Narrow, separately authorised exceptions cover secondary renewal and recovery in the circumstances defined by Authorization §§2.4–2.5. |
| Optional learning re-engagement | Subject to an approved policy and learner preferences, send limited, contextual reminders that offer a recap or next step; stop as applicable when the learner returns, completes, loses access or opts out. | No exact inactivity threshold, count or timing is approved. Separate optional reminders from essential account, assessment and service communications; do not imply that inactivity proves difficulty. |
| Reviewed session / outcome | Send or surface the authorised relevant status, delay notice or decision for the relevant user and account after independent checks. | Do not include protected answers, private conversation, sensitive inference or private faculty notes in email; do not imply an AI-generated message is written by faculty. Sponsors receive approved status/outcomes only. |
| Verification / recovery | Send codes or renewal notices only through the approved identity flow and permitted target, then reflect verified outcome in CMP-01. | Do not treat a sent message as successful verification. Exact code expiry, retry, exception notice and clocks remain open; no support override is assumed. |

## Dependencies and verification

SYS-01 enforces actor and email authority; SYS-03/04 decide organisation eligibility and entitlement; SYS-08 provides authorised human support; SYS-09 records minimised permission, delivery and outcome evidence without full chat content. Provider identity/terms, actual SES or payment configuration, notification legal basis, categories, suppression, retention and human response capacity need later decisions. India learner-data storage and processing direction applies; no actual external integration is approved here.

Candidate tests, **not executed**: unconfirmed versus trusted payment; payment-confirmed/activation-pending; duplicate confirmation; active-address switch; permitted verified-secondary recovery; expired secondary and renewal boundary; opt-out and stop conditions; no private learner detail to sponsor; failed required permission or trace blocks affected action.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted Level 2 architecture detail from approved foundational sources; decisions and proposed checks remain open. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-474); open decisions and unexecuted checks remain. |
