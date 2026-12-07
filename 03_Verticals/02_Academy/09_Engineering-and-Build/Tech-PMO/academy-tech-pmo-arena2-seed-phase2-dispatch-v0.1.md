---
title: "Academy Tech PMO — Arena 2 dispatch: content seed phase 2 and publish gate (v0.1)"
type: vertical-kb
status: dispatched
version: v0.1
date: 2026-12-04
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
tags: [academy, tech-pmo, arena-2, seed, practice, publish-gate, review-flags]
---

# Arena 2 dispatch: content seed phase 2 and publish gate (v0.1)

Follows `academy-tech-pmo-arena2-t13-publish-dispatch-v0.1.md` (T13 reported at `4c7f3ce`, unverified). Decisions come from `academy-tech-pmo-content-seed-review-v0.2.md`.

## 1. Decisions this dispatch relies on

- Load 51 more files: 49 learner practice files (`seed-practice`) and 2 FDE lessons (`seed`). Total loaded after this phase: 117.
- Manifest v0.2 supersedes v0.1 for decisions. Drive file ID `1jUKpV1bBtzfMdR9zewN6QjtWPz-VFwMT`, MD5 `e13ebedd8f2f273fa673335c4b8664f2`.
- Publish gate: a version with an open review flag cannot be published. 24 loaded lessons are flagged. Clearing a flag is a later task (T13b).
- Not loaded in this phase: the 5 FDE project activities with embedded tutor sections (`hold-embedded-internal`) and the 9 AG lessons with internal notes (`hold-lesson-internal-note`).

## 2. Relayable prompt (for Arena 2)

```
ROLE: Arena 2, Platform repository (quint-academy-platform). Implement, test and report. Do not deploy.

REPO AND BRANCH
- Work only on branch arena/4250bc0b-quint-academy-platform. Base on HEAD (expected 4c7f3ce). Do not touch main.
- Keep apps/api/src/server.ts out of every commit. Keep google_drive/ staging untracked.
- No frontend, auth, infrastructure, AWS or deployment changes.

SOURCE
- Manifest v0.2 (Drive file 1jUKpV1bBtzfMdR9zewN6QjtWPz-VFwMT, MD5 e13ebedd8f2f273fa673335c4b8664f2). Verify the MD5 first. v0.1 is superseded for decisions.
- Content root and folder IDs as in the earlier seed dispatch (12_Programmes 1yrFzCQqNNBR8ehv-9JmlEmsobGu8Et2m; AG 17Q3HNNRJEvJkjIawscO7QQ3ardrQ6u4T; FDE 1zubDWESwaJePWOB9TECkuyOMeFeCgmtc).

STEP 1 — SELECT
Select rows whose decision is exactly `seed`, `seed-fqp-lesson` or `seed-practice`. Expect exactly 117 (seed 52; seed-fqp-lesson 16; seed-practice 49). Load nothing else. Stop before loading if the count differs and report.

STEP 2 — VERIFY ALL 117
Find each file by path and read its Drive md5Checksum. It must equal the manifest md5. Verify the 66 already loaded as well as the 51 new files. On any mismatch or missing file, do not load it, list it, and continue.

STEP 3 — INDEX
Append the 51 new rows to content-seed/drive-index.tsv (drive_file_id, basename, md5). Keep the 66 existing rows unchanged. The index must contain only these three columns, with no lesson text.

STEP 4 — LOAD (local sandbox only, unpublished)
- Copy the 51 new files into content-seed/from-drive/<relative_path> (the mirror).
- Load all 117 into the sandbox database as unpublished, with the T13 lineage fields.
- Review flag rule: for each Markdown file, a line is flagged if it starts with ">" and matches this case-insensitive pattern: internal|authoring|not learner|founder-approved|PR #|delivery note. Store the count of flagged lines per row in a new review_flags field. Expected: 24 of the 66 existing rows are flagged (AG 16 seed and FDE 8 FQP). The 51 new rows are flagged 0.
- Do not load the 5 embedded-tutor project files or the 9 flagged AG lessons held as hold-lesson-internal-note.

MIGRATION
- Add migration 0018, numbered after 0017. It adds review_flags (integer, default 0, NOT NULL) to the content table. Additive and idempotent. Do not change migrations 0001–0017.

PUBLISH GATE
- The publish command must refuse any version with review_flags > 0. Enforce this in the CLI and in the database (the existing 0017 guard trigger, extended in 0018 or a new trigger). Test both layers with one flagged row and one unflagged row.
- The read service continues to return only published rows. Confirm that no flagged row can become published through any path, including a forced UPDATE as the owner role.

TESTS (Vitest)
- Selection returns exactly 117 with the expected per-decision counts.
- Verify-all: 117 matched, 0 mismatched, 0 missing.
- Idempotent second run: no duplicate rows, no duplicate files.
- Flagged rows: review_flags = 24 among the 66, and 0 among the 51 new rows.
- Excluded decisions are never loaded (hold-embedded-internal and hold-lesson-internal-note).
- Publish gate: a flagged row is refused in the CLI and by the trigger; an unflagged row can be published in a rolled-back test transaction.
- Run the root suite and typecheck. Report the existing toolchain.test.ts Node-version failure separately; do not change it.

DATABASE
- Local sandbox only. No destructive reset. Never run docker compose down -v.

REPORT (required format)
1. Commit hash(es) and pushed branch.
2. Files changed (count and list).
3. Manifest v0.2 MD5 check result.
4. Selection counts; verify-all results (matched, mismatched, missing), split for the 66 and the 51.
5. Index row count after append (expected 117).
6. Migration number; review_flags results (24 among the 66, 0 among the 51).
7. Publish gate test results (CLI and trigger).
8. Test counts per suite; typecheck result; Node version.
9. Any deviation, stated plainly.
```

## 3. What Arena 1 checks on return

- 117 loaded; 51 new files match Drive MD5.
- Exactly 24 flagged among the 66; none among the 51.
- Publish gate refuses flagged rows through both layers.
- No embedded-tutor project files or flagged AG lessons loaded.
- Migration 0018 follows 0017 and is additive.

## 4. Change record

| Revision | Change |
|---|---|
| v0.1 (2026-12-04) | Phase 2 dispatch: 51 new files, review flags, publish gate. |
