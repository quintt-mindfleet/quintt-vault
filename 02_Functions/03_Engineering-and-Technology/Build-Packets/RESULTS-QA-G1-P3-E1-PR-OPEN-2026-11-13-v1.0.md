---
title: "QA G1/P3-E1 Source-Only PR Open Result"
type: result
status: evidence-recorded
version: v1.0
date: 2026-11-13
owner: Anand Ganesan (Founder & MD)
implementation_actor: Arena 2
repository: quintt-ai/academy-platform
lane: "ARENA 2 | PLATFORM | G1/P3-E1 | PR CI SOURCE-ONLY TEST ISOLATION"
platform_pr: "https://github.com/quintt-ai/academy-platform/pull/21"
classification: Hybrid IP
access: full-read-all-team
related:
  - "[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
  - "[[BUILD-QA-G1-P3-SOURCE-ONLY-ANALYTICS-READ-MODEL-CONTRACT-v1.0]]"
  - "[[BUILD-QA-G1-P3-E1-PR-CI-SOURCE-ONLY-TEST-ISOLATION-v1.0]]"
  - "[[RESULTS-QA-G1-P3-SOURCE-ONLY-PREFLIGHT-2026-11-13-v1.0]]"
---

# QA G1/P3-E1 Source-Only PR Open Result

## Disposition

```text
G1/P3-E1_SOURCE_ONLY_PR: OPEN — NOT YET ACCEPTED
```

Arena 2 completed the approved source-only PR-CI isolation work and opened
[Academy Platform PR #21](https://github.com/quintt-ai/academy-platform/pull/21). The PR is a
reviewable source-only implementation artefact; it is neither merged implementation nor
production evidence. Automatic PR CI had not yet been observed at the time of the Arena 2
handoff, so no CI pass/fail outcome is asserted here.

## Baseline and scope

| Item | Recorded outcome |
|---|---|
| Repository | `quintt-ai/academy-platform` only |
| `origin/main` baseline | `cb22d0001f373a8e51ee1d801929e9d533baf68b` |
| Starting branch state | Only the three retained `contracts/analytics/` draft files were changed |
| Analytics draft preservation | The three draft files remained byte-identical through the CI-isolation work |
| PR | [#21](https://github.com/quintt-ai/academy-platform/pull/21), labelled G1/P3 and G1/P3-E1 |
| Working tree after PR | Clean |

The reported PR changed the source-only analytics draft files plus `.github/workflows/ci.yml`.
No other repository or runtime plane was part of this work.

## Source-only CI isolation evidence

The prior default PR CI path installed dependencies, ran contract/type checks, and then invoked
`npm test`, which selected a database-integrated RLS test and could load dotenv.

For this branch's PR only, Arena 2 changed the selected CI path to:

```bash
env -i PATH="$PATH" node --test contracts/analytics/read-models.test.mjs
```

The reported workflow evidence is:

- `actions/checkout@v4` is the only authorized external PR infrastructure step;
- workflow permission is `contents: read` only;
- checkout sets `persist-credentials: false`;
- the edited workflow contains no GitHub Secrets, `environment`, OIDC/`id-token`, or
  token-expression reference; and
- other PRs and pushes retain their existing test steps.

The selected test imports only Node `test`, `assert`, and `fs`, plus the local pure contract
module. It reads schema source as text and constructs SQL strings. Arena 2 reported no database
client, environment access, subprocess, or network call in that test path. The `env -i` invocation
passes only `PATH` to the test process.

## Local validation

| Check | Outcome |
|---|---|
| Isolated static/unit command | `env -i PATH="$PATH" node --test contracts/analytics/read-models.test.mjs` |
| Test result | 4 of 4 passed |
| Whitespace validation | `git diff --check` passed |
| Automatic PR CI | Not yet observed; no result asserted |

Arena 2 reported that no database, migration, AWS, RDS, secret, deployment, or workflow command
ran locally. It did not inspect, print, export, persist, or pass a GitHub checkout credential to
application or test code.

## P3 source-contract gaps retained

The PR retains the two source-contract gaps discovered during the earlier preflight:

1. no authoritative committed Platform source for Tutor-attributed usage/failure events; and
2. no authoritative committed Platform source for commerce transition-history events.

They are documented rather than inferred from generic logs or current-state rows. This does not
close the associated P3 coverage; it preserves the no-speculation boundary for review.

## Unchanged production posture

This source-only PR does not authorize and did not perform:

- live Aurora/RDS access, a catalog audit, data reads, or data writes;
- AWS, Cognito, EC2, S3, SES, SSM, Secrets Manager, or deployment access;
- migration execution, a local database harness, Docker database, or SQL command;
- `.env` or secret-value access;
- production deployment, compatibility claim, or G1 `PASS` declaration.

The P2 live-Aurora catalog and migration-ledger audit remains mandatory before any production
migration, deployment, or live-compatibility acceptance.

## Next acceptance action

Observe the automatic check outcome for Platform PR #21 without rerunning or dispatching a
workflow. If it reports a secret-free pass consistent with the isolated command, record the exact
check name, commit SHA, and non-secret outcome for review. If it fails, record the first
non-secret failure category; do not bypass, rerun, or broaden the workflow.

P3 remains `PACKET_APPROVED` until review/merge and the remaining P3 source-contract coverage is
disposed. It is not `IMPLEMENTED_MAIN`, and Gate 1 remains blocked for production exit.

## Rollback posture

No production change exists. If PR #21 is rejected or a review identifies a source-only boundary
failure, resolve it by normal Git source change or close/revert the PR as appropriate. No database
or runtime rollback applies.
