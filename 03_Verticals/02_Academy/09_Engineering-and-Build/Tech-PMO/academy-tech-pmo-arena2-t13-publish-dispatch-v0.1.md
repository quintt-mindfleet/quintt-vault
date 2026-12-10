---
title: "Academy Tech PMO — Arena 2 dispatch: T13 publish and authorised read (v0.1)"
type: vertical-kb
status: reported
version: v0.1
date: 2026-12-04
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
tags: [academy, tech-pmo, arena-2, t13, publish, read, audit]
---

# Arena 2 dispatch: T13 publish and authorised read (v0.1)

Follows `academy-tech-pmo-arena2-seed-dispatch-v0.1.md` (reported at `ad3ea68`, unverified by Arena 1). T13 stays open until this dispatch is reported.

## 1. Founder decisions this dispatch relies on (2026-12-04)

- **Publishing is a platform-owner command.** It is deliberate, audited (actor, time, version, reason), and never reachable from the learner API. Learners can never publish.
- **`content-seed/drive-index.tsv` is committed** to the private Platform repository. It holds Drive IDs and checksums only, no lesson text.
- The Platform repository is private. Local sandbox only. No AWS.

## 2. Relayable prompt (for Arena 2)

```
ROLE: Arena 2, Platform repository (quint-academy-platform). Implement, test and report. Do not deploy.

REPO AND BRANCH
- Work only on branch arena/4250bc0b-quint-academy-platform. Base on HEAD (expected ad3ea68). Do not touch main.
- Keep apps/api/src/server.ts (pre-existing preview change) out of every commit.
- No frontend design work, no Phase A changes, no 3D changes, no auth changes, no infrastructure, no deployment.

GOAL
Finish T13. Three parts: (A) commit the loader index; (B) the platform-owner publish command with audit; (C) the authorised read service and protected-file check. Learner-facing routes are NOT part of this task.

PART A — LOADER INDEX
- Commit content-seed/drive-index.tsv (approved by the Founder). Check that it contains only basename, Drive file ID, and MD5 columns, with no lesson text. Report the row count (expected 66 selected rows, or the full index if that is how it was built; state which).
- Confirm the loader runs from a clean clone with only the index and the committed Markdown, with no local staging. Report the command.

PART B — PUBLISH COMMAND (platform owner, audited)
Migration: next number after 0016. Add a publish-event table: id, lesson_version_id, action (publish | unpublish), actor (owner identity), reason (required, non-empty), created_at. Append-only: no UPDATE or DELETE grants for any application role.
Command (CLI under tooling/content-seed/, not an HTTP route):
- Requires an owner identity. In the sandbox, the owner identity comes from an environment variable naming a test-only owner. Never print or commit a credential value.
- `publish <lesson_version_id> --reason "<text>"` sets published = true and writes one publish event in the same transaction. `unpublish` does the reverse, with the same audit.
- Idempotent: publishing an already-published version writes no duplicate event and no error. Report the behaviour.
- Refuse to publish any version whose decision is not seed or seed-fqp-lesson, or whose path is in a protected or archive area. Enforce this in code and in a database check or trigger, and test both.
- Every published row has at least one publish event (consistency query, tested).

PART C — AUTHORISED READ SERVICE AND PROTECTED-FILE CHECK
- Add a server-side read function (no HTTP route): it returns lesson content only for published versions, and only for a caller whose role is authorised to read published content. Unauthorised roles get a denial, not an empty success that hides the cause.
- Protected file check: the content store must never serve protected-assessor, archive, faculty, tutor, review, hold or register files, even if a row is forced into the table. Test with a forced row.
- Confirm the app role has SELECT only on published rows, and no INSERT, UPDATE or DELETE on the content tables or the event table. Test with the app role.

TESTS (Vitest)
- Publish requires the owner identity; a non-owner is denied and writes nothing.
- Publish writes exactly one event; second publish is a no-op; unpublish writes one event.
- Read returns only published versions; unpublished versions are never returned, including to the owner read path.
- Protected, archive, hold and internal paths cannot be published or read, including with a forced row.
- Every published row has an event (consistency test).
- App role permissions (SELECT only on published; no writes to content or event tables).
- Run the full root suite and typecheck. Report the existing toolchain.test.ts Node-version failure separately; do not change it.

DATABASE
- Local sandbox only. Migration applied to the sandbox test database only. No destructive reset. Never run docker compose down -v.
- Report the migration number and that it is additive and idempotent (re-run exit 0).

CONSTRAINTS
- No AWS, no S3, no audio. No secrets in chat or commits.
- No new dependency without stopping to report it first.
- Do not change migrations 0001–0016.

REPORT (required format)
1. Commit hash(es) and pushed branch.
2. Files changed (count and list).
3. Part A: index row count; clean-clone loader run result; confirmation of no lesson text in the index.
4. Part B: migration number; publish, unpublish, idempotency results; owner-denial result; decision and path refusal results; consistency test result.
5. Part C: read-service results; protected-file check with a forced row; app-role permission test results.
6. Test counts per suite; typecheck result; Node version used.
7. Any deviation from this prompt, stated plainly. State explicitly whether T13 publish and authorised read are complete.
```

## 3. What Arena 1 checks on return

- The index is committed and contains no lesson text.
- Publish is owner-only, audited, idempotent, and refuses protected, archive and non-seed rows.
- The read service returns only published rows, and the protected-file check holds even with a forced row.
- The app role cannot write content or events.
- The migration number follows 0016 and is additive.
- No learner route exists for publish or read.

## 5. Arena 2 report: T13 finish (received 2026-12-04)

Arena 2 reports `4c7f3ce` on `arena/4250bc0b-quint-academy-platform` (on top of `ad3ea68`), 8 files, +1,528/−24. Parts A, B and C are reported complete. Root suite 176/177; the one failure is the pre-existing `toolchain.test.ts` Node-version check. T13 suites 60/60. Frontend 46/46 (unchanged). Migration 0017 applied to `academy_test` only.

Arena 1 review (not verified; the Platform repo is not readable from this session):

| Item | Status |
|---|---|
| Part A: index committed (66 rows, 3 columns, no lesson text) | Accepted on report. Arena 2 narrowed the index from 72 to 66 rows. The Founder approved committing the index, not the narrowing; the six dropped rows are recorded in the manifest, so Arena 1 accepts the narrowing. |
| Part B: owner-only, audited, idempotent publish; append-only events; dual-layer refusal | Accepted on report. |
| Part C: read service, published-only, forced-row protected check, app-role matrix | Accepted on report. No HTTP route added. |
| Migration 0003 chain | Risk: `tooling/local/migrate.sh` fails at 0002 on an evolved database. Arena 2 applied 0017 directly, as with 0016. Mac consolidation must use the clean reset path, not a re-run on the sandbox. |
| Sandbox audit events (51) | Accepted. Sandbox-only state, never committed. |
| Phase A branch | Still gates the merge to `main`. |

Status: T13 is reported complete on the Platform side. Arena 1 verification waits for the Mac consolidation pass.

## 6. What Arena 1 checks on return

## 7. Change record

| Revision | Change |
|---|---|
| v0.1 (2026-12-04) | Founder decided: owner command, audited; index committed. Prompt prepared for T13 publish and authorised read. |
| v0.1b (2026-12-04) | Arena 2 T13 finish report recorded (`4c7f3ce`, unverified). Status: reported. |
