---
title: "Academy — Programme and Entitlement Management System Architecture"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-sys-04-programme-entitlements-architecture-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-system-component-tracker-v0.1]]", "[[academy-system-and-component-architecture-v0.1]]", "[[academy-sys-04-programme-entitlements-specification]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/02_Systems/SYS-04_Programme-and-Entitlements/academy-sys-04-programme-entitlements-architecture.md"
tags: [academy, architecture, system, locked]
---

# SYS-04 — Programme and Entitlement Management: System Architecture

> **Founder-approved and locked initial architecture.** A logical responsibility boundary derived from [[academy-authorization-architecture]] and the [[academy-system-and-component-architecture-v0.1|A11 map]]. It approves the initial logical system architecture, not a deployment, provider, data schema, API, persona charter, implementation or release. Distinct logical components need not be distinct services.

## Purpose and components

| Tracker ID | Logical component | Responsibility and boundary |
|---|---|---|
| CMP-06 | Enrolment and validity | Represent each programme entitlement, activation and one-year validity independently, with current access checks. |
| CMP-07 | Seats and programme credits | Maintain one learner-seat allocation with one or more programme entitlements, programme-specific credit eligibility and reservation relationships. |
| CMP-08 | AG completion verification for FDE | Gate FDE study beyond the free preview on verified full Quintuple AG completion, including applicable formal requirements. |

## Architectural responsibilities and safeguards

1. AG can be purchased separately; FDE learner purchase is the AG + FDE bundle. Free viewing does not start paid validity; sponsored learner must accept the invitation first.
2. Two free FDE lessons are available before AG completion without teaching Tutor; beyond that preview full AG completion must be verified, certificate issuance may be pending and no external equivalence is approved for now.
3. A single seat may contain multiple entitlements; remove AG independently and assess its credit while FDE remains active.
4. On formal programme removal: up to 20% of completed paid content returns one full programme credit, >20% through 50% half, and >50% none; combine two halves only within the same programme.
5. Temporary suspension does not itself trigger credit and the original expiry does not automatically pause; a separately authorised exception may apply.

## Dependencies, failures and human authority

Every protected request requires current identity, purpose and independently enforced authority at the relevant boundary; apply this where the component accesses protected data or acts. Required unavailable permission or trace controls block affected work; do not invent a bypass. Design minimised linked evidence and an appropriate human support or review route. This is a conceptual responsibility, not a claim all operations are automatically logged by infrastructure.

- Completion verification evidence, paid activation ordering, programme credit value/validity and transition of existing learners remain open.

## Downstream specification

[[academy-sys-04-programme-entitlements-specification|SYS-04 specification]] expresses observable requirements and candidate checks; detailed requirements, data models and contracts remain subject to review, and no test has been run. Source conflicts require controlled reconciliation.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted logical system architecture and boundaries from approved sources. |
| v1.0 | 2026-11-23 | Founder approved the initial system-level batch; prior draft preserved. Detailed design, unresolved decisions and later delivery gates remain open. |
