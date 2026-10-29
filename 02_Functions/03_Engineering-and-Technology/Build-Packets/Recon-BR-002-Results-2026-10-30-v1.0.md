---
title: "Recon BR-002 results — branch topology and production parity, 30 October 2026"
type: audit
status: living
version: v1.0
last_updated: 2026-10-30
owner: Founder
classification: internal
agent_scope: internal-exclude
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/Recon-BR-002-Results-2026-10-30-v1.0.md"
tags: [audit, branches, git, findings, academy-platform]
related:
  - "[[RECON-BR-002-branch-topology-v1.0]]"
  - "[[AUDIT-BR-001-branch-reconciliation-v1.0]]"
  - "[[Branch-Reconciliation-Results-2026-10-30-v1.0]]"
  - "[[BUILD-BR-003-reconciliation-sequence-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
---

# Recon BR-002 results — topology and production parity

`RECON-BR-002` was executed across all five repositories, `fetch_rc=0` for each, nothing changed. This record verifies the bundle, corrects two things this vault had wrong, and revises the merge sequence because the topology is not what the sequence assumed.

## 1. Verification

| Check | Result |
|---|---|
| Tip counts against `AUDIT-BR-001`'s not-merged counts | api 3 tips from 6 branches, frontend 4 from 8, platform 2 from 2 — **consistent** |
| Production distance against merge cost | api `3b4c93b` at 25 from main; `org-analytics` costs 28 = 25 + 3 above production — **consistent** |
| Frontend distance | `start-here-trim` unique 30 = production distance 30 — **consistent** |
| Merge bases | frontend `programme-catalogue` and `start-here-trim` share base `531a645` (the PR #10 head) — **consistent** with a single branch line splitting at `org-dashboard` |
| Absence checks | api 3, frontend 4, platform 2 tips; tutor and infra none — **matches the topology lists exactly** |

The runner reported three deviations honestly: a spurious `origin` entry from the remote-HEAD alias (filtered from the tips by `unique=0`), an ancestry matrix printed over all remote branches rather than only the unmerged ones, and the api working directory being checked out on `feat/org-analytics`. None affects a result; all three are recorded.

## 2. What the topology actually is

**The estate is not one stack per repository. It is a trunk with side branches, and in the frontend a fork.**

| Repo | The line | Independent tips |
|---|---|---|
| api | `fix/certificate-name-and-title` → `org-roster-foundation` → `org-dashboard` → `org-analytics` | `feat/c00-org-contracts`, `fix/admin-students-auth-response-shape` |
| frontend | `org-frontend` → `org-dashboard` → *forks* → `org-analytics` → `programme-catalogue`, **and** → `programme-release` → `start-here-trim` | `feat/auth-visual-redesign`, `feat/c00-org-contracts` |
| platform | — | `feat/items-tier1-reconcile`, `fix/e09-learner-segment-headings` |
| tutor, infra | nothing outside `main` | — |

**The fork is the finding.** `programme-catalogue` (29 commits) and `start-here-trim` (30) both descend from `org-dashboard` and then diverge. Only one of them contains production.

## 3. Production parity, confirmed

| Repo | Production | On main | Carried by | Distance |
|---|---|---|---|---|
| api | `3b4c93b` | **no** | `feat/org-dashboard` and `feat/org-analytics` | 25 |
| frontend | `7421c03` | **no** | `feat/start-here-trim` only | 30 |
| platform, tutor, infra | — | yes | `main` | 0 |

The target-selection rule in `BUILD-BR-003` holds and is now proven: for api it picks `feat/org-dashboard` (25 extra) over `feat/org-analytics` (28), which is correct because `org-analytics` is three commits *above* production and ends at `36e248e` — the REL3 candidate rolled back on 15 October.

## 4. Two corrections to this vault

**Correction 1 — the frontend's recorded production was understated.** `AUDIT-BR-001`'s recorded-state table said v22 (`bc3f5eb`, 15 October) with main at `a9aa8aa8`. The tracker's evidence index carries two later rows: frontend **v25 `4847314`** and **v26 `7421c03`**, both 16 October. `RECON-BR-002` used v26, which is right. The audit packet's table was stale by one day and one release, and the runner was correct to flag the disagreement rather than silently prefer one.

**Correction 2 — the branch line is linear through the released versions.** `bc3f5eb` (v22) sits at the tip of `org-dashboard`, and `programme-release` and `start-here-trim` descend from it. So v22 → v25 → v26 is one continuous line. That matters because it means **merging `start-here-trim` lands every recorded release**, not just the last one.

## 5. New findings

**N-29 — The frontend fork means one merge does not close the gap.** High.
`programme-catalogue` is a 29-commit sibling that contains production's ancestor but not production, and is not contained by `start-here-trim`. After merging `start-here-trim` for parity, `programme-catalogue` remains 29 commits outside `main` — including **4 analytics commits** (`ee9bc10`, `9aa6784`, `8335088`, `9ecbcdf`) that sit above `org-dashboard` and were never released.

**N-30 — Merging `programme-catalogue` would re-apply already-shipped content.** High, and it is why this is a decision rather than a merge.
L-01 and L-02 are recorded **DONE** on `REL5`, frontend release **v25 `4847314`** — which is on the `start-here-trim` line. The same catalogue content exists on `programme-catalogue` under **different SHAs** (`8221fc4` UI1 G5 against `c6f327c` on the release line). The work was promoted into the release line, not merged. A mechanical merge of both lines would apply that content twice.

**N-31 — `feat/c00-org-contracts` is a cross-repository pair, and both halves are stranded.** Medium.
api `29930cd` (2 commits) and frontend `9dbad30` (2 commits), both independent tips, both based on older mains (`b99623a` and `1c26940`). C-00 is recorded in the vault as contracts work; half of it outside `main` on each side is exactly the pairing failure the correlation step exists to catch. **Merge both or neither — never one.**

**N-32 — `feat/auth-visual-redesign` is 11 commits of stranded visual work.** Medium, and strategically relevant.
26 files, +546/−262, based at `ebf8b09` — before PR #10. It is the only branch in the estate that is explicitly a visual redesign, which connects it to the standing finding that the market rejected the current presentation. It is also the branch most likely to be superseded: the released line has since moved. **This is a decision, not a merge**, and it should be read before the frontend redesign work is scoped, because it may already contain a rejected attempt.

**N-33 — The api working directory is checked out on `feat/org-analytics`.** High.
Not on `main`. Anyone running a command in that directory in recent weeks was operating on production-plus-three, whose tip is the rolled-back `36e248e`. A second worktree at `/Users/ag/Desktop/P-ENG05-F7v2-evidence/api-3b4c93b` holds the production SHA itself, detached — that is the production evidence checkout and must be preserved, not pruned.

**N-34 — The five at-risk branches are stale, not recent.** Medium.
Their two-way diffs against today's `main` show mass deletions (`hotfix/d2-version-stamp` at +1477/−8703), which is the signature of branches that predate months of `main`, not of branches holding valuable recent work. Their only-unique commits are merge commits and one substantive commit each. **Push them for preservation; do not merge them.** The runner's note that these are two-way diffs rather than merge previews is correct and should be carried into any reading of them.

## 6. What this changes about the sequence

`BUILD-BR-003`'s merge targets survive — api `feat/org-dashboard`, frontend `feat/start-here-trim` — and its rule was correct for the reason it was written. But the packet was incomplete in three ways the topology exposes:

1. It treated each repository as having one merge target. **Frontend has four tips**, and the packet has to say explicitly which three are *not* merged and why.
2. It did not anticipate that the sibling frontend line **was already shipped by promotion**, so it had no instruction to prevent a double-apply (N-30).
3. It did not say that `feat/c00-org-contracts` must be handled as a pair across two repositories (N-31).

`BUILD-BR-003` v1.1 corrects all three. No merge has been executed, so nothing needs undoing.

## 7. Deferred by decision, not by omission

After the parity merges, six tips will still sit outside `main`. Each is a decision, and each now has a named owner question:

| Branch | Commits | Why it stays out |
|---|---|---|
| api `feat/org-analytics` | 28 (3 above production) | tip is the rolled-back REL3 candidate `36e248e` |
| api `feat/c00-org-contracts` | 2 | pair with frontend; merge both or neither (N-31) |
| api `fix/admin-students-auth-response-shape` | 1 | unknown intent; single commit `0de37b7` not referenced anywhere in the tracker |
| frontend `feat/programme-catalogue` | 29 | contains 4 unreleased analytics commits; catalogue content already shipped as REL5 (N-29, N-30) |
| frontend `feat/auth-visual-redesign` | 11 | pre-PR-#10 visual work, likely superseded; read before the redesign is scoped (N-32) |
| frontend `feat/c00-org-contracts` | 2 | pair with api (N-31) |
| platform `feat/items-tier1-reconcile` | 7 | PR #12 open; content decision, B-31 gate |
| platform `fix/e09-learner-segment-headings` | 1 | PR #9 open; re-check after #12 |

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-30 | Verification of the `RECON-BR-002` bundle. Confirms the merge-target rule and the production distances; corrects the frontend's recorded production from v22 to v26 and notes the linear release line; establishes that the frontend forks at `org-dashboard`; and records six findings, of which two are pilot-relevant: the 29-commit sibling that one merge cannot close, and the fact that merging it would re-apply content already shipped as REL5 under different SHAs. | masterpod (Strategy & Capital) |
