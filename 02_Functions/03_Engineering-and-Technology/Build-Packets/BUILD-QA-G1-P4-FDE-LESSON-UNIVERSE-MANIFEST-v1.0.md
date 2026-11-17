---
title: "BUILD-QA-G1-P4 — FDE lesson-universe manifest"
type: build-packet
status: pinned-baseline-object-capture-authorized
version: v1.0
date: 2026-11-13
gate: G1
work_item: P4
implementation_owner: Arena 2 / Academy Platform
review_owner: Arena 1
classification: internal
related:
  - "[[RESULTS-QA-G1-P4-SOURCE-INVENTORY-2026-11-13-v1.0]]"
  - "[[RESULTS-QA-G1-P1-FDE-RUNTIME-METADATA-2026-11-13-v1.0]]"
  - "[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [build-packet, quintuple-academy, G1, P4, fde, assessment, source-only]
---

# BUILD-QA-G1-P4 — FDE lesson-universe manifest

## 1. Authority and bounded purpose

The Founder directed Arena to progress sequentially through the next safe tracker action without
waiting for a separate prompt after each completed milestone. Under Amendment A6 and the P4 source
inventory's already-identified safe slice, this packet authorizes **only** the source-only preflight
for a Platform FDE lesson-universe manifest and static consistency test.

The purpose is to create a reviewable control over the existing committed 36-lesson FDE universe.
It must not create or infer assessment questions, answer keys, source quotes, scoring, passing
criteria, learner answers, or validator/SME approval. It does not close P4.

## 2. Fixed boundaries

This packet authorizes no database, service, environment, or deployment action. It does **not**
authorize:

- assessment content, answer keys, source quotes, scores, approvals, or learner-facing claims;
- a migration, schema change, API/frontend change, runtime integration, Docker/container, or cloud
  operation;
- AWS/RDS/Supabase access, CLI use, database connection, `.env` or configuration inspection,
  credentials, secrets, learner/application data, or CI/workflow action; or
- a P4 `PASS`, P3 merge, G1 `PASS`, deployment, or production claim.

The committed learner-content SQL remains historical source layout for this static source task only.
It is not authority to access Supabase or an active runtime.

## 3. S1 — FDE lesson-source and static-test-layout capture

**Machine / terminal:** Founder Mac, a fresh non-production Terminal window; do not use an
AWS, RDS, `psql`, Docker, or service terminal.

**Checkout / directory:** existing Academy Platform checkout:

```zsh
cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-platform'
```

**Purpose:** capture only the tracked FDE learner-content source location and the existing
source-only test/layout candidates needed to propose a manifest. It does not execute Node/npm, a
test, a migration, an application, or a service; it does not read package scripts, configuration,
or environment values.

```zsh
if [ "$(git branch --show-current 2>/dev/null)" = 'main' ] \
  && [ -z "$(git status --porcelain 2>/dev/null)" ]; then
  printf '%s\n' 'P4_FDE_MANIFEST_PREFLIGHT_BEGIN'
  git rev-parse HEAD

  git ls-files -- \
    supabase/migrations/20261113160000_fde_learner_content_pack.sql \
    contracts \
    tests | sed -n '1,240p'

  git grep -n -E 'chapter_id|F[1-5]\.[1-3]\.[1-3]' -- \
    supabase/migrations/20261113160000_fde_learner_content_pack.sql 2>/dev/null | sed -n '1,260p'

  printf '%s\n' 'P4_FDE_MANIFEST_PREFLIGHT_CAPTURED'
else
  printf '%s\n' 'P4_FDE_MANIFEST_PREFLIGHT_STOP'
fi
```

**Expected result:** the clean Platform `main` SHA, the tracked learner-content migration path,
existing `contracts`/`tests` candidate filenames, and chapter-ID source context, followed by
`P4_FDE_MANIFEST_PREFLIGHT_CAPTURED`.

**Stop condition:** if the checkout is unavailable, not on `main`, dirty, the migration path is not
tracked, or the stop marker appears, return only the marker, branch/status, SHA when available, and
filenames/context already printed. Do not switch branches, edit a file, execute Node/npm/tests,
inspect a package/configuration/environment file, access a database/cloud/service, or widen into
assessment content.

### S1 outcome — active Platform checkout preserved; no source read or mutation

S1 returned `P4_FDE_MANIFEST_PREFLIGHT_STOP` because the existing Platform checkout is on
`feat/p3-audited-analytics-contract`, not `main`. The command's branch guard stopped before it read
source, ran a test, or changed the P3 checkout. That is the correct stop behaviour: P3's open branch
must remain untouched, and switching it is neither needed nor authorized for P4.

### S1b — pinned-baseline Git-object capture (authorized, no checkout switch)

The P4 source inventory already identifies committed Platform baseline
`d94db1163126ba3264be053defe405b1e4b72519`. S1b reads only that existing local Git object if it is
present. It does not switch or update any branch, fetch from GitHub, alter the P3 checkout, execute
Node/npm/tests, read configuration/environment values, or contact a service.

**Machine / terminal:** Founder Mac, the same non-production Academy Platform terminal, remaining
on its current P3 branch.

**Purpose:** capture the exact tracked FDE learner-content source and static test/layout candidates
from the pinned baseline object without touching the active checkout.

```zsh
cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-platform'

baseline='d94db1163126ba3264be053defe405b1e4b72519'
current_branch="$(git branch --show-current 2>/dev/null)"
current_status="$(git status --porcelain 2>/dev/null)"

if [ -n "$current_branch" ] \
  && [ -z "$current_status" ] \
  && git cat-file -e "${baseline}^{commit}" 2>/dev/null \
  && git cat-file -e "${baseline}:supabase/migrations/20261113160000_fde_learner_content_pack.sql" 2>/dev/null; then
  printf '%s\n' 'P4_FDE_MANIFEST_BASELINE_OBJECT_BEGIN'
  printf '%s\n' "CURRENT_BRANCH=${current_branch}"
  git rev-parse "$baseline"

  git ls-tree -r --name-only "$baseline" -- contracts tests \
    supabase/migrations/20261113160000_fde_learner_content_pack.sql | sed -n '1,240p'

  git show "${baseline}:supabase/migrations/20261113160000_fde_learner_content_pack.sql" \
    | grep -n -E 'chapter_id|F[1-5]\.[1-3]\.[1-3]' | sed -n '1,260p'

  printf '%s\n' 'P4_FDE_MANIFEST_BASELINE_OBJECT_CAPTURED'
else
  printf '%s\n' 'P4_FDE_MANIFEST_BASELINE_OBJECT_STOP'
fi

unset baseline current_branch current_status
```

**Expected result:** the current branch name is displayed only as a preservation marker, followed by
the exact pinned baseline SHA, its tracked candidate filenames, its chapter-ID source context, and
`P4_FDE_MANIFEST_BASELINE_OBJECT_CAPTURED`.

**Stop condition:** if the working tree is dirty, the pinned object or its learner-content file is
absent, or the stop marker appears, return the marker and any non-sensitive branch/SHA information
already printed. Do not fetch, pull, switch branches, edit source, execute Node/npm/tests, inspect
configuration/environment, access database/cloud/service, or widen into assessment content.

## 4. Intended later source-only implementation, not yet authorized

Only after S1 identifies the existing static-test layout may Arena propose exact files and a minimal
Node static test. The proposal must be limited to a machine-readable manifest of the committed
chapter-ID/lesson-UUID pairs and a static consistency test that proves:

1. exactly 36 unique FDE chapter/lesson pairs match the committed learner-content source;
2. no manifest entry carries a question, answer/key, quote, score, approval, learner response, or
   executable code; and
3. the test reads local tracked source text only and never imports application/configuration code or
   opens a database/service connection.

No implementation is authorized by this S1 preflight. A later packet must preserve the distinct P4
blocker: Founder and named SME-approved assessment content is still required before P4 can pass.

## 5. Current disposition

```text
P4_FDE_LESSON_UNIVERSE_MANIFEST: S1 BRANCH GUARD STOPPED / PINNED BASELINE OBJECT CAPTURE AUTHORIZED
P4_ASSESSMENT_CONTENT: BLOCKED — FOUNDER AND NAMED SME APPROVAL REQUIRED
P4: BLOCKED — NOT PASS
G1: BLOCKED — P3, P4, P5
```

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-13 | Founder-directed automatic tracker progression records the next P4 safe source-only preflight. It is limited to FDE learner-content identity and test-layout capture; it neither invents assessment content nor authorizes an implementation, runtime, database, cloud, CI, deployment, or P4 completion. |
| v1.0 | 2026-11-13 | S1 correctly stopped at the active P3 Platform feature branch before any source read or mutation. S1b uses the already-inventoried local Git baseline object only, avoiding a branch switch, fetch, configuration read, test, or P3 working-tree change. |
