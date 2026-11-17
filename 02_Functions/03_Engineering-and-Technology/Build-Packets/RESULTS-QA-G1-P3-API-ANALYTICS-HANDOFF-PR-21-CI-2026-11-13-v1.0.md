---
title: "QA G1/P3 API Analytics Handoff PR #21 CI Result"
type: result
status: source-only-static-proof-pass-pr-ci-red-no-merge
date: 2026-11-13
version: v1.0
gate: G1
work_item: P3
implementation_owner: Academy API / Founder-local worktree
review_owner: Arena 1
classification: internal
scope: Fresh Academy API P3 analytics-handoff source contract, isolated proof, and reported PR CI outcome
related:
  - "[[RESULTS-QA-G1-P3-IMPLEMENTED-MAIN-2026-11-13-v1.0]]"
  - "[[BUILD-QA-G1-P3-GAP-SOURCE-OWNER-DISPOSITION-v1.0]]"
  - "[[BUILD-QA-G1-P3-API-PROFILE-NAMES-CI-ROOT-CAUSE-v1.0]]"
tags: [result, quintuple-academy, G1, P3, academy-api, analytics, audit, source-only, ci]
---

# QA G1/P3 API Analytics Handoff PR #21 CI Result

## Scope and commits

A fresh Academy API implementation began from clean local `main` baseline
`6c84d444211e07495154bc76d26aa6f3c3f73d41`. It did not revive, copy, or merge the closed API PR
#20 material.

The source-only contract was committed as:

```text
7a43b0da7d387e2f02b41238a3a8acedbbdf4312 feat(academy): add P3 analytics handoff contract
```

The subsequent minimal TypeScript correction was committed as:

```text
a2b412776dcf9e6cccf43bf54ebbb3d1778c6b08 fix(academy): expose P3 handoff error code
```

The normal review branch is `feat/p3-analytics-handoff-contract`, and Academy API PR
[#21](https://github.com/quintt-ai/academy-api/pull/21) is open against `main`.

| Changed file | Purpose |
|---|---|
| `src/contracts/p3-analytics-handoff.ts` | Tenant/action/actor-validated, learner-safe P3 analytics/audit handoff contract. |
| `tests/p3-analytics-handoff.test.ts` | Isolated contract proof. |

## Isolated proof

Before and after the TypeScript correction, the permitted isolated command passed:

```text
npx vitest run tests/p3-analytics-handoff.test.ts
Test Files 1 passed (1)
Tests 5 passed (5)
```

The five assertions cover required tenant/action/actor context, separated Tutor usage and failure
actions, represented commerce-transition validation, exclusion of prohibited raw/key-bearing fields
from analytics input, and source independence from database/configuration/environment/services.
`git diff --check` returned no output.

## Reported automatic CI outcome

The initial PR #21 automatic `build-and-test` failed at TypeScript compilation because
`P3AnalyticsHandoffError` did not expose `code`. The two-line, source-only correction at `a2b4127`
addressed that exact compiler error. The automatically triggered recheck then reached and completed
the full `npm test` stage, establishing that the TypeScript build step did not stop the workflow.

The recheck's full suite is red:

```text
Test Files 7 failed | 36 passed | 1 skipped (44)
Tests 28 failed | 356 passed | 6 skipped (390)
```

The new isolated P3 test passed inside that same recheck:

```text
✓ tests/p3-analytics-handoff.test.ts (5 tests)
```

The displayed failures are database-schema/fixture-dependent broad-suite failures outside the two-file
P3 contract scope. They include missing `profiles.phone`, missing `enrollments.granted_by`, absent
`profiles.onboarding_version`, an `enrollments_program_check` rejection for `fde`, and absent
`student_signals`. They affect profile, coupon, payment activation, organization, and FDE-onboarding
tests. The previously recorded API baseline `6c84d444` is already CI-red for the displayed
profile/coupon missing-column subset; the reported output does not establish full failure equivalence
for every current broad-suite failure.

No CI exception is claimed. No migration, database/cloud/configuration access, deployment, runtime
validation, certificate action, learner-data action, or production claim occurred in this P3 lane.

## Current disposition

```text
P3_API_ANALYTICS_HANDOFF_STATIC_PROOF: PASS (5/5)
P3_API_PR_21: OPEN / AUTOMATIC BROAD CI RED / NO MERGE
P3: NOT PASS
G1: BLOCKED
```

The next action requires a separately authorized, bounded root-cause decision for the red broad-suite
schema/fixture failures. It must not treat the P3 isolated test result as a CI bypass or production
acceptance.
