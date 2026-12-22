---
title: "Academy — Assessment, Faculty and Certification System Architecture"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-sys-07-assessment-faculty-architecture-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-system-component-tracker-v0.1]]", "[[academy-system-and-component-architecture-v0.1]]", "[[academy-sys-07-assessment-faculty-specification]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/02_Systems/SYS-07_Assessment-Faculty-and-Certification/academy-sys-07-assessment-faculty-architecture.md"
tags: [academy, architecture, system, locked]
---

# SYS-07 — Assessment, Faculty and Certification: System Architecture

> **Founder-approved and locked initial architecture.** A logical responsibility boundary derived from [[academy-assessment-and-certification-architecture]] and the [[academy-system-and-component-architecture-v0.1|A11 map]]. It approves the initial logical system architecture, not a deployment, provider, data schema, API, persona charter, implementation or release. Distinct logical components need not be distinct services.

## Purpose and components

| Tracker ID | Logical component | Responsibility and boundary |
|---|---|---|
| CMP-15 | Assessment evidence and assignment | Separate practice from disclosed formal assessment; route protected evidence to explicitly assigned authorised human assessors. |
| CMP-16 | Faculty qualification and assignment | Maintain distinct application, eligibility, FQP study, human qualification and later assignment steps. |
| CMP-17 | Certificates and challenge | Support authorised certificate outcomes, independent retention and learner feedback, challenge and reassessment under approved rules. |

## Architectural responsibilities and safeguards

1. Quintuple controls AG/FDE curricula, faculty and assessment; organisations may nominate but cannot appoint Quintuple assessors.
2. The assigned approved human makes independent formal assessment decisions; AI recommendations and FDE 0–4 advisory scores do not independently certify.
3. AG FQP study requires verified full AG completion including formal requirements; certificate issuance may follow. Experienced-entry FDE FQP uses application and fictional practical pre-check, not mandatory FDE completion.
4. FDE evidence includes at least one actual application run or test for certification; learner and reviewer use local VS Code/OpenCode and submit ZIP evidence; no mandatory live demo.
5. A technical interruption does not automatically fail an attempt; a valid pre-expiry submission may be assessed after expiry, without extending other entitlements automatically.

## Dependencies, failures and human authority

Every protected request requires current identity, purpose and independently enforced authority at the relevant boundary; apply this where the component accesses protected data or acts. Required unavailable permission or trace controls block affected work; do not invent a bypass. Design minimised linked evidence and an appropriate human support or review route. This is a conceptual responsibility, not a claim all operations are automatically logged by infrastructure.

- Assessment standards, assessor capacity, evidence retention, verified certificate delivery and challenge handling require individual specifications and qualified review.

## Downstream specification

[[academy-sys-07-assessment-faculty-specification|SYS-07 specification]] expresses observable requirements and candidate checks; detailed requirements, data models and contracts remain subject to review, and no test has been run. Source conflicts require controlled reconciliation.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted logical system architecture and boundaries from approved sources. |
| v1.0 | 2026-11-23 | Founder approved the initial system-level batch; prior draft preserved. Detailed design, unresolved decisions and later delivery gates remain open. |
