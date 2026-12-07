---
title: "Academy Tech PMO — Arena 2 dispatch: content seed from Drive (v0.1)"
type: vertical-kb
status: reported
version: v0.1
date: 2026-12-04
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
tags: [academy, tech-pmo, arena-2, seed, google-drive, t13]
---

# Arena 2 dispatch: content seed from Drive (v0.1)

Relayed by the Founder to Arena 2 (Platform). The text in section 2 is the relayable prompt. Source rules: `academy-tech-pmo-content-seed-instructions-v0.2` (on Drive and in the vault as `academy-tech-pmo-content-seed-instructions-v0.1.md`, v0.2 inside), and the manifest.

## 1. Founder decisions this dispatch relies on (2026-12-04)

- Load 66 files: 50 `seed` learner lessons (AG 16, FDE 34) and 16 `seed-fqp-lesson` FQP learner lessons. All unpublished.
- Everything else stays held (see the instructions for the full list).
- Shared Drive folder with the Arena 2 account: approved.
- Platform repository is private; committing the 66 lesson Markdown files and the loader is approved.
- Local sandbox database only. No Mac access needed.

## 2. Relayable prompt (for Arena 2)

```
ROLE: Arena 2, Platform repository (quint-academy-platform). Implement and report. Do not deploy.

REPO AND BRANCH
- Work only on branch arena/4250bc0b-quint-academy-platform. Base on HEAD (expected e13fc6a). Do not touch main.
- Do not commit the uncommitted change in apps/api/src/server.ts. Keep it out of every commit and report it.
- Do not change frontend design, Phase A, the 3D mark, auth, infrastructure, or deployment.

GOAL
Seed the 66 approved lesson files from Google Drive into the local sandbox database, unpublished, with lineage. Build the minimum T13 storage needed for this (versioned lesson record with lineage; unpublished by default). Publishing and the learner read path are not part of this task.

SOURCE (Google Drive; the Founder has shared it with you)
- Content root: 1zyu9m0CEO4e2p_0OoBo4QRixmB6gGjiw
- 12_Programmes: 1yrFzCQqNNBR8ehv-9JmlEmsobGu8Et2m
- AG programme: 17Q3HNNRJEvJkjIawscO7QQ3ardrQ6u4T
- FDE programme: 1zubDWESwaJePWOB9TECkuyOMeFeCgmtc
- Manifest (TSV, 516 rows: relative_path, md5, vault_status, decision): Drive file 10XvwKewbR2DR0t86_wwZyXGY-HEyIal_ (MD5 e6b4764ac67331693e63767f8be76c14)
- Instructions (v0.2): Drive file 1AAL0GCiXvWMwFn-3OmECIjJl3bErqy4N (MD5 7a62d1f1789c0f141151784483f7ef7b)
Both are in the content root. Read them first.

STEP 0 — ACCESS
Confirm you can read the manifest and the 12_Programmes folders. If you cannot, stop, report the exact error, and do not ask for credentials in chat.

STEP 1 — SELECT
Select rows where decision is exactly `seed` or `seed-fqp-lesson`. Expect exactly 66 (seed 50; seed-fqp-lesson 16). Load no other decision. Report any count difference and stop before loading if the count is not 66.

STEP 2 — VERIFY
For each selected file, find it by its path under 12_Programmes and read its Drive md5Checksum. It must equal the manifest md5. On mismatch or a missing file, do not load that file; list it in the report and continue with the rest.

STEP 3 — LOAD (local sandbox only)
- Target: the local sandbox database (academy_test, or your sandbox equivalent). Do not touch any Mac database.
- Store a lesson record per file with: manifest relative_path, Drive file ID, md5, vault_status, decision, version (from the file name, e.g. v1.0 or v0.1), and load timestamp.
- Every record is UNPUBLISHED. No learner release flag. Learners must see nothing.
- Commit the loader code, its tests, and the 66 Markdown files under content-seed/from-drive/<relative_path>. Commit nothing else from Drive.
- Idempotent: a second run gives the same row counts and checksums.
- Never load: protected assessor files, archive files, faculty or internal guidance, tutor guidance, review or blueprint files, hold files, script registers, audio, or the design PNGs.

STEP 4 — TESTS (Vitest)
Add tests for: loads exactly the selected decisions; excludes every other decision; rejects a checksum mismatch; idempotent second run; every record is unpublished; no protected or archive path is ever loaded. Run the full frontend and API test suites and typecheck. Report results.

DATABASE
- Use the local sandbox only. Do not run any destructive reset. Never run docker compose down -v.
- Any migration you add must be numbered after the latest existing migration. Report its number.

CONSTRAINTS
- No AWS, no secrets in chat or in commits, no change to main, no deployment.
- Do not add a dependency without reporting it first. If a package is needed, stop and ask.

REPORT (required format)
1. Commit hash(es) and pushed branch.
2. Files changed (count and list of new or edited paths).
3. Drive read check: yes or no, and the error if no.
4. Counts: selected; verified by checksum; mismatched; missing; loaded (per decision, per programme).
5. Confirmation that zero unpublished-flag violations and zero excluded-decision loads occurred.
6. Migration number, if any.
7. Test counts (per suite), typecheck result, Node version used in the sandbox.
8. Any deviation from this prompt, stated plainly.
```

## 3. Arena 2 report (received 2026-12-04) and Arena 1 review

Arena 2 reports `ad3ea68` on `arena/4250bc0b-quint-academy-platform` (`e13fc6a..ad3ea68`), 72 files (+7,605/−0): 66 Markdown lessons under `content-seed/from-drive/`, migration `0016_content_lesson_version.sql`, loader and selection logic under `tooling/content-seed/`, two new test suites (41 tests), and a one-line `tsconfig.json` change.

Reported counts: selected 66 (50 seed, 16 seed-fqp-lesson); Drive checksums verified 66/66; mismatches 0; missing 0; loaded 66 (AG 24, FDE 42). All `vault_status = locked`. `published` is false for all 66 rows. The migration is applied to `academy_test` only.

Arena 1 review:

| Item | Status |
|---|---|
| Counts and decisions | Accepted on report. Arena 1 cannot read the Platform repo to verify. |
| `published` column (default false) | Accepted. It matches "unpublished by default", and no path can set it true. |
| `content-seed/drive-index.tsv` left uncommitted | Arena 1 amends the prompt: commit it. It holds Drive IDs and checksums only, no lesson text, and the loader cannot run from the repo without it. Founder to confirm. |
| Postgres at `127.0.0.1:5433` | Arena 2 to confirm it is the sandbox database, not the Mac. Low risk, since the sandbox cannot reach the Mac loopback. |
| Test suite | Root suite 157/158. The one failure is the pre-existing `toolchain.test.ts` Node 26 check, unchanged. |
| Branch | Lives on the Phase A branch. Merge to `main` waits for the Phase A decision. |
| T13 | Open. Publish, authorised read and object-access checks are not built. |

## 4. What Arena 1 checks on return

- Count is 66; checksums verified; mismatches listed.
- No unpublished-flag violations; no excluded-decision loads.
- Committed content matches the manifest rows.
- Node version and test counts reported.
- Any new migration number follows the existing sequence.

## 5. Change record

| Revision | Change |
|---|---|
| v0.1 (2026-12-04) | Dispatch prepared after Founder decisions. Manifest and instructions uploaded to the Drive content root. |
| v0.1a (2026-12-04) | Arena 2 report recorded (`ad3ea68`, unverified). Review table added. Status: reported. |
