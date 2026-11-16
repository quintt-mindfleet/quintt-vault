---
title: "QA G1/P3 Source-Only Analytics Read-Model Contract"
type: build-packet
status: approved
version: v1.0
date: 2026-11-13
owner: Anand Ganesan (Founder & MD)
implementation_owner: Arena 2
repository: quintt-ai/academy-platform
lane: "ARENA 2 | PLATFORM | G1/P3 | SOURCE-ONLY ANALYTICS READ-MODEL CONTRACT"
classification: Hybrid IP
access: full-read-all-team
related:
  - "[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
  - "[[BUILD-QA-G1-P2-ACTIVITY-EVIDENCE-CONTRACT-AUDIT-v1.0]]"
---

# QA G1/P3 Source-Only Analytics Read-Model Contract

## 1. Authority and purpose

This is the approved Arena 2 packet for **P3 — Analytics read-model contract** in Gate 1 of the
controlling Academy completion plan. It implements the governed, tenant-safe source contract for
aggregate Academy analytics without contacting or changing any live environment.

Founder Amendment A2 permits this bounded source-only work while P2 remains blocked on the safe
read-only live-Aurora catalog and migration-ledger audit. P2 remains mandatory before any
production migration, deployment, or claim that the live Aurora schema matches this contract.

## 2. Lane and repository lock

```text
LANE: ARENA 2 | PLATFORM | G1/P3 | SOURCE-ONLY ANALYTICS READ-MODEL CONTRACT
REPOSITORY: quintt-ai/academy-platform only
```

Arena 2 must begin from a clean checkout of the current approved `origin/main`. Before editing,
it must record the complete `origin/main` SHA in its implementation PR and state whether it is the
tracker's recorded baseline or an approved successor. If the repository cannot be accessed, the
working tree is not clean, or the main SHA cannot be recorded, stop without editing.

No other Academy repository may be opened, edited, or used for implementation in this packet.

## 3. Permitted work

Arena 2 may:

1. inspect the Platform source, historical migration chain, existing tests, and schema-contract
   conventions;
2. create additive source-only analytics read-model definitions, query contracts, or migration
   definitions using those established conventions;
3. add static or unit tests that do not start a database, apply a migration, connect to RDS, or
   contact another environment;
4. update repository-local documentation that directly explains the P3 source contract; and
5. commit and open one reviewable Platform PR.

The contract must provide tenant-safe aggregate read-model coverage for:

- learner completion/progress;
- enrolment and entitlement state;
- commerce state and transitions available in the authoritative Platform schema;
- assessment aggregate state, without answer-key exposure;
- Tutor usage/failure aggregates available in the authoritative Platform schema; and
- operational/audit summaries.

Use actual authoritative source relations and established Platform conventions. The models must
be aggregate-only and tenant-scoped by construction. They must never select or emit answer-key
content, learner-submitted answer body, learner code, tokens, credentials, raw email, or
unnecessary direct learner identity fields.

Where a required source relation or event is absent from the Platform contract, do not invent a
new runtime, external integration, or synthetic data source. Record the exact gap and its affected
P3 coverage in the PR as a source-contract blocker.

## 4. Mandatory boundaries

Arena 2 must not:

- invoke AWS CLI or access AWS, RDS, Cognito, EC2, S3, SES, Secrets Manager, SSM, or a deployed
  environment;
- use `psql`, an RDS connection string, `.env` values, credentials, access tokens, certificates,
  or secret values;
- execute, apply, rehearse, or validate a migration against any database, including a local
  database created by a test harness;
- make a production deployment or run a deployment workflow;
- modify historical `supabase/` material merely because it is present; it is source-layout input
  only unless the actual Platform source convention requires an additive source definition;
- change authentication, Cognito, identity-link, learner-code-execution, Tutor, or voice-delivery
  behaviour; or
- state or imply that the live Aurora catalog, migration ledger, or runtime is compatible with
  the implementation.

A source migration definition, if the existing Platform convention needs one, is source only. It
must not be executed under this packet.

## 5. Required implementation evidence

The implementation PR must contain:

1. the full `origin/main` baseline SHA and a clean-start statement;
2. the named gate and item: `G1/P3`;
3. a compact coverage matrix mapping each required P3 aggregate category to its source relation,
   tenant boundary, aggregate output, and explicit excluded fields;
4. a list of every changed file and every intentionally unchanged repository area;
5. static/unit test commands and their results, with an explicit statement that no database,
   migration, AWS, RDS, secret, or deployment command ran;
6. each source-contract gap, if any, without a speculative workaround;
7. production prerequisites: P2 live-Aurora audit, review of any migration definition, Founder
   deployment packet, and production read-only acceptance; and
8. the rollback consequence: source-only PR rollback is a Git revert; no production rollback is
   applicable because this packet authorizes no production action.

## 6. Acceptance checks

Before requesting review, Arena 2 must establish all of the following from repository source and
static/unit tests only:

- every read model is tenant-scoped and returns aggregates rather than row-level learner data;
- no answer-key, learner answer body, learner code, credential, token, raw email, or unnecessary
  direct identity field is selected or exposed by the new contract;
- every declared read-model relation/query has a documented source dependency and an identified
  tenant boundary;
- static/unit tests cover tenant scoping and prohibited-field absence for each implemented model;
- no non-Platform repository file, environment file, credential, or bulk formatting change is
  included; and
- the PR makes no live-RDS compatibility assertion.

A source-only PR may be reviewed and merged only through normal GitHub review. It does not change
P2's `BLOCKED` production-evidence status, does not make G1 `PASS`, and does not authorize any
migration execution or deployment.

## 7. Stop conditions

Stop and report without improvisation if:

- `origin/main` cannot be accessed, is dirty, or has no recordable exact SHA;
- required source relations cannot be established from source without using an environment or a
  secret;
- the intended test command would start a database or execute migrations;
- meeting the contract would require a change in another Academy repository, an AWS change, or a
  production connection; or
- a proposed model would expose a prohibited field or weaken tenant isolation.

Report the non-secret reason in the PR or implementation handoff. Do not change scope to resolve
a stop condition.
