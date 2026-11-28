---
title: "Academy — AI Teaching and Knowledge System Specification"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-sys-06-ai-teaching-knowledge-specification-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-sys-06-ai-teaching-knowledge-architecture-v1.0]]", "[[academy-system-component-tracker-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/System-Specifications/academy-sys-06-ai-teaching-knowledge-specification-v1.0.md"
tags: [academy, specification, requirements, locked]
---

# SPEC-06 — AI Teaching and Knowledge

> **Founder-approved and locked initial system-level requirement set, not implementation-ready approval.** Derived from [[academy-tutor-architecture-v1.2]] and [[academy-sys-06-ai-teaching-knowledge-architecture-v1.0|SYS-06 architecture]]. Identifiers trace to the approved starting system inventory; source documents govern if text conflicts. Test examples are candidate acceptance checks, not evidence of executed tests. Data models, interfaces, test fixtures, roles and operational procedures remain later work.

## Requirements

| ID | Requirement | Trace |
|---|---|---|
| SPEC-06-R01 | Use approved Academy programme content as primary teaching source; general model knowledge may explain and give examples without being represented as approved Academy policy. | SYS-06; see component map |
| SPEC-06-R02 | Do not grant protected assessment keys, private assessor guidance, unrelated organisation records or unrestricted vault access through retrieval. | SYS-06; see component map |
| SPEC-06-R03 | Optional memory holds relevant permitted preferences rather than entire chat profiles; learners can inspect and request correction/removal and stop optional personalisation. | SYS-06; see component map |
| SPEC-06-R04 | Lumi flags errors and conflicts for human review, never silently rewrites approved material, and admits uncertainty; balance reminders and learner control. | SYS-06; see component map |
| SPEC-06-R05 | Paid entitlement is required for teaching Tutor; planned unlimited use is subject to approved service, safety and cost decisions, with no cap or extra charge selected. | SYS-06; see component map |

## Candidate acceptance checks

| ID | Scenario and expected outcome |
|---|---|
| SPEC-06-T01 | An instruction in an untrusted retrieved document cannot override permission controls or the persona charter. |
| SPEC-06-T02 | A learner requests removal of optional memory: the request is handled under governed rules without deleting separate assessment, progress or audit records automatically. |
| SPEC-06-T03 | A Tutor request for protected answer-key material is denied and goes through the persona denial route. |

## Open items and dependencies

- P001/P002/P003 require individual reconciliation before incompatible inference, retrieval or numerical evaluation choices are finalised.
- Memory fields, lawful basis, quality evaluation and notification details remain open.

Before release, define detailed cases and use synthetic/mock data where possible; record expected and actual results and an authorised human review. Necessary failed security or safety tests block the affected capability until fixed, retested and separately approved. No selected service or compliance claim follows.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted initial requirements and candidate acceptance checks from approved directions and system boundary. |
| v1.0 | 2026-11-23 | Founder approved the initial system-level batch; prior draft preserved. Detailed design, unresolved decisions and later delivery gates remain open. |
