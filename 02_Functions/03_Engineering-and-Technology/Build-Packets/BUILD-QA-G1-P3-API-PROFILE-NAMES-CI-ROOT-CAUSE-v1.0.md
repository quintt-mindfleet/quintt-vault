---
title: "BUILD-QA-G1-P3 — API profile-names CI root-cause"
type: build-packet
status: source-repair-static-proof-pass-pr-review-pending
version: v1.0
date: 2026-11-13
gate: G1
work_item: P3
implementation_owner: OpenCode source-only lane
review_owner: Arena 1
classification: internal
related:
  - "[[BUILD-QA-G1-P3-AUDITED-ANALYTICS-SOURCE-CHANGE-v1.0]]"
  - "[[RESULTS-QA-G1-P3-IMPLEMENTED-MAIN-2026-11-13-v1.0]]"
  - "[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [build-packet, quintuple-academy, G1, P3, academy-api, ci, profile-names, source-only]
---

# BUILD-QA-G1-P3 — API profile-names CI root-cause

## 1. Authority and bounded purpose

The Founder directed continued development after the P3 source PRs were opened. This packet starts a
**new, source-only root-cause lane** for the Academy API CI failure that blocks P3 source review.
It does not reopen the completed metadata-only provenance path, authorize a CI exception, or change
P3's `NOT PASS` disposition.

Founder-reported GitHub CI evidence identifies failing `tests/profile-names.test.ts` expectations:
HTTP `500` where the test expects `200`/`404`, `PROFILE_REQUIRED` where it expects
`PROFILE_NAME_REQUIRED`, and `422` where it expects `201`. The check annotations do not publish
these failures at either the P3 PR head or its fixed baseline. Source must therefore establish the
actual test contract and implementation path before any repair is proposed.

OpenCode may inspect and implement non-frontend tracked source only. It must not access AWS/RDS,
Supabase cloud, a deployed service, secrets, configuration/environment values, learner or application
data, raw CI logs, execute tests, execute migrations, deploy, or claim live-RDS compatibility.

## 2. Non-goals and hard boundaries

This packet does **not** authorize:

- `npm test`, Vitest, integration/coupon/profile database tests, Docker/containers, or any runtime;
- migration/schema edits, `db:migrate`, Supabase CLI/cloud, RDS/AWS, deployment, workflow dispatch,
  or CI rerun;
- access to `.env`, local configuration, containers, cloud secrets, raw CI logs, credentials, or
  learner/application data;
- a Platform PR merge, API PR merge, CI exception, branch-protection bypass, or P3 `PASS`; or
- any frontend/Voice Tutor work.

A source repair is not authorized until static discovery locks the directly involved files, identifies
a safe isolated static/unit test command, and Arena reviews the proposed delta.

## 3. S1 — source-only filename discovery

**Machine / terminal:** Founder Mac, existing Academy API source terminal.

**Purpose:** confirm that the current P3 source branch is at its committed head and list only the
tracked test/source filenames mentioning the profile-name contract. It does not run Node/npm/tests,
read configuration, call GitHub, or mutate source.

```zsh
cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-api'

if [ "$(git rev-parse HEAD 2>/dev/null)" = 'b938bae2046a8bd3c763aee0d1d5ac1d90ac07f0' ] \
  && [ -z "$(git status --porcelain 2>/dev/null)" ]; then
  git grep -l -i -E 'profile-names|PROFILE_NAME_REQUIRED|PROFILE_REQUIRED|/v1/profile|profile.*name' -- \
    tests src 2>/dev/null | sed -n '1,160p'
  printf '%s\n' 'P3_API_PROFILE_NAMES_SOURCE_FILES_CAPTURED'
else
  printf '%s\n' 'P3_API_PROFILE_NAMES_SOURCE_FILES_STOP'
fi
```

**Expected:** a bounded filename list followed by `P3_API_PROFILE_NAMES_SOURCE_FILES_CAPTURED`.

**Stop:** if the branch head is not `b938bae2046a8bd3c763aee0d1d5ac1d90ac07f0`, the checkout is
dirty, or the stop marker appears. Do not switch branches, edit source, run a test, inspect config,
read a log, or access any database/cloud/service.

### S1 outcome and S2 — narrow test/implementation context (authorized, no mutation)

S1 returned its expected capture marker at the P3 API branch head. The discovered candidate set is
bounded enough to exclude configuration, enrollment, certificate, viva, and unrelated test helpers
from the next read. The relevant test/implementation path for S2 is limited to:

- `tests/profile-names.test.ts`;
- `src/app.ts` only for route mounting context;
- `src/routes/profile.ts`;
- `src/repositories/ProfileRepository.ts`; and
- `src/utils/profileNames.ts`.

S2 reads selected tracked source text only. It does not run Node/npm, execute a test, import the app,
read `src/config/env.ts` or any other configuration, access a log, or mutate source.

**Machine / terminal:** Founder Mac, same clean Academy API source terminal.

```zsh
cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-api'

if [ "$(git rev-parse HEAD 2>/dev/null)" = 'b938bae2046a8bd3c763aee0d1d5ac1d90ac07f0' ] \
  && [ -z "$(git status --porcelain 2>/dev/null)" ]; then
  sed -n '1,320p' tests/profile-names.test.ts

  git grep -n -i -C 5 -E 'PROFILE_NAME_REQUIRED|PROFILE_REQUIRED|profile.*name|/v1/profile|display.?name|first.?name|last.?name|validate|c\.json' -- \
    src/app.ts \
    src/routes/profile.ts \
    src/repositories/ProfileRepository.ts \
    src/utils/profileNames.ts 2>/dev/null | sed -n '1,620p'

  printf '%s\n' 'P3_API_PROFILE_NAMES_CONTEXT_CAPTURED'
else
  printf '%s\n' 'P3_API_PROFILE_NAMES_CONTEXT_STOP'
fi
```

**Expected:** test text plus route/repository/utility contexts followed by
`P3_API_PROFILE_NAMES_CONTEXT_CAPTURED`.

**Stop:** on the stop marker, or if the displayed test imports a database client, app/configuration,
or a network helper as its only practical execution path. Do not run a test or inspect any wider
source/configuration/log/runtime target; return the displayed source context for Arena classification.

### S2 outcome and S3 — validation dependency context (authorized, no mutation)

S2 returned `P3_API_PROFILE_NAMES_CONTEXT_CAPTURED`. It establishes that the current
`tests/profile-names.test.ts` is **not** a safe P3 repair test command: it imports `app`, `pool`, and
`env`, mutates the environment flag at request time, seeds/deletes database rows through fixture
helpers, and contains DB-gated route cases. Do not run it or the global Vitest suite.

The source context confirms that `PUT /v1/profile` applies
`validateBody(studentProfileSchema.partial())` before the handler, then the handler reads
`c.req.json()` to preserve raw-field presence before applying the name gate. The observed profile
contract requires direct source context for those two dependencies before a cause or repair is
claimed: `src/middlewares/validate.ts` and the `studentProfileSchema` definition in
`src/types/contracts.ts`.

S3 reads only the minimal validation/schema lines from those direct tracked dependencies. It does not
run Node/npm/tests, import source, read configuration, access a log, or mutate source.

**Machine / terminal:** Founder Mac, same clean Academy API source terminal.

```zsh
cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-api'

if [ "$(git rev-parse HEAD 2>/dev/null)" = 'b938bae2046a8bd3c763aee0d1d5ac1d90ac07f0' ] \
  && [ -z "$(git status --porcelain 2>/dev/null)" ]; then
  git grep -n -i -C 8 -E 'validateBody|studentProfileSchema|PROFILE_REQUIRED|PROFILE_NAME_REQUIRED|safeParse|validatedBody|c\.req\.json' -- \
    src/middlewares/validate.ts \
    src/types/contracts.ts \
    src/routes/profile.ts 2>/dev/null | sed -n '1,680p'

  printf '%s\n' 'P3_API_PROFILE_NAMES_VALIDATION_CONTEXT_CAPTURED'
else
  printf '%s\n' 'P3_API_PROFILE_NAMES_VALIDATION_CONTEXT_STOP'
fi
```

**Expected:** validation middleware, schema, and profile route context followed by
`P3_API_PROFILE_NAMES_VALIDATION_CONTEXT_CAPTURED`.

**Stop:** on the stop marker. Do not run a test, inspect `.env`/configuration, access a database,
read CI logs, or widen into a different route/test/dependency before Arena classifies this context.

### S3 outcome and S4 — schema/enrollment/type dependency context (authorized, no mutation)

S3 returned `P3_API_PROFILE_NAMES_VALIDATION_CONTEXT_CAPTURED` and establishes a direct
source-level failure candidate: `validateBody` consumes `c.req.json()` and stores only parsed data in
`validatedBody`, while `PUT /v1/profile` subsequently consumes `c.req.json()` again to obtain raw
field-presence semantics. The route has no displayed body-read recovery path; this double-read is
consistent with the observed profile-route `500` outcomes, but no runtime causation claim is made.

The route's `PROFILE_NAME_REQUIRED` response is displayed and aligns with the profile-write test's
expected reason. To determine the remaining profile-name/error-code paths and a type-safe minimal
repair, direct source context is still required for:

- the actual `profileSchema` definition behind `studentProfileSchema`;
- the `AppEnv` variables/type boundary that currently defines `validatedBody`; and
- the name-gate branch in `EnrollmentRepository.createEnrollment`, which the displayed test calls
  with its fake client.

S4 reads only those direct tracked source contexts. It does not run Node/npm/tests, import source,
read environment/configuration values, access a log, or mutate source.

**Machine / terminal:** Founder Mac, same clean Academy API source terminal.

```zsh
cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-api'

if [ "$(git rev-parse HEAD 2>/dev/null)" = 'b938bae2046a8bd3c763aee0d1d5ac1d90ac07f0' ] \
  && [ -z "$(git status --porcelain 2>/dev/null)" ]; then
  git grep -n -i -C 10 -E 'profileSchema|studentProfileSchema|first_name|last_name|PROFILE_NAME_REQUIRED|PROFILE_REQUIRED|createEnrollment|REQUIRE_PROFILE_NAMES|validatedBody|Variables' -- \
    src/types/contracts.ts \
    src/types/env.ts \
    src/repositories/EnrollmentRepository.ts \
    src/middlewares/validate.ts \
    src/routes/profile.ts 2>/dev/null | sed -n '1,760p'

  printf '%s\n' 'P3_API_PROFILE_NAMES_SCHEMA_ENROLLMENT_TYPE_CONTEXT_CAPTURED'
else
  printf '%s\n' 'P3_API_PROFILE_NAMES_SCHEMA_ENROLLMENT_TYPE_CONTEXT_STOP'
fi
```

**Expected:** schema, AppEnv variable, validation, enrollment name-gate, and route contexts followed
by `P3_API_PROFILE_NAMES_SCHEMA_ENROLLMENT_TYPE_CONTEXT_CAPTURED`.

**Stop:** on the stop marker. Do not run a test, inspect `.env` or a configuration value, read CI
logs, access a database/cloud service, or edit source. Return only the displayed source context for
Arena classification.

### S4 outcome and S5 — bounded source repair/test contract (authorized)

S4 returned `P3_API_PROFILE_NAMES_SCHEMA_ENROLLMENT_TYPE_CONTEXT_CAPTURED`. It establishes the
complete source chain:

1. `validateBody` consumes JSON, validates it, and stores only `validatedBody`;
2. `AppEnv.Variables` declares `validatedBody` but no raw-body counterpart;
3. the profile `PUT` route then reads JSON a second time before the profile-name branch; and
4. the enrollment gate correctly distinguishes a missing profile (`PROFILE_REQUIRED`) from a present
   but unnamed profile while the flag is enabled (`PROFILE_NAME_REQUIRED`).

The double read explains the observed chain without a runtime claim: a profile write can fail before
its name-gate response or upsert, leaving later enrollment to see no profile and return
`PROFILE_REQUIRED`. The safe repair is to preserve the middleware's already-parsed raw object in the
request context and consume that context value in both validated profile handlers, rather than read
the body twice. The profile schema remains unchanged; it is already `.partial()` at the `PUT` route,
and no database/schema/environment action is needed.

OpenCode may now change only these tracked files:

- `src/middlewares/validate.ts` — retain the raw parsed object as `rawBody` in request context in
  addition to the existing `validatedBody`;
- `src/types/env.ts` — add `rawBody?: Record<string, unknown>` as the corresponding optional,
  non-secret context variable type;
- `src/routes/profile.ts` — replace the repeated JSON reads in validated profile handlers with
  `c.get('rawBody')` while preserving raw-field-presence semantics; and
- new `tests/p3-profile-names-source-contract.test.mjs` — a Node built-in static source assertion
  test reading only the preceding tracked source files plus `EnrollmentRepository.ts`.

Do not alter `studentProfileSchema`, the name utility, `EnrollmentRepository`, database code,
configuration/environment files, migrations, CI/workflow code, the P3 audit files, or any frontend.

The new static source test must prove:

1. `validateBody` parses the request body once, stores both the raw object and parsed
   `validatedBody`, then calls `next()`;
2. `AppEnv.Variables` types the optional raw-body context value without a secret/configuration value;
3. validated `PUT /v1/profile` and `POST /v1/profile/onboarding` use the raw-body context value and
   do not contain a second `await c.req.json()`;
4. the profile name gate still returns `422` with `PROFILE_NAME_REQUIRED`; and
5. `EnrollmentRepository` retains `PROFILE_REQUIRED` only for a missing profile and
   `PROFILE_NAME_REQUIRED` for invalid name parts under the flag.

After the source edit, run only:

```zsh
node --test tests/p3-profile-names-source-contract.test.mjs
npm run lint
npm run build
```

**Hard stop:** do not run `npm test`, the existing profile-name Vitest test, any integration/coupon
test, Docker/container command, CI rerun, migration, cloud/database operation, or environment/config
inspection. If the repair needs a file outside the four allowed changes, stop and return the proposed
diff; do not widen scope.

### S5 outcome — source repair and static proof passed; normal PR review remains pending

The bounded repair was completed and pushed on Academy API branch
`feat/p3-audited-analytics-actions` as commit
`8b6ab0d` (`fix(profile): retain validated raw request body`). Its committed scope is exactly the
four authorized files:

- `src/middlewares/validate.ts` retains the once-parsed body as `rawBody` before it continues with
  the existing parsed `validatedBody`;
- `src/types/env.ts` types `rawBody?: Record<string, unknown>`;
- `src/routes/profile.ts` consumes the request-context raw body in the validated `PUT /v1/profile`
  and `POST /v1/profile/onboarding` handlers, preserving raw-field-presence checks without another
  body parse; and
- `tests/p3-profile-names-source-contract.test.mjs` provides the permitted Node static source
  contract for the middleware, context type, handlers, retained `422` / `PROFILE_NAME_REQUIRED`, and
  distinct enrollment profile error codes.

Founder-reported source-only proof passed: the Node test passed **5/5**, `npm run lint` completed
with **0 errors**, `npm run build` passed, and the staged diff had no whitespace errors with exactly
the approved four-file scope. No global Vitest test, database, configuration/environment read,
container, cloud, migration, deployment, CI rerun, or raw CI-log access occurred. This is static
source evidence only: it does not establish a runtime root cause, a green PR check, a CI provenance
result, a merge decision, or P3 `PASS`. No current CI result at the new commit was retrieved or
claimed; do not manually rerun CI.

## 4. Required later proof, not yet authorized

A future bounded repair must prove using a safe isolated static/unit command—not the global CI suite—that:

1. the returned status and error code align with the established profile-name source contract;
2. create/update behavior is deliberate and validated, not inferred from a database fixture;
3. any error mapping is tenant-safe and does not expose identity/profile data; and
4. the existing P3 audit taxonomy files remain unchanged unless Arena separately approves a directly
   necessary source relationship.

## 5. Current disposition

```text
P3_API_PROFILE_NAMES_CI_ROOT_CAUSE: SOURCE REPAIR / STATIC PROOF PASS — NORMAL PR REVIEW PENDING
P3_API_SOURCE_CHANGE: PR #20 UPDATED AT 8b6ab0d — CI NOT RE-EVALUATED / NO MERGE
P3_PLATFORM_SOURCE_CHANGE: PR #22 CLEAN — NO MERGE
P3: IMPLEMENTED_MAIN — NOT PASS
G1: BLOCKED — P3, P4, P5
```

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-13 | Founder-directed bounded, source-only discovery after P3 API PR CI reported unannotated profile-name failures. No test, log, configuration, cloud, database, migration, deployment, or source edit is authorized in S1. |
| v1.0 | 2026-11-13 | S1 captured the expected profile-name candidate filenames at P3 API head `b938bae`. S2 restricts reading to the named profile test, route, repository, utility, and route-mount source contexts; it does not inspect `src/config/env.ts`, execute a test, or mutate source. |
| v1.0 | 2026-11-13 | S2 captured the profile context and rejects `tests/profile-names.test.ts` as DB/app/env-dependent. It found the direct validation/schema dependency boundary—`validateBody(studentProfileSchema.partial())` plus raw body read—and authorizes only S3 source context for those dependencies. |
| v1.0 | 2026-11-13 | S3 confirmed the direct double-read source candidate (`validateBody` JSON parse followed by profile route raw JSON parse) and displayed the profile-write `PROFILE_NAME_REQUIRED` response. S4 is limited to the direct profile schema, AppEnv variable type, and EnrollmentRepository name-gate contexts; no repair is yet authorized. |
| v1.0 | 2026-11-13 | S4 established the complete source chain and authorizes a four-file non-frontend repair: retain `rawBody` in validated request context, type it, consume it in validated profile handlers, and add only a Node static source-contract test. Global/database tests and all runtime/configuration/cloud paths remain prohibited. |
| v1.0 | 2026-11-13 | S5 repair passed static proof and was pushed as Academy API `8b6ab0d`: Node source-contract test 5/5, lint zero errors, and build pass, with the staged scope limited to the four authorized files. No global test, database/cloud/configuration/CI access, manual CI rerun, deployment, or merge occurred. Normal PR review remains pending; P3 is not `PASS`. |
