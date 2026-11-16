---
title: "BUILD-QA-G1-P2 — activity/evidence contract source audit"
type: build-packet
status: ready-for-read-only-preflight
version: v1.0
date: 2026-11-13
gate: G1
work_item: P2
repository: academy-platform
source_baseline: d2dec2a
execution_owner: Arena 2
review_owner: Arena 1
production_authority: Founder local terminal only
classification: internal
related:
  - "[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
  - "[[RESULTS-QA-G1-P1-FDE-RUNTIME-METADATA-2026-11-13-v1.0]]"
  - "[[BUILD-SCHEMA-017-activity-submissions-v1.0]]"
  - "[[_Learner-Pack-Manifest-v1.0]]"
  - "[[FDE-Programme-Blueprint-v1.0]]"
  - "[[FDE-CAS-Addendum-v1.0]]"
tags: [build-packet, quintuple-academy, G1, P2, academy-platform, activity-submissions, fde]
---

# BUILD-QA-G1-P2 — activity/evidence contract source audit

> **Packet class: read-only preflight.** This is the only authorized P2 activity in this
> packet. It discovers the actual `academy-platform` source contract before an implementation
> packet exists. It does not authorize a source edit, migration apply, commit, push, deployment,
> database query, or production action.

## 1. Objective

G1/P2 requires an FDE learner activity/evidence model that accepts explicit, bounded submission
artefacts **as data**, never as executable learner code.

The FDE pack already contains 36 lesson records with one `self_paced_activities[]` definition per
lesson. Historical evidence says that `activity_submissions` was introduced to persist an atomic
activity submission, but that record predates the current source baseline and cannot be treated as
proof of the present contract.

This packet establishes, from `academy-platform` GitHub `main` at `d2dec2a`:

1. whether the source migration/schema for `activity_submissions` is present and unambiguous;
2. whether its identity, tenancy, atomic-submit, RLS, and data-only boundaries support P2;
3. whether the current schema has explicit byte/structure bounds and a durable activity identity;
4. whether the Platform source contains any learner-code execution/runner surface;
5. the smallest safe next action: no change and P2 result, or a separately approved implementation
   packet with an exact, additive change set.

## 2. Governing constraints

| Constraint | Required interpretation in this audit |
|---|---|
| FDE Blueprint §8.1–§8.3 | Client-side Pyodide/browser TypeScript/local Git/fixtures only. Server-side code execution, Judge0, container runners, and generic code-runner services are out of scope. |
| Completion Plan G1/P2 | Store explicit, bounded learner evidence; do not represent it as server-executed code. |
| Completion Plan G2/A2 | API validation/submit endpoints are a later API gate. This Platform packet must not implement, assume, or test API behaviour. |
| Learner-Pack Manifest T6 | Activity schema is authored in `frontmatter.self_paced_activities[]` with `match_title`, `type`, `guidance`, `completion_rule`, and declared field definitions. |
| Corpus boundary | Submission artefacts, assessment apparatus, and answers must not become Tutor corpus content. This packet must not add any ingestion/indexing path. |
| Preservation | Existing FDE content, progress, identity links, and production data are not touched or revalidated here. |

## 3. Exact scope

### In scope

- Read-only inspection of the clean `academy-platform` source tree at `d2dec2a`.
- Static review of migrations, schema functions/triggers/policies, and code references to
  `activity_submissions`, `activity_key`, and `self_paced_activities`.
- Read-only search for server-side learner-code execution or runner components.
- A secret-free evidence return and decision disposition.

### Out of scope

- Any edit, test fixture, generated migration, reformat, dependency install, local DB reset,
  `supabase db push`, database connection, RDS query/write, or production operation.
- API, Tutor, frontend, infrastructure, Cognito, SES, S3, analytics, assessment-bank, capstone,
  or commerce work.
- Altering FDE source content, `sandbox_required`, activities, answer keys, learner submissions,
  progress, or identity data.

## 4. Arena 2 preflight — must all pass before inspection

Run from the `academy-platform` checkout only. Do not switch to, create, or push any branch.

```bash
set -euo pipefail

EXPECTED_SHORT='d2dec2a'
test "$(git branch --show-current)" = 'main'
test -z "$(git status --porcelain)"
git fetch origin main --quiet

HEAD="$(git rev-parse HEAD)"
EXPECTED="$(git rev-parse "${EXPECTED_SHORT}^{commit}")"
REMOTE_MAIN="$(git rev-parse origin/main)"

printf 'HEAD=%s\nEXPECTED=%s\nORIGIN_MAIN=%s\n' "$HEAD" "$EXPECTED" "$REMOTE_MAIN"
test "$HEAD" = "$EXPECTED"
test "$REMOTE_MAIN" = "$EXPECTED"
printf 'QA_G1_P2_PREFLIGHT_PASS\n'
```

**Stop and report, with no further command, if any preflight check fails.** A newer source
`main`, a dirty tree, or a different checkout is not an invitation to adapt the packet.
Arena 1 must amend the source baseline first.

## 5. Read-only audit procedure

### A. Locate the authoritative migration history

```bash
set -euo pipefail

printf '%s\n' '--- migration files that mention activity submissions ---'
rg -l --glob '*.sql' 'activity_submissions' supabase/migrations | sort

printf '%s\n' '--- every migration reference with line numbers ---'
rg -n --glob '*.sql' 'activity_submissions|activity_key|self_paced_activities' supabase/migrations

printf '%s\n' '--- migration chain tail ---'
find supabase/migrations -maxdepth 1 -type f -name '*.sql' -printf '%f\n' | sort | tail -20
```

Record every matching migration filename and SHA-256. Do not assume that historical migration
`0101_activity_submissions.sql` is still the only relevant file or that its old line numbers are
current.

### B. Extract the actual data contract, without executing it

For each matching migration, report only the source declarations for:

- table name and columns;
- primary, unique, foreign-key, and CHECK constraints;
- indexes;
- RLS enablement, policies, grants, and DELETE posture;
- triggers/functions touching `activity_submissions`;
- any `answers`/JSONB size, type, key-set, status, revision, feedback, score, or timestamp rule;
- any relation to lesson, user, tenant, and activity identity.

Use a source excerpt with line numbers, not a database probe. Redact nothing that is already safe
schema text, but do not print environment files, URLs, tokens, or credentials.

### C. Locate application-facing source references without changing them

```bash
set -euo pipefail

printf '%s\n' '--- platform references ---'
rg -n --glob '!node_modules/**' --glob '!dist/**' \
  'activity_submissions|activitySubmission|activity_key|self_paced_activities' .

printf '%s\n' '--- execution/runner deny-list search ---'
rg -n -i --glob '!node_modules/**' --glob '!dist/**' \
  'judge0|code[ _-]?runner|container[ _-]?runner|server[ _-]?side.*execut|execute.*learner.*code|docker.*run|child_process|spawn\(|exec\(' . || true
```

Classify each hit as one of: migration/schema, test-only, documentation/comment, unrelated
platform tooling, or potentially learner-code execution. Do not declare “no execution surface”
unless every hit is classified.

### D. Compare the actual schema to the P2 contract

Answer each item with **PASS**, **GAP**, or **NOT PROVABLE FROM PLATFORM SOURCE**, plus a source
path and line range:

| P2 question | Pass condition |
|---|---|
| Atomic learner activity identity | Exactly one submission identity exists for learner + lesson + durable activity identifier; resubmission semantics are defined. |
| Tenant and learner isolation | The data model has tenant/user/lesson linkage and RLS/policy source sufficiently scopes read/write to the canonical actor/tenant model. |
| Evidence is data, not execution | Submission fields store structured/textual evidence only. No schema/function/trigger queues, compiles, runs, or interprets learner content. |
| Explicit submission state | Draft/submitted lifecycle and submitted-time invariant are source-enforced or a GAP is reported. |
| Bounded payload | The source defines an explicit, reviewable size/shape bound for answers/evidence, or the absence is reported as a GAP. PostgreSQL’s physical maximum is not an acceptable product bound. |
| Durable activity identity | Activity identity survives an authored display-title change, or a title-slug/key dependency is reported as a GAP. |
| No answer-key/Tutor leakage path | No migration/source declaration adds learner submissions to chunks, embeddings, or a Tutor-readable corpus. |
| No server-runner surface | The deny-list search and all relevant schema/application hits show no learner-code execution path. |

## 6. Mandatory stop conditions

Stop immediately and return the evidence gathered so far if any of these occurs:

- source baseline/preflight is not exact;
- more than one incompatible definition of `activity_submissions` appears and source order does
  not resolve it;
- the audit requires a database connection or execution to answer a question;
- any source path evaluates, compiles, shells out, containers, or sends learner code to a runner;
- unexpected tracked changes appear;
- a secret, token, connection string, or personal data is encountered.

Do not fix, delete, migrate, commit, or “test by applying” after a stop.

## 7. Required Arena 2 return

Return one secret-free report with this exact structure:

```text
QA_G1_P2_SOURCE_AUDIT
baseline: <full HEAD SHA>
origin_main: <full SHA>
working_tree: clean
migration_files:
  - <path> sha256=<hash>
source_contract:
  table: <name or absent>
  identity: <actual constraint or absent>
  rls_and_grants: <actual declarations>
  data_only_boundary: <actual columns/functions/triggers>
  explicit_payload_bound: <actual constraint or ABSENT>
  durable_activity_identity: <actual mechanism or TITLE-SLUG GAP>
  corpus_or_embedding_reference: <none or paths>
runner_denylist_hits:
  - <path:line — classification>
P2_matrix:
  atomic_identity: PASS|GAP|NOT_PROVABLE
  tenancy_and_rls: PASS|GAP|NOT_PROVABLE
  data_not_execution: PASS|GAP|NOT_PROVABLE
  submission_state: PASS|GAP|NOT_PROVABLE
  bounded_payload: PASS|GAP|NOT_PROVABLE
  durable_activity_identity: PASS|GAP|NOT_PROVABLE
  no_corpus_leakage: PASS|GAP|NOT_PROVABLE
  no_server_runner: PASS|GAP|NOT_PROVABLE
verdict: PASS|BLOCKED
next_safe_action: <none / exact packet required>
changes_made: none
```

## 8. Disposition rules

- Arena 1 may record **P2 PASS** only if every P2 matrix line is `PASS`; this packet itself never
  marks P2 complete.
- A `GAP` results in `BLOCKED`, not an ad-hoc edit. Arena 1 then drafts a separate, single-purpose
  implementation packet specifying the precise additive migration or contract change.
- A payload-size bound, if absent, needs an explicit Founder decision based on FDE evidence sizes;
  do not invent a character/byte limit.
- A title-derived `activity_key` is a documented key-stability concern. Do not “fix” it by
  rewriting 36 records during this audit; any explicit activity-ID migration needs its own source,
  compatibility, and data-preservation packet.
- Any implementation packet remains source-only until it is reviewed, committed, merged to
  GitHub `main`, and separately approved for Founder local-terminal deployment.

## 9. Acceptance of this packet

This packet passes when Arena 2 returns the required report from the exact baseline with
`changes_made: none`. It intentionally does not pass G1/P2.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-13 | Initial bounded, read-only Platform-source preflight for G1/P2. Separates discovery from implementation; prevents server-execution drift; requires proof of evidence bounds and durable activity identity before a P2 pass or change packet. |
