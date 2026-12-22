---
title: "Academy — Infrastructure design requirements batch"
type: vertical-kb
status: locked
version: v1.0
supersedes: "Prior v0.1 revision removed after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-infrastructure-operations-detailed-specification]]", "[[academy-postgresql-enforcement-policy-design]]", "[[academy-infrastructure-application-boundaries]]", "[[academy-infrastructure-environment-separation]]", "[[academy-infrastructure-local-development]]", "[[academy-infrastructure-network-ingress-egress]]", "[[academy-infrastructure-identity-context]]", "[[academy-infrastructure-postgresql-enforcement]]", "[[academy-infrastructure-files-audio-storage]]", "[[academy-infrastructure-models-and-integrations]]", "[[academy-infrastructure-secrets-and-privilege]]", "[[academy-infrastructure-change-and-deployment]]", "[[academy-infrastructure-backup-cost-location]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/14_Infrastructure/Design-Requirements/academy-infrastructure-design-batch.md"
tags: [academy, infrastructure, design-requirements, locked]
---

# Infrastructure design requirements batch

> **Founder-approved design requirements at stated scope (D-469); not authority to implement.** Existing approved sources govern. Candidate checks are unexecuted. No AWS/Supabase or other external resource was inspected or changed, and no service, infrastructure, database, repository, credentials, test, migration or deployment was created.

## Purpose

These approved documents describe infrastructure **requirements and decision boundaries** for an Academy build, not an approved cloud architecture. They make already approved business, security and operational rules implementable without inventing the unresolved stack, topology, database engine hosting or production provider. Start with [[academy-infrastructure-operations-detailed-specification|approved IO-01–14]], [[academy-postgresql-enforcement-policy-design|enforcement policy]] and [[academy-developer-design-shared-conventions|data/contract designs]]. The current [[academy-build-design-discussion|modular-application recommendation]] is a hypothesis, not an approved deployment topology.

| Design file | Coverage |
|---|---|
| [[academy-infrastructure-application-boundaries|Application boundaries and deployment shape]] | Components and deployment boundaries |
| [[academy-infrastructure-environment-separation|Environment separation and data flows]] | Local, preproduction and production isolation |
| [[academy-infrastructure-local-development|Local development environment design]] | Synthetic, reproducible local setup requirements |
| [[academy-infrastructure-network-ingress-egress|Network ingress and egress boundaries]] | Ingress, egress and trust separation |
| [[academy-infrastructure-identity-context|Trusted identity and operation context]] | Actor and context binding |
| [[academy-infrastructure-postgresql-enforcement|PostgreSQL deployment and enforcement]] | PostgreSQL roles, policy and data |
| [[academy-infrastructure-files-audio-storage|Files and prepared-audio storage]] | Files, S3 intention and access |
| [[academy-infrastructure-models-and-integrations|Model and external-integration boundaries]] | Provider and external-system checks |
| [[academy-infrastructure-secrets-and-privilege|Secrets, service identities and privileged operations]] | Credential and privileged access controls |
| [[academy-infrastructure-change-and-deployment|Build, change and deployment safeguards]] | CI/CD and release gates |
| [[academy-infrastructure-backup-cost-location|Backup, recovery, geography and cost]] | Recovery, regional controls and spend |

## Existing directions and open decisions

AWS-first and cost-conscious; fresh **local PostgreSQL**; enforce applicable policy in PostgreSQL for protected data stored there and separately for files/actions/tools; S3 intended for files/audio; India is the learner-data storage and AI-processing target, with US/EU exception only for fictional educational projects. Other databases may be justified. Production RDS/Aurora, Cognito, Bedrock, local stack, application topology, identity mechanism, production region and model/provider remain undecided. AWS credit evidence is not proof of deployed resources. Programmes and tutor scripts are locked inputs.

Each document identifies data/action boundaries, failure behaviour, unexecuted checks and blocking decisions. Before implementation, resolve the concrete stack/ownership and trusted-context mechanisms; assess actual privacy, service terms and geography; prepare working configurations only after separate authority. This batch does not complete all authoring or alter the separately pending #648 and AG amendment.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded infrastructure design requirements; decisions and execution remain separate. |
| v1.0 | 2026-11-23 | Founder approved the selected design requirements at stated scope (D-469); open choices and unexecuted checks remain. |
