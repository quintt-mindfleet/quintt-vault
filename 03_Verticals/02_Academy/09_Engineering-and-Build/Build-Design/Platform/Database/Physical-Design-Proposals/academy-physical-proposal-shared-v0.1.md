---
title: "Academy PostgreSQL Physical Design Proposal — Cross-domain transaction, event and access design"
version: "0.1"
status: draft
---

# Cross-domain transaction, event and access design

**Working design proposal, not approved SQL or authority to build.** Derived from [[academy-integration-database-integrity-v0.1]] and its controlled sources. Names and groupings are illustrative candidates, not approved schema or independent services.

## Candidate entities and constraints

| Candidate entity | Key facts (types and nullability open) | Required semantic invariant |
|---|---|---|
| `operation_dedup` | actor/scope, operation type, key, request fingerprint, outcome reference | Same authorised request and key returns original outcome; changed intent is conflict. |
| `domain_outbox` | producer, event ID/version, aggregate ref, minimum scoped payload, state | Persist local fact and required intent in one transaction; event is not authority. |
| `consumer_receipt` | consumer, producer/event identity, processing result | Receipt and local consumer effect should commit together; duplicates do not double-apply. |
| `reconciliation_case` | source/target refs, mismatch/uncertainty, state, permitted owner and trace | Safe human/system repair rechecks source facts and current authority. |
| `policy_decision_ref` | actor/purpose/resource/action, result, contextual policy evidence as allowed | Not a reusable universal grant; sensitive actions recheck current context. |

## Transactions and enforcement

**Design boundaries:** these are illustrative responsibility groupings, not a mandate for global tables. Modules may own local equivalents. Unique constraints must use exact actor/scope and retention semantics after approval; no unbounded storage or leaking existence in idempotency responses. Treat external side effects as at-least-once/uncertain unless the chosen provider proves stronger guarantees. Do not rely on a database transaction to commit an external charge or email.

**Enforcement:** database roles and privileges must protect owner, migration, superuser/BYPASSRLS and pooled-connection paths. If RLS is later selected, prove every actual role/path rather than assuming owner and privileged roles are covered. File links, search indexes and tool calls require separate checks. Store secrets outside records/logs. Unexecuted: duplicate consumer, crash after remote action, reused idempotency key with changed payload, missing policy source, privileged direct read and leaked pool context. Open: data model, isolation, trust context, retention, schema migration and operations.
