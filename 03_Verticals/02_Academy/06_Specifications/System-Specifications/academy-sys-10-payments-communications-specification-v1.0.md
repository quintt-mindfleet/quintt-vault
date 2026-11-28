---
title: "Academy — Payments and Communications System Specification"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-sys-10-payments-communications-specification-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-sys-10-payments-communications-architecture-v1.0]]", "[[academy-system-component-tracker-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/System-Specifications/academy-sys-10-payments-communications-specification-v1.0.md"
tags: [academy, specification, requirements, locked]
---

# SPEC-10 — Payments and Communications

> **Founder-approved and locked initial system-level requirement set, not implementation-ready approval.** Derived from [[academy-authorization-architecture-v1.2]] and [[academy-sys-10-payments-communications-architecture-v1.0|SYS-10 architecture]]. Identifiers trace to the approved starting system inventory; source documents govern if text conflicts. Test examples are candidate acceptance checks, not evidence of executed tests. Data models, interfaces, test fixtures, roles and operational procedures remain later work.

## Requirements

| ID | Requirement | Trace |
|---|---|---|
| SPEC-10-R01 | Razorpay is the payment direction; confirmed provider state, not an untrusted client assertion, governs payment-dependent activation. | SYS-10; see component map |
| SPEC-10-R02 | Verified organisation requests of up to 25 learner seats use standard rate direction; requests above 25 require a custom quote and separate requests do not accumulate into the threshold. | SYS-10; see component map |
| SPEC-10-R03 | If payment succeeds but access does not activate, show known status and offer human investigation; do not ask a user to pay again simply because activation is delayed. | SYS-10; see component map |
| SPEC-10-R04 | Normal Academy messages go only to the active address; verified-secondary recovery and post-expiry renewal are narrow exceptions. | SYS-10; see component map |
| SPEC-10-R05 | Prices, discounts, refunds, commercial credit terms and actual provider integration are not selected here. | SYS-10; see component map |

## Candidate acceptance checks

| ID | Scenario and expected outcome |
|---|---|
| SPEC-10-T01 | A forged client payment-success message cannot activate an entitlement. |
| SPEC-10-T02 | A confirmed payment with failed activation remains unresolved and is routed to support rather than presented as a new charge. |
| SPEC-10-T03 | An ordinary notice is not sent to an inactive secondary address. |

## Open items and dependencies

- Provider integration, message events, recovery notice details and pricing/financial controls remain open.

Before release, define detailed cases and use synthetic/mock data where possible; record expected and actual results and an authorised human review. Necessary failed security or safety tests block the affected capability until fixed, retested and separately approved. No selected service or compliance claim follows.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted initial requirements and candidate acceptance checks from approved directions and system boundary. |
| v1.0 | 2026-11-23 | Founder approved the initial system-level batch; prior draft preserved. Detailed design, unresolved decisions and later delivery gates remain open. |
