---
title: "Academy — Infrastructure and Operations System Architecture"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-sys-11-infrastructure-operations-architecture-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-system-component-tracker-v0.1]]", "[[academy-system-and-component-architecture-v0.1]]", "[[academy-sys-11-infrastructure-operations-specification]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/02_Systems/SYS-11_Infrastructure-and-Operations/academy-sys-11-infrastructure-operations-architecture.md"
tags: [academy, architecture, system, locked]
---

# SYS-11 — Infrastructure and Operations: System Architecture

> **Founder-approved and locked initial architecture.** A logical responsibility boundary derived from [[academy-aws-infrastructure-and-credit-evidence]] and the [[academy-system-and-component-architecture-v0.1|A11 map]]. It approves the initial logical system architecture, not a deployment, provider, data schema, API, persona charter, implementation or release. Distinct logical components need not be distinct services.

## Purpose and components

| Tracker ID | Logical component | Responsibility and boundary |
|---|---|---|
| CMP-24 | Data, files and model interfaces | Provide controlled storage and service interfaces compatible with approved identity, privacy and purpose limitations. |
| CMP-25 | Monitoring and recovery | Plan security monitoring, recovery, operational observability and protected administrative access without assuming existing infrastructure is reusable. |

## Architectural responsibilities and safeguards

1. AWS-first and PostgreSQL-centred are directions, not a requirement that PostgreSQL be the only store or that each system have its own database.
2. Fresh local PostgreSQL is the local development direction; RDS versus Aurora, other databases, production configurations and any existing-resource reuse remain open.
3. S3 is the intended direction for approved audio/files; storage and AI processing for learner data target India, with the limited fictional-project exception not extending to learner records.
4. Assess AWS credits, eligible charge types, provider terms, current resource inventory, security and ongoing costs before commitments; the supplied billing report is not a live inventory.
5. Protect existing account and paid-user continuity; no backup restoration, migration, database change or deployment is authorised by this document.

## Dependencies, failures and human authority

Every protected request requires current identity, purpose and independently enforced authority at the relevant boundary; apply this where the component accesses protected data or acts. Required unavailable permission or trace controls block affected work; do not invent a bypass. Design minimised linked evidence and an appropriate human support or review route. This is a conceptual responsibility, not a claim all operations are automatically logged by infrastructure.

- Reconcile P001/P002/P003 and historical RLS individually before incompatible final technical choices; assess P007/P010 and other inherited ADRs as relevant.
- Production recovery strategy, reuse, cost ceiling, alerting and credentials remain open.

## Downstream specification

[[academy-sys-11-infrastructure-operations-specification|SYS-11 specification]] expresses observable requirements and candidate checks; detailed requirements, data models and contracts remain subject to review, and no test has been run. Source conflicts require controlled reconciliation.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted logical system architecture and boundaries from approved sources. |
| v1.0 | 2026-11-23 | Founder approved the initial system-level batch; prior draft preserved. Detailed design, unresolved decisions and later delivery gates remain open. |
