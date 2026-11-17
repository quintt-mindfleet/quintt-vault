---
title: "BUILD-QA-G1-P4 — FDE lesson-universe manifest"
type: build-packet
status: source-only-preflight-authorized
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
P4_FDE_LESSON_UNIVERSE_MANIFEST: PREFLIGHT AUTHORIZED / SOURCE CAPTURE PENDING
P4_ASSESSMENT_CONTENT: BLOCKED — FOUNDER AND NAMED SME APPROVAL REQUIRED
P4: BLOCKED — NOT PASS
G1: BLOCKED — P3, P4, P5
```

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-13 | Founder-directed automatic tracker progression records the next P4 safe source-only preflight. It is limited to FDE learner-content identity and test-layout capture; it neither invents assessment content nor authorizes an implementation, runtime, database, cloud, CI, deployment, or P4 completion. |
