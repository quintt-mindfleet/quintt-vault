---
title: "Academy Level 2 — Data, service and operational boundaries"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-data-service-and-operational-boundaries-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-operating-architecture-v1.1]]", "[[academy-persona-foundation-architecture-v1.0]]", "[[academy-corpus-and-persona-knowledge-boundary-v1.1]]", "[[academy-sys-11-infrastructure-operations-architecture-v1.0]]", "[[academy-sys-09-trace-safety-architecture-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-11_Infrastructure-and-Operations/academy-l2-data-service-and-operational-boundaries-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Data, service and operational boundaries

> **Founder-approved at stated scope (D-474).** Extends existing logical responsibilities without amending locked sources, approving open decisions or authorising implementation. Candidate checks are not test results.

## Purpose and scope

[[academy-operating-architecture-v1.1|Operating Architecture]] §§5–7, [[academy-persona-foundation-architecture-v1.0|Persona Foundation]] §§3–7 and [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus Boundary]] §§1–3 require controlled data, model and operational interfaces. The initial SYS-11 document names CMP-24/25 without mapping these dependencies in one place. This draft is logical Level 2 architecture, not an infrastructure design, deployment or an approved production choice.

## Service and data boundaries

| Interface | Logical responsibility | Constraint |
|---|---|---|
| Account, organisation and data | CMP-24 exposes only independently authorised data to the acting user, persona or service for the stated task and organisation. Use distinct identities and credentials; enforce at every protected boundary. | Shared infrastructure does not share authority or records. Fresh local PostgreSQL is the later local direction, with PostgreSQL-enforced policy and independent controls at files, tools and services. It is not the only permitted store; database/schema and production product remain open. |
| Teaching content and files | Receive only human-approved, versioned source and asset outputs from CMP-09; deliver or retrieve only after independent permission checks. S3 is intended for approved files/audio. | The vault is an authoring source, not presumed runtime. No existing S3 bucket, migration, upload or access is assumed. Metadata alone does not enforce access. |
| AI/model interface | Send only authorised task-needed context to a model/fallback individually assessed for persona, task, privacy, location, permission, quality and cost. Keep model separate from persona identity. | No provider training on learner data without explicit approval; no production model/provider is selected. LiteLLM is a local-testing option, not a production mandate. India learner-data storage and AI processing direction applies; the US/EU exception is limited to fictional project processing and excludes learner records and review conversations. |
| Tools and delegated actions | Accept a separately authorised request with purpose, actors, data/action scope and independently checked credentials; guard duplicate execution and report actual or uncertain outcome. | No persona receives unrestricted credentials, inherited grants or authority to change its own charter. Human-controlled tool changes, excess investigation and safe failure require design and review. |
| Monitor, recover and pause | CMP-25 supports scoped operational health, audit access, incident response and recovery with SYS-09; preserve minimised correlation and separate private content. | If required permission or trace fails, block affected interactions absent an approved safe process. Founder can pause capability/persona/all and approves restart after a kill-switch pause; no other operator is appointed here. |
| Continuity and cost | Plan backup/recovery and cost visibility, including aggregate Tutor usage without retaining full chats for cost accounting. Consider AWS credits, terms and eligible charges before commitment. | AWS-first is direction, not evidence of live resources or a selected RDS/Aurora deployment. No Tutor cap or extra charge is selected. Production/migration/cutover and existing-user continuity require separate authority and decisions. |

## Open choices and candidate verification

Production topology, trust implementation, network and service identities, provider/location evidence, trace retention, alert thresholds, human operations, restoration/incident handling and cost ceilings remain open. Current Academy fresh-build decision makes legacy Academy constraints historical by default; applicable current obligations and non-legacy canon still require review. Proposed unexecuted checks include cross-organisation access, unapproved model fallback, protected file retrieval, tool duplicate handling, permission/trace outage, pause and controlled restart, and backup recovery under separately authorised test scope. No database, cloud or repository action follows from this draft.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted Level 2 architecture detail from approved foundational sources; decisions and proposed checks remain open. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-474); open decisions and unexecuted checks remain. |
