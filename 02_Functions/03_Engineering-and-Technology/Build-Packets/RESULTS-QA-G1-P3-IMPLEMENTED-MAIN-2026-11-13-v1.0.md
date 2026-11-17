---
title: "QA G1/P3 Analytics Source Contract Implemented-Main Result"
type: result
status: implemented_main
version: v1.0
date: 2026-11-13
owner: Anand Ganesan (Founder & MD)
implementation_actor: Arena 2
repository: quintt-ai/academy-platform
lane: "ARENA 2 | PLATFORM | G1/P3 | SOURCE-ONLY ANALYTICS READ-MODEL CONTRACT"
platform_pr: "https://github.com/quintt-ai/academy-platform/pull/21"
platform_merge: "d94db1163126ba3264be053defe405b1e4b72519 (user-reported merge; later observed as local origin/main reference during P4 source inventory)"
classification: Hybrid IP
access: full-read-all-team
related:
  - "[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
  - "[[RESULTS-QA-G1-P2-AURORA-HARDENING-REMEDIATION-2026-11-13-v1.0]]"
  - "[[RESULTS-QA-G1-P3-SOURCE-OWNER-DISCOVERY-2026-11-13-v1.0]]"
  - "[[BUILD-QA-G1-P3-AUDITED-ANALYTICS-SOURCE-CHANGE-v1.0]]"
  - "[[BUILD-QA-G1-P3-API-PROFILE-NAMES-CI-ROOT-CAUSE-v1.0]]"
  - "[[RESULTS-QA-G1-P3-E1-PR-OPEN-2026-11-13-v1.0]]"
  - "[[BUILD-QA-G1-P3-SOURCE-ONLY-ANALYTICS-READ-MODEL-CONTRACT-v1.0]]"
  - "[[BUILD-QA-G1-P3-GAP-SOURCE-OWNER-DISPOSITION-v1.0]]"
  - "[[BUILD-QA-G1-P3-E1-PR-CI-SOURCE-ONLY-TEST-ISOLATION-v1.0]]"
---

# QA G1/P3 Analytics Source Contract Implemented-Main Result

## Disposition

```text
G1/P3: IMPLEMENTED_MAIN — NOT P3 PASS; NOT G1 PASS; NO PRODUCTION ACTION
```

Founder reported that Academy Platform [PR #21](https://github.com/quintt-ai/academy-platform/pull/21)
merged into `main` at short merge SHA `d94db11`. GitHub reported one successful check and no
merge conflict. A later read-only P4 source inventory recorded local `origin/main` at the matching
full SHA `d94db1163126ba3264be053defe405b1e4b72519`; that task did not independently verify remote
freshness. This result records both evidence boundaries without making a live-environment claim.

This establishes the governing active state `IMPLEMENTED_MAIN`: Arena 2's bounded source-only
implementation is on the Platform mainline. It is not production evidence, a live-Aurora schema
claim, P3 `PASS`, or Gate 1 `PASS`.

## Merged source-only scope

The merged PR contains only the reported Platform source-only analytics contract and PR-CI
isolation scope:

- `.github/workflows/ci.yml`;
- `contracts/analytics/README.md`;
- `contracts/analytics/read-models.mjs`; and
- `contracts/analytics/read-models.test.mjs`.

The contract creates tenant-scoped aggregate query definitions over established Platform source
relations. It excludes learner answer bodies, learner code, answer keys, tokens, credentials, raw
email, and direct learner identity fields. The query binder requires a tenant already authorized
by its caller; it does not implement authentication or authorization.

## Source-only CI evidence

The reported automatic check passed. The PR-specific path used only the Founder A3-authorized
GitHub Actions checkout and:

```bash
env -i PATH="$PATH" node --test contracts/analytics/read-models.test.mjs
```

Arena 2 reported:

- `permissions: contents: read` only;
- `actions/checkout@v4` with `persist-credentials: false`;
- no GitHub Secrets, `environment`, OIDC/`id-token`, or token-expression reference;
- 4 of 4 isolated static/unit tests passed; and
- `git diff --check` passed.

No database, migration, AWS, RDS, secret, deployment, manual workflow, or production operation
was performed. No GitHub checkout credential was inspected, printed, exported, persisted, or
passed to application/test code.

## P3 coverage and remaining gaps

The merged contract provides source-only aggregate definitions for the source relations available
to Platform for completion/progress, enrolment, entitlement, current commerce status, assessment,
operations, and audit data.

The following required P3 categories remain explicitly unresolved:

1. **Tutor usage/failure:** Platform source establishes no Tutor-attributed usage/failure event.
   Generic sessions and system errors do not establish Tutor attribution.
2. **Commerce transition history:** Platform source establishes no tenant-scoped payment
   transition-history event. Current payment status is not a transition history.

These gaps were documented in the PR rather than being inferred from generic logs or current-state
rows. The Founder selected authoritative source/owner mapping and directed source-only validation
before any decision. Candidate contexts show a potential Tutor-to-API audit handoff and a potential
API payment/audit persistence path. Relay source now validates the Academy API audit log as the
durable source for audited Tutor usage and recognized unavailable failures; API payment/audit source
is durable for its represented pending/succeeded/verified transitions. Generic upstream Tutor
errors remain un-audited and no additional payment taxonomy was discovered. Platform alignment
confirmed tenant-safe aggregate boundaries but no safe existing outcome/transition measures.
`[[RESULTS-QA-G1-P3-SOURCE-OWNER-DISCOVERY-2026-11-13-v1.0]]` closes source mapping `PASS`. The
S2 result in `[[BUILD-QA-G1-P3-AUDITED-ANALYTICS-SOURCE-CHANGE-v1.0]]` returned both capture
markers and classified the source-only proof path: the API global Vitest suite is rejected because
its payment-activation test is database/environment-dependent; the Platform RLS suite and nested
contract build are not approved; only the specified Node static/unit test plus API lint/build may
run after the bounded edit. The Platform S3 working-tree change has passed source review: it is
limited to the three permitted analytics files, replaces the unbounded audit total with exactly the
seven action-filtered measures, retains tenant-bound aggregate-only SQL, and passes its isolated
Node test 5/5 with a clean diff check. The linked API S3 working-tree change has also passed source
review: its isolated Node source assertion passed 3/3, TypeScript build passed, lint had zero errors
and no new warnings, and its diff check was clean. It maps all four bounded Tutor outcomes, audits
generic upstream failures before a normal 502 while preserving the audit-failure hard stop, and
emits only the three represented payment actions. The reviewed changes are now committed on dedicated
non-main branches and have source PRs open: Academy API `b938bae` / [PR #20](https://github.com/quintt-ai/academy-api/pull/20) and Academy Platform `683c096` / [PR #22](https://github.com/quintt-ai/academy-platform/pull/22). Their check/review state was then captured: Platform PR #22's `build-and-test` check passed and it is `CLEAN`, while API PR #20's `build-and-test` check failed at run `44096612227` and it is `UNSTABLE`. Read-only job/step metadata then isolated the API stop to `build-and-test` → **Test** step #12 at the expected head SHA. Check annotations show existing profile/API-auth HTTP-500 expectations and coupon settlement's missing `granted_by` column (`42703`), rather than a displayed P3 static-test assertion. The fixed pre-P3 API commit `6c84d444` also has a failed CI run `43776531457`, establishing a red API CI baseline. Its annotations match the displayed integration/profile and coupon/missing-column subset, including the same settlement update trace. However, a Founder GitHub CI diagnostic identifies additional failing `tests/profile-names.test.ts` assertions in PR #20: unexpected HTTP `500`, `PROFILE_REQUIRED` in place of `PROFILE_NAME_REQUIRED`, and `422` in place of `201`. The prior annotation transcripts were display-truncated, so full equivalence is not established. The narrow baseline/PR profile-names annotation comparison then returned empty arrays on both sides: the reported profile-names failures are unannotated and cannot be attributed through the permitted metadata-only path. API CI remains red and PR #20 is `UNSTABLE`; neither PR may merge. They are source-only evidence, not runtime/production evidence or a P3 `PASS`. P3 cannot be marked `PASS` by inventing a source, exposing raw learner data, weakening tenant isolation, or treating the future action taxonomy as existing runtime behavior.

## Unchanged gates and production posture

- P2 is now `PASS` by `[[RESULTS-QA-G1-P2-AURORA-HARDENING-REMEDIATION-2026-11-13-v1.0]]`; this
  does not resolve P3's independent source gaps or authorize an unrelated production action.
- P4 (FDE assessment bank) remains `BLOCKED` pending Founder/SME-approved FDE assessment content;
  P5 (FDE capstone/certificate readiness) remains `NOT_STARTED`.
- Gate 1 remains `BLOCKED` for production exit by P3–P5.
- No API, Tutor, infrastructure, frontend, identity, voice-delivery, or production runtime work
  is authorized by this result.

## Next decision

Do not deploy or begin a database migration. The Founder directed continued development through
`[[BUILD-QA-G1-P3-API-PROFILE-NAMES-CI-ROOT-CAUSE-v1.0]]`, a new static source-discovery lane.
Its S1 filename capture passed at API head `b938bae`; S2 captured the named profile test,
route-mount, route, repository, and utility contexts. That test is DB/app/env-dependent and cannot
run in this lane. S3 confirmed the direct JSON-body double-read candidate between validation middleware and the profile
route; S4 established the profile schema, AppEnv variable type, and enrollment name-gate contexts.
The resulting four-file source repair/test contract was completed at Academy API commit `8b6ab0d`
on the existing PR #20 branch: typed `rawBody` is retained in validated context and consumed by the
validated profile handlers, with a Node static source-contract test. The permitted proof passed
(Node 5/5, lint zero errors, and TypeScript build), and the staged scope was exactly the four
authorized files. It did not reopen global tests/logs/runtime or access any database, cloud,
configuration/environment, container, migration, deployment, or manual-CI-rerun path. This is static
source evidence only; it neither establishes a runtime cause nor a green check at the new API head.
Do not merge either PR. A future P3 completion decision still requires ordinary successful source
review/merge evidence for both deltas and must not claim a runtime, deployment, or production
validation result.

## Rollback posture

No production rollback applies. If a source defect is found, use a normal reviewed Git revert in
`academy-platform`; do not perform any RDS or runtime action.
