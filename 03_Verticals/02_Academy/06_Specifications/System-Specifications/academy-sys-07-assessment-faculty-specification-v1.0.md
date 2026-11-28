---
title: "Academy — Assessment, Faculty and Certification System Specification"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-sys-07-assessment-faculty-specification-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-sys-07-assessment-faculty-architecture-v1.0]]", "[[academy-system-component-tracker-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/System-Specifications/academy-sys-07-assessment-faculty-specification-v1.0.md"
tags: [academy, specification, requirements, locked]
---

# SPEC-07 — Assessment, Faculty and Certification

> **Founder-approved and locked initial system-level requirement set, not implementation-ready approval.** Derived from [[academy-assessment-and-certification-architecture-v1.2]] and [[academy-sys-07-assessment-faculty-architecture-v1.0|SYS-07 architecture]]. Identifiers trace to the approved starting system inventory; source documents govern if text conflicts. Test examples are candidate acceptance checks, not evidence of executed tests. Data models, interfaces, test fixtures, roles and operational procedures remain later work.

## Requirements

| ID | Requirement | Trace |
|---|---|---|
| SPEC-07-R01 | Quintuple controls AG/FDE curricula, faculty and assessment; organisations may nominate but cannot appoint Quintuple assessors. | SYS-07; see component map |
| SPEC-07-R02 | The assigned approved human makes independent formal assessment decisions; AI recommendations and FDE 0–4 advisory scores do not independently certify. | SYS-07; see component map |
| SPEC-07-R03 | AG FQP study requires verified full AG completion including formal requirements; certificate issuance may follow. Experienced-entry FDE FQP uses application and fictional practical pre-check, not mandatory FDE completion. | SYS-07; see component map |
| SPEC-07-R04 | FDE evidence includes at least one actual application run or test for certification; learner and reviewer use local VS Code/OpenCode and submit ZIP evidence; no mandatory live demo. | SYS-07; see component map |
| SPEC-07-R05 | A technical interruption does not automatically fail an attempt; a valid pre-expiry submission may be assessed after expiry, without extending other entitlements automatically. | SYS-07; see component map |

## Candidate acceptance checks

| ID | Scenario and expected outcome |
|---|---|
| SPEC-07-T01 | An assessor without an explicit current assignment cannot read a protected submission or keys. |
| SPEC-07-T02 | A formal assessment outcome cannot be issued solely because an AI returned a score. |
| SPEC-07-T03 | An interrupted review is routed fairly instead of automatically marked failed. |

## Open items and dependencies

- Assessment standards, assessor capacity, evidence retention, verified certificate delivery and challenge handling require individual specifications and qualified review.

Before release, define detailed cases and use synthetic/mock data where possible; record expected and actual results and an authorised human review. Necessary failed security or safety tests block the affected capability until fixed, retested and separately approved. No selected service or compliance claim follows.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted initial requirements and candidate acceptance checks from approved directions and system boundary. |
| v1.0 | 2026-11-23 | Founder approved the initial system-level batch; prior draft preserved. Detailed design, unresolved decisions and later delivery gates remain open. |
