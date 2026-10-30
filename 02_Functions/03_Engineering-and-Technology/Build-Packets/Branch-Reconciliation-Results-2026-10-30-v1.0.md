---
title: "Branch reconciliation results — five academy repositories, 30 October 2026"
type: audit
status: living
version: v1.1
last_updated: 2026-10-30
owner: Founder
classification: internal
agent_scope: internal-exclude
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/Branch-Reconciliation-Results-2026-10-30-v1.0.md"
tags: [audit, branches, git, findings, academy-platform]
related:
  - "[[AUDIT-BR-001-branch-reconciliation-v1.0]]"
  - "[[RECON-BR-002-branch-topology-v1.0]]"
  - "[[Audit-Results-2026-10-30-Academy-Repos-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
---

# Branch reconciliation results — 30 October 2026

`AUDIT-BR-001` was executed in one opencode window across all five repositories. All five were found and fetched, `fetch_rc=0` for each, and no branch, commit or file was changed.

**The estate is not clean.** Tutor and infra are clean on both absence checks. Platform holds no unpushed work but two open pull requests. Api and frontend fail both checks.

## 1. The finding that matters

**`main` is not what runs in production, in two of five repositories — and the gap is measured in dozens of commits, not in staleness.**

| Repo | `origin/main` | Last recorded production | Distance | Production code lives on |
|---|---|---|---|---|
| academy-api | `d29eec5` | v21 label `3b4c93b` | **25 commits** | `feat/org-dashboard`, not `main` |
| academy-frontend | `a9aa8aa8` | v26 `7421c03` | **30 commits** | `feat/start-here-trim`, not `main` |
| academy-platform | `1d10c56` | `1d10c56` | 0 | `main` |
| academy-tutor | `12cb74f` | `12cb74f` | 0 | `main` |
| academy-infra | `1f0ddf8` | `1f0ddf8` | 0 | `main` |

This is B-25 confirmed with numbers rather than as a suspicion. It was recorded on 13 October as "production runs unmerged branches: reconcile so main equals production" and left in `REVIEW`.

**A second, worse statement sits underneath it.** The frontend carries no commit stamp (B-15, B-05b). So the vault's production figure for the frontend is the last *recorded* release — 16 October, v26 — while `main` advanced on 24 October when PR #10 merged. Nobody can say which of those is deployed, because the frontend's `/health` does not report a SHA. **The control that would settle this is the exact control that was never built.** That is why B-15 is not housekeeping.

## 2. The estate in one table

| Repo | Absence 1 (branches outside main) | Absence 2 (unpushed work) | Already-merged local branches |
|---|---|---|---|
| academy-api | **FAIL — 6** | **FAIL — 3** | 11 |
| academy-frontend | **FAIL — 8** | **FAIL — 2** | 15 |
| academy-platform | **FAIL — 2** | CLEAN | 17 |
| academy-tutor | CLEAN | CLEAN | 2 |
| academy-infra | CLEAN | CLEAN | 1 |

46 local branches across the estate are already merged into `main` and still exist. Two stale worktrees hold old checkouts (frontend `rel5-fe` at `4847314`, platform `platform-release` at `179fdf0`), and api holds one stash.

Arithmetic checked and internally consistent: merged plus not-merged equals the remote count in every repository, and the absence-1 counts match the not-merged counts exactly.

## 3. New findings

**N-19 — `main` is 25 commits behind the last recorded production in api, and the production commit is mid-branch.** `PILOT-GATE`, critical.
`3b4c93b` is recorded as api v19 and v21. It is the tip of `feat/org-dashboard`, and it also appears inside `feat/org-analytics`. `main` sits at `d29eec5`. Any packet that assumes `main` is the code users run is wrong about api.

**N-20 — The frontend's deployed commit cannot be determined at all.** `PILOT-GATE`, critical.
Last recorded release: v26 `7421c03` on `feat/start-here-trim`, 30 commits outside `main`. Then PR #10 merged to `main` on 24 October at `a9aa8aa8`. With no SHA stamp (B-15, B-05b), there is no way to tell which is live. This is not a branch-hygiene problem; it is an observability gap that a branch report cannot close.

**N-21 — The stranded branches are a stack, not eight independent lines.** High.
Frontend commit counts rise 11 → 20 → 24 → 28 → 29 → 30 across `org-frontend`, `org-dashboard`, `org-analytics`, `programme-release`, `programme-catalogue`, `start-here-trim`, and the newer branches' commit lists contain the older branches' commits. Api shows the same shape (2 → 22 → 25 → 28). If confirmed by ancestry, **merging the top of each stack lands everything below it**, and merging a lower branch is redundant.

**N-22 — Five local branches hold commits that exist on no origin ref.** High.
Api: `feat/c2-assessment-serving-scoring` (`dd82399`, "C2-R2 cooldown/cap/pass_gate"), `hotfix/a2-tutor-closed` (`d670d61`), `hotfix/d2-version-stamp` (`7e88ffd`). Frontend: `hotfix/a1-coupon` (`05ed371`), `hotfix/a2-tutor-closed` (`ba57ecf`). These are the only state in the audit that exists in exactly one place. Two of the api ones look like work the tracker records as already shipped by a different route (D-13 records cooldown and cap shipped in api #6 as `d29eec5`), so they may be duplicates — **but "may be a duplicate" is a hypothesis, and the fix is a push, not a delete.**

**N-23 — The frontend checkout cannot be trusted to answer "what is current".** Medium.
Local `main` is `ec6de87`, five commits behind `origin/main` `a9aa8aa8`, and the working tree carries 27 untracked files (`.vscode/` and 26 `scripts/e2e-*.cjs` probe scripts). Any manual check run in that directory recently would have been run against stale code.

**N-24 — Accumulated hygiene that hides real state.** Medium.
46 merged local branches, 2 stale worktrees, 1 stash. None is dangerous alone. Together they make "is this merged?" a question that gets answered by looking at a branch list rather than by ancestry — which is how B-25 survived twelve days as a `REVIEW` row.

**N-25 — Platform history was rewritten.** Medium.
`refs/original/refs/heads/main` at `3fc9a27`, dated 2026-08-17, is `git filter-branch` residue. Consequences: any platform SHA recorded before that date may no longer resolve, and — as the audit runner correctly diagnosed — a naive `git ls-remote` comparison picks up the backup ref and reports a false divergence. The runner's handling of this was right and is recorded as a deviation, not a defect.

**N-26 — The certificate fix is merged on one side and stranded on the other.** High.
`fix/certificate-name-and-title` merged into frontend `main` via PR #10 (`531a645`). On api the same work sits at `3221a12`, five commits, PR #7 open since 13 October. A user-facing certificate fix that exists only on one half of the pair is exactly the failure the cross-repository correlation step exists to catch.

**N-27 — Platform PR #9 is not in the vault record.** Low.
`fix/e09-learner-segment-headings` (`9e65968`) is open alongside PR #12. The vault records #12 only. Second open PR on the same repository, unrecorded.

**N-28 — Merging the deepest branch would put a rolled-back release on `main`.** Critical, and it changes the plan.
The tip of api `feat/org-analytics` is `36e248e`. The tracker records `36e248e` as the **REL3 api candidate that was rolled back on 15 October**, with REL3b printing `HELD: no GO`. So the branch that looks like the obvious merge target — the longest one — ends in code that was deliberately not shipped. **Merging by depth is wrong here. `main` must be reconciled to what production runs (`3b4c93b`), not to the tip of the longest branch.**

## 4. What the audit cannot tell us

- Whether the recorded production SHAs are still deployed. The api stamp exists but is hand-typed (B-15); the frontend stamp does not exist.
- Which of `feat/programme-*` came first — commit counts suggest a stack, but counts are not ancestry.
- Whether the 46 merged branches point at commits that are genuinely contained in `main` or merely have similar names.
- Whether any of the stranded branches builds or passes CI. Merge cost is a file-level measure, not a proof.

## 5. Why the next packet is read-only too

The obvious next move — "merge everything into main" — is now demonstrably unsafe for two independent reasons: the targets are stacks whose order is unproven (N-21), and the deepest tip on api is a release that was rolled back (N-28). Before any merge is written, three things must be established mechanically: the ancestry matrix, the net change each candidate would land, and which branch carries what production runs.

That is `RECON-BR-002`, and it is deliberately still read-only. Merging on a guessed topology is how the middle of a stack gets silently dropped.

## 6. Disposition

| Item | Verdict |
|---|---|
| Arithmetic of the bundle | verified — merged + not-merged = remote count in all five; absence-1 counts match |
| Absence 1 across the estate | not satisfied: 16 branches outside `main` (6 api, 8 frontend, 2 platform) |
| Absence 2 across the estate | not satisfied: 5 local branches holding unpushed commits (3 api, 2 frontend) |
| Tracker impact | B-25 quantified and raised; B-15/B-05b raised in consequence; C-21/C-22 noted as sitting on an unmerged branch; PR #9 added |
| Rows moved to DONE | **none** — no row in this audit is evidence of completed work |

## 7. The sequence ran — outcome (added 30 Oct, v1.1)

`BUILD-BR-003` was executed through Step 4. The three claims it made held, and the one it got wrong was caught before it could do damage.

| # | Claim in `AUDIT-BR-001` | Outcome |
|---|---|---|
| 1 | api `main` is 25 commits behind recorded production | **falsified, then fixed** — `3b4c93b` is now an ancestor of api `main` (`2436e93`) |
| 2 | frontend's deployed commit is unknowable | **partly resolved** — v25 `4847314` and v26 `7421c03` are recorded in the tracker; what production runs *now* is still unknowable (B-15) |
| 3 | the stranded branches form stacks, not independent lines | **half right** — a stack on api, a **fork** on frontend. One merge per repository was not enough |
| 6 | merging the longest api branch is wrong | **confirmed, and for the stated reason** — `feat/org-analytics` ends at `36e248e`, the REL3 candidate rolled back 15 Oct |

### What the sequence cost, and what it found

Reaching parity took **four packets, not one**. Only the first was about branches:

- `BUILD-BR-003` — the merges. Steps 0-4 clean; both targets matched the prediction.
- `RECON-BR-004` — a red check on the api reconcile PR. Cause: api CI builds against platform `main`, and platform had been broken since 13 Oct. **17 days of red, unnoticed.**
- `BUILD-CI-005` — `0083` asserted a pre-state no migration produces. Its own follow-up `0086` was unreachable, so **the corrected fix had never run anywhere**.
- `BUILD-CI-006` — `0098` named a production row id the chain cannot generate. Then: **the migration chain has never been reproducible from zero.** Not "broke on 13 Oct" — never worked.

The pattern is the finding. **None of these were branch problems.** Reconciliation exposed them because it was the first time anyone asked whether `main` could be trusted, and the answer required building the thing from scratch.

### The claim this record now stands behind, and the one it does not

It stands behind: **`main` carries production in api and frontend.** Both production commits are ancestors of their respective `main`.

It does **not** stand behind: **that the repository can rebuild production.** Production holds an item id `cd0bf5c5-…` that no migration generates. Production's rows were created by something outside this chain — a seed, script or manual insert. That is B-22 in data rather than in a precondition, and it is why a green api CI means "CI can build *a* database", not "the chain describes production".

### One queued consequence

`0086` has never applied anywhere. The next `platform-deploy` dispatch will apply `0083` (deferred), `0086` (the wording fix) and `0098` (business-key update) to production together. **The wording `0086` sets is the wording production will end up with** — B-27's ledger is still at `0061`, so that dispatch would also apply roughly 37 migrations. Recorded as N-47.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-30 | Verification of the `AUDIT-BR-001` bundle. Records that `main` is 25 to 30 commits away from recorded production in api and frontend, that the frontend's deployed commit is unknowable until the SHA stamp exists, that the stranded branches form stacks rather than independent lines, that five local branches hold the only copy of their commits, and that the deepest api branch ends in a release that was rolled back — which makes "merge the longest branch" the wrong instruction. Ten findings, three pilot gates. | masterpod (Strategy & Capital) |
| v1.1 | 2026-10-30 | Adds §7: the sequence was executed. Three of the audit's claims held, the "stack" claim was half right because the frontend forks, and the work that blocked parity was not branch work at all — it was two migrations that could only ever have worked in production. Records what `main` now equals production at, and the separate claim it does not support. | masterpod (Strategy & Capital) |
