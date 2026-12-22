---
title: "Academy — Identity and Access System Architecture"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-sys-01-identity-access-architecture-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-system-component-tracker-v0.1]]", "[[academy-system-and-component-architecture-v0.1]]", "[[academy-sys-01-identity-access-specification]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/02_Systems/SYS-01_Identity-and-Access/academy-sys-01-identity-access-architecture.md"
tags: [academy, architecture, system, locked]
---

# SYS-01 — Identity and Access: System Architecture

> **Founder-approved and locked initial architecture.** A logical responsibility boundary derived from [[academy-authorization-architecture]] and the [[academy-system-and-component-architecture-v0.1|A11 map]]. It approves the initial logical system architecture, not a deployment, provider, data schema, API, persona charter, implementation or release. Distinct logical components need not be distinct services.

## Purpose and components

| Tracker ID | Logical component | Responsibility and boundary |
|---|---|---|
| CMP-01 | Human identity | Establish a verified signed-in Academy account; resolve one active address and its approved verification and recovery state without merging identities. |
| CMP-02 | AI and service identity | Identify the actual persona or delegated actor separately from requesting human and technical service credentials; bind trustworthy current task and account context. |
| CMP-03 | Independent policy enforcement | Evaluate actor, action, resource, purpose, current role, relationship, entitlement, consent and relevant restrictions; deny by default at every protected boundary. |

## Architectural responsibilities and safeguards

1. One email belongs to only one Academy account; separate accounts and different addresses apply to direct and each sponsored relationship.
2. A user can have up to two associated addresses, one active; securely signed-in users can switch between verified addresses without a fresh code for every ordinary switch.
3. Adding a secondary requires a code to active A and a separate code to B; B2B organisation approval applies. A secondary unused for 30 days loses verification, with a five-day reminder and a 15-day direct-renewal period after expiry; after it verify through active A first.
4. When active A is inaccessible, an unexpired verified secondary may receive a recovery code; where no eligible address is accessible, no support override is assumed.
5. If required checks cannot complete, protected access stays blocked; no client-supplied scope, model prompt or caller assertion alone confers authority.

## Dependencies, failures and human authority

Every protected request requires current identity, purpose and independently enforced authority at the relevant boundary; apply this where the component accesses protected data or acts. Required unavailable permission or trace controls block affected work; do not invent a bypass. Design minimised linked evidence and an appropriate human support or review route. This is a conceptual responsibility, not a claim all operations are automatically logged by infrastructure.

- Cognito pools, agent credentials and current-context propagation remain open; P001/P002/P003 and the historical data/RLS design require applicable review.
- Exact clock boundaries, pending-address reservations, session and recovery details remain to be specified.

## Downstream specification

[[academy-sys-01-identity-access-specification|SYS-01 specification]] expresses observable requirements and candidate checks; detailed requirements, data models and contracts remain subject to review, and no test has been run. Source conflicts require controlled reconciliation.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted logical system architecture and boundaries from approved sources. |
| v1.0 | 2026-11-23 | Founder approved the initial system-level batch; prior draft preserved. Detailed design, unresolved decisions and later delivery gates remain open. |
