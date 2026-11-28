---
title: "Academy — Programme and Entitlement Management System Specification"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-sys-04-programme-entitlements-specification-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-sys-04-programme-entitlements-architecture-v1.0]]", "[[academy-system-component-tracker-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/System-Specifications/academy-sys-04-programme-entitlements-specification-v1.0.md"
tags: [academy, specification, requirements, locked]
---

# SPEC-04 — Programme and Entitlement Management

> **Founder-approved and locked initial system-level requirement set, not implementation-ready approval.** Derived from [[academy-authorization-architecture-v1.2]] and [[academy-sys-04-programme-entitlements-architecture-v1.0|SYS-04 architecture]]. Identifiers trace to the approved starting system inventory; source documents govern if text conflicts. Test examples are candidate acceptance checks, not evidence of executed tests. Data models, interfaces, test fixtures, roles and operational procedures remain later work.

## Requirements

| ID | Requirement | Trace |
|---|---|---|
| SPEC-04-R01 | AG can be purchased separately; FDE learner purchase is the AG + FDE bundle. Free viewing does not start paid validity; sponsored learner must accept the invitation first. | SYS-04; see component map |
| SPEC-04-R02 | Two free FDE lessons are available before AG completion without teaching Tutor; beyond that preview full AG completion must be verified, certificate issuance may be pending and no external equivalence is approved for now. | SYS-04; see component map |
| SPEC-04-R03 | A single seat may contain multiple entitlements; remove AG independently and assess its credit while FDE remains active. | SYS-04; see component map |
| SPEC-04-R04 | On formal programme removal: up to 20% of completed paid content returns one full programme credit, >20% through 50% half, and >50% none; combine two halves only within the same programme. | SYS-04; see component map |
| SPEC-04-R05 | Temporary suspension does not itself trigger credit and the original expiry does not automatically pause; a separately authorised exception may apply. | SYS-04; see component map |

## Candidate acceptance checks

| ID | Scenario and expected outcome |
|---|---|
| SPEC-04-T01 | At exactly 20% issue one full programme credit; at exactly 50% issue half; above 50% issue none, subject to approved operation. |
| SPEC-04-T02 | An entitled learner may view the FDE preview before AG completion but is denied the next FDE lesson until full completion is verified. |
| SPEC-04-T03 | An FDE credit does not itself grant the AG component or standalone FDE purchase. |

## Open items and dependencies

- Completion verification evidence, paid activation ordering, programme credit value/validity and transition of existing learners remain open.

Before release, define detailed cases and use synthetic/mock data where possible; record expected and actual results and an authorised human review. Necessary failed security or safety tests block the affected capability until fixed, retested and separately approved. No selected service or compliance claim follows.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted initial requirements and candidate acceptance checks from approved directions and system boundary. |
| v1.0 | 2026-11-23 | Founder approved the initial system-level batch; prior draft preserved. Detailed design, unresolved decisions and later delivery gates remain open. |
