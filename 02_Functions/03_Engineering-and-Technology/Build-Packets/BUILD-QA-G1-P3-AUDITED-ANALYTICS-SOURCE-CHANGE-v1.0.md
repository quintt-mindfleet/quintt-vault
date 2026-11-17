---
title: "BUILD-QA-G1-P3 — audited analytics source change"
type: build-packet
status: source-change-api-profile-repair-static-proof-pass-review-pending
version: v1.0
date: 2026-11-13
gate: G1
work_item: P3
implementation_owner: OpenCode source-only lane
review_owner: Arena 1
classification: internal
related:
  - "[[RESULTS-QA-G1-P3-SOURCE-OWNER-DISCOVERY-2026-11-13-v1.0]]"
  - "[[RESULTS-QA-G1-P3-IMPLEMENTED-MAIN-2026-11-13-v1.0]]"
  - "[[BUILD-QA-G1-P3-API-PROFILE-NAMES-CI-ROOT-CAUSE-v1.0]]"
  - "[[BUILD-QA-G1-P3-GAP-SOURCE-OWNER-DISPOSITION-v1.0]]"
  - "[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [build-packet, quintuple-academy, G1, P3, analytics, audit, source-only]
---

# BUILD-QA-G1-P3 — audited analytics source change

## 1. Authority and scope

`RESULTS-QA-G1-P3-SOURCE-OWNER-DISCOVERY-2026-11-13-v1.0` maps `academy-api` as the durable
source-system owner for existing tenant-scoped Tutor audit and payment/audit events. P3 remains
incomplete because its Platform aggregate contract may not read JSON payloads and the current action
taxonomy does not safely distinguish every required Tutor usage/failure measure or commerce
transition.

This packet authorizes **source-only preflight and preparation** for a bounded cross-repository
implementation. OpenCode may inspect and implement non-frontend source only. It must not access
AWS/RDS, Supabase cloud, a deployed service, secrets, configuration/environment values, learner or
application data, execute migrations, deploy, or claim live-RDS compatibility.

## 2. Required bounded source delta

Subject to S1 preflight/test discovery and review, the implementation must:

1. **Academy API — Tutor audit action taxonomy**
   - emit one aggregate-safe action per audited Tutor outcome—`TUTOR_RELAY_ANSWER`,
     `TUTOR_RELAY_ABSTAIN`, `TUTOR_RELAY_UNAVAILABLE`, or `TUTOR_RELAY_UPSTREAM_FAILURE`—without
     requiring a query to inspect `audit_log.payload`;
   - add `TUTOR_RELAY_UPSTREAM_FAILURE` as a durable tenant-scoped action before any generic
     upstream-error response is returned; and
   - preserve the existing hard-stop posture: a required audit write failure withholds the normal
     response and is itself operationally recorded. Existing `TUTOR_RELAY` history is retained and
     is not silently reclassified.

2. **Academy API — commerce transition action taxonomy**
   - emit `PAYMENT_PENDING` when the existing pending ledger row is appended and
     `PAYMENT_SUCCEEDED` when the existing succeeded ledger row is appended, retaining the existing
     `PAYMENT_VERIFIED` action in the same transaction as settlement/activation; and
   - not invent or emit actions for refunds, chargebacks, cancellations, or failed transitions until
     a real owning flow exists.

3. **Academy Platform — aggregate-only analytics contract**
   - add tenant-scoped aggregate action-count models/measures over `public.audit_log` for the
     action taxonomy emitted above;
   - retain the source contract's no-payload/no-answer/no-identity/no-payment-reference rule;
   - document exact source ownership, event coverage, and explicitly unrepresented transitions;
   - update static/unit tests to prove tenant binding, aggregate-only SQL, action predicates, and
     prohibited-field absence.

No migration, schema change, new runtime/integration, database test, deployment, external API call,
or frontend work is part of this packet.

## 3. S1 — static test and target-file preflight

**Machine / terminal:** Founder Mac, a new source-only terminal. It reads only package script names
and tracked test/source filenames. It does not execute tests, open configuration, or mutate source.

```zsh
api_root='/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-api'
platform_root='/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-platform'

if [ -d "$api_root/.git" ]; then
  cd "$api_root"
  api_status="$(git status --porcelain 2>/dev/null)"
  printf '%s\n' 'P3_API_SOURCE_CHANGE_PREFLIGHT_BEGIN'
  git rev-parse HEAD
  printf '%s\n' "$api_status"
  if [ -z "$api_status" ]; then
    api_scripts="$(node -e 'const p=require("./package.json"); for (const k of Object.keys(p.scripts||{}).sort()) console.log(k)' 2>/dev/null)"
    api_scripts_rc=$?
    if [ "$api_scripts_rc" -eq 0 ]; then
      printf '%s\n' "$api_scripts" | sed -n '1,160p'
      git grep -l -i -E 'relay|TUTOR_RELAY|appendAuditLog|PAYMENT_VERIFIED|appendPayment|verifyPayment' -- \
        src/routes src/repositories tests 2>/dev/null | sed -n '1,200p'
      printf '%s\n' 'P3_API_SOURCE_CHANGE_PREFLIGHT_END'
    else
      printf '%s\n' 'P3_API_SOURCE_CHANGE_PREFLIGHT_STOP'
    fi
  else
    printf '%s\n' 'P3_API_SOURCE_CHANGE_PREFLIGHT_STOP'
  fi
else
  printf '%s\n' 'P3_API_SOURCE_CHANGE_PREFLIGHT_STOP'
fi

if [ -d "$platform_root/.git" ]; then
  cd "$platform_root"
  platform_status="$(git status --porcelain 2>/dev/null)"
  printf '%s\n' 'P3_PLATFORM_SOURCE_CHANGE_PREFLIGHT_BEGIN'
  git rev-parse HEAD
  printf '%s\n' "$platform_status"
  if [ -z "$platform_status" ]; then
    platform_scripts="$(node -e 'const p=require("./package.json"); for (const k of Object.keys(p.scripts||{}).sort()) console.log(k)' 2>/dev/null)"
    platform_scripts_rc=$?
    if [ "$platform_scripts_rc" -eq 0 ]; then
      printf '%s\n' "$platform_scripts" | sed -n '1,160p'
      git grep -l -i -E 'analyticsReadModels|audit_events|audit_log|payments|tenant' -- \
        contracts/analytics package.json 2>/dev/null | sed -n '1,160p'
      printf '%s\n' 'P3_PLATFORM_SOURCE_CHANGE_PREFLIGHT_END'
    else
      printf '%s\n' 'P3_PLATFORM_SOURCE_CHANGE_PREFLIGHT_STOP'
    fi
  else
    printf '%s\n' 'P3_PLATFORM_SOURCE_CHANGE_PREFLIGHT_STOP'
  fi
else
  printf '%s\n' 'P3_PLATFORM_SOURCE_CHANGE_PREFLIGHT_STOP'
fi

unset api_root platform_root api_status platform_status api_scripts api_scripts_rc platform_scripts platform_scripts_rc
```

**Expected:** clean source heads, package script names, and candidate tracked test/source filenames.
**Stop:** if a checkout is missing/dirty or package script listing fails, return the markers and safe
filenames only. Do not run a script, inspect configuration, access runtime/cloud/database, or edit
source. Arena uses the result to define exact source tests and changed files before OpenCode work.

### S1 outcome and S2 static test-contract discovery (authorized, no mutation)

S1 passed cleanly at the mapped source heads. The API exposes `test`, `lint`, `build`, and `dev`
script names and has exact relay/payment-activation test candidates. Platform exposes the
`contracts/analytics` static contract/test files plus a `test` script; `db:migrate` is present but
remains categorically prohibited for this work.

S2 reads only the values of the named package scripts and narrow tracked test/contract contexts. It
does not run Node/npm, execute a test, read configuration, start a database, apply a migration, or
change any source. This determines whether an isolated static/unit command exists and establishes
the assertions that must change before OpenCode implementation.

**Machine / terminal:** Founder Mac, same clean source-only terminal.

```zsh
cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-api'
if [ "$(git rev-parse HEAD 2>/dev/null)" = '6c84d444211e07495154bc76d26aa6f3c3f73d41' ] \
  && [ -z "$(git status --porcelain 2>/dev/null)" ]; then
  node -e 'const p=require("./package.json"); for (const k of ["test","lint","build"]) console.log(`${k}=${(p.scripts||{})[k]||"<absent>"}`)' 2>/dev/null
  git grep -n -i -C 4 -E 'TUTOR_RELAY|appendAuditLog|audit|upstream|failure|PAYMENT_VERIFIED|appendPayment|verifyPayment|pending|succeeded' -- \
    tests/relay.test.ts \
    tests/payment-activation.test.ts \
    src/routes/relay.ts \
    src/repositories/PaymentRepository.ts 2>/dev/null | sed -n '1,520p'
  printf '%s\n' 'P3_API_TEST_CONTRACT_CONTEXT_CAPTURED'
else
  printf '%s\n' 'P3_API_TEST_CONTRACT_CONTEXT_STOP'
fi

cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-platform'
if [ "$(git rev-parse HEAD 2>/dev/null)" = '33794c9f3984236b8e6b2ce75f5634ac81bfd44f' ] \
  && [ -z "$(git status --porcelain 2>/dev/null)" ]; then
  node -e 'const p=require("./package.json"); for (const k of ["test","build:contracts","db:migrate"]) console.log(`${k}=${(p.scripts||{})[k]||"<absent>"}`)' 2>/dev/null
  git grep -n -i -C 4 -E 'audit_events|audit_log|payments|status|tenant|prohibited|payload|action' -- \
    contracts/analytics/read-models.mjs \
    contracts/analytics/read-models.test.mjs \
    contracts/analytics/README.md 2>/dev/null | sed -n '1,520p'
  printf '%s\n' 'P3_PLATFORM_TEST_CONTRACT_CONTEXT_CAPTURED'
else
  printf '%s\n' 'P3_PLATFORM_TEST_CONTRACT_CONTEXT_STOP'
fi
```

**Expected:** script text and selected static source/test context, followed by both capture markers.
**Stop:** on a stop marker, a script that starts a database or an environment-dependent test, do not
run it or substitute another command. Return the safe source-only output so Arena can constrain or
reject the proposed implementation path.

### S2 outcome — static test contracts classified

Both expected capture markers were returned at the pinned, clean source heads. No test, build,
lint, migration, database, cloud, configuration, or runtime command was run during S2.

| Repository | Discovered command or context | Classification | Disposition |
|---|---|---|---|
| Academy API | `test=vitest run` | **REJECTED** | It is an unrestricted suite command. The displayed `tests/payment-activation.test.ts` explicitly runs against a local historical Supabase stack, has an environment dependency, opens a pool, and directly writes payment/audit data. It is not an eligible P3 static/unit command. Do not run it, and do not use Supabase in any form. |
| Academy API | `tests/relay.test.ts` | **NOT A PROVEN TARGET** | The narrow matching context did not expose assertions for the required action taxonomy or generic-upstream durable audit. It must not be treated as proof for this change. |
| Academy API | `lint=eslint src/**/*.ts` | **APPROVED STATIC CHECK** | This is a source-file lint command only. It may run after the bounded source edit; it is not a database or environment test. |
| Academy API | `build=tsc` | **APPROVED STATIC CHECK** | This is a TypeScript compilation command only. It may run after the bounded source edit; it is not a database or environment test. |
| Academy Platform | `test=tsx --test tests/rls.test.ts` | **REJECTED** | It is not the analytics contract test and S2 provides no basis to classify it as source-only or environment-free. Do not run or substitute it. |
| Academy Platform | `node --test contracts/analytics/read-models.test.mjs` | **APPROVED STATIC/UNIT CHECK** | The existing source-only contract test asserts generated tenant-bound aggregate SQL, predicate allowlists, prohibited-field absence, and source relation documentation. It reads tracked source text only and does not connect to a database. |
| Academy Platform | `build:contracts=npm --prefix contracts run build` | **NOT APPROVED** | S2 captured only the wrapper; the nested command was not inspected and is not needed for P3 proof. Do not run it. |
| Academy Platform | `db:migrate=tsx pipeline/migrate.ts` | **CATEGORICALLY PROHIBITED** | Never run it for P3. |

The use of historical `supabase/` paths in the Platform contract is source-layout evidence only.
It is not an active runtime authority and does not authorize a Supabase query, CLI, cloud access,
configuration access, migration, or local stack.

### S3 — permitted source-only implementation and proof contract

The test contract is now sufficiently bounded for OpenCode's non-frontend source-only lane. It may
change only these tracked source files and add the named API static test:

- Academy API: `src/routes/relay.ts`, `src/repositories/PaymentRepository.ts`, and new
  `tests/p3-audited-analytics-source.test.mjs`;
- Academy Platform: `contracts/analytics/read-models.mjs`,
  `contracts/analytics/read-models.test.mjs`, and `contracts/analytics/README.md`.

No migration/schema source, configuration, environment file, runtime/deployment code, frontend,
cloud resource, database, or historical Supabase asset may change. The API test must be a Node
built-in source assertion test: it may read only the two named tracked API source files and must not
import the application, load environment/configuration, make a network request, create a pool, or
open a database connection.

After the source edit, the complete approved command set is exactly:

```zsh
# Academy API — source-only assertions, then static source checks
node --test tests/p3-audited-analytics-source.test.mjs
npm run lint
npm run build

# Academy Platform — existing isolated source-only contract test
node --test contracts/analytics/read-models.test.mjs
```

The new API static test must prove all of the following from the tracked source text:

1. `src/routes/relay.ts` emits exactly the four Tutor action codes
   `TUTOR_RELAY_ANSWER`, `TUTOR_RELAY_ABSTAIN`, `TUTOR_RELAY_UNAVAILABLE`, and
   `TUTOR_RELAY_UPSTREAM_FAILURE` through the immutable audit append path;
2. the recognized `isTutorUnavailable` 503 branch persists
   `TUTOR_RELAY_UNAVAILABLE`, while the generic non-503/transport upstream-error branch persists
   `TUTOR_RELAY_UPSTREAM_FAILURE` before its `UPSTREAM_ERROR` 502 response;
3. a required Tutor audit write failure remains a hard stop that withholds the normal response; and
4. `src/repositories/PaymentRepository.ts` emits `PAYMENT_PENDING` when it appends the represented
   pending ledger row, `PAYMENT_SUCCEEDED` when it appends the represented succeeded row, and
   retains `PAYMENT_VERIFIED` for settlement/activation—without inventing failed, refunded,
   cancellation, chargeback, or reversal actions.

The Platform test must be extended to prove that its tenant-filtered, single-relation
`public.audit_log` aggregate contract counts only these seven action values; projects neither
action nor payload; remains parameter-bound; and documents the represented coverage plus the
explicitly unrepresented commerce transitions. Existing `payments` measures remain current-state
measures, not a transition history.

**Hard stop:** do not run `npm test`, `tsx --test tests/rls.test.ts`, `npm run build:contracts`,
`npm run db:migrate`, any migration command, or any command that starts a database, requires an
environment, accesses Supabase/AWS/RDS/cloud/secrets, or calls a service. If the bounded edit cannot
satisfy the assertions with the approved commands alone, stop and return the source diff for Arena
review; do not widen scope.

### S3 outcome — Platform static implementation review PASS; API pending

OpenCode reported an uncommitted Platform working-tree change limited to the three allowed
analytics files. `git diff --check` was clean, and the only approved Platform command,
`node --test contracts/analytics/read-models.test.mjs`, passed 5 of 5 tests.

Arena review of the supplied diff and targeted test context confirms that the Platform change:

- replaces the unbounded `audit_events.total_rows` measure with exactly seven action-filtered row
  counts: the four Tutor relay outcomes and the three represented payment actions;
- uses `action` only as a literal `FILTER` predicate in the existing tenant-bound, one-relation
  aggregate generator—never as a projection, payload dimension, identity, or free-text field;
- extends the expected-measure list and predicate allowlist with exactly the same seven values;
- asserts exact action-to-measure mapping and SQL action-filter order, rejects an unbounded total,
  and keeps the pre-existing SQL shape, tenant-binding, and prohibited-field tests; and
- documents represented action coverage while retaining `payments` as current stored state rather
  than a transition chain or conversion funnel.

This is **reviewed source-only working-tree evidence**, not a commit, PR, merge, deployment,
migration, runtime claim, or P3 `PASS`. No Platform commit or push is authorized until the linked
API implementation has been reviewed together.

### S3 outcome — API static implementation review PASS; source commit/PR pending

The required API test was subsequently added. OpenCode reported an uncommitted API working-tree
delta limited to the two permitted source files and new
`tests/p3-audited-analytics-source.test.mjs`. The approved Node source assertion passed 3 of 3
tests, `npm run build` passed, `npm run lint` returned zero errors with the pre-existing 65 warnings
only, and `git diff --check` was clean.

Arena review of the supplied source diff and test confirms that the API change:

- maps answer and abstain to their exact Tutor actions and maps `error`/unknown decisions to
  `TUTOR_RELAY_UPSTREAM_FAILURE`; no quoted legacy `TUTOR_RELAY` action remains in relay source;
- writes `TUTOR_RELAY_UNAVAILABLE` on the recognized 503 path and writes
  `TUTOR_RELAY_UPSTREAM_FAILURE` before each generic non-2xx/transport `UPSTREAM_ERROR` 502 path;
- retains the required hard-stop behavior: failure of either new generic-upstream audit write records
  the operational error/alert path and withholds the normal 502 response with `AUDIT_FAILURE`;
- appends `PAYMENT_PENDING` only after a newly inserted pending ledger claim, and not after an
  idempotent existing claim; and
- inserts `PAYMENT_SUCCEEDED` after the succeeded ledger row is returned and retains
  `PAYMENT_VERIFIED` in the existing settlement/activation transaction. No unrepresented payment
  action is introduced.

The new Node test reads only the two named API source files, imports no application/configuration,
and does not open a pool, make a network call, or access a database. It asserts bounded action
mapping, generic-failure audit ordering/hard-stop behavior, and the represented payment-action
persistence paths. This is **reviewed source-only working-tree evidence**, not a commit, PR,
merge, deployment, migration, runtime claim, or P3 `PASS`.

### S4 outcome — source PRs opened; checks/review pending

The reviewed deltas were preserved without committing to either `main` checkout:

| Repository | Source branch | Commit | PR | Scope evidence |
|---|---|---|---|---|
| Academy API | `feat/p3-audited-analytics-actions` | `b938bae` | [quintt-ai/academy-api#20](https://github.com/quintt-ai/academy-api/pull/20) | Commit reports exactly the two allowed source files plus `tests/p3-audited-analytics-source.test.mjs`. |
| Academy Platform | `feat/p3-audited-analytics-contract` | `683c096` | [quintt-ai/academy-platform#22](https://github.com/quintt-ai/academy-platform/pull/22) | Commit reports exactly the three allowed analytics contract files. |

The Founder terminal returned both GitHub PR URLs following successful push. These are distinct
repository-scoped source PRs; no merge, deployment, migration, database, cloud, or runtime action
occurred under this packet. Arena's GitHub context could not independently resolve the two private
repository slugs, so PR check/review state remains Founder-visible evidence to capture next.

### S5 outcome — API CI failure stop; Platform CI passed; diagnosis pending

Founder-visible PR state is pinned to the expected source commits and branches:

| Repository | PR / head | State | CI result | Review / merge posture |
|---|---|---|---|---|
| Academy API | #20 / `b938bae2046a8bd3c763aee0d1d5ac1d90ac07f0` on `feat/p3-audited-analytics-actions` | `OPEN`, base `main` | `CI / build-and-test` completed **FAILURE** at GitHub run `44096612227`; merge state `UNSTABLE` | No review decision. **STOP** — do not merge or alter the PR until the failing step is diagnosed. |
| Academy Platform | #22 / `683c0961d0c6f23f2fc9b6b8c3c987748c9aeaea` on `feat/p3-audited-analytics-contract` | `OPEN`, base `main` | `Academy Platform CI / build-and-test` completed **SUCCESS** at GitHub run `44096766034`; merge state `CLEAN` | No review decision. Do not merge while linked API PR #20 is stopped. |

The read-only job/step metadata then confirmed the expected API head SHA and identified exactly one
failed step: `build-and-test` job, **Test** step #12 (`completed` / `failure`). The failure cause is
still not inferred from its name or conclusion. The next permitted action is a read-only GitHub
check-annotation query for that check run; do not retrieve raw logs, rerun a workflow, inspect
configuration/secrets, or modify source until the annotation result is classified.

### S6 outcome — API test annotations captured; baseline comparison pending

The check-annotation query returned no P3 static-source assertion failure. Its displayed failures
are in the existing broad integration/coupon suite:

- `tests/integration.test.ts` Profile/API-auth expectations received HTTP `500` where `200` or `404`
  was expected; and
- `tests/coupons.test.ts` settlement expected a duplicate/cap error but received PostgreSQL `42703`
  because column `granted_by` was absent, with the trace reaching the pre-existing enrollment update
  in `PaymentRepository.verifyPayment`.

The annotation query also returned an unrelated GitHub Actions Node 20 deprecation warning. No raw
log, database, migration, environment, configuration, secret, service, or test rerun was accessed.

These annotations establish that the failed CI step is a broad DB-backed integration/coupon path,
not a displayed P3 static test assertion. They do **not** by themselves establish whether the
failure predates API commit `b938bae` or was introduced by its source change. The next permitted
action is a read-only status listing for `CI` runs on fixed baseline API commit
`6c84d444211e07495154bc76d26aa6f3c3f73d41`; no source change or merge is authorized.

### S7 outcome — fixed API baseline CI is already failing; annotation equivalence pending

The fixed pre-P3 API head `6c84d444211e07495154bc76d26aa6f3c3f73d41` has a completed, failed
`CI` run `43776531457`. This proves the API CI baseline is non-green before P3 source commit
`b938bae`; the PR #20 CI failure cannot be treated as a newly established P3-only regression from
status alone.

The baseline-run status does not establish whether its failing annotations exactly match the PR's
profile/API-auth and coupon/missing-column failures. The next permitted action is a read-only,
annotation-only query against the baseline check run. No raw logs, test execution, workflow rerun,
source edit, merge, deployment, database, cloud, configuration, or secret action is authorized.

### S8 outcome — displayed annotations partially match; Profile-names provenance unresolved

Baseline check `133003960789` matches the displayed PR #20 annotation subset for:

- the three `tests/integration.test.ts` Profile/API-auth assertions (`500` received where
  `200`/`404` is expected);
- the coupon-cap assertion at `tests/coupons.test.ts:591` receiving PostgreSQL `42703` for absent
  `granted_by` rather than the expected `23505`; and
- the settlement trace through `PaymentRepository.verifyPayment` to the enrollment update. The
  source line shifts from baseline line 152 to PR line 180 only because the reviewed P3 additions
  precede the pre-existing update.

The annotation warning about GitHub Actions Node 20 deprecation is also identical. However, the
Founder-reported GitHub CI diagnostic identifies additional failing
`tests/profile-names.test.ts` assertions—unexpected HTTP `500`,
`PROFILE_REQUIRED` in place of `PROFILE_NAME_REQUIRED`, and `422` in place of `201`. The prior
annotation transcripts were display-truncated, so they do not establish whether this complete
profile-names failure set is also present in the fixed baseline.

Therefore the earlier full baseline-equivalence disposition is withdrawn. API PR #20 remains
`UNSTABLE`; no CI exception, approval, or merge is authorized. The next permitted action is a
read-only, annotation-only comparison of `academy-api/tests/profile-names.test.ts` between PR
check `134085284440` and baseline check `133003960789`. No raw logs, test execution, workflow
rerun, source edit, merge, deployment, database, cloud, configuration, or secret action is
authorized.

### S9 outcome — Profile-names failures are unannotated; metadata-only provenance exhausted

Both targeted annotation queries returned an empty array: GitHub emitted no
`academy-api/tests/profile-names.test.ts` check annotation on either PR #20 or the fixed baseline.
This is not a test pass and does not establish that the Founder-reported profile-names failures are
absent; it establishes only that they are not available through the allowed annotation metadata.

The approved metadata-only diagnostic path is exhausted. The failure is unannotated, its provenance
is unresolved, and PR #20 must remain stopped. Do not infer baseline equivalence from the unchanged
P3 file scope or use logs/test execution to fill the gap. Any broader CI root-cause investigation or
CI-exception/merge policy is a new Founder decision outside this bounded P3 source-only packet.
Platform PR #22 remains CI-green but must not merge independently while the linked API PR is stopped.

### S10 outcome — authorized profile-body repair passed static proof and updated API PR #20

The bounded follow-on packet
`[[BUILD-QA-G1-P3-API-PROFILE-NAMES-CI-ROOT-CAUSE-v1.0]]` completed its source-only repair at
Academy API commit `8b6ab0d` on the existing PR #20 branch. The commit changes exactly its four
permitted files: validation middleware preserves typed raw request input, the profile handlers consume
that request context rather than parse JSON again, and the new Node static source-contract test proves
the retained profile and enrollment error-code distinctions.

Founder-reported proof is limited to the authorized commands: the Node test passed 5/5, lint had zero
errors, and the TypeScript build passed. The staged diff was clean and its scope was exactly the four
approved files. Neither the global Vitest suite nor any database, configuration/environment,
container, cloud, migration, deployment, raw-log, or manual-CI-rerun path was used. This resolves a
static source candidate only; it does not make a runtime causation claim or establish a green CI
result for the new commit. Normal API PR review and the linked-P3 merge decision remain pending.

## 4. Acceptance and stop conditions

A future source implementation must prove by static/unit tests only:

- action taxonomy is tenant-scoped, aggregate-safe, and does not require payload inspection;
- generic upstream Tutor failures receive the same durable audit discipline as other audited Tutor
  outcomes;
- commerce actions correspond only to actually represented transitions;
- Platform queries remain one-relation, aggregate-only, parameter-bound, and exclude all prohibited
  fields; and
- no database, migration, cloud, secret, deployment, or frontend action occurred.

Stop rather than improvise if the static source proves an action cannot be emitted in the same
transaction, an event would require a new schema/runtime integration, or the existing test command
starts a database or contacts an environment.

## 5. Current disposition

```text
P3_SOURCE_OWNER_MAPPING: PASS
P3_PLATFORM_SOURCE_CHANGE: PR #22 CI PASS — REVIEW PENDING
P3_API_SOURCE_CHANGE: PR #20 UPDATED AT 8b6ab0d — PROFILE REPAIR STATIC PROOF PASS / CI NOT RE-EVALUATED / NO MERGE
P3_SOURCE_CHANGE: PLATFORM CI PASS / API REPAIR STATIC PROOF PASS / NORMAL REVIEW PENDING / NO MERGE
P3: IMPLEMENTED_MAIN — NOT PASS
G1: BLOCKED — P3, P4, P5
```

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-13 | Initial bounded source-only API/Platform proposal after source discovery mapped Academy API audit/payment persistence and identified the action-coded analytics delta needed for P3. |
| v1.0 | 2026-11-13 | S1 passed cleanly at API `6c84d444` and Platform `33794c9`; it identified exact relay/payment-activation and analytics static-test candidates. S2 reads only script text and narrow source/test context; it does not execute a command or access an environment. |
| v1.0 | 2026-11-13 | S2 returned both expected capture markers. It rejects the API global Vitest suite because its payment-activation test is DB/environment-dependent, rejects Platform's unrelated RLS suite and uninspected nested build, and retains only source-only Node/static checks. S3 locks the seven action values, changed-file boundary, exact post-edit checks, and required assertions before OpenCode implementation. |
| v1.0 | 2026-11-13 | Platform S3 working-tree review passed: exactly the seven action-filtered audit measures replaced the unbounded audit total; static test passed 5/5 and diff check was clean. It remains uncommitted. API S3 remained pending until its required Node source assertion was added. |
| v1.0 | 2026-11-13 | API S3 working-tree review passed: four bounded Tutor actions, generic upstream audit-before-502/hard-stop behavior, and the three represented payment actions are source-tested; Node test passed 3/3, build passed, lint had zero errors and no new warnings, and diff check was clean. Both source deltas require normal reviewable source PRs; P3 remains not `PASS`. |
| v1.0 | 2026-11-13 | The reviewed changes were committed on dedicated non-main source branches and source PRs opened: Academy API `b938bae` / PR #20 and Academy Platform `683c096` / PR #22. Founder-visible PR checks and review remain required. |
| v1.0 | 2026-11-13 | PR-state capture confirmed expected heads/base branches. Platform PR #22 CI passed and is `CLEAN`, pending review. API PR #20 CI failed (`build-and-test`, run `44096612227`) and is `UNSTABLE`; no cause is inferred. Source change stops pending read-only job/step metadata. |
| v1.0 | 2026-11-13 | Read-only run metadata pinned the failed API head and isolated the stop to `build-and-test` → **Test** step #12. No raw log was retrieved and no cause is inferred; a narrow check-annotation query is next. |
| v1.0 | 2026-11-13 | Check annotations show existing integration/profile HTTP 500 failures and coupon settlement's missing `granted_by` column (`42703`), not a displayed P3 static-test failure. They do not establish provenance; fixed-baseline CI status is required before any source response. |
| v1.0 | 2026-11-13 | Fixed API baseline `6c84d444` has failed CI run `43776531457`, so baseline CI is already red. Exact failure equivalence remains unproven pending a narrow baseline annotation query; no source response or merge is authorized. |
| v1.0 | 2026-11-13 | Baseline check annotations match the displayed integration/profile and coupon/missing-column subset; the `PaymentRepository` trace line shifts only after P3 insertions. |
| v1.0 | 2026-11-13 | Founder GitHub review identified additional `tests/profile-names.test.ts` CI failures not present in the truncated annotation transcript. Full CI baseline equivalence is withdrawn pending a narrow, annotation-only profile-names comparison. No merge exception or merge is authorized. |
| v1.0 | 2026-11-13 | Both PR and fixed-baseline profile-names annotation queries returned `[]`. The failure is unannotated, metadata-only provenance is exhausted, and no P3 source merge is authorized absent a new Founder CI-investigation or CI-exception decision. |
| v1.0 | 2026-11-13 | The separately authorized profile-body source repair passed its static proof and was pushed as Academy API `8b6ab0d`: Node source-contract test 5/5, lint zero errors, build pass, and four-file staged scope. No global/runtime/CI/cloud/database/configuration action occurred. API PR #20 still requires normal review; no CI result at the new head was retrieved and no merge is authorized. |
