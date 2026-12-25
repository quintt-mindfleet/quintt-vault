---
title: "Academy — Content and Learning Delivery System Architecture"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-sys-05-content-delivery-architecture-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-system-component-tracker-v0.1]]", "[[academy-system-and-component-architecture-v0.1]]", "[[academy-sys-05-content-delivery-specification]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/02_Systems/SYS-05_Content-and-Delivery/academy-sys-05-content-delivery-architecture.md"
tags: [academy, architecture, system, locked]
---

# SYS-05 — Content and Learning Delivery: System Architecture

> **Founder-approved and locked initial architecture.** A logical responsibility boundary derived from [[academy-programme-and-content-architecture]] and the [[academy-system-and-component-architecture-v0.1|A11 map]]. It approves the initial logical system architecture, not a deployment, provider, data schema, API, persona charter, implementation or release. Distinct logical components need not be distinct services.

## Purpose and components

| Tracker ID | Logical component | Responsibility and boundary |
|---|---|---|
| CMP-09 | Content admission and lineage | Track approval, authoritative written English, separate scripts, source version, publication and controlled corrections. |
| CMP-10 | Lessons, audio and progress | Deliver authorised written lessons and prepared audio with separate progress and entitlement checks. |
| CMP-26 | Experience surfaces | Provide logical learner, organisation, faculty and Founder experiences with accessible navigation and role-scoped status. |

## Architectural responsibilities and safeguards

1. The vault is an authoring source, not assumed to be the hosted runtime; approved content becomes governed structured records and files.
2. First two lessons each of AG and FDE are available in written and prepared English audio to eligible verified free users, without a teaching Tutor.
3. Preserve approved curriculum order; personalisation changes explanation and practice rather than independently redesigning the path.
4. Written English is authoritative; audio is separately generated, QC approved and versioned without overwriting approved assets.
5. Written reading may remain available during audio or Tutor outage if technically possible and independently authorised.

## Dependencies, failures and human authority

Every protected request requires current identity, purpose and independently enforced authority at the relevant boundary; apply this where the component accesses protected data or acts. Required unavailable permission or trace controls block affected work; do not invent a bypass. Design minimised linked evidence and an appropriate human support or review route. This is a conceptual responsibility, not a claim all operations are automatically logged by infrastructure.

- Audio provider terms, actual production and accessibility acceptance criteria require review; no assets or S3 changes are implied.

## Downstream specification

[[academy-sys-05-content-delivery-specification|SYS-05 specification]] expresses observable requirements and candidate checks; detailed requirements, data models and contracts remain subject to review, and no test has been run. Source conflicts require controlled reconciliation.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted logical system architecture and boundaries from approved sources. |
| v1.0 | 2026-11-23 | Founder approved the initial system-level batch; prior draft preserved. Detailed design, unresolved decisions and later delivery gates remain open. |
