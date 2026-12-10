---
title: "Academy Tech PMO — Restart status and log (v0.1)"
type: vertical-kb
status: active
version: v0.1
date: 2026-12-03
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
tags: [academy, tech-pmo, restart, status, evidence, pmo]
---

# Academy Tech PMO — Restart status and log (v0.1)

Companion to [[academy-tech-pmo-restart-phase-plan-v1.1]]. Status is recorded here, not in the plan. A phase is Done only when its done-when test passes with full output and exit codes, and Arena 1 records acceptance in §2. Nothing in this file is Done.

## 1. Phase status

| Phase | Name | Status | Evidence accepted | Note |
|---|---|---|---|---|
| 0 | Restart foundation | Not accepted | None | Gate not run on the consolidation branch. Toolchain pin change pending (D-04). |
| 1 | Content in the local database | Not started on the consolidation branch | None | Learner source inputs exist on the candidate branch. No seed command run. |
| 2 | Identity and access | Not accepted | None | Identity code exists on main. Frozen until Phase 1 is accepted. |
| 3 | Learner experience | Frozen | None | Shell and persona code exists on the candidate branch. Frozen. |
| 4 | Commercial and assessment | Frozen (scaffold only) | None | Scaffold folders on main. |
| 5 | AI and support | Frozen (scaffold only) | None | Support code exists on main. |
| 6 | Mac consolidation | Parked | None | Mac access not confirmed (see O-2). |
| 7 | AWS validation | Not started | None | Needs AWS authority. |
| 8 | B2B | Frozen (scaffold only) | None | Organisation scaffold on main. |
| 9 | Platform operations | Frozen (scaffold only) | None | Governance scaffold on main. |
| 10 | Production and launch | Not started | None | Needs G4. |

## 2. Acceptance log

| Date | Phase | Item | Accepted by | Evidence |
|---|---|---|---|---|
| — | — | No acceptances recorded yet | — | — |

## 3. Decision register

Decisions below are recorded as approved in this session's chat unless marked otherwise. "Unverified" means the ID appeared in an older plan and I could not find its text in the vault.

| ID | Decision | Status | Owner |
|---|---|---|---|
| D-01 | Baseline is `main`. Consolidation branch = candidate tip plus removal reverts. Main moves only after gates pass and the Founder approves a non-force push. | Approved (chat) | Founder, executed by Arena 1 |
| D-02 | `arena/phase0-restart` is retired as a build line. Reference only. Not merged. Deletion needs Founder approval. | Approved (chat) | Founder |
| D-03 | Test database rule: disposable clusters only, through the T04 guard. No test or script may reach `academy_test`, `academy_dev` or port 5433. | Rule existed; enforcement decided by Arena 1 | Arena 1 |
| D-04 | Toolchain pin: Node 26.14.0, pnpm 12.27.0, PostgreSQL 16.16 outside the repo. Main's `package.json` pins pnpm 11.5.2, so a reviewed commit changes it with a regenerated lockfile. The 11.5.2 figure in the Platform handoff is stale. | Decided by Arena 1; pin change not yet made | Arena 1 |
| D-05 | T05 status conflict. Phase 2 requires it resolved first. | Open | Founder |
| D-06 | Migrations `0001`–`0022` kept as they are. No renumbering. Restart's `0001_b2c_own_scope` is superseded. | Decided by Arena 1 | Arena 1 |
| D-07 | 3D asset (`quint-mark-3d`, commit `68d4a00`) removed from the baseline by revert. Plan T10/T11 stay unassigned. | Approved (chat) | Founder |
| D-08 | Publish is not part of Phase 1. Publish entry points removed from the baseline by revert. | Approved (chat) | Founder |
| D-09 | Shell and persona placeholders accepted on the other track. Reference only. | Unverified | Founder |
| D-10 | Whole-programme seed rounds in Phase 1 (plan v1.1). | Approved (chat) | Founder |
| D-11 | Scope freeze: work outside the active phase does not start. Frozen areas are recorded in §4. | Approved (chat) | Founder |
| D-12 | Removal method changed from commit reverts to one file-level removal commit on the consolidation branch. Reason: 19 of 29 candidate reverts conflict; 4c7f3ce and 39f9bb7 mix in-scope Phase 1 code (read service, seed loader) with out-of-scope publish code; independent dry runs do not show sequence effects. Applied migrations are not removed; the database guards stay. | Decided by Arena 1 | Arena 1 |
| D-13 | Development moves to OpenCode on the founder's Mac. Arena 1 is CTO: decisions, review and verification from pasted results only. Arena 2 and Arena 3 are retired once their evidence is handed over. Replaces the remote-development arrangement recorded earlier (remote agents build, Mac runs last). Same gates: no push to `main`, no publish in Phase 1 (D-08), no `--write` without a reviewed dry run, no load to `academy_dev` without the founder's approval. Bedrock spend is funded from the AWS startup credit ($1000). Each Mac step is a copy-paste dispatch with a structured result block. | Approved (chat, 2026-12-03) | Founder, executed by Arena 1 |
| D-14 | Four `lesson_preview` rows published by migration 0009 are a pre-existing state of the migration history and stay as they are. The Phase 1 rule "nothing published" applies to `content_lesson_version` rows: all 117 seeded rows are unpublished. No migration file and no 0009 row is changed. | Decided by Arena 1 (founder delegated technical items, 2026-12-03) | Arena 1 |
| D-15 | The partial `academy` database (9 untracked tables, provenance unknown) is not a Phase 1 target. Untouched: no drop, no migrate, no seed. `academy_dev` is created fresh. | Decided by Arena 1 | Arena 1 |
| D-16 | Learner-text gate. Loading the 117 rows as unpublished drafts is allowed now. Publishing any changed row needs the founder's approval after the learner-text ledger re-run (gate-1 §10). Publish is outside Phase 1 (D-08). | Decided by Arena 1; publish approval stays with founder | Arena 1 / founder |
| D-17 | Treatment of gate B-3 (the vault has no definition). `academy_dev` writes need: (a) Arena 1 review of the Part A rehearsal output, (b) Arena 1 review of the Part B dry run, and (c) the founder's explicit go in chat. | Decided by Arena 1; the founder's go is still required | Arena 1 / founder |
| D-18 | Phase 1 done-when "extraction clean" is read as: all 117 loaded rows pass extraction (PASS, no fail reason), and the 40 rows with residual internal text are loaded as unpublished drafts that cannot be published. The database trigger from 0019 refuses publish unless extraction is clean, the body is present and the review flags are zero. The 40 are fixed by their owners (owner worklist) and re-extracted before any publish. Scope stays at the 117 approved rows (option R3); the 89 rows missing from the repository are blocked and logged. | Decided by Arena 1 | Arena 1 |
| D-19 | Founder approved all 12 FDE industry scenario packs (plan entry 2.76, 2026-12-05). Amended in place to v0.2, status `locked`, changelog row added; internal reviewer sentences removed from the learner body; no new file. First-release scope: product scope v0.8 §2 and §9 include all approved FDE scenario packs. Load to `academy_dev` only after the scenario rehearsal output is reviewed (D-17). | Founder go in chat 2026-12-10 ("seed go"); recorded by Arena 1 | Founder; Arena 1 |
| D-20 | The 77 script registers (`seed-metadata-review`) are not loaded in Phase 1. Faculty and reviewers use manifest v0.3 in the vault. A separate internal table is deferred until after launch (schema approval needed). | Technical decision by Arena 1, 2026-12-10 | Arena 1 |
| D-21 | The vault is the source of truth for content. Google Drive copies are not updated. The 12 Drive file IDs are kept only as `drive_file_id` references, so Drive copies may differ from the vault md5. | Founder, chat 2026-12-10 | Founder |
| D-22 | Vault branch merged to `main` on the founder's instruction (2026-12-10), ahead of Phase 1 completion. This applies to this merge only. | Founder, chat 2026-12-10 | Founder |
| O1–O7 | Earlier open items (palette, audio, FQP placement, T17 charter, offer terms, 77-script seed version, etc.). | Unverified. Not in the vault. Open. | Founder |

## 4. Area ledger (what exists, by branch and status)

Status keys: PRESENT = code exists on a branch. FROZEN = present, no new work, tested only when its phase opens. REMOVE = to be reverted from the baseline. Nothing here is verified by tests. "Present" is not "built".

| Area | Where | Status | Phase |
|---|---|---|---|
| Toolchain and root config | main | PRESENT (pnpm pin to change, D-04) | 0 |
| Disposable test guard (T04) | candidate, after main | PRESENT | 0 |
| Shared-port test helper and academy_test reset script | main | REMOVE (D-03) | 0 |
| API default port 5433 | main | REMOVE or correct (D-03) | 0 |
| Identity, roles, RLS (T05–T06) | main | FROZEN until Phase 2 | 2 |
| Account privacy, catalogue, preview, progress, support, org-intent work tagged T07-A–T21-A | main | FROZEN; tags are from another plan (see §5) | 2–5 |
| Persona, shell, home, Phase A UI (T09, T12, Phase A) | candidate | FROZEN | 3 |
| Onboarding and internal ops (T07-B, T08-B–D2) | candidate | FROZEN | 2–3 |
| Migrations 0001–0012 | main | PRESENT | 0–2 |
| Migrations 0013–0022 | candidate | PRESENT. 0016 is the lesson-version schema; 0017–0022 include publish-related items. | 1 (0016) / frozen (others) |
| Content inputs: 117 learner files (manifest v0.2) | candidate | PRESENT. Not seeded, not published. | 1 |
| Manifest v0.3 | candidate | PRESENT. Not reviewed. | 1 |
| Seed loader (T13 data part) | candidate | PRESENT. Not run against a disposable cluster as an accepted gate. | 1 |
| Read layer for published lessons (T14) | candidate | PRESENT. Not accepted. | 1 |
| Publish command, publish event, owner simulation, bootstrap operator, Gate 1 republish scripts | candidate | REMOVE (D-08) | — |
| Mac seed scripts | candidate | REMOVE (Mac step parked) | — |
| Scenario publish policy and scenario seed tags (9fb0ac7, 340c3d2) | candidate | REMOVE (D-08). Scenario candidate and load test to be assessed in Phase 3. | — |
| 3D asset (`quint-mark-3d`, 68d4a00) | candidate | REMOVE (D-07) | — |
| Modules scaffold: assessment, communications, curriculum, entitlements, governance, organisations, payments, persona, qualifications, support | main | FROZEN scaffold | 4–9 |
| Restart line: Step 1.1 runner, 5 commits | `arena/phase0-restart` | RETIRED (D-02). Reference only. | — |

## 5. Mapping note: task IDs on the branches

The branches label work with task IDs from other plans. The same ID can mean something different in the restart plan. Work is mapped by content, not by ID.

| Branch label | Restart plan meaning | Example |
|---|---|---|
| T23 (frontend scaffold, main) | T23 = programme entitlements (Phase 4) | `e2a5a8b` |
| T10-A (index unpublished previews, candidate) | T10 = inspect 3D source (unassigned) | `cf2f8fb` |
| T11-A (queued support request, main) | T11 = 3D masters (unassigned) | `4486c48` |
| T14-A (refuse invitations until verified, main) | T14 = discovery and free preview; invitations are T37 (Phase 8) | `8acf74f` |

## 6. Evidence register

| Evidence | Source | Result | Accepted? |
|---|---|---|---|
| Audit A (main, fresh bare clone) | Arena 2, `/home/user/s12-evidence/audit/main-audit.git` | Head `15c59b9`, 32 commits, 0 behind main. Migrations 0001–0012. Test helper requires `academy_test` on 5433. Secret-scan matches in 4 files, values not yet checked. | Factual inventory only |
| Audit B (candidate, fresh bare clone) | Arena 2, `/home/user/s12-evidence/audit/4250bc0b-audit.git` | Head `dc9f869`, 120 commits, 88 ahead of main, all 32 main commits included. Migrations 0001–0022. 117 learner files. Steps 8–17 incomplete. | Factual inventory only, partial |
| Restart line (GitHub web view) | Founder screenshot | Head `a5b2b91`, 5 ahead, 32 behind main | Factual, not re-verified in a clone |
| Dispatches 10–13 (sandbox clone) | Arena 2 sandbox | Results contradicted GitHub and each other (impossible counts, changing commit subjects, future dates, garbled output). | Void. Not evidence. |
| Dispatch 14, Part 2 (restart vs main) | Arena 2, candidate instance | No merge-base (exit 1). Counts 32 and 5 equal the total commit counts, so the histories are unrelated. Restart history is 5 commits rooted at `3382dbc` (empty tree). | Factual, accepted |
| Dispatch 14, Part 3 (revert dry run) | Arena 2, scratch clone | 10 CLEAN, 19 CONFLICT, 29 tested, each against the tip alone. Sequence effects not tested. | Factual, accepted as input; method changed (D-12) |
| Dispatch 14, Part 1 (secret scan) | Arena 2 | Output lost file paths in redaction. Not usable. Must be redone with locations only. | Rejected |
| Mac pull to `e07b4fa` (user-run, OpenCode, read-only checks plus branch switch) | User's Mac, `quint-academy-platform` | Switched from `arena/4250bc0b` to `arena/a2bb07ea` tracking origin. HEAD `e07b4fa`, tree clean, no stashes. `database/migrations` tail shows 0022 and 0024. Manifest 517 lines, drive index 117, `content-seed/from-drive` 117 files. Toolchain: Node v24.15.0 (required 26.14.0, not yet met); pnpm 11.5.2 (met). `pnpm install` not run. No database command run. `.nvmrc` on this commit reads 26.14.0. | Factual, accepted for the pull. Toolchain step open. |
| Mac Node install attempt (user-run, fnm via Homebrew) | User's Mac | `brew install fnm` OK (fnm 1.39.0). `fnm install 26.14.0` OK (x64). `fnm use 26.14.0` printed "Using Node v26.14.0", but the next `node --version` still printed v24.15.0; `pnpm --version` 11.5.2. Likely a shell hash or PATH ordering issue, not yet diagnosed. `pnpm install` not run. Side effects on the Mac: Homebrew auto-update, `brew autoremove` removed 15 formulae (including cairo, glib, fontconfig, freetype, libpng, libx11), and `brew cleanup` removed old Go versions and caches. No repo or database change. | Factual. Toolchain step open. Brew side effects reported to user. |
| Mac toolchain and frozen install (user-run) | User's Mac | After `hash -r`: `node --version` v26.14.0; `pnpm --version` 11.5.2. `pnpm install --frozen-lockfile` EXIT 0 ("Lockfile is up to date"; Packages +8 in node_modules). `git status` shows no changes; HEAD `e07b4fa`. Other Node binaries on the PATH (nvm v24.15.0, `/usr/local/bin/node`) remain; new shells need the fnm step first. pnpm 12.28.0 update notice ignored; approved version 11.5.2. No database command run. | Factual, accepted. Toolchain gate passed. |
| Mac local DB version check (user-run, read-only) | User's Mac | `tooling/local/compose.yaml` image `postgres:16-bookworm` (major 16). Rehearsal C used PostgreSQL 16.16, so the major matches and no rehearsal repeat is needed. `docker ps` printed nothing (Docker status not yet confirmed). `lsof` on 5433 shows no listener. Homebrew has `postgresql@14` 14.24_1 installed, not used by the platform; do not start it on 5433. `psql` client 18.4. | Factual, accepted. Next: confirm Docker and compose services. |
| Mac Docker and compose (user-run, read-only) | User's Mac | Docker 29.8.2; Docker Compose v5.5.0; compose service list: `postgres` (single service). Container not started yet. | Factual, accepted. |
| Process change (OpenCode on Mac) | User chat | Approved as D-13 in §3. Dispatch log: `academy-opencode-mac-dispatch-log-v0.1.md`. | Decided. |
| Phase 1 content load on the Mac (`academy_dev`, dispatches 14–16) | User's Mac, OpenCode | Migrations 0001–0022 and 0024 applied (23, tracked). Preflight: PostgreSQL 16.16. Seed write: inserted 117; second write skipped 117. Clean 77, residual 40 (drafts, D-18), published 0, blank 0. Final preflight: 117 rows (52 / 16 / 49 / 0); unpublished 117; `lesson_preview` published 4 (0009, D-14). Commit `40a3872` on `arena/a2bb07ea-quint-academy-platform`. Scratch rehearsal `academy_rehearsal_mac` passed earlier with the same counts (dispatch 10). | Factual. Phase 1 load criteria met for the 117-row scope. Founder acceptance pending. |
| Mac dispatch 01 (OpenCode, user-run) | User's Mac | Steps 0–2 verified (branch, HEAD `e07b4fa`, clean, Node v26.14.0, pnpm 11.5.2, manifest sha256 `02d80bca…9587`, 517/117/117). Step 3 stopped: Docker daemon not running (OrbStack socket missing). No database command run. | Factual, accepted. Dispatch 02 issued. |
| Arena 3 handover (partial) | Arena 3 relay | Owner worklist (40 rows; 12/5/8/15) accepted; matches vault worklist §3. `classification.tsv` and `residual-report.txt` not available (sandbox gone). Rehearsal A/B/C counts accepted as record. | Partly accepted. Mac dry run must reproduce clean 77 / residual 40. |

## 7. Open Founder items

| ID | Question | Why it matters |
|---|---|---|
| O-1 | Has any content been published anywhere (local or other)? | Phase 1 rule: nothing published. Publish code is being removed. |
| O-2 | Did a Mac seed run or Mac publication actually happen? Commit titles say yes; Phase 6 says parked. | Phase 6 entry and the Phase 1 rule. |
| O-3 | Was the work from T05 onward authorised? The vault records approval for Sprint 1 (T01–T04) only. | If not authorised, it stays frozen until accepted. |

## 8. Known defects in earlier documents (corrected in v1.1)

- Plan v1.0 linked to this status file, which did not exist. Fixed: created.
- Plan v1.0 cited D-01, D-03, D-05, D-08, D-09 and O1–O7 without vault text. Fixed: §3 defines each with its status.
- Plan v1.0 stated pnpm 12.27.0 while the Platform handoff says Corepack pnpm 11.5.2. Fixed: D-04 decides 12.27.0 and marks the handoff figure stale.
- Plan v1.0 change log said the Founder had agreed the sequence. No approval was recorded. Fixed: v1.1 records approvals as chat approvals in §3.

## 9. Proposals log (scope control)

Any item not in the active phase is logged here and not started. No entries yet.

| ID | Proposal | Raised | Status |
|---|---|---|---|
| — | — | — | — |
