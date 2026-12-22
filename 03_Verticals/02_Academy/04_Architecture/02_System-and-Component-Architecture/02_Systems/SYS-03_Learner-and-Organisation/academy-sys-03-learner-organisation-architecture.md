---
title: "Academy — Learner and Organisation Management System Architecture"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-sys-03-learner-organisation-architecture-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-system-component-tracker-v0.1]]", "[[academy-system-and-component-architecture-v0.1]]", "[[academy-sys-03-learner-organisation-specification]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/02_Systems/SYS-03_Learner-and-Organisation/academy-sys-03-learner-organisation-architecture.md"
tags: [academy, architecture, system, locked]
---

# SYS-03 — Learner and Organisation Management: System Architecture

> **Founder-approved and locked initial architecture.** A logical responsibility boundary derived from [[academy-product-scope-and-first-release-boundary]] and the [[academy-system-and-component-architecture-v0.1|A11 map]]. It approves the initial logical system architecture, not a deployment, provider, data schema, API, persona charter, implementation or release. Distinct logical components need not be distinct services.

## Purpose and components

| Tracker ID | Logical component | Responsibility and boundary |
|---|---|---|
| CMP-04 | Learner and organisation accounts | Maintain distinct direct and sponsored account contexts, organisation verification and authorised relationships. |
| CMP-05 | Invitations, cohorts and assignments | Maintain organisation delegation, cohort relationships, scoped invitation reservations and separately assigned faculty and assessors. |

## Architectural responsibilities and safeguards

1. Organisation may explore the free experience before verification, but paid organisation actions and invitations require Quintuple verification.
2. An authorised owner, admin or delegated coordinator invites only within delegated scope; an invitation reserves a seat with selected entitlements for seven days, and cancellation or expiry releases the reservation.
3. Reject addresses already associated with any Academy account, including inactive verified and expired-but-associated secondary addresses, without revealing account details; prevent duplicate pending invitations.
4. An organisation cannot appoint Quintuple faculty or assessors; Quintuple controls qualification and individual assignment.
5. When sponsorship ends preserve independently retainable verifiable earned certificates without merging B2C or transferring organisation learning records.

## Dependencies, failures and human authority

Every protected request requires current identity, purpose and independently enforced authority at the relevant boundary; apply this where the component accesses protected data or acts. Required unavailable permission or trace controls block affected work; do not invent a bypass. Design minimised linked evidence and an appropriate human support or review route. This is a conceptual responsibility, not a claim all operations are automatically logged by infrastructure.

- Verification evidence, replacement-owner handling, invitation race handling and exact offboarding workflow remain open.

## Downstream specification

[[academy-sys-03-learner-organisation-specification|SYS-03 specification]] expresses observable requirements and candidate checks; detailed requirements, data models and contracts remain subject to review, and no test has been run. Source conflicts require controlled reconciliation.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted logical system architecture and boundaries from approved sources. |
| v1.0 | 2026-11-23 | Founder approved the initial system-level batch; prior draft preserved. Detailed design, unresolved decisions and later delivery gates remain open. |
