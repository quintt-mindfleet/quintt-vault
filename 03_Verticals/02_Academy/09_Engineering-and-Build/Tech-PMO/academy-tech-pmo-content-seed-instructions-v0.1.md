---
title: "Academy Tech PMO — Content seed instructions from Google Drive (v0.1, draft for Founder confirmation)"
type: vertical-kb
status: draft
version: v0.1
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
tags: [academy, tech-pmo, content, seed, google-drive, arena-2]
---

# Content seed instructions (v0.1, draft)

Date: 2026-12-04. Owner: Arena 1. Status: **draft, not dispatched**. Dispatch waits for the Founder's confirmation of the open items in section 5.

Purpose: let Arena 2 seed the approved curriculum and activities into the local Platform database from Google Drive, so that Mac access is not needed for seeding. The Mac is needed only for the consolidated checkpoint later.

## 1. Source (Google Drive)

Root folder (shared with the Arena 2 account, to be confirmed): `1zyu9m0CEO4e2p_0OoBo4QRixmB6gGjiw`

| Folder | Drive ID |
|---|---|
| `12_Programmes` | `1yrFzCQqNNBR8ehv-9JmlEmsobGu8Et2m` |
| `12_Programmes/01_AI-Governance-Programme` | `17Q3HNNRJEvJkjIawscO7QQ3ardrQ6u4T` |
| `12_Programmes/02_Forward-Deployed-Engineer-Programme` | `1zubDWESwaJePWOB9TECkuyOMeFeCgmtc` |
| `12_Programmes/Supporting-Evidence` | `1PCtNV6BTH3bXKjvDJXAntZxslRTevhs2` |
| `Approved` (105 PNG studies) | `1OH1rk_fUxV7dmzaT2L9Qa93wSsEODgJq` |

The authoritative list of files, with their decisions and MD5 checksums, is the manifest in the vault: `academy-content-seed-manifest-v0.1.tsv` (516 rows: 411 Markdown files and 105 PNG studies). Arena 2 reads the manifest from the vault copy the Founder provides, or from the file list the Founder shares. If neither is available, stop and report.

## 2. Verification before any load

1. For every manifest row, find the Drive file by its folder path and name. Read its `md5Checksum`. It must equal the manifest MD5. Files are uploaded as plain Markdown or PNG, not converted to Google Docs. If a checksum differs, do not load that file; list it in the report.
2. Count the files per decision. Expected counts: seed 50; fqp-confirm 49; seed-metadata-review 77; review-needed 13; faculty-internal-hold 43; hold-draft 19; hold-lesson-review 11; hold-non-lesson-review 111; excluded-protected 5; excluded-archive 2; reference-only 31; design-reference 105. Total 516.
3. Report any missing or extra file. Do not load a partial set silently.

## 3. What to load (by decision)

| Decision | Load? | Rule |
|---|---|---|
| `seed` (50) | Yes, as **unpublished** content | Learner-facing lesson files only (AG `ag-mNN-lNN-*` and FDE `fde-mNN-uNN-lNN-*`), locked, with no internal, guidance, tutor, review, assessor or activity token in the file name. |
| `hold-lesson-review` (11) | No, until Arena 1 reviews each file | Lesson-pattern files whose names contain a review token (for example "use-case", "project", "practice"). Several are learner lessons; Arena 1 decides file by file. |
| `hold-non-lesson-review` (111) | No, until Arena 1 reviews | Module overviews, activity and practice files, teaching cases, programme definitions, scenarios, and review indexes. Activity and case files are needed by T16, so they are priority for review. |
| `fqp-confirm` (49) | **Only after Founder confirms** | FQP lessons, practice and overviews under `05_Faculty-and-Delivery`. |
| `seed-metadata-review` (77) | **Only after Founder confirms** | Script registers: keys and status metadata only, not learner text. |
| `review-needed` (13) | No | Assessment blueprints, review indexes, and Independent Human Decision standards. Held for Arena 1 review. |
| `faculty-internal-hold` (43) | No | Faculty guidance, review and quality guidance, assessor material, and the "Internal Learning Guidance" companion file for each AG lesson (25 files, tutor-facing). Faculty content is loaded after the live platform exists. |
| `hold-draft` (19) | No | Status is not `locked`. |
| `excluded-protected` (5) | **Never** | Protected assessor materials. Must not be learner-visible in any store the learner app can read. |
| `excluded-archive` (2) | No | Archive. |
| `reference-only` (31) | No | Supporting evidence and traces. |
| `design-reference` (105) | No | Design references. Not seeded into content. Used only by the design phase later. |

Scope correction (2026-12-04): the first manifest (197 seed) classed tutor guidance, blueprints, indexes and proposals as seed. The corrected manifest keeps only 50 lesson files as seed. The change record below lists it.

Audio scripts (`English-Master-Scripts`, `Regional-Scripts`) are not loaded. Audio is produced by a separate team. The Platform uses only the audio object keys from the dictionary.

## 4. How to load

1. Build the content loader on the existing curriculum interface (T13). If that interface does not exist yet, stop and report the gap; do not invent a schema.
2. Every loaded record stores: manifest path, Drive file ID, MD5, source status, and version. This gives full lineage.
3. Every loaded item is **unpublished**. No learner release flag is set. Learners see nothing until a separate publish step, which is not part of this task.
4. Seed only into the local sandbox database (`academy_test` or the sandbox equivalent). Do not touch the Mac database.
5. The loader is idempotent. Running it twice gives the same row counts and checksums.
6. Store no secret values. Do not commit the seed files to Git unless the Founder confirms the repository is private and approves committing the Markdown; otherwise keep them out of Git.

## 5. Founder confirmations needed before dispatch

1. **FQP.** Confirm what FQP means in this context. The vault uses it both for the Faculty Qualification Programme (files under `05_Faculty-and-Delivery`) and for the formal qualification (T28, S15). Confirm whether the 49 `fqp-confirm` files are learner content to load for Gate 1.
2. **Review holds.** Confirm the 13 `review-needed` files stay held until Arena 1 reviews them, and the 77 script registers are loaded as metadata only.
3. **Governance.** All 411 Markdown files carry `agent_scope: internal-exclude` in the vault. Confirm that sharing this seed scope with the Arena 2 account, and loading it into the local database, is your decision and overrides that marker for the locked `seed` files.
4. **Repository.** Confirm that the Platform repository is private, if the Markdown is to be committed.

## 6. Report back

- Arena 2 commit hash, changed files, and loader command.
- Checksum results per decision (matched, mismatched, missing).
- Row counts loaded per programme and per module, unpublished.
- Confirmation that no `excluded-protected`, `excluded-archive`, `faculty-internal-hold` or `hold-draft` item was loaded.
- Test counts and the sandbox Node version used.
- Any deviation, stated.

## 7. Change record

| Revision | Change |
|---|---|
| v0.1 (2026-12-04) | Created from the Drive upload by the Founder. Manifest with MD5 checksums created. Draft pending Founder confirmation. |
| v0.1a (2026-12-04) | Narrowed the seed set from 197 to 50 learner lessons after review. The first pass wrongly included tutor guidance and internal items. Added the hold-lesson-review and hold-non-lesson-review categories. Moved 25 AG "internal-guidance" companion files to faculty-internal-hold. Final: seed 50, hold-lesson-review 11, faculty-internal-hold 43. |
