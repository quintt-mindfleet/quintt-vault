---
title: "Academy — AWS Infrastructure Direction and Credit Evidence"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, cfopod, ethicspod, pmopod]
related:
  - "[[academy-operating-architecture-v0.1]]"
  - "[[academy-persona-foundation-architecture-v0.1]]"
  - "[[academy-authorization-architecture-v1.1]]"
  - "[[academy-corpus-and-persona-knowledge-boundary-v1.1]]"
  - "[[Academy-Platform-Infra-Spec-v1.0]]"
  - "[[academy-pmo-master-index-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/14_Infrastructure/academy-aws-infrastructure-and-credit-evidence-v0.1.md"
tags: [academy, infrastructure, aws, credits, evidence, draft]
---

# Academy — AWS Infrastructure Direction and Credit Evidence

> **Working reference, not a deployment inventory or production design.** The Founder requested a temporary Academy infrastructure folder and consideration of existing AWS services for reuse and improvement. The user-provided AWS credit-usage export and credit summary are billing evidence, not a live AWS resource inspection. No infrastructure, database, migration, deployment or external-system action is authorised by this document. This is not an amendment to locked sources or an A11 gate approval. Later placement can be considered through a separately agreed move and link-impact review.

## 1. Founder direction and design boundaries

- Pursue a cost-conscious **AWS-first** direction and consider available AWS credits and existing services when evaluating the Academy design. The Founder intends a **PostgreSQL-centred** structured-data and enforceable-policy foundation, translating approved rules and persona charters into real controls, not merely storing their text. A persona is a governed actor, not automatically a customer tenant. Independent checks apply to each task, tool, handoff and data access; database controls do not by themselves secure model calls, files or every application path.
- PostgreSQL-centred does **not** mean PostgreSQL must be the only database or service. Other AWS services or suitable technologies may be considered when justified by requirements, safety, cost and separately approved architecture; no additional product is selected by the Founder’s historical experiments.
- Start from the existing fresh local PostgreSQL direction. Evaluate AWS-hosted PostgreSQL, including RDS and Aurora PostgreSQL, later; neither product, one production database instance, nor reuse of any particular existing database is selected. Pooled infrastructure with logical organisation isolation remains the recommended starting direction in [[academy-authorization-architecture-v1.1|Authorization Architecture]]; isolation must be designed and tested.
- Reuse or improve existing AWS services **where verified and appropriate**, without assuming that usage means they are suitable, safe, currently active or exclusively Academy resources. Review dependencies and existing learner/payment records before any proposed change. No deletion, migration, restoration, redeployment or resource modification follows.
- S3 is the intended direction for audio/files. Cognito for human identity, AWS service identities and Bedrock model access are candidates for assessment, not evidence of selection or operation. Confirm actual model/API, service terms, applicable credit usage and India learner-data storage and AI-processing requirements before use. The fictional-project US/EU exception does not automatically extend to learner records.
- Required foundations and reconciliation precede A11; system/component architecture, data design, executable policies, infrastructure specifications, service selection and release follow separate approvals. [[Academy-Platform-Infra-Spec-v1.0|Historical infrastructure specification]] is reference material and must be individually reconciled; it does not establish current infrastructure.

## 2. Evidence: credit and report

Founder provided an AWS Activate Founders summary showing **$1,000 issued**, **$0 applied/used**, **$1,000 available**, **$55.80 estimated used** and **$944.20 estimated remaining**, with expiration shown as **November 30, 2028**. These are a snapshot and estimated amounts can change; available and estimated balances are different measures, not a confirmed final balance. Verify actual balance, expiration, eligible usage and billing before commitments. The Founder-provided eligibility list includes RDS, S3, Cognito, Bedrock, EC2, VPC, CloudWatch and other services; specific charges, models, regions, third-party fees and terms still need verification. Credit is not a spending cap; additional or ineligible charges can be billed.

The attached credit-usage CSV contains **49 estimated line items for November 2026** in one account. Summing signed `Amount applied` values gives **−$55.796949**, approximately **$55.80 of estimated credit usage**. Negative signs in the export are reported here as positive usage magnitudes; this is not confirmed final spending, a forecast, or necessarily the whole AWS bill. Totals below are computed from the export, not live AWS queries. Account and credit identifiers and the raw export are intentionally not reproduced in the vault.

| Service as reported | Estimated credit usage (USD, rounded) | What this suggests — not a resource inventory |
|---|---:|---|
| Amazon RDS | $34.707274 | Database-related charges; engine, database, region and resource identity not shown. |
| Amazon EC2 | $10.887352 | Compute-related charges; instance purpose and current status unknown. |
| Amazon VPC | $5.202269 | Network-related charges; components and reason unknown. |
| Amazon CloudWatch | $2.656472 | Monitoring/logging-related charges; configuration and retention unknown. |
| AWS KMS | $1.806946 | Key-management-related charges; keys, use and access unknown. |
| Amazon Route 53 | $0.500000 | DNS-related charges; zones and records unknown. |
| AWS Data Transfer | $0.016088 | Data-transfer-related charges; paths and region unknown. |
| AWS Cost Explorer | $0.010000 | Cost-management-related charges. |
| Amazon S3 | $0.006287 | Storage-related charges; buckets, contents and access unknown. |
| Amazon Bedrock | $0.002636 | Bedrock-related charges; model, API, region and data sent unknown. |
| Amazon SES | $0.001530 | Email-related charges; identities and current configuration unknown. |
| AWS Secrets Manager | $0.000095 | Secrets-related charges; secret identity and current status unknown. |
| **Total** | **$55.796949** | **49 estimated items; values sum before rounding.** |

The absence of Cognito or any other service from this export does **not** establish absence of a resource or prior use; it records credit usage only. Equally, a listed service or eligible-product name is not proof of an active, Academy-specific, secure or reusable resource. It does not identify the engine, service SKU, model, geography, deployment, ownership, workload or data, nor validate costs outside credit application.

## 3. Reuse assessment — to be verified before decisions

| Area | What to establish without altering resources | Candidate next design question |
|---|---|---|
| Database | Inventory RDS/Aurora resources, engine/version, region, owners, data, current users, access paths, backups and recovery evidence; identify paid learners and protected records through an authorised process. | Fresh local PostgreSQL first; compare new versus existing managed PostgreSQL, isolation, upgrade and migration risks. No reuse or migration is assumed. |
| Compute and network | Identify EC2 workloads, VPC/network components, links to production and what drives charges. | Can any current configuration safely support a fresh build, or is separation preferable? Assess capacity and security. |
| Identity and access | Inventory Cognito and IAM/service identities separately, including tenant boundaries, permissions and MFA as applicable. | Assess reuse without transferring or merging B2C/B2B records or treating personas as human accounts. |
| Files, email and domain | Identify S3 buckets and access, SES identities, Route 53 records and dependencies; verify geography and ownership. | Can approved file/audio and messaging needs reuse existing resources safely? Preserve data and versions. |
| AI | Identify actual Bedrock usage, model/API, region, terms and data flows without accessing learner content unnecessarily. | Evaluate suitability, India processing, costs, permitted context, fallback and independent tool checks. No model or provider is selected by this report. |
| Operations and security | Identify CloudWatch logs/retention, KMS keys, Secrets Manager usage, backup and recovery status, permissions and alerts. | Assess least privilege, scoped evidence, lawful retention, traceability, resilience and costs. No control is presumed tested. |
| Cost | Review current balance, billing details and exact charge attribution, eligible services, budget/alert configuration and expiry. | Compare expected recurring charges and alternatives; no spend limit, budget or alert is assumed to exist. |

Resource inspection requires appropriate authority and must be read-only unless the Founder separately authorises a change. The available report does not itself authorise AWS access or changes. Record findings with minimal sensitive details; do not store credentials, secrets, private learner records or unnecessary account identifiers in the vault.

## 4. Open work and dependencies

1. Confirm service inventory and which resources actually serve Academy; distinguish existing use from candidates and historical claims.
2. Map approved authorization rules and persona charters to enforceable data and service controls, with human-controlled change, independent point-of-use checks, cross-organisation tests and correct handling of denied requests. Technical schema and policies follow the foundation gate.
3. Compare RDS PostgreSQL and Aurora PostgreSQL only after availability, cost, safety, backup/recovery and workload needs are assessed; decide fresh versus reuse separately. PostgreSQL vector capabilities are an option for later assessment, not a selected extension or retrieval design.
4. Verify India data flows and service/model availability and terms, including actual Bedrock API; credit eligibility is not a privacy or security approval.
5. Reconcile relevant historical infrastructure, RLS and RAG ADRs individually; preserve legacy sources and approved learner records. No blanket supersession or automatic reuse.
6. Decide future folder placement and linkage as a controlled documentation change; no movement is authorised by this temporary folder.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Recorded Founder AWS-first and PostgreSQL-centred direction, analysed supplied estimated credit usage, and listed read-only reuse questions and safeguards. |
| v0.1 | 2026-11-23 | Clarified that a PostgreSQL-centred foundation does not prohibit other justified databases or services. |
