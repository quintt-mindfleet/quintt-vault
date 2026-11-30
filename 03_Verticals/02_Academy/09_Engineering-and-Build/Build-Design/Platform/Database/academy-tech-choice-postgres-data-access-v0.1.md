---
title: "Academy Build Design — PostgreSQL data access and migration decision preparation"
version: "0.1"
status: draft
---

# PostgreSQL data access and migration decision preparation

> **Decision-preparation draft, not an approved stack, package selection or development authority.** Applies [[academy-record-integrity-design-packs-approval-v1.0|D-563]] at its stated scope. Previously approved Academy requirements and later controlled amendments remain authoritative.

## Decision to make

The Founder selected an initial PostgreSQL database with logical ownership. Recommend evaluating **reviewed SQL migrations plus a constrained PostgreSQL driver** before adopting an ORM that may obscure row-level policy, privilege and transaction behaviour. An ORM or query builder is not ruled out; it must expose and test the same controls. `pg` is an available candidate, not an approved dependency. SQL, schema names, driver, migration library and managed database service are not selected.

**Requirements:** data held in PostgreSQL must enforce applicable policy there; clients cannot choose trusted policy context. Design and test privileged owner/superuser/BYPASSRLS and security-definer paths, connection pool reset, workers, migrations and backup/restore. Restrict services and DB roles to justified operations; enforce independent checks on S3/files, tools, APIs and actions. Plan source lineage, traceable corrections and lawful retention/disposal. Transaction design must guard seat and credit races, but cannot guarantee a remote payment, email or model effect.

**Candidate evaluation:** compare SQL migrations + driver, query builder, and ORM on policy transparency, transactional control, schema drift, rollback, generation, maintainability and Intel local compatibility. Evaluate pgvector only after defining approved source, model, version consistency, privacy, provider and failure policy; an embedding match is not authorisation. No schema, vector extension, production database choice or installation follows from this note.

Inputs: [[academy-build-postgres-ownership-enforcement-v0.1|PostgreSQL enforcement draft]], [[academy-record-integrity-design-packs-batch-v0.1|record-integrity packs]] and approved data sources. Candidate direct-SQL, privilege bypass, pool leakage, restored-policy and race tests are unexecuted.
