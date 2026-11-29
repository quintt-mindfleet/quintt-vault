---
title: "Academy — PostgreSQL deployment and enforcement"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-infrastructure-design-batch-v0.1]]", "[[academy-infrastructure-operations-detailed-specification-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/14_Infrastructure/Design-Requirements/academy-infrastructure-postgresql-enforcement-v0.1.md"
tags: [academy, infrastructure, design-requirements, draft]
---

# PostgreSQL deployment and enforcement

> **Draft design requirements for Founder review; not authority to implement.** Existing approved sources govern. Candidate checks are unexecuted. No AWS/Supabase or other external resource was inspected or changed, and no service, infrastructure, database, repository, credentials, test, migration or deployment was created.

**Sources:** [[academy-postgresql-enforcement-policy-design-v1.2]]; [[academy-developer-design-shared-conventions-v1.0]]; five linked physical data designs.

## Deployment-independent controls

| Area | Requirement / decision boundary |
|---|---|
| Storage | Local PostgreSQL is direction; production hosting, separate databases/schemas and RDS/Aurora choice remain open. Specify store per protected dataset and independent checks outside PostgreSQL. |
| Roles | Separate normal runtime, migration, maintenance, jobs and human administration; identify owner, superuser and BYPASSRLS exposures. No unrestricted persona DB credential. |
| Policy | Bind trusted actor/context to each protected transaction and apply database-enforced policy for applicable protected data; explicitly evaluate direct queries, privileged paths and empty/missing context. RLS syntax, connection roles and trusted propagation are not yet selected. |
| Data integrity | Implement approved record invariants, state transitions, uniqueness and atomic transaction/idempotency boundaries after precision, retention and concurrency choices are settled. Use [[academy-data-design-entitlement-payment-v1.0|entitlement/payment]] and other approved designs at stated scope. |
| Recovery / change | Version migrations and rollback or forward-repair plans; never imply reversing a schema change reverses an external payment or data disclosure. Protect backups and verify authorised restoration. |

**Candidate checks:** own account allow, cross-org and sponsor raw-answer deny, table-owner bypass, pooled context leakage, competing final seat, duplicate payment event and failed transaction rollback. Run only when separately authorised; none executed.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded infrastructure design requirements; decisions and execution remain separate. |
