---
title: "Academy — Payments and Communications System Architecture"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-sys-10-payments-communications-architecture-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-system-component-tracker-v0.1]]", "[[academy-system-and-component-architecture-v0.1]]", "[[academy-sys-10-payments-communications-specification]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/02_Systems/SYS-10_Payments-and-Communications/academy-sys-10-payments-communications-architecture.md"
tags: [academy, architecture, system, locked]
---

# SYS-10 — Payments and Communications: System Architecture

> **Founder-approved and locked initial architecture.** A logical responsibility boundary derived from [[academy-authorization-architecture]] and the [[academy-system-and-component-architecture-v0.1|A11 map]]. It approves the initial logical system architecture, not a deployment, provider, data schema, API, persona charter, implementation or release. Distinct logical components need not be distinct services.

## Purpose and components

| Tracker ID | Logical component | Responsibility and boundary |
|---|---|---|
| CMP-22 | Payment confirmation and disputes | Consume trusted payment confirmation and support authorised documented investigation without granting access on a client claim. |
| CMP-23 | Notices and messaging | Send authorised notices to the active verified address with defined narrow recovery and renewal exceptions. |

## Architectural responsibilities and safeguards

1. Razorpay is the payment direction; confirmed provider state, not an untrusted client assertion, governs payment-dependent activation.
2. Verified organisation requests of up to 25 learner seats use standard rate direction; requests above 25 require a custom quote and separate requests do not accumulate into the threshold.
3. If payment succeeds but access does not activate, show known status and offer human investigation; do not ask a user to pay again simply because activation is delayed.
4. Normal Academy messages go only to the active address; verified-secondary recovery and post-expiry renewal are narrow exceptions.
5. Prices, discounts, refunds, commercial credit terms and actual provider integration are not selected here.

## Dependencies, failures and human authority

Every protected request requires current identity, purpose and independently enforced authority at the relevant boundary; apply this where the component accesses protected data or acts. Required unavailable permission or trace controls block affected work; do not invent a bypass. Design minimised linked evidence and an appropriate human support or review route. This is a conceptual responsibility, not a claim all operations are automatically logged by infrastructure.

- Provider integration, message events, recovery notice details and pricing/financial controls remain open.

## Downstream specification

[[academy-sys-10-payments-communications-specification|SYS-10 specification]] expresses observable requirements and candidate checks; detailed requirements, data models and contracts remain subject to review, and no test has been run. Source conflicts require controlled reconciliation.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted logical system architecture and boundaries from approved sources. |
| v1.0 | 2026-11-23 | Founder approved the initial system-level batch; prior draft preserved. Detailed design, unresolved decisions and later delivery gates remain open. |
