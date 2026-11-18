---
title: "Academy Path A Schema-Only Capture Protocol — No-Execution Design"
type: controlled-production-read-protocol-design
status: protocol-drafted-execution-not-authorised
captured_date: 2026-11-13
scope: [aurora-postgresql, schema-only, disposable-baseline, provenance]
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-Platform-Canonical-Baseline-Provenance-Evidence-2026-11-13]]"
  - "[[Academy-Infra-Disposable-Baseline-Design-2026-11-13]]"
  - "[[Academy-API-and-Platform-Contract-Lock-2026-11-18]]"
  - "[[../Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, path-a, schema-only, aurora, protocol, no-execution]
---

# Academy Path A Schema-Only Capture Protocol — No-Execution Design

## Authority and purpose

Founder approved preparation of this protocol design only. **It does not authorize Terminal commands,
production access, database reads, schema capture, artifact creation, source change, baseline creation,
merge or deployment.**

Path B proved no qualifying frozen artifact exists in Platform source. Path A would, if separately
approved for execution, establish a data-free, sanitized, schema-only provenance artifact for the
future isolated disposable baseline. It must not replace Platform/API proof, and it must never involve
production rows or a production clone.

## Strict execution boundary for any future approval

A later execution packet may be run only by the Founder in the authorised Local Mac Terminal, using an
already-authorised nonsecret connection mechanism. The connection mechanism, endpoint, user, password,
token and certificate material must never be printed, pasted into Arena/Vault, put in a command history,
or included in this document.

The future procedure must be one bounded, read-only schema metadata/capture operation. It must not:

- query, dump, count, sample or export application-table rows;
- use `pg_dump --data-only`, `COPY`, `INSERT` export, `pg_dumpall`, global-role dump, replication or
  database clone tooling;
- change roles, settings, ACLs, RLS, objects, data, migrations, AWS resources, or deployment state;
- write an artifact to a repository, cloud store, shared path or external service;
- show raw captured DDL, function bodies, comments/defaults, connection data or credentials in chat;
- capture password hashes, role passwords, private keys, tokens, endpoints or raw environment values.

`pg_dumpall --globals-only` is explicitly prohibited because role/global output can include sensitive
role/password material. A baseline role manifest, if later needed, must be generated only from a
separately reviewed metadata-only projection that excludes secrets.

## Required staged gates

### Gate A — execution authorization

Before any command is drafted for execution, Founder must separately approve all of the following:

1. the use of a read-only local connection path;
2. the exact database/schema scope;
3. protected local artifact location, file permission and destruction plan;
4. the nonsecret command invocation method; and
5. the nominated local operator/reviewer.

### Gate B — pre-flight safety confirmation

The later packet must confirm, without disclosing values, that:

- target is the authoritative production schema boundary and is used read-only;
- client/server compatibility is suitable for schema metadata capture;
- default transaction-read-only protection and bounded timeout are in force where supported;
- the output target is local, private, permission-restricted and outside a source repository;
- the session cannot print an environment value or connection string; and
- no migration/deployment command is in scope.

If any pre-flight check is unavailable or unexpected, the procedure stops without retrying through a
mutating or broader command.

### Gate C — capture scope

A future schema-only artifact candidate must be limited to the objects essential to proof fidelity:

- required schemas and extensions;
- table/type/index/constraint definitions for the Admin query dependency surface;
- approved, data-free function definitions and ownership/security metadata;
- RLS enablement/force state and policy definitions;
- relation/column ACLs; and
- a separately safe, no-secret role/attribute/membership manifest for the minimum required roles.

The intended surface includes `public.entitlements`, dependent `users`/`enrollments`, claim/helper
functions, `is_admin()`, required `auth` primitives, relevant role definitions and the pre-candidate
ACL/RLS/constraint state. Scope must be narrowed further if any object cannot be demonstrated free of
secret/data leakage.

### Gate D — fail-closed local hygiene scan

The raw local candidate must remain private and must not be pasted or attached to Arena. Before it can
be considered for sanitization, a local review must fail closed on indicators of data or secrets,
including row-export syntax, credential/token patterns, connection references, endpoint identifiers and
unreviewed comments/defaults. A failed scan means destroy the local candidate and record only a
sanitized failure classification in Vault.

Passing a text-pattern scan does not establish safety. A nominated reviewer must confirm that the
candidate contains no rows, learner/business data, secrets, connection material or unsafe function
payload before any derived artifact is proposed.

### Gate E — Vault provenance acceptance

Only a sanitized, data-free derived artifact—not the raw local capture—may later be proposed for Vault
review. It must be accompanied by:

- immutable local artifact hash and creation timestamp;
- exact source/target revision relationship;
- declared object/schema inventory;
- documented omissions and proof-fidelity impact;
- role/helper/RLS/ACL compatibility manifest without secrets;
- local-destruction confirmation for raw capture; and
- a statement that no rows, counts, samples or data-bearing output were read or retained.

Vault acceptance is not baseline implementation approval. A further Founder decision is required before
any artifact is committed, a baseline is created, or the Platform candidate is applied.

## Future decision sequence

```text
1. Founder approves Path A execution gates and exact local operator procedure.
2. Founder-local read-only schema-only capture occurs, or stops safely.
3. Raw local candidate is scanned/reviewed and destroyed or sanitized locally.
4. Vault reviews only safe provenance metadata and any approved sanitized artifact.
5. Founder separately approves or rejects disposable-baseline implementation.
6. If approved: Infra implements isolated baseline; Platform proves SQL/RLS; API proves HTTP.
7. Vault reviews proof, migration sequence and rollback before any PR/merge decision.
```

## Non-goals retained

This protocol does not permit an empty-schema reconstruction, historical replay, production clone,
shared-dev reset, test execution, Platform/API source change, direct production grant, deployment,
AWS/EC2/Caddy/DNS/IAM action, or learner Analytics/Frontend work.

**PATH A PROTOCOL DESIGN COMPLETE — NO TERMINAL, SOURCE, DATABASE, AWS, OR DEPLOYMENT ACTION WAS
EXECUTED.**
