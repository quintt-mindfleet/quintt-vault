---
title: "Academy — Infrastructure and Operations Detailed Specification"
type: vertical-kb
status: locked
version: v1.1
supersedes: "[[academy-infrastructure-operations-detailed-specification-v1.0]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, cfopod, pmopod]
related: ["[[academy-sys-11-infrastructure-operations-architecture-v1.0]]", "[[academy-aws-infrastructure-and-credit-evidence-v0.1]]", "[[academy-persona-foundation-architecture-v1.0]]", "[[academy-architecture-reconciliation-register-v0.1]]", "[[academy-pmo-master-index-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-infrastructure-operations-detailed-specification-v1.1.md"
tags: [academy, specification, infrastructure, operations, security, locked]
---

# Academy — Infrastructure and Operations Detailed Specification

> **Founder-approved initial specification, not build-ready.** Covers SYS-11/CMP-24–25 and supporting controls across systems. [[academy-sys-11-infrastructure-operations-architecture-v1.0|SYS-11 architecture]], [[academy-authorization-architecture-v1.2|Authorization]] and [[academy-governance-ethics-privacy-security-requirements-v0.3|Governance]] govern if this synthesis conflicts. Selected decision trace and candidate tests are incomplete and unexecuted. This is not authority to access AWS/Supabase, create a database, restore data, deploy, incur charges or release.

## 1. Requirements and selected decision trace

| ID | Requirement / source | Boundary / checks | Still open |
|---|---|---|---|
| IO-01 | AWS-first and PostgreSQL-centred are directions; fresh local PostgreSQL is the later local-development direction. Other justified databases/services remain possible; no production RDS/Aurora or one-database mandate is selected. **D-003**, **D-127**, **D-375**. | CMP-24; IO-T01 | Topology, environment separation, engine choice and cost/approval. |
| IO-02 | Approved policies must become real PostgreSQL-enforced controls where protected data is held there, supplemented by independently enforced file, tool, API and action boundaries. Identity and task context are trustworthy, not model prompts or user-supplied grants. Persona Foundation §§1–3, 6; Authorization §§2, 7–8. | CMP-03/24; IO-T02 | Exact role/RLS implementation, trusted context propagation, admin bypass and verification; no executable policy is asserted. |
| IO-03 | India is the target for learner-data storage and AI processing; the US/EU exception is limited to fictional educational project processing, not automatically learner records/review conversations. Assess actual data flow, provider terms and location before use. **D-040**, **D-315**. | CMP-24; IO-T03 | Verified provider capabilities, backups/logging location and qualified privacy/legal review. |
| IO-04 | Assess each model/provider and fallback for intended persona/task, safety, terms, data handling, geography and cost; provide minimum necessary context and no learner-data provider training without separate explicit approval and applicable safeguards. **D-065**, **D-311–314**. | CMP-24; IO-T04 | Provider choice, fallback triggers, contracts, change monitoring and technical controls. |
| IO-05 | S3 is intended for files/audio; Founder uploads approved output after team generation/QC, using approved non-overwriting `Audio/` keys and lineage. **D-130–132**, **D-134**. | CMP-09/10/24; IO-T05 | Actual bucket, URL, access paths, operation, rights and release evidence. No audio/S3 action claimed. |
| IO-06 | Treat existing AWS credit and billing evidence as cost evidence, not proof of live resources, usable credits for a particular charge, location or permissions. Separately authorised read-only inventory precedes reuse decisions; verify credit terms, spending and ongoing costs. **D-375**; [[academy-aws-infrastructure-and-credit-evidence-v0.1|AWS evidence]]. | CMP-24/25; IO-T06 | Resource inventory, credit eligibility, alert thresholds, cost model and budget ownership. Credit is not a spending cap. |
| IO-07 | Preserve existing users/enrolments and commercial obligations for later assessment; no assumption that old system is a fresh-build blueprint. Backup/restore/migration/cutover require separate scope and authority. **D-002–004**, **D-086**. | CMP-24/25; IO-T07 | Record inventory, mapping, integrity, migration and contingency; three reported paid AG users are not independently verified by billing. |
| IO-08 | Founder's decision not to test restore applies only to previous system. Define and test the new production recovery approach before release, with authorised evidence; do not claim backup recoverability from a backup alone. **D-042**. | CMP-25; IO-T08 | Recovery objectives, restore process, test environment, authorised operators and frequency. No backup or restore action is authorised now. |
| IO-09 | Access for human personnel and services follows approved role, current need and scope, with periodic review and removal upon end; separately manage credentials and do not give personas unrestricted database credentials. **D-068**, **D-323**, Authorization §§2, 8. | CMP-02/03/24; IO-T09 | Identity provider/service identity, credential lifecycle, privileged break-glass and monitoring. |
| IO-10 | Required permission/trace failure blocks affected interaction, no unapproved bypass; ensure independently authorised reading/support where technically possible. **D-306–309**, **D-359**. | CMP-03/20/21/25; IO-T10 | Outage, queue and safe alternative design; no automatic alternative approved. |
| IO-11 | Support Founder-controlled pause at capability, persona or all-persona scope; safely stop or flag in-flight work, notify and recheck authority on recovery; Founder approves restart. **D-210–211**, **D-310**, Persona Foundation §6. | CMP-21/25; IO-T11 | Control implementation, staffing, propagation, independent human support and tested procedures. |
| IO-12 | Record, contain and escalate potential security/privacy incidents proportionately; document obligations, controls and obtain appropriate qualified review before release. **D-041**, **D-067**, **D-071**. | CMP-20/25; IO-T12 | Severity, owner, evidence retention, notification and legal review; no statutory deadline invented. |
| IO-13 | Apply [[academy-fresh-build-legacy-applicability-decision-v1.0|D-435]]: old Academy legacy ADRs and historical data/RLS are reference, not fresh-build requirements by default. Assess technology choices against current approved Academy obligations and applicable non-legacy canonical governance; explicitly approve any legacy idea before fresh adoption. Preserve independent privacy, security, location and enforcement controls. | CMP-24/25; IO-T13 | Current-source trace, open model/storage decisions and qualified risk evidence; no legacy numerical gate adopted by this requirement. |
| IO-14 | Initial UAT uses mock/synthetic data where possible, with actual expected/actual results and authorised human review. Failure of required safety controls blocks affected capability until corrected, retested and separately approved. **D-044**, **D-185**; Persona Foundation §7. | CMP-25; IO-T14 | Fixture scope, security verification, release gates and real-data authority. |

## 2. Operational evidence and change lifecycle

**Plan → verify → approve → operate → review** is a proposed process, not a running environment. Before an infrastructure choice, document purpose, data categories and flows, actor/tenant boundaries, geography, security, cost and affected current approved decisions and applicable non-legacy canonical obligations; verify actual evidence and obtain appropriate approvals. Local testing, read-only inventory, production access, migration, deployment, recovery tests and release are separate actions requiring their own scope and authority. A billing line cannot prove a resource exists or is safe to reuse.

For a model, storage, policy or provider change, assess affected personas, learners, systems, ADRs, privacy and rollback; retest relevant controls and record authorised decision before use. Observability should be minimised and access-controlled; cost reporting is aggregate where possible and is not blanket chat capture. A pause, outage or suspected incident must not create a policy bypass or unconfirmed success claim.

## 3. Candidate acceptance checks — not executed

| ID | Scenario and expected outcome |
|---|---|
| IO-T01 | Proposal assumes all systems require one database or that existing Aurora is selected: reject assumption; compare justified options after authorisation. |
| IO-T02 | Application path is bypassed and cross-organisation protected PostgreSQL data is requested: database-enforced applicable policy denies; separate file/tool boundaries also checked. |
| IO-T03 | Provider claims India hosting but learner context or logs are processed elsewhere: do not approve use until actual data flows and applicable rules are reviewed. |
| IO-T04 | Fallback is available but has no approved task/privacy/location assessment: do not use. |
| IO-T05 | Replacing approved audio: retain original and use approved new object-key revision after team QC and Founder upload; no live bucket assumed. |
| IO-T06 | Credit report shows past database spend: do not assert live database, resource ownership or charge eligibility without independent verification. |
| IO-T07 | A proposed fresh build would overwrite existing user data: block pending separately authorised continuity, migration and cutover plan. |
| IO-T08 | Previous backup exists but restore was not tested: report recoverability unknown; define and later test new-production recovery separately. |
| IO-T09 | Service/persona attempts to use unrestricted credentials or former staff retain access: independently deny/remove under approved access process. |
| IO-T10 | Permission or required trace service fails: block affected interaction; preserve independently authorised functions where feasible and no unapproved bypass. |
| IO-T11 | Founder pauses a persona mid-action: stop safely where possible, flag completed/unstoppable effects, inform and require Founder-approved restart with rechecks. |
| IO-T12 | Potential privacy incident is observed before cause established: contain where safe and escalate to accountable human; assess communications with qualified review. |
| IO-T13 | A proposal treats a legacy numerical retrieval gate as mandatory solely because it appears in an old ADR: reject that inference; check current approved fresh requirements and applicable non-legacy canon, then obtain any required approval for a new choice. |
| IO-T14 | Required isolation or recovery test fails: record actual result, block affected capability and retest after fix before release approval. |

## 4. Remaining work

Perform authorised resource/credit evidence collection later; assess current approved decisions and applicable non-legacy canonical obligations, and author environments, data classification, infrastructure contracts, threat model, backup/restore, incident and cost procedures with qualified review. Set measured recovery objectives, capacity and ownership based on evidence rather than inventing numbers. No infrastructure, AWS account, Supabase project, old code or learner record was inspected or changed here.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted infrastructure and operations requirements, evidence boundaries and candidate checks from selected sources. |
| v1.0 | 2026-11-23 | Founder approved the reviewed initial document; prior draft preserved. Open decisions, detailed contracts, unexecuted tests and readiness gates remain. |
| v1.1 | 2026-11-23 | Applied approved D-435 fresh-baseline reference corrections under [[academy-fresh-baseline-legacy-reference-controlled-correction-proposal-v1.0|controlled proposal]] (D-437); other approved requirements and unexecuted checks retained. |
