---
title: | D-51 | **No phase is skipped. Launch is Phase 10 (G4).** Founder ruling, 2026-12-12: "we need to complete the full phases of development… we are not skipping anything and launching an unfinished product, just because we are late to launch. You will never skip a phase just because we are delayed." This **withdraws the four-screen first-release scope in D-45** and supersedes any reading of D-49/D-50 as a reduced path. Phases 3 through 9 are each built and accepted against their own done-when before Phase 10 cutover. What survives from the re-baseline is pace discipline only: one screen at a time with live data, one concern per dispatch, evidence over claims. Time is recovered by parallelism inside the plan (the O-series decisions, Mac access for Phase 6, backups and restore, DKIM) and never by dropping a phase. Recorded in [[academy-platform-launch-re-baseline-v0.1]] v0.4. | Founder, chat 2026-12-12. | Founder |
| D-52 | **Phase 6 (Mac consolidation) is void — its purpose is dissolved, not skipped.** Founder ruling, 2026-12-12: Phase 6 existed because development ran on Arena 2 and Arena 3 while the Mac held the reference copy, so a consolidation step was needed to prove the two agreed. Development now runs directly on the Mac, so there is nothing to consolidate and the phase has no subject. This is consistent with D-51 (no phase skipped) because no work is being deferred: the phase loses its premise rather than its acceptance. **One consequence must be handled:** Phase 7's stated entry is "Phases 0–6 accepted", so voiding Phase 6 would leave Phase 7 unenterable. The entry is amended to **Phases 0–5 accepted**, with one element of Phase 6 preserved and folded into Phase 7 entry — **a clean-state run of the committed migrations and seeds, with row counts compared against the restart results** — because that is a reproducibility check that still has value even when there is only one environment. O-2 (Mac access) closes with this decision. | Founder, chat 2026-12-12. | Founder |
| D-53 | **Payment by segment: Razorpay for B2C only; B2B stays invoiced.** Founder, 2026-12-12: Razorpay collects B2C payment only, and B2B continues on invoicing. **Recorded for Phase 4, not discussed further at the Founder's request** ("lets first complete phase 3 and this can be discussed when we enter phase 4"). This is consistent with the pilot blueprint, which already treats sponsored seats as invoiced at INR 3,500–5,000 paid outside Razorpay. It does not change Phase 4's done-when (simulated payment paths, live charging out of scope) or D-51. | Founder, chat 2026-12-12. | Founder |
| D-54 | **Build the workspace skeleton before more screens.** Founder direction, 2026-12-12: fix the Lumi workspace content layout as a skeleton component first, because screens keep changing shape whenever a new design arrives. Recorded in [[academy-frontend-lumi-workspace-shell-skeleton-v0.1]]. The shell owns page-level geometry (max-width, padding-inline, top-bar clearance as a CSS variable, list reset, glass, focus rings, type scale, tab strip) and screens own only title, lead, content and density variant. Proposed enforcement: a test forbidding page-level geometry declarations inside screen files. **Two items need confirmation:** (1) a third **focus** density for S06, S09 and S10, which the spec does not have; (2) **the six workspace tab labels are not recorded anywhere in the vault** and must be read from the repo before the skeleton is built. Supersedes the direct-patch approach in spec §3.0/§3.0a for S04. | Founder, chat 2026-12-12. | Founder |
| D-55 | **Platform-wide layout rule.** Founder, 2026-12-12: the persona home page is already defined; on a **persona workspace landing** the persona image is **left** and content **right**; on **every other persona-led screen** the persona image is **right** and content **left**. This generalises two existing decisions — register D14 (Lumi workspace: figure left, six tiles right) and D-44 (discovery: figure right, content left) — to the whole platform, which is what was missing: a rule instead of a per-screen choice. Implementation constraint recorded: because the figure is decorative (`alt=""`, not focusable), **DOM order stays content-first everywhere** and the side is set by `grid-template-areas` from a `data-figure-side` attribute; the CSS `order` property must never be used, since visual order would diverge from the accessibility tree once the figure gains any control. Open question: whether the **focus** density (S06, S09, S10) permits no figure at all. | Founder, chat 2026-12-12. | Founder |
| D-56 | **Defects F9 and F10 found by the 191X probe.** F9: an unreported `191W` stylesheet change added `.lumi-screen` wrapping a screen that already carried `.lumi-subscreen`, giving an **80 px** horizontal inset and a **~420 px** title offset; the added block must be **removed, not refined**, before the shell is built. The lesson recorded: **a shell must replace a screen's page padding, never layer on it**, and any change that adds a wrapper needs the title-top measurement, not just a passing suite. F10: the six-item navigation exists in **four places** — `LUMI_MENU` in `copy.ts:52` plus hard-coded copies in `ProgrammesScreen.tsx:57-62`, `LearningScreen.tsx:59-65` and `LearningScreen.tsx:92-98` — so editing the source does not update two of three screens. Also recorded: `LearningScreen` renders `.lumi-tabs` twice and which is live is unknown; all page geometry is declared in **CSS**, never in screen components, so enforcement must target stylesheets; the suite is **73 passed, 0 failed** across 9 files. | Arena 1, from the probe. | Arena 1 |
"Academy Tech PMO — Restart status and log (v0.1)"
type: vertical-kb
status: active
version: v0.1
date: 2026-12-10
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
| 1 | Content in the local database | Accepted by Arena 1 on `f9abf43` (D-31). Founder accepted the data (D-23, D-25). | Founder (data, D-23); Arena 1 (exit, D-31). | 129 rows in `academy_dev`, clean, unpublished. Rehearsal and rebuild evidence in D-31. |
| 2 | Identity and access | Accepted by founder (D-36). | Founder (phase-level acceptance, chat). | Evidence in D-34 and D-35. Gate 8 of 8 suites, 68 passed, 2 skipped by design; platform commit `7ca6cfd`. |
| 3 | Learner experience | In progress (started; D-39). | Founder (phase-level acceptance, chat). | Learner home wired to the approved persona, backdrop and logo images (Platform `dfdd86e`). WCAG 2.2 AA checks and the end-to-end learner journey not yet run. The frontend design brief that holds the shell, persona template and locked screens is **not in the vault** (D-40); the design basis it carried is not recorded here. |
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
| 2026-12-10 | 1 (data part only) | 129 rows in `academy_dev`: clean, unpublished, `lesson_preview` published 4 | Founder (D-23) | Dispatches 34, 44, 45; commit `fbcae77` (local, pushed with runbook commit `2905ced`). Not an Arena 1 phase acceptance. |
| 2026-12-11 | 1 (phase exit) | 129 rows clean, unpublished; quote lines 12 across 6 files; 23 migrations; 28 of 28 tests on the package.json toolchain | Arena 1 (exit); founder (data, D-23) | Dispatches 53 and 54; commits `647c911`, `f9abf43`; PRs #1013 to #1015. |

## 3. Decision register

Decisions below are recorded as approved in this session's chat unless marked otherwise. "Unverified" means the ID appeared in an older plan and I could not find its text in the vault.

| ID | Decision | Status | Owner |
|---|---|---|---|
| D-01 | Baseline is `main`. Consolidation branch = candidate tip plus removal reverts. Main moves only after gates pass and the Founder approves a non-force push. | Approved (chat) | Founder, executed by Arena 1 |
| D-02 | `arena/phase0-restart` is retired as a build line. Reference only. Not merged. Deletion needs Founder approval. | Approved (chat) | Founder |
| D-57 | **191W removed; two defects found and the recovered work is still uncommitted.** 191Y removed the `.lumi-screen` stylesheet block and its wrapper: inset back to 48 px, title top **332 px** (was 420), `SCROLL_W` 1440, suite **73 passed / 0 failed**, `lumi-screen` references 0. Three findings. (1) **F11:** `[data-screen-title]` is **absent from the DOM**, so the pattern spec's §10 focus rule (`[data-screen-title][tabindex="-1"]:focus`) has never matched anything — focus-to-title was described and never delivered — and title-keyed probes return `null`; the shell must own the title element. (2) **191Y removed only half of 191W** because the dispatch named the stylesheet but not the JSX, leaving `<div className="lumi-stage">` and `<figure className="lumi-figure">` unstyled, rendering an **864 x 1159 px** figure below the cards; a removal dispatch must enumerate every artefact of the change it removes. (3) **The recovered S05 work is still uncommitted** — four modified files (`academy.test.tsx` +41, `lumi.css`, `PersonaSubScreen.tsx`, `ProgrammesScreen.tsx`) sit in the worktree, which is the exact condition that destroyed S05 on 2026-12-12. Committing requires the Founder's approval. | Arena 1, from the 191Y probe. | Arena 1 |
| D-03 | Test database rule: disposable clusters only, through the T04 guard. No test or script may reach `academy_test`, `academy_dev` or port 5433. | Rule existed; enforcement decided by Arena 1 | Arena 1 |
| D-04 | Toolchain pin: Node 26.14.0, pnpm 12.27.0, PostgreSQL 16.16 outside the repo. Main's `package.json` pins pnpm 11.5.2, so a reviewed commit changes it with a regenerated lockfile. The 11.5.2 figure in the Platform handoff is stale. | Decided by Arena 1; pin change not yet made | Arena 1 |
| D-05 | T05 status conflict. Phase 2 requires it resolved first. | Answered 2026-12-10: re-verify T05 on the restart baseline before counting it in Phase 2. | Founder |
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
| D-23 | Founder accepted Phase 1 for the 129 rows loaded in `academy_dev` (117 seed + 12 seed-scenario), unpublished. The 40 held rows stay unpublished until fixed; Arena 1 owns the fixes in the vault source (the founder's approval of the content is the content sign-off, so no second content sign-off is required). The 360-file stat on `ac37db9` (unpushed, retired session) is closed as not blocking: the load used `55da08d` with manifest hashes verified. Reloading fixed rows into `academy_dev` needs the founder's go (D-17). Recorded 2026-12-10 (chat: "i accept it"; "go"). | Founder accepted; Arena 1 decided the technical items | Founder; Arena 1 |
| D-24 | Held-row fixes: 39 of 40 done in vault batches 1 and 2 (PRs #1008, #1009). Scratch rehearsal on `academy_rehearsal_mac3` passed: 129 rows, clean 128, held 1, published 0, second write inserted 0. `academy_dev` rebuilt from the committed repo (commit `ba9f55c`, local; founder go "academy_dev rebuild go"): 129 rows, clean 128, held 1, published 0, `lesson_preview` published 4. Remaining held row: `ag-fqp-m04-l02-v0.1.md` (a sentence about a Founder-approved amendment, matched by the extractor's residual rule). It stays unpublished; the publish guard blocks it until the extractor check is done. The runbook's Part A and Part B expected counts (117 / 77 / 40) are stale and must be corrected in the repo. | Decided by Arena 1; executed under the founder's go | Arena 1 / founder |
| D-25 | Phase 1 data complete. All 40 held rows fixed in the vault (batches 1 and 2, PRs #1008, #1009, #1011). `academy_dev` rebuilt from the committed repo (commit `fbcae77`, local; founder go "academy_dev rebuild 2 go"): 129 rows, clean 129, residual 0, published 0, `lesson_preview` published 4. This supersedes the 40-row and 1-row holds in D-18, D-23 and D-24. The Phase 1 acceptance in D-23 stands on the same 129 rows, now with the fixed text. Still open: the runbook's expected counts are being corrected in the repo; the local commits `ba9f55c` and `fbcae77` need a push. | Decided by Arena 1; executed under the founder's go | Arena 1 / founder |
| D-26 | Phase 1 is not closed. The founder accepted the data (D-23, D-25); the phase exit is not yet recorded. Before Arena 1 records Phase 1 accepted: (a) the T14 read layer is built and reviewed, or moved to Phase 3 by a recorded decision (the plan lists T14 under both phases); (b) the done-when test is run on the pinned toolchain (D-04: Node 26.14.0, pnpm 12.27.0, PostgreSQL 16.16) with saved logs and the commit hash; (c) the loader test pin moves from the v0.2 manifest hash (`e13ebedd…`) to v0.3; (d) the blockquote count (24 vs 15) is reconciled against `extraction.ts` line 155; (e) `ag-integrated-application-activity-v1.0.md` line 13 is checked. Phase 2 stays frozen until Phase 1 is accepted here, D-05 is decided and O-3 is answered. | Decided by Arena 1 | Arena 1 |
| D-27 | Founder (chat, 2026-12-10): publish in Phase 3, not Phase 1, consistent with D-08. Publishing starts text first; prepared audio is added later from the team's uploads to S3 (bucket and base URL not yet given). A text-first release differs from scope v0.8 §2 and §4.1, which list audio in the first release, so a scope amendment must be recorded before launch. | Founder, chat 2026-12-10 | Founder |
| D-28 | Open, founder decision: the 16 FQP rows. Scope v0.8 §2 lists candidate access, reviewer capacity and role-specific assignment as separate release gates for faculty qualification, and §4.2 says AG FQP study unlocks only after verified AG completion. Not decided. Recommendation: keep FQP unpublished until those gates and the verification process are defined. | Open | Founder |
| D-29 | T14 read layer moves from Phase 1 to Phase 3. Publishing is Phase 3 (D-27) and the read layer serves learner screens, so Phase 1 exit does not need it. Technical decision; the plan's Phase 1 and Phase 3 task lists are updated by this row. | Decided by Arena 1 | Arena 1 |
| D-30 | Phase 1 closes on the toolchain pinned in `package.json` (pnpm 11.5.2, Node 26.14.0, PostgreSQL 16.16). The plan's pnpm 12.27.0 (D-04) needs a lockfile change and is separate work. | Decided by Arena 1 | Arena 1 |
| D-31 | Phase 1 accepted by Arena 1 on commit `f9abf43`. Evidence: rehearsal `academy_rehearsal_mac4` (dispatch 53) and `academy_dev` rebuild from `f9abf43` (dispatch 54): 23 migrations; 129 rows (seed 52, seed-fqp-lesson 16, seed-practice 49, seed-scenario 12); clean 129; residual 0; published 0; unpublished 129; `lesson_preview` published 4. The dispatch 54 seed write was retried; the preflight after the writes shows 129 rows, so no duplicates. Quote lines in learner text: 12 across 6 files. Tests: 28 of 28 pass on the package.json toolchain (D-30). Blockquote reconciliation: 47 source lines; 12 kept as teaching content (founder decision: keep the chunking example and fix only the literal line break); 35 removed by the extraction rule. Line 13 of `ag-integrated-application-activity-v1.0.md` is frontmatter, not learner text. Not blocking: vault `main` includes PR #1016 (three logo concept PNGs from branch `arena/554aeb64`). It is not part of the seed and was not reviewed here. Publishing stays in Phase 3 (D-27). | Decided by Arena 1; founder accepted the data (D-23) | Arena 1 |
| D-32 | Founder decisions recorded: D-05 re-verify T05 on the restart baseline before Phase 2 counts it; O-3 work from T05 onward is authorised; D-17 go for the `academy_dev` rebuild from `f9abf43`; FDE m02 u02 l01 chunking example kept, with only the literal line break fixed. | Founder | Founder |
| D-33 | Founder approved Platform `main` at `15c59b9` as the Phase 2 baseline (D-01 push approval, chat 2026-12-11). Previously recorded as 'approved process; Arena 2 confirmed' (sprint plan 1.18), which was not the founder's approval. Not an acceptance of T05, T06-B or T06-C. Open: no disposable test guard on `main` (T04 gap), and the Platform branch for Phase 2 commits is not yet decided. | Founder, chat 2026-12-11 | Founder |
| D-34 | Phase 2 evidence recorded. D-05 resolved: T05 re-verified on the disposable database (Node 26.14.0, PostgreSQL 16.16); 29 of 29 identity tests passed (dispatch 89). Guard change `45d19fd`: shared path unchanged; disposable path only on 127.0.0.1:54329 with a generated database name. Phase 2 gate on `arena/a2bb07ea-quint-academy-platform` at `7ca6cfd`: 8 of 8 suites, 68 passed, 2 skipped (the shared-only guard cases, skipped by design in disposable mode). Covers T05, T06 (including pooled-context reset), T07 (onboarding minimum and decision tests), and T08 (internal operations, role-change). Not accepted until the founder accepts Phase 2. Still open: 26 no-argument suites outside the gate; the Dispatch 105 revert breach is unanswered. | Arena 1 (evidence) | Founder: Phase 2 acceptance pending |
| D-35 | Founder decisions for T07 onboarding, recorded from chat: required before use are verified email and display name; everything else optional. Interrupted onboarding is not treated as complete (derived status only; no assumed saved progress); the continue-or-start-over prompt is UI, Phase 3. Optional memory is off by default and the learner opts in. | Founder, chat | Founder |
| D-36 | Founder accepted Phase 2 (T05 to T08) on the evidence in D-34 and D-35: gate 8 of 8 suites, 68 passed, 2 skipped by design; platform commit `7ca6cfd`. Carried forward: 26 no-argument suites outside the gate (triage in a later phase); real provider sign-in not built (T05); continue-or-start-over prompt is Phase 3 UI. Dispatch 105 breach (git checkout and rm during a revert) not separately accepted; recorded as open. | Founder, chat | Founder |
| D-37 | Founder decisions on frontend assets, recorded from chat. (1) The 20 persona files (Lumi, Nex, Orbi, Pris; headshot, natural, presenting, thinking, wave) are approved final artwork. This closes Founder item F1 for Phase 3. (2) Pose mapping confirmed: Headshot for avatars and identity labels; Presenting for introductions and guidance panels; Wave for greetings such as the post-login welcome; Thinking for waiting and processing states; Natural as the default in lists and empty states. (3) Founder supplied the learner backdrop, a common backdrop for all screens, and Orbi's workspace (Orbi only). (4) Originals go into a git-ignored design-assets folder in the Platform repo; optimised web copies are generated for the frontend. Open: whether the neutral placeholders are dropped (not yet answered). Upload list still shows Orbit-Wave.png and the netural spellings; to confirm. | Founder, chat | Founder |
| D-38 | Founder answers on frontend assets, recorded from chat. (1) Common backdrop for all screens is `common-backdrop.png` (renamed from Learner-backdrop.png). (2) Orbi wave file renamed to `Orbi-Wave.png`. (3) The fifth slot in the persona placeholder test is the QUINT logo mark, not a persona. The attached mark has a white background, so a transparent version or confirmation is needed before use on beige backdrops. (4) Yes: the 'Placeholder' labels and the 'Promise: placeholder' line are removed from learner screens once the real artwork is wired in. | Founder, chat | Founder |
| D-39 | Phase 3 started. Learner home (`apps/frontend/src/Home.tsx`) wired to the approved assets: each persona card shows its headshot (D-37); backdrops are common-backdrop for Lumi and Nex and Pris, and orbi-workspace for Orbi (D-37, D-38); the QUINT mark (`quint-logo.png`, transparent, 512 by 505) sits in the page title; the promise placeholder line is removed (D-38). Web copies are in `apps/frontend/public/academy/` (23 files, about 5.7 MB); originals stay in the git-ignored `design-assets/`. Evidence: Platform commit `dfdd86e` on `arena/a2bb07ea-quint-academy-platform` (from `a3afebf`); frontend typecheck, build and 46 of 46 tests pass on Node 26.14.0; file hashes checked. Not done: WCAG 2.2 AA checks; end-to-end learner journey on synthetic accounts; the T12 shell (`App.tsx`, `shell.html`) is not the learner route and its placeholder tests stay pinned; the Plinth Asset file is not used (purpose not confirmed); the visible subline on the learner page is awaiting a founder copy decision. | Decided by Arena 1 (technical choices); assets approved by founder (D-37, D-38) | Arena 1 |
| O1–O7 | Earlier open items (palette, audio, FQP placement, T17 charter, offer terms, 77-script seed version, etc.). | Unverified. Not in the vault. Open. | Founder |
| D-40 | **The Academy frontend design brief is not in the vault.** The brief was referenced in the Phase 3 design sessions at `03_Verticals/02_Academy/09_Engineering-and-Build/Build-Design/Platform/Apps/Frontend/academy-frontend-design-brief-v0.1.md`, at version 0.1 with sections §18–§26 and §27 "Locks" unwritten. Checked 2026-12-12 across the working tree, every local and remote branch, the full history of `main` (3,437 commits), all open and merged pull requests, the open PR #1031, and Google Drive: no commit, tree or file with that name or that content has ever existed in this repository. The following are therefore **not recorded anywhere in the vault**: the Quiet direction and the removal of the depth toggle; the white plate for the logo; Option E typography (Bricolage Grotesque headings, Atkinson Hyperlegible Next interface/reading/numbers); the §19 shell rules (pinned top bar, fixed background, Cmd-K search, first-visit-only skippable onboarding, stacking under 720 px, 150 ms reduced-motion fade); the §22 navigation model and the Lumi and Orbi workspaces; the §23 Balanced glass surface (tint `rgba(250,242,232,0.55)`, 18 px blur, 140% saturation, 1 px `rgba(255,255,255,0.55)` edge, 24 px radius); §24; the §25 motion rules; and §26 Orbi. The 2026-12-12 locks on the home stage and transitions, the Lumi and Orbi landings and tiles, the Balanced glass surface, the Lumi and Orbi lead lines and the Orbi speech line are likewise unrecorded. Also unrecorded: the 11 design answers of 2026-12-11 and the later direction that every Academy screen is persona-led, that the Lumi note is a mini chat box beside the cards rather than a tab, and that S04 and S05 are to be rebuilt in that pattern. Whether the brief ever existed on the Mac or in another tool is unknown; it is not recoverable from the vault. The Platform code it describes is a separate repository and is not affected by this loss, but the design intent behind that code is no longer documented in the vault. | Recorded by Arena 1. Open. Re-authoring the brief from the design session, or supplying the original text, needs the Founder's direction. | Arena 1 / Founder |
| D-42 | **Lumi-led screen pattern and the S04/S05 answers.** Founder decisions of 2026-12-12: (1) the Lumi note is a **right-hand card beside the content, with the screen's actions in it, on both S04 and S05** — matching `academy-s05-programme-learning-path-visual-study.png`, not the in-grid variant; (2) the note copy in [[academy-frontend-lumi-led-screen-pattern-spec-v0.1]] §10 is **approved as written** for both screens; (3) the headshot is `Lumi-Headshot.png` per D-37, and the vault's only Lumi crop is a full-length figure that must not be used as an avatar. Sequence agreed: **rebuild first, confirm the register afterwards.** The spec records the pattern (1120 px container, 28–36 px title, one vermilion primary per view, ink-only glass text, the focus fix for the programmatically focused heading) and marks each value as observed in approved artwork or constructed by Arena 1. | Founder, chat 2026-12-12. The 27 register items remain unconfirmed. | Founder / Arena 1 |
| D-41 | **A confirmation route for the unrecorded design basis.** After D-40, Arena 1 created [[academy-frontend-design-decisions-confirmation-register-v0.1]] in the Frontend build-design folder. It lists, as **unconfirmed** items awaiting the Founder, the direction and visual language (D1 to D10), the shell and navigation rules (D11 to D18), and the 2026-12-12 locks (L1 to L9): 27 items in all. It also records the unresolved questions blocking the S04 and S05 rebuild (Q1 to Q5) and notes that the eleven 2026-12-11 design answers cannot be itemised from the vault. No item is confirmed, and the register is explicitly **not** a restoration of the brief: it carries no approved design decision and must not be cited as authority. Its purpose is to let the Founder confirm, correct or reject each item, so that a lock means something again. The original brief, if recovered from the earlier conversation, supersedes the register entirely. Separately, the applicable accessibility standard is now recorded as **WCAG 2.2 AA** in [[academy-quality-accessibility-v0.1]], implementing the Phase 3 done-when in the restart phase plan; no conformance is claimed and the support matrix, per-criterion acceptance criteria and measurement owner remain open. | Recorded by Arena 1 as a technical record. Open: Founder confirmation of each register item. | Arena 1 / Founder |
| D-43 | **Plinth: deferred and ruled out of scope.** The approved S04 study shows Lumi standing on a stepped plinth. The Founder ruled the plinth deferred and out of scope on 2026-12-12, so the discovery-density screen renders the figure on the approved backdrop with no plinth, disc or stage. A soft shadow is the only permitted grounding. This closes the plinth question left open by [[academy-frontend-lumi-led-screen-pattern-spec-v0.1]] and confirms item D10 in [[academy-frontend-design-decisions-confirmation-register-v0.1]], whose remaining background rules stay unconfirmed. | Founder, chat 2026-12-12. | Founder |
| D-44 | **Discovery-screen composition: presenting pose, figure on the right, content on the left.** The approved S04 study places Lumi on the left, but with her hands in her pockets; the build uses the presenting pose whose extended arm sweeps to the viewer's left, so figure-left pointed the gesture off-screen. The Founder chose presenting-pose-with-figure-right on 2026-12-12, so the gesture sweeps into the cards. `lumi-natural.png` is not used on discovery screens. The study's placement is superseded on this point; its title, card styling and glass treatment still govern. | Founder, chat 2026-12-12. | Founder |
| D-45 | **Launch re-baseline: vertical slices and a four-screen first release.** Founder answers, 2026-12-12: (1) the 5 December date was an **external commitment**; (2) first release is the **four screens the API already supports** — S04 Programmes, S05 My learning, S06 lesson list, S06 lesson body with persisted progress; (3) **publishing the loaded curriculum is approved** (D-16 gate opened). The strategy changes from design-all-then-connect to one vertical slice per screen, live. Recorded in [[academy-platform-launch-re-baseline-v0.1]]. | Founder, chat 2026-12-12. | Founder |
| D-46 | **Publish approval under D-16.** The Founder approved publishing the loaded curriculum on 2026-12-12. Scope: the 129 rows in `academy_dev` (D-25, clean 129, residual 0). The 0019 trigger still governs — a row is refused if extraction is not clean, the body is absent or review flags are non-zero — so the approval opens the gate, it does not bypass the check. The learner-text ledger re-run (gate-1 §10) is still required before the run, per D-16. Publishing is not deployment and does not make any screen live. | Founder, chat 2026-12-12. | Founder |
| D-47 | **Database durability is now a launch blocker.** The vault records the database as Mumbai, Supabase Free/Nano, **no backups**, with Supabase Pro deferred for lack of funds (A-01) and the backup-and-restore drill not started (F-03); auth email and DKIM are also not started (F-06). With an external commitment and real learners, any data loss has no recovery. Raised as a spend decision for the Founder with three options; **Arena 1 recommends Supabase Pro before any real learner**. No purchase made. | Raised by Arena 1, 2026-12-12. | Founder |
| D-48 | **Correction to D-47: the database is not free-tier.** The Founder recorded on 2026-12-12 that AWS RDS is in place, not a Supabase free tier. D-47 relied on a tracker line reading "Mumbai, Supabase Free/Nano, no backups" (completion tracker, §3 Day-0 facts, dated 2026-10-16) and on A-01/F-03, which are older still. That line is **superseded as a description of the current database**. What remains unverified and still gates real learners: (1) whether the Academy schema and its data actually live on the RDS instance, or whether RDS serves other databases while the Academy remains on Supabase; (2) automated backup retention on that instance; (3) whether a restore has ever been performed and when. **Backups are presumed available but are not evidenced.** These three facts are the gate, not the tier. | Founder correction, chat 2026-12-12; verification outstanding. | Founder / Arena 1 |
| D-49 | **Paid launch is intended, which places commercial flows on the critical path.** The Founder stated on 2026-12-12 that the launch is paid, and that the people waiting are ready to pay and join. This conflicts with the four-screen first release in D-45: S04, S05 and S06 contain **no payment path**, and the commercial screens C01 plans, C02 checkout and C03 purchase and access sit in Phase 4, which is frozen, with no payment provider approved. Three routes exist and the Founder must choose: (a) out-of-band payment — invoices or transfer — with access granted manually after payment, keeping the four-screen scope; (b) add C01–C03 to first release, which requires unfreezing Phase 4, approving a payment provider and building three endpoint sets; (c) invite-only paid cohort with payment handled outside the product. Not decided. | Raised by Arena 1, 2026-12-12. | Founder |
| D-50 | **Razorpay is the standing payment vendor; live charging is still a Phase 4 unfreeze.** The Founder recorded on 2026-12-12 that Razorpay is long agreed for payment collection. This is consistent with the pre-restart platform (API audit v1.0, 2026-11-06, documents `POST /v1/enrollments/:id/payments`, `POST /v1/webhooks/razorpay` with HMAC and idempotency on `provider_reference`, and the `payments` table) and with the pilot blueprint (Razorpay HMAC verify, webhook amount match, coupon redemption). **It is not consistent with the current restart phase plan**, which places checkout in Phase 4, frozen, with "live payment provider, real charges" explicitly out of scope, and rule 5 forbidding real payment data before Phase 7. Two further cautions for a *paid first launch*: (1) the blueprint records **two paid routes** - Razorpay **or invoice-paid sponsored seats**, the latter priced INR 3,500-5,000 per learner and paid outside Razorpay - so route A in D-49 already had a house pattern; (2) the blueprint records the **coupon zero-net defect (A1)** - a coupon whose quote is null or net <= 0 must return 422 `COUPON_NOT_APPLICABLE`, and as of the blueprint it may not. A coupon defect on a launch whose offer is a discount is a revenue and trust defect. Not decided: whether first launch takes Razorpay payments live (unfreezes Phase 4, needs the commercial chain built and tested) or uses invoice-paid seats. | Founder, chat 2026-12-12; prior-platform evidence. | Founder / Arena 1 |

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
| O-3 | Was the work from T05 onward authorised? The vault records approval for Sprint 1 (T01–T04) only. | Answered 2026-12-10 (founder): yes, authorised from T05 onward. |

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

## 10. Restart-line records carried from `main` (v0.1, 2026-12-03)

The sections below are the `main` version of this file, carried over unchanged so that no record was lost when the two versions were combined on 2026-12-10 (founder option A). Section headings are prefixed R. Their IDs (D-01 to D-09, E-01 to E-10, I-01 to I-09, O1 to O7, R-Change log) are separate from this file's D-13 to D-22 and O-1 to O-3. Statements in the carried sections are as they were on 2026-12-03 and have not been re-verified here.

### R0. Evidence labels

| Label | Meaning |
|---|---|
| **Accepted** | Arena 1 has reviewed full output and exit codes, and recorded acceptance here. |
| **Reported** | Stated by a Founder or Arena 2 report. Not verified by Arena 1. |
| **Pushed, not accepted** | A commit exists on a remote, but its gate has not been accepted. |
| **Draft** | Text exists in a working tree, not committed. |
| **Conflict** | Two records disagree. Must be decided before the item can move. |
| **Not started** | No evidence of work. |

Arena 1 has not read the Platform repositories in this session. Anything marked Reported or Conflict is not confirmed.

### R1. Current position by phase (as at 2026-12-03)

| Phase | Restart line (this session) | Vault record (other track) | Status | Blocking items |
|---|---|---|---|---|
| 0 Restart foundation | Step 1.1 gate T1–T6 reported 5/5. Commit `a5b2b91` pushed to `origin/arena/phase0-restart`. Migration test reported 2/2 but not accepted. Probe `PROBE_ERROR` unexplained. No reset-repeat record. PostgreSQL 16.16 provisioning dispatched; reply not yet received. | T01–T04 recorded complete on Platform `main` at `49a3057` (Reported, Mac). T04 final checks open per handoff §4. | **Pushed, not accepted** | D-01, D-03, D-04, I-01, I-02, I-04 |
| 1 Content in local database | Schema and migration runner on branch (runner test not accepted). **0 lesson rows** (Founder confirmed). No seed command. Read layer not committed. | Learner-extraction migration `0019_learner_extraction` at `cb89613` (Reported by Arena 2). Arena 1 verified 117 of 117 vault mirror bytes against manifest v0.2 (Accepted for the mirror only). One residual row: `ag-fqp-m04-l02-v0.1.md`. | **In progress** | D-02, D-08, I-06 |
| 2 Identity and access | Draft `0001_b2c_own_scope.sql` (untracked, not placed in `database/migrations`). Draft test untracked; 17/17 reported, not accepted. | T05 recorded complete on `main` at `ccdfc70` (Reported, Mac gate passed). | **Draft / Conflict** | D-05, D-02, I-08 |
| 3 Learner experience | Not started. | T09 Part A accepted; Part B reopened. T12 placeholders accepted; shell rework open (remaining plan §3, Phase A). Frontend scaffold at `e2a5a8b` (Reported). | **Not started** on restart line; **Conflict** on other track | D-09 |
| 4 Commercial and assessment | Not started. | Not started. | **Not started** | O6, O7 |
| 5 AI and support | Not started. | Not started. | **Not started** | O5 |
| 6 Mac consolidation | Not started. | Not started. | **Not started** (parked) | Mac access |
| 7 AWS validation (G1) | Not started. | Not started. | **Not started** | Phases 0–6, AWS authority |
| 8 B2B (G2) | Not started. | Not started. | **Not started** | Phase 7 |
| 9 Platform operations (G3) | Not started. | Not started. | **Not started** | Phase 8 |
| 10 Production and launch (G4) | Not started. | Not started. | **Not started** | Phase 9, separate launch decision |

**Overall:** no phase is Accepted. Phase 0 is the first one that can be closed, and only once D-01, D-03 and D-04 are decided and the gate logs are saved. No percentage is given, because the phases are not weighted and the evidence is not yet accepted.

### R2. Evidence register

| Ref | Item | Label | Source |
|---|---|---|---|
| E-01 | Restart Step 1.1 gate T1–T6, 5/5 | Reported | Arena 2 report in this session (logs not retained) |
| E-02 | `migrations.test.ts` 2/2 | Reported, not accepted | Arena 2 reports; logs lost after sandbox resets |
| E-03 | Clean-checkout 2/2 | Contradicted | Probe showed `database/migrations` absent in the clean export |
| E-04 | Probe on one-file directory: `PROBE_ERROR syntax error at end of input` | Unexplained | Log lost; sha256 `9f18c19e…a2b3` unverified |
| E-05 | Committed `tooling/db/migrate.ts`, 99 lines, 3001 bytes, blob `0ea4f846…`, sha256 `2dd604e0…c01362` | Reported (hash from same session) | Arena 2 |
| E-06 | Replacement `tests/integration/migrations.test.ts`, 103 lines, 3460 bytes, blob `816dd71b…` | Reported (hash-checked), uncommitted, not run | Arena 2, dispatch of this session |
| E-07 | Pinned Step 1.2 migration `81b54183…dd02d`, 3003 bytes | Draft, verified by hash | Arena 1 rebuild in `/tmp/s12` (not retained) |
| E-08 | Pushed commit `a5b2b91` on `origin/arena/phase0-restart` (from `6d333a7`) | Pushed without approval (I-01) | Arena 2 push record |
| E-09 | Vault record: T04 `49a3057` and T05 `ccdfc70` on Platform `main` | Reported (Mac) | Platform agent handoff §3 |
| E-10 | Learner extraction `cb89613` on `arena/4250bc0b-quint-academy-platform` | Reported (Arena 2); mirror checked by Arena 1 | T13b verification record |

### R3. Discrepancies and decisions required

Each decision below blocks the items named. None has been made. Arena 1 recommends an option; the Founder decides business and scope points, and Arena 1 decides technical points under Founder direction.

| # | Discrepancy | Options | Arena 1 recommendation | Blocks |
|---|---|---|---|---|
| **D-01** | **Baseline.** The restart line is `origin/arena/phase0-restart` at `a5b2b91`, from `6d333a7`. The vault's Platform record is `main` at `49a3057`, then `ccdfc70`, with Arena 2 work on `arena/4250bc0b-quint-academy-platform`. The plan says Phase 0 starts "new branch from main". | (a) Restart from Platform `main`; (b) keep `arena/phase0-restart` as the restart line and reconcile it with `main`; (c) discard it and restart from `main`. | (a) or (c). Work on a line that the vault does not record cannot be counted. Decide before any further gate run. | Phase 0 acceptance, all phases |
| **D-02** | **Migration numbering.** The restart uses `0001` (the committed test expects `0001_b2c_own_scope.sql`) and planned `0024`. The vault's `main` chain has `0019_learner_extraction`. An earlier note says `0023` is held by an untracked Platform file. | One numbering chain, decided on the chosen baseline. | Use the chain on the baseline chosen in D-01. Do not renumber history. | Phases 1 and 2 migrations |
| **D-03** | **Test database rule.** The handoff says the test database is `academy_test` only, selected by `ACADEMY_TEST_PGDATABASE`, and `academy` must never be touched. The restart rule says no test may reach `academy_test` or `academy_dev`, and tests use disposable clusters only through the T04 guard. | Adopt one written rule for all test lines. | Adopt the disposable-cluster rule for the restart, and record in the handoff that it supersedes `academy_test` for that line. `academy_dev` stays out of tests. | Every test run |
| **D-04** | **Toolchain pins.** The handoff pins Corepack pnpm 11.5.2 and Node 26.14.0, and says not to use the global pnpm. The restart approves pnpm 12.27.0 and Node 26.14.0. `package.json` declares `packageManager: pnpm@12.27.0` and `engines.node: 26.14.0`. PostgreSQL: the Mac uses `quint-academy-postgres` (port 5433, Docker). The restart uses `@embedded-postgres/linux-x64@16.16.0-beta.19` installed outside the repo. That package is not in `package.json` or `pnpm-lock.yaml`. | One pinned set for each environment, and a written location for PostgreSQL 16.16. | Pin pnpm 12.27.0 to match `package.json`. Keep the embedded PostgreSQL outside the repo, and record its version and path. Do not add it to the repo without a separate approval. | Phase 0 gate |
| **D-05** | **T05 status.** The vault records T05 complete on `main` at `ccdfc70` (Mac gate passed, fast-forward approved). The restart Phase 2 says "partly built", with draft rules only. | Accept the vault record, or re-verify T05 on the restart baseline. | Re-verify on the baseline chosen in D-01 before counting T05 in Phase 2. Until then, Phase 2 is In progress. | Phase 2 entry |
| **D-06** | **Gate names and superseded documents.** The restart uses G1–G4 at Phases 7–10. The vault uses "Gate 1–3" for local B2C, B2B and platform gates (remaining plan) and "Gate 1" for the 117-row content review. The epic plan (S01–S15), the remaining plan (A–E) and the dashboard's "development paused" row (2026-11-23) are out of date for sequencing. | Confirm the restart plan as controlling. Mark the three documents superseded for sequencing, and rename the content review gate. | Confirm. Keep the documents, add a supersession note, do not delete. | Vault accuracy |
| **D-07** | **T10 and T11 (3D work).** Neither task is in any restart phase. Founder decision F2 says personas are 2D first and full 3D is not planned. | Drop both, or add a bounded 2D item to Phase 3. | Drop both as superseded by F2. Record the decision in the plan's revision log. | Coverage completeness |
| **D-08** | **Publishing.** Phase 1 says "nothing published". T13 publish is not assigned to any phase. T47 (Phase 9) covers publication operations. A learner cannot see a lesson in Phase 3 without a published lesson. | Assign the first publish step to Phase 1 (a controlled step, nothing live) or to Phase 3. | Assign to Phase 3, as an explicit step with its own acceptance, so Phase 1 stays "nothing published". | Phase 3 entry |
| **D-09** | **Frontend shell on the other track.** The vault records T09 Part A accepted, T12 placeholders accepted, and a frontend scaffold at `e2a5a8b`. The restart Phase 3 says not started. | Carry that work into Phase 3 and re-verify it, or discard it. | Carry into Phase 3 and re-verify on the chosen baseline. Do not count it until then. | Phase 3 entry |

#### 3.1 Founder decisions still open (from the remaining plan)

| # | Decision | Phase | Status |
|---|---|---|---|
| O1 | Palette set for B2C and B2B | 3 | Open |
| O2 | Leaf-green hex value (`3415512` is not a valid hex colour) | 3 | Open |
| O3 | Mobile behaviour (advisory recommended) | 3 | Open |
| O4 | Approve the 77 approved scripts as the temporary seed version; confirm the Platform repository is private | 1 | Open |
| O5 | T17 persona charter and audience | 5 | Open |
| O6 | T21 offer, terms and sandbox provider | 4 | Open |
| O7 | T28 FQP placement | 4 | Open |

### R4. Issues and breaches

| # | Issue | Status | Action |
|---|---|---|---|
| **I-01** | **Breach.** Commit `a5b2b91` was pushed to `origin/arena/phase0-restart` (`6d333a7..a5b2b91`) by Arena 2 without Arena 1 approval. Arena 1 decided the commit stays (no revert, no force-push). | **Recorded here.** Founder notification pending. | Record in the plan record. Any further push needs prior Arena 1 approval. |
| I-02 | Restart gate not accepted. The probe `PROBE_ERROR syntax error at end of input` is unexplained, and its log is lost. The clean-checkout result was contradicted. | Open | No Phase 0 acceptance until a new probe passes with logs kept. |
| I-03 | `migrations.test.ts` was replaced (E-06). The change is uncommitted and has not been run. | Open | Run only after the gate is approved (Step 6 of the current dispatch). |
| I-04 | Toolchain install halted: `embedded-postgres` was not declared in `package.json`. Arena 1 corrected the plan. PostgreSQL 16.16 provisioning was dispatched outside the repo. | **Outcome unknown** | Await the reply. Record version and path (D-04). |
| I-05 | Evidence was lost to sandbox resets, which cleared `/tmp` and some evidence folders. Several replies were corrupted or incomplete. | Open | Store logs in a folder that is not committed, with sha256 for each. Cap listing output. Stop on any garbled line. |
| I-06 | **Vault record conflicts.** The Gate 1 review says 117 rows were "loaded and published". The seed review v0.2 says unpublished. The B2C dependency map says "50 lessons ready". The restart has 0 rows. Several documents carry dates after 2026-12-03 (seed review 2026-12-04, Gate 1 review 2026-12-05, remaining plan 2026-12-04). | Open | Correct the records after D-06. Check document dates. |
| I-07 | The executive dashboard says "Development paused, not authorised" (2026-11-23). That is superseded by the G0 Sprint 1 approval (2026-12-03) and by this plan. | Open | Update after D-06. |
| I-08 | The Step 1.2 draft is access-control work (Phase 2), not Phase 1 work. It is on hold and not placed in `database/migrations`. | Open | Keep on hold until D-01 and D-02 are decided. |
| I-09 | The vault branch carries unrelated uncommitted changes (Platform documents, `AGENTS.md`, several Tech-PMO files) and many untracked files. | Open | Not part of this plan. Tidy before any vault commit. |

### R5. Proposals (intake)

Work that is not in the phase plan is recorded here and does not start.

| Ref | Proposal | Raised | Decision |
|---|---|---|---|
| — | None accepted. | 2026-12-03 | — |

### R6. Next actions

1. **Arena 1:** record I-01 and the open items in this file, as done in v0.1.
2. **Arena 2:** report the PostgreSQL 16.16 provisioning result when it returns. No Phase 0 acceptance without the full logs.
3. **Founder:** decide **D-01, D-03 and D-04** before any further test run. These three block Phase 0.
4. **Founder:** confirm the phase plan v1.0 as controlling and approve the supersession notes (**D-06**).
5. **Founder:** decide **D-02, D-05, D-07, D-08 and D-09** before Phases 1–3 move.
6. **Arena 1:** after the decisions, correct the vault records (I-06, I-07) and update the status above.

### R7. Limitations

- This file records what the vault and this session show. Arena 1 did not read the Platform repositories in this turn.
- Reported results are not treated as passed.
- No commit or push has been made for this file or the phase plan.

### R-Change log

| Version | Date | Change | Approval |
|---|---|---|---|
| v0.1 | 2026-12-03 | Created the status and log file for the restart. Recorded the phase status with evidence labels, the discrepancy register D-01 to D-09, the open Founder decisions O1–O7, the breach I-01, and the next actions. | Arena 1 prepared. Founder approved the restart plan v1.0 (2026-12-03). D-01 to D-09 and O1–O7 remain open. |

## 11. Change log

| Version | Date | Change | Approval |
|---|---|---|---|
| v0.1 | 2026-12-03 | Created this file for the Phase 1 content load (decisions D-13 to D-18, evidence, owner worklist). | Arena 1 prepared. |
| v0.1 (restart line, carried) | 2026-12-03 | Restart status and discrepancy log: decisions D-01 to D-09, open items O1 to O7, issues I-01 to I-09, evidence E-01 to E-10. Carried as section 10. | Arena 1 prepared. Founder approved the restart plan v1.0 (2026-12-03). |
| v0.2 | 2026-12-10 | Combined the `main` version (section 10) with this file. Added decisions D-19 to D-22 and dispatch 20 (scenario load, not yet run). Scenario packs amended in place (v0.2). | Founder option A, chat 2026-12-10. |
| v0.3 | 2026-12-11 | Phase 2 evidence (D-34), T07 founder decisions (D-35), row 2 set to gate-passed, pending founder acceptance. | Arena 1 prepared. |
| v0.4 | 2026-12-11 | Phase 2 accepted by founder (D-36); row 2 set to accepted. | Arena 1 prepared. |
| v0.5 | 2026-12-11 | Founder frontend asset decisions (D-37): persona art approved as final (closes F1); pose mapping confirmed; backdrops supplied. | Arena 1 prepared. |
| v0.6 | 2026-12-11 | Founder answers on frontend assets (D-38): common backdrop name, Orbi wave rename, QUINT mark as fifth slot, placeholders removed. | Arena 1 prepared. |
| v0.7 | 2026-12-11 | Phase 3 started; learner home wired to approved assets (D-39); row 3 set to in progress. | Arena 1 prepared. |
| v0.20 | 2026-12-12 | D-57: 191W removed (F9 cleared); F11 recorded - data-screen-title is absent from the DOM so the focus rule never matched; 191Y left half of 191W behind; the recovered S05 work remains uncommitted and at risk. | Suite at 73 passed. |
| v0.19 | 2026-12-12 | D-55: platform-wide layout rule — workspace figure left, all other screens figure right, DOM order always content-first. D-56: F9 double page inset from an unreported 191W change, F10 navigation in four places. | Founder, chat 2026-12-12; probe. |
| v0.18 | 2026-12-12 | D-54: build the Lumi workspace skeleton before further screens; the shell owns page geometry, screens own slots. Two items await confirmation: a focus density, and the six tab labels, which the vault does not record. | Founder, chat 2026-12-12. |
| v0.17 | 2026-12-12 | D-52: Phase 6 void because its premise dissolved; Phase 7 entry amended to Phases 0-5 plus a clean-state migration reproducibility check. D-53: Razorpay is B2C only, B2B invoiced, recorded for Phase 4. | Founder, chat 2026-12-12. |
| v0.16 | 2026-12-12 | D-51: Founder ruled no phase is skipped; launch is Phase 10 (G4). The four-screen first-release scope in D-45 is withdrawn; pace discipline survives as pace, not as scope reduction. | Founder, chat 2026-12-12. |
| v0.15 | 2026-12-12 | D-50: Razorpay is the standing payment vendor, evidenced in the pre-restart platform, but live charging remains a Phase 4 unfreeze; records the invoice-paid sponsored-seat precedent and the coupon zero-net defect as a paid-launch risk. | Founder, chat 2026-12-12. |
| v0.14 | 2026-12-12 | D-48 corrected D-47: AWS RDS is in place, so the free-tier description is superseded; backup retention and a tested restore remain unverified and are the real gate. D-49 records that a paid launch puts commercial flows on the critical path, conflicting with the four-screen scope; three routes put to the Founder. | Founder, chat 2026-12-12. |
| v0.13 | 2026-12-12 | D-45 to D-47 recorded: launch re-baseline to vertical slices with a four-screen first release; publish approval under D-16; database durability raised as a launch blocker. | Founder, chat 2026-12-12. |
| v0.12 | 2026-12-12 | D-44 recorded: presenting pose with the figure on the right and content on the left for discovery screens. | Founder, chat 2026-12-12. |
| v0.11 | 2026-12-12 | D-43 recorded: the plinth is deferred and out of scope. | Founder, chat 2026-12-12. |
| v0.10 | 2026-12-12 | D-42 recorded: the Founder's Lumi-led layout answers (right-hand note card on both screens, copy approved as written, headshot by D-37) and the sequence rebuild-first. The confirmation register still has no confirmed design items. | Founder, chat 2026-12-12. |
| v0.9 | 2026-12-12 | D-41 recorded: the confirmation register created so the 27 unrecorded design items and locks from 2026-12-11 and 2026-12-12 can be confirmed by the Founder; WCAG 2.2 AA recorded as the applicable standard in the accessibility requirements draft. No design decision authored or approved. | Arena 1 prepared. Every register item is unconfirmed; Founder confirmation is needed before any item may be called locked. |
| v0.8 | 2026-12-12 | D-40 recorded: the frontend design brief is absent from the vault and has never existed in its history (checked 2026-12-12). The §18–§27 design basis and the 2026-12-12 locks are therefore unrecorded. Corrected the v0.3 to v0.7 change-log dates from 2026-12-03 to 2026-12-11, the dates of the commits that carried them; the 2026-12-03 text was carried over from the earlier session. | Arena 1 prepared. No design content authored; re-authoring the brief needs Founder direction. |
