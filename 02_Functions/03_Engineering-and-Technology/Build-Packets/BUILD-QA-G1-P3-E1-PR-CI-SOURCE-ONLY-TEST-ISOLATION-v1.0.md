---
title: "QA G1/P3-E1 Platform PR CI Source-Only Test Isolation"
type: build-packet
status: approved
version: v1.0
date: 2026-11-13
owner: Anand Ganesan (Founder & MD)
implementation_owner: Arena 2
repository: quintt-ai/academy-platform
lane: "ARENA 2 | PLATFORM | G1/P3-E1 | PR CI SOURCE-ONLY TEST ISOLATION"
classification: Hybrid IP
access: full-read-all-team
related:
  - "[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
  - "[[BUILD-QA-G1-P3-SOURCE-ONLY-ANALYTICS-READ-MODEL-CONTRACT-v1.0]]"
  - "[[RESULTS-QA-G1-P3-SOURCE-ONLY-PREFLIGHT-2026-11-13-v1.0]]"
---

# QA G1/P3-E1 Platform PR CI Source-Only Test Isolation

## 1. Authority and purpose

This packet is the narrow enabler for the paused G1/P3 source-only analytics read-model work.
Arena 2 correctly stopped because the current Platform PR CI test command can read `.env` and run
a database-integration test. This packet permits the minimum source-only change required to make
the default PR test path safe for the P3 contract review.

It does not authorize a test database, migration execution, any environment/secret access, a
production connection, or a change to product runtime behaviour. Amendment A3 adds one narrow
exception: GitHub Actions may use its automatically injected ephemeral credential solely to check
out this repository for the default PR CI run, subject to §3.1. It does not authorize the agent,
application, test code, or any other workflow step to access that credential.

## 2. Lane and repository lock

```text
LANE: ARENA 2 | PLATFORM | G1/P3-E1 | PR CI SOURCE-ONLY TEST ISOLATION
REPOSITORY: quintt-ai/academy-platform only
```

Work on the same assigned Arena 2 branch holding the uncommitted P3 draft. Before further edits,
record the complete `origin/main` SHA and confirm the working tree's changed files are limited to
the reported `contracts/analytics/` P3 draft. If there are unrelated changes, stop and report;
do not reset, discard, or modify them.

## 3. Permitted work

Arena 2 may inspect only tracked repository source, test configuration, package scripts, and
GitHub Actions workflow definitions needed to determine the default PR test path. It may make the
minimum Platform-only source changes needed to:

1. create or select a named static/unit test command for the P3 contract;
2. ensure the default PR CI path executes only that safe static/unit command for this source-only
   PR; and
3. prove from source and a local command run that the selected test path does not read `.env`,
   create or connect to a database, execute migrations, or contact an external environment.

### 3.1 Founder-authorized GitHub PR infrastructure exception

For this packet only, the default GitHub Actions PR workflow may contact GitHub solely through
`actions/checkout@v4` to check out this same repository. The workflow must declare exactly the
minimum repository permission:

```yaml
permissions:
  contents: read
```

The checkout step must set `persist-credentials: false`. No workflow step may reference GitHub
Secrets, an `environment`, OIDC or `id-token`, a token expression, or a credential-bearing
variable. Arena 2 must not read, print, export, persist, inspect, or pass the GitHub-provided
credential to application or test code. This exception is for automatic repository checkout only;
it does not authorize any other external service or runtime call.

The existing uncommitted P3 contract draft may be retained and included with the CI/test-isolation
change in **one** eventual reviewable PR, after the safe path is established. Do not broaden the
P3 implementation beyond the original packet.

## 4. Required CI safety properties

The resulting default PR path must satisfy all of the following:

- the test command uses no `DATABASE_URL`, `PG*`, `.env`, secret, token, or certificate input;
- it starts no PostgreSQL, Docker database, local service, or database test harness;
- it executes no migration, seed, schema apply, or SQL command;
- it makes no AWS/RDS/Cognito/EC2/S3/SES/SSM/Secrets Manager request;
- the workflow declares only `permissions: contents: read`, uses `actions/checkout@v4` with
  `persist-credentials: false`, and contains no GitHub Secrets, `environment`, OIDC/`id-token`,
  or token/credential expression outside GitHub's automatic checkout mechanism;
- it does not alter production, deployment, release, or workflow-dispatch behaviour; and
- it continues to run only repository-static/unit tests relevant to this P3 source-only PR.

Database-integration tests may remain in the repository, but they must not be part of the default
PR path used by this source-only P3 review. Do not delete a test merely to make the path pass.
Do not introduce a bypass that silently marks the integration test successful without running its
stated checks.

## 5. Explicitly prohibited work

Arena 2 must not:

- read, print, copy, edit, or load `.env` or any secret-bearing file;
- run the current database-integration command, any test that might invoke it, or any command that
  starts a database or executes migrations;
- use AWS CLI, `psql`, a DB client, a connection string, Docker/database service, a deployed
  environment, or any external endpoint other than the §3.1 GitHub automatic checkout;
- change application/database runtime logic, schema semantics, authentication, identity links,
  Tutor, voice delivery, infrastructure, deployment, or a second repository;
- dispatch, rerun, cancel, or otherwise control a GitHub Actions workflow; or
- make a live-Aurora compatibility claim.

## 6. Required local verification

Before commit/push/PR creation, Arena 2 must provide:

1. the complete `origin/main` SHA and changed-file list;
2. the exact default PR CI command before and after the source change;
3. source-level proof identifying why the after-command cannot reach a database or `.env` path;
4. source-level proof that the workflow has only `permissions: contents: read`, checkout uses
   `persist-credentials: false`, and it references no GitHub Secrets, `environment`,
   OIDC/`id-token`, or token/credential expression;
5. the local static/unit test command and its result;
6. an explicit statement that no database, migration, AWS, RDS, secret, deployment, or workflow
   command ran locally; and
7. confirmation that the P3 analytics draft still records the Tutor-attributed usage/failure and
   commerce-transition-history gaps without speculative substitutes.

Run only the selected static/unit command after this proof. Do not run the old integrated command
to compare behaviour.

## 7. PR and review requirements

If and only if the safety properties and local verification all pass, commit the minimal
test-isolation source change and the retained P3 draft, then open one Platform PR. The PR must
include:

- `G1/P3-E1` and `G1/P3` in its title/description;
- the exact `origin/main` SHA;
- before/after PR CI commands and the reason the new default path is source-only;
- every changed file and why it is needed;
- the P3 analytics coverage matrix and source-contract gaps required by the parent packet;
- local test command/result; and
- a clear statement that automatic PR CI may use only the A3-authorized GitHub checkout
  (`permissions: contents: read`; `persist-credentials: false`) and the newly isolated
  static/unit command; and
- confirmation that no database/migration/AWS/RDS/secret/deployment operation was performed by
  Arena 2 and no GitHub credential was inspected, printed, exported, persisted, or passed to
  application/test code.

An automated CI result is not production evidence and does not change P2's live-Aurora audit
requirement.

## 8. Stop conditions

Stop without committing, pushing, opening a PR, or changing scope if:

- proving a safe default PR path requires reading `.env`, running a database test, executing a
  migration, contacting an environment other than the §3.1 automatic GitHub checkout, or
  accessing a secret;
- the current CI topology cannot isolate the source-only command without a broader build-system,
  repository, or deployment change;
- the same branch contains unrelated edits beyond the reported P3 draft; or
- opening the PR would still run a database-integrated test or expose a secret path.

Report the exact non-secret blocker. Preserve the uncommitted P3 draft; do not discard it or
attempt a runtime/database rollback.
