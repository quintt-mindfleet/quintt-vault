---
title: "Academy — Support and Governance Review System Specification"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-sys-08-support-governance-specification-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-sys-08-support-governance-architecture-v1.0]]", "[[academy-system-component-tracker-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/System-Specifications/academy-sys-08-support-governance-specification-v1.0.md"
tags: [academy, specification, requirements, locked]
---

# SPEC-08 — Support and Governance Review

> **Founder-approved and locked initial system-level requirement set, not implementation-ready approval.** Derived from [[academy-product-scope-and-first-release-boundary-v0.4]] and [[academy-sys-08-support-governance-architecture-v1.0|SYS-08 architecture]]. Identifiers trace to the approved starting system inventory; source documents govern if text conflicts. Test examples are candidate acceptance checks, not evidence of executed tests. Data models, interfaces, test fixtures, roles and operational procedures remain later work.

## Requirements

| ID | Requirement | Trace |
|---|---|---|
| SPEC-08-R01 | Orbi may use approved support information and task-relevant authorised account facts; it does not automatically issue refunds or change accounts. | SYS-08; see component map |
| SPEC-08-R02 | Free Orbi support has a daily limit whose quantity and reset remain undecided; when exhausted explain the limit and preserve a direct human request route. | SYS-08; see component map |
| SPEC-08-R03 | Pris advises on designated disclosures and authorised purpose- and lesson-scoped audits; independent controls enforce decisions and private conversations are not blanket-monitored. | SYS-08; see component map |
| SPEC-08-R04 | All denied persona requests remain blocked pending Founder review through Nex; approvals are request-specific and cannot bypass applicable consent, privacy or organisation checks. | SYS-08; see component map |
| SPEC-08-R05 | Confirm request status and provide only supportable response windows; urgent matters may route to authorised humans without granting the denied access. | SYS-08; see component map |

## Candidate acceptance checks

| ID | Scenario and expected outcome |
|---|---|
| SPEC-08-T01 | A learner can submit a human-support request even when the free AI-support allowance is exhausted. |
| SPEC-08-T02 | An Orbi request for a sensitive chat without required approval is blocked and reviewed without giving human staff blanket access. |
| SPEC-08-T03 | Pris advice to allow is insufficient by itself to grant a protected disclosure. |

## Open items and dependencies

- Free limit, reset, routing, capacity, response windows and denial queue recovery remain open; no safe alternative is currently approved.

Before release, define detailed cases and use synthetic/mock data where possible; record expected and actual results and an authorised human review. Necessary failed security or safety tests block the affected capability until fixed, retested and separately approved. No selected service or compliance claim follows.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted initial requirements and candidate acceptance checks from approved directions and system boundary. |
| v1.0 | 2026-11-23 | Founder approved the initial system-level batch; prior draft preserved. Detailed design, unresolved decisions and later delivery gates remain open. |
