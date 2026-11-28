---
title: "Academy — Infrastructure and Operations System Specification"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-sys-11-infrastructure-operations-specification-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-sys-11-infrastructure-operations-architecture-v1.0]]", "[[academy-system-component-tracker-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/System-Specifications/academy-sys-11-infrastructure-operations-specification-v1.0.md"
tags: [academy, specification, requirements, locked]
---

# SPEC-11 — Infrastructure and Operations

> **Founder-approved and locked initial system-level requirement set, not implementation-ready approval.** Derived from [[academy-aws-infrastructure-and-credit-evidence-v0.1]] and [[academy-sys-11-infrastructure-operations-architecture-v1.0|SYS-11 architecture]]. Identifiers trace to the approved starting system inventory; source documents govern if text conflicts. Test examples are candidate acceptance checks, not evidence of executed tests. Data models, interfaces, test fixtures, roles and operational procedures remain later work.

## Requirements

| ID | Requirement | Trace |
|---|---|---|
| SPEC-11-R01 | AWS-first and PostgreSQL-centred are directions, not a requirement that PostgreSQL be the only store or that each system have its own database. | SYS-11; see component map |
| SPEC-11-R02 | Fresh local PostgreSQL is the local development direction; RDS versus Aurora, other databases, production configurations and any existing-resource reuse remain open. | SYS-11; see component map |
| SPEC-11-R03 | S3 is the intended direction for approved audio/files; storage and AI processing for learner data target India, with the limited fictional-project exception not extending to learner records. | SYS-11; see component map |
| SPEC-11-R04 | Assess AWS credits, eligible charge types, provider terms, current resource inventory, security and ongoing costs before commitments; the supplied billing report is not a live inventory. | SYS-11; see component map |
| SPEC-11-R05 | Protect existing account and paid-user continuity; no backup restoration, migration, database change or deployment is authorised by this document. | SYS-11; see component map |

## Candidate acceptance checks

| ID | Scenario and expected outcome |
|---|---|
| SPEC-11-T01 | A proposed model/provider using learner data cannot be approved until actual data flows and geography have been assessed. |
| SPEC-11-T02 | A file access path cannot bypass organisation and user authorization merely because the database path is protected. |
| SPEC-11-T03 | A recovery plan cannot claim successful restoration without authorised test evidence. |

## Open items and dependencies

- Reconcile P001/P002/P003 and historical RLS individually before incompatible final technical choices; assess P007/P010 and other inherited ADRs as relevant.
- Production recovery strategy, reuse, cost ceiling, alerting and credentials remain open.

Before release, define detailed cases and use synthetic/mock data where possible; record expected and actual results and an authorised human review. Necessary failed security or safety tests block the affected capability until fixed, retested and separately approved. No selected service or compliance claim follows.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted initial requirements and candidate acceptance checks from approved directions and system boundary. |
| v1.0 | 2026-11-23 | Founder approved the initial system-level batch; prior draft preserved. Detailed design, unresolved decisions and later delivery gates remain open. |
