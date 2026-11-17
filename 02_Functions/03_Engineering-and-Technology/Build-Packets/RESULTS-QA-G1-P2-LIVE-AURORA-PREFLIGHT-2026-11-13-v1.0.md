---
title: "QA G1/P2 — live Aurora psql preflight result"
type: result
status: blocked_no_authenticated_database_session
version: v1.0
date: 2026-11-13
gate: G1
work_item: P2
repository: academy-platform
execution_authority: Founder local terminal
review_authority: Arena 1
classification: internal
related:
  - "[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
  - "[[BUILD-QA-G1-P2-LIVE-AURORA-CATALOG-AUDIT-v1.0]]"
  - "[[RESULTS-QA-G1-P2-SOURCE-CONTRACT-2026-11-13-v1.0]]"
tags: [result, quintuple-academy, G1, P2, aurora, psql, blocker]
---

# QA G1/P2 — live Aurora psql preflight result

## Result

```text
P2_SOURCE_CONTRACT: PASS
P2_LIVE_AURORA_CATALOG_AUDIT: NOT_STARTED
P2_PRODUCTION_EVIDENCE: BLOCKED
BLOCKER: AURORA_PSQL_AUTHENTICATION_FAILED
```

## Safe terminal evidence

The Founder completed the password-free local connection setup and opened a local SSH tunnel to the
configured Aurora writer route. A local `psql` connection through that route reached PostgreSQL
password authentication for the configured database user, then stopped with:

```text
FATAL: password authentication failed for user "academy_admin"
```

No authenticated database session was established. Therefore no catalog, ledger, application-data,
or learner-data query ran; the live P2 SQL audit was not pasted; no migration, deployment, AWS/RDS
mutation, secret retrieval, or source change occurred.

The response confirms only that the configured tunnel route reached a PostgreSQL authentication
surface. It does not independently prove live-database identity, certificate state, schema state,
or migration compatibility.

## Required boundary

The password was not copied into chat, `.pg_service.conf`, `.pgpass`, an environment file, a
repository, or a Vault record. It must not be requested, retrieved from service/container
environment, logged, or reset merely to satisfy this audit.

The existing local SSH tunnel and password-free PostgreSQL service profile may be retained for a
future approved attempt. The Founder may retry only with a known-current credential supplied from
their approved local credential store, outside chat.

If that credential is unavailable or no longer valid, the next action is a separately approved
production credential-rotation and dependent-service convergence packet. It is not part of P2,
must not be improvised, and must not begin from an authentication failure.

## Gate disposition

P2 remains `BLOCKED for production evidence`. The exact Aurora ledger, migration
`20261116000000`, FDE activity IDs, catalog relation, constraints, indexes, trigger/function, RLS,
policies, and grants remain unmeasured.

This does not invalidate the recorded `P2_SOURCE_CONTRACT: PASS`, does not authorize any RDS
write, and does not create an OpenCode implementation task.

## Safe next action

Use the approved local credential source to retry `psql "service=quintt-academy-prod-writer"`
without sharing a value. On an authenticated `postgres=>` prompt, execute
`BUILD-QA-G1-P2-LIVE-AURORA-CATALOG-AUDIT-v1.0.md` exactly. Otherwise retain this blocker and
continue only with independently authorized source-only work.
