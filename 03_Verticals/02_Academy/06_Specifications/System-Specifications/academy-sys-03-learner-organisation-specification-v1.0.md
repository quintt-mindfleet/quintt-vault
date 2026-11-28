---
title: "Academy — Learner and Organisation Management System Specification"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-sys-03-learner-organisation-specification-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-sys-03-learner-organisation-architecture-v1.0]]", "[[academy-system-component-tracker-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/System-Specifications/academy-sys-03-learner-organisation-specification-v1.0.md"
tags: [academy, specification, requirements, locked]
---

# SPEC-03 — Learner and Organisation Management

> **Founder-approved and locked initial system-level requirement set, not implementation-ready approval.** Derived from [[academy-product-scope-and-first-release-boundary-v0.4]] and [[academy-sys-03-learner-organisation-architecture-v1.0|SYS-03 architecture]]. Identifiers trace to the approved starting system inventory; source documents govern if text conflicts. Test examples are candidate acceptance checks, not evidence of executed tests. Data models, interfaces, test fixtures, roles and operational procedures remain later work.

## Requirements

| ID | Requirement | Trace |
|---|---|---|
| SPEC-03-R01 | Organisation may explore the free experience before verification, but paid organisation actions and invitations require Quintuple verification. | SYS-03; see component map |
| SPEC-03-R02 | An authorised owner, admin or delegated coordinator invites only within delegated scope; an invitation reserves a seat with selected entitlements for seven days, and cancellation or expiry releases the reservation. | SYS-03; see component map |
| SPEC-03-R03 | Reject addresses already associated with any Academy account, including inactive verified and expired-but-associated secondary addresses, without revealing account details; prevent duplicate pending invitations. | SYS-03; see component map |
| SPEC-03-R04 | An organisation cannot appoint Quintuple faculty or assessors; Quintuple controls qualification and individual assignment. | SYS-03; see component map |
| SPEC-03-R05 | When sponsorship ends preserve independently retainable verifiable earned certificates without merging B2C or transferring organisation learning records. | SYS-03; see component map |

## Candidate acceptance checks

| ID | Scenario and expected outcome |
|---|---|
| SPEC-03-T01 | An expired invitation releases its reservation; resend is a new invitation after fresh checks. |
| SPEC-03-T02 | An organisation administrator cannot retrieve another organisation’s learners or a learner’s separate B2C account. |
| SPEC-03-T03 | A faculty role alone does not confer assessor access to an unassigned submission. |

## Open items and dependencies

- Verification evidence, replacement-owner handling, invitation race handling and exact offboarding workflow remain open.

Before release, define detailed cases and use synthetic/mock data where possible; record expected and actual results and an authorised human review. Necessary failed security or safety tests block the affected capability until fixed, retested and separately approved. No selected service or compliance claim follows.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted initial requirements and candidate acceptance checks from approved directions and system boundary. |
| v1.0 | 2026-11-23 | Founder approved the initial system-level batch; prior draft preserved. Detailed design, unresolved decisions and later delivery gates remain open. |
