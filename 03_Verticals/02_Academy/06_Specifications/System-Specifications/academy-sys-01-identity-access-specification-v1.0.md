---
title: "Academy — Identity and Access System Specification"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-sys-01-identity-access-specification-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-sys-01-identity-access-architecture-v1.0]]", "[[academy-system-component-tracker-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/System-Specifications/academy-sys-01-identity-access-specification-v1.0.md"
tags: [academy, specification, requirements, locked]
---

# SPEC-01 — Identity and Access

> **Founder-approved and locked initial system-level requirement set, not implementation-ready approval.** Derived from [[academy-authorization-architecture-v1.2]] and [[academy-sys-01-identity-access-architecture-v1.0|SYS-01 architecture]]. Identifiers trace to the approved starting system inventory; source documents govern if text conflicts. Test examples are candidate acceptance checks, not evidence of executed tests. Data models, interfaces, test fixtures, roles and operational procedures remain later work.

## Requirements

| ID | Requirement | Trace |
|---|---|---|
| SPEC-01-R01 | One email belongs to only one Academy account; separate accounts and different addresses apply to direct and each sponsored relationship. | SYS-01; see component map |
| SPEC-01-R02 | A user can have up to two associated addresses, one active; securely signed-in users can switch between verified addresses without a fresh code for every ordinary switch. | SYS-01; see component map |
| SPEC-01-R03 | Adding a secondary requires a code to active A and a separate code to B; B2B organisation approval applies. A secondary unused for 30 days loses verification, with a five-day reminder and a 15-day direct-renewal period after expiry; after it verify through active A first. | SYS-01; see component map |
| SPEC-01-R04 | When active A is inaccessible, an unexpired verified secondary may receive a recovery code; where no eligible address is accessible, no support override is assumed. | SYS-01; see component map |
| SPEC-01-R05 | If required checks cannot complete, protected access stays blocked; no client-supplied scope, model prompt or caller assertion alone confers authority. | SYS-01; see component map |

## Candidate acceptance checks

| ID | Scenario and expected outcome |
|---|---|
| SPEC-01-T01 | A person has separate B2C and organisation accounts: requesting organisation records from the personal account is denied. |
| SPEC-01-T02 | A revoked assignment or entitlement is rechecked on next protected access; unrelated independently authorised access remains. |
| SPEC-01-T03 | An expired secondary cannot be used for recovery; eligible direct renewal is distinguished from verified status. |

## Open items and dependencies

- Cognito pools, agent credentials and current-context propagation remain open; P001/P002/P003 and the historical data/RLS design require applicable review.
- Exact clock boundaries, pending-address reservations, session and recovery details remain to be specified.

Before release, define detailed cases and use synthetic/mock data where possible; record expected and actual results and an authorised human review. Necessary failed security or safety tests block the affected capability until fixed, retested and separately approved. No selected service or compliance claim follows.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted initial requirements and candidate acceptance checks from approved directions and system boundary. |
| v1.0 | 2026-11-23 | Founder approved the initial system-level batch; prior draft preserved. Detailed design, unresolved decisions and later delivery gates remain open. |
