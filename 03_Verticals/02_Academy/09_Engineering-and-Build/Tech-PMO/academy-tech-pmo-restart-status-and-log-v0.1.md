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
