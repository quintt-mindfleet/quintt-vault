---
title: "Academy Dependency Plan — Database access and migrations recommendation"
version: "0.1"
status: draft
---

# Database access and migrations recommendation

**Decision preparation only.** [[academy-technical-options-batch-v0.1|Existing options]], [[academy-tech-dependency-candidate-register-v0.1|candidate metadata]], [[academy-retrieval-design-batch-v0.1|retrieval design]] and controlled requirements apply. Recommendations are comparison baselines, not approved technology, a version pin, a deployment, an installed dependency or authorisation to develop. No product tests or benchmarks have run. Verify compatibility, current support, security, legal terms and actual operating cost before selection.

## Candidate baseline and alternatives
Recommend evaluating **reviewed SQL migrations + parameterised `pg` driver**, with an optional query builder only if it demonstrates the necessary policy and transaction control. Compare a type-safe query builder and ORM against the same fixtures, rather than selecting based on typing alone. The initial approved direction is one PostgreSQL database with module ownership and restricted access, not an approved schema or unrestricted shared user.

Registry metadata observed: `pg` 8.23.1 declares Node >=16 and optional peer `pg-native` >=3.0.1; `node-pg-migrate` 9.0.0 declares Node >=20.11 and peer `pg` >=4.3.0 <9.0.0; `kysely` 0.29.9 declares Node >=22. These ranges are suggestive only: inspect peer metadata, actual supported runtimes and migration review/security properties, and do not assume each peer is required or selected. Neither migration tool nor query builder is selected.

## Required design surface
Separate migration/owner credentials from ordinary application and worker credentials; define scope by owning module and controlled operations. SQL must use parameters; source of policy context cannot be set by untrusted callers. A connection pool needs transaction-bound context setup and guaranteed cleanup on commit, rollback, error and reuse. Evaluate PostgreSQL RLS with direct queries, table owners, privileged bypass roles, functions and worker paths; application checks and database checks are complementary, and DB access does not authorise files or tools. Record whether roles and constraints in [[academy-physical-design-proposal-batch-v0.1|physical proposals]] are actually enforceable.

Migration plan needs ordered version control, privileges, compatibility during deployments, backups, interruption detection, forward repair and explicit rollback limitations; not all migrations are safely reversible. Test locally only after authorisation on an isolated synthetic DB, never change the Founder's existing database. Measure seat/credit concurrency and pooled context isolation. DB transactions cannot make provider, object-store or cross-repository effects atomic.

**Open:** PostgreSQL major version and managed service; role/ownership/RLS design; migration runner, client and builder; deployment strategy, transaction semantics, restore and cost. **Unexecuted:** direct owner bypass, pooled context leakage, mid-migration failure and duplicate credit consumption.
