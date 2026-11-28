---
title: "Academy — Infrastructure and Operations System Architecture"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-system-component-tracker-v0.1]]", "[[academy-system-and-component-architecture-v0.1]]", "[[academy-sys-11-infrastructure-operations-specification-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/System-Designs/academy-sys-11-infrastructure-operations-architecture-v0.1.md"
tags: [academy, architecture, system, draft]
---

# SYS-11 — Infrastructure and Operations: System Architecture

> **Draft for review.** A logical responsibility boundary derived from [[academy-aws-infrastructure-and-credit-evidence-v0.1]] and the [[academy-system-and-component-architecture-v0.1|A11 map]]. It is not approval of an individual system, deployment, provider, data schema, API, persona charter, implementation or release. Distinct logical components need not be distinct services.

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
5. Protect existing account and paid-user continuity; no backup restoration, migration, database change or deployment is authorised by this draft.

## Dependencies, failures and human authority

Every protected request requires current identity, purpose and independently enforced authority at the relevant boundary; apply this where the component accesses protected data or acts. Required unavailable permission or trace controls block affected work; do not invent a bypass. Design minimised linked evidence and an appropriate human support or review route. This is a conceptual responsibility, not a claim all operations are automatically logged by infrastructure.

- Reconcile P001/P002/P003 and historical RLS individually before incompatible final technical choices; assess P007/P010 and other inherited ADRs as relevant.
- Production recovery strategy, reuse, cost ceiling, alerting and credentials remain open.

## Downstream specification

[[academy-sys-11-infrastructure-operations-specification-v0.1|SYS-11 draft specification]] expresses observable requirements and candidate checks; requirements, data models and contracts remain subject to review, and no test has been run. Source conflicts require controlled reconciliation.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted logical system architecture and boundaries from approved sources. |
