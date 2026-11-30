---
title: "Academy Technical Options — PostgreSQL access and migrations"
version: "0.1"
status: draft
---

# PostgreSQL access and migrations

**Decision-preparation draft** for DT-04, DT-07, DT-11; expands [[academy-transaction-boundaries-batch-approval-v1.0|D-572]] and [[academy-tech-dependency-candidate-register-v0.1|candidate dependency register]]. Comparisons are logical trade-offs, not verified vendor claims or selected products. Existing approved decisions and locked ADRs prevail.

| Option | Potential benefit | Cost or risk to evaluate |
|---|---|---|
| Reviewed SQL migrations and a constrained driver | Explicit policy, privileges and transaction behaviour can be inspected. | More manual SQL and migration discipline; requires strong review and safe parameterisation. |
| Query builder plus reviewed SQL for policy/migrations | Ergonomic typed query construction while retaining direct SQL for advanced controls. | Generated queries and transaction boundaries still need inspection; version drift and escape hatches matter. |
| ORM with reviewed raw SQL/policy migrations | Schema and model ergonomics may reduce routine work. | Must prove it does not hide row policy, bypass roles, unsafe pooling or transaction semantics. |

**Provisional evaluation direction:** start by comparing reviewed SQL plus constrained driver against alternatives for the actual policy and concurrency needs. PostgreSQL is the approved initial database; driver, ORM, migration tool, schema and RLS details are not selected. Database, file and tool enforcement remain independent.

**Evidence before choosing:** migration review and rollback/forward repair approach; direct DB tests for owner/superuser/BYPASSRLS, workers and pooled context; representative seat and credit races; backup/restore including privileges; parameterisation and support/licence checks. Candidate checks are unexecuted.

**Dependencies / hold:** approved actor/context and logical owner boundaries before physical schema; no real or existing local database alteration. PostgreSQL transaction cannot atomically include provider, object-storage or cross-repository effects.

## Approval boundary

Before selection, record the actual option versions, supported environments, evidence/date, trade-offs, costs, security/privacy, deciding authority, affected sources and controlled ADR or amendment as applicable. This brief authorises no installation, data use, development, testing, infrastructure or release.
