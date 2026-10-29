---
title: "BUILD-BR-003 — the reconciliation sequence: main to production parity"
type: sop
status: living
version: v1.1
last_updated: 2026-10-30
owner: Founder
classification: internal
agent_scope: internal-exclude
repository: all five academy repositories
changes_repository: true
estimated_minutes: 45
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-BR-003-reconciliation-sequence-v1.0.md"
tags: [build-packet, git, merge, reconciliation, opencode]
related:
  - "[[Branch-Reconciliation-Results-2026-10-30-v1.0]]"
  - "[[AUDIT-BR-001-branch-reconciliation-v1.0]]"
  - "[[RECON-BR-002-branch-topology-v1.0]]"
  - "[[Recon-BR-002-Results-2026-10-30-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
---

# BUILD-BR-003 — the reconciliation sequence

> **This is the first packet that writes.** It changes git refs and branches. It does **not** deploy, build, migrate or touch any environment.

## What this sequence does, and what it deliberately does not

It brings `main` in each repository up to **the code production is recorded as running**, using a rule that is mechanical rather than judgemental:

> **Merge the branch that contains the recorded production commit and has the fewest extra commits.**

That rule matters. On api, the production commit `3b4c93b` is contained by both `feat/org-dashboard` (25 extra commits) and `feat/org-analytics` (28). The longest branch ends at `36e248e` — the REL3 candidate **rolled back on 15 October**. Picking by length would put rolled-back code on `main`. Picking by *shortest containing branch* reaches parity at `3b4c93b` and leaves the unshipped tail outside, where it belongs until someone decides on it.

**It does not deploy.** Merging `main` forward and deploying are separate acts with separate gates (`Build-Discipline-Framework` §4, §5). After this packet the repositories are consistent; what runs in production is unchanged until a deploy packet says otherwise.

## The topology, now measured (v1.1)

`RECON-BR-002` was run. The estate is a trunk with side branches, and the frontend forks:

- **api** — `fix/certificate-name-and-title` → `org-roster-foundation` → `org-dashboard` → `org-analytics`. Production `3b4c93b` sits at the top of `org-dashboard`.
- **frontend** — `org-frontend` → `org-dashboard` → **fork**: one line runs `org-analytics` → `programme-catalogue`, the other runs `programme-release` → `start-here-trim`. Production `7421c03` is at the top of `start-here-trim`.
- **platform** — two independent tips. **tutor, infra** — nothing outside `main`.

**Two consequences that shape this packet.** First, one merge per repository is not enough to close the frontend gap — `programme-catalogue` is a 29-commit sibling that no merged branch contains. Second, that sibling must **not** be merged: its catalogue content already shipped as REL5 (frontend v25 `4847314`) on the other line, under different SHAs, so a merge would apply it twice.

### Branches this packet leaves outside `main`, deliberately

| Branch | Commits | Why it stays out | Handled in |
|---|---|---|---|
| api `feat/org-analytics` | 28 (3 above production) | tip is `36e248e`, the REL3 candidate rolled back 15 Oct | Step 4 |
| api `feat/c00-org-contracts` | 2 | pairs with frontend; merge both or neither | Step 4 |
| api `fix/admin-students-auth-response-shape` | 1 | single commit, intent not recorded | Step 4 |
| frontend `feat/programme-catalogue` | 29 | contains 4 unreleased analytics commits; catalogue already shipped as REL5 | Step 4 |
| frontend `feat/auth-visual-redesign` | 11 | pre-PR-#10 visual work, likely superseded | Step 4 |
| frontend `feat/c00-org-contracts` | 2 | pairs with api | Step 4 |
| platform `feat/items-tier1-reconcile` | 7 | PR #12, content decision | Step 4 |
| platform `fix/e09-learner-segment-headings` | 1 | PR #9, re-check after #12 | Step 4 |

## RULES — different from the audit packets, because this one writes

1. **ONE STEP PER TURN.** Run Step 0, paste its output, **stop**. Do not run Step 1 until you are told to. Each step is a separate decision.
2. **NEVER DEPLOY.** No `fly deploy`, `fly secrets`, `docker push`, `supabase db push`, no secret changes, no environment changes. Git refs only.
3. **NO HISTORY REWRITE.** No `git rebase`, no `git push --force`, no `git reset --hard`, no `filter-branch`, no amend of pushed commits. If a merge goes wrong, revert it — do not rewrite it.
4. **NO DELETION WITHOUT PROOF.** A branch is deleted only if `git merge-base --is-ancestor <branch> origin/main` says yes. **Never `git branch -D`.** If `-d` refuses, the branch holds unmerged work and that is the finding.
5. **STOP ON CONFLICT.** If a merge produces a conflict, abort it, print the conflicted files, and stop. Do not resolve a conflict without a written instruction — conflict resolution is authorship, not mechanics.
6. **NO SECRETS.** No remote URLs, no `.env` values, no `git config --list`.
7. **STOP RATHER THAN IMPROVISE.** If any preflight verdict differs from what this packet predicts, stop and report. The prediction is part of the evidence.

## The sequence, and why it is in this order

| # | Step | Repos | Why here |
|---|---|---|---|
| 0 | Preflight | all five | Refuses to proceed on a wrong assumption. Read-only apart from `fetch` |
| 1 | Preserve at-risk work | api, frontend | The only single-copy state. Push before anything can disturb the branch list |
| 2 | Reconcile api | api | Parity is knowable (`3b4c93b`), conflict risk is lowest |
| 3 | Reconcile frontend | frontend | A **true merge** with two-sided divergence — conflicts are plausible here |
| 4 | Close platform PRs | platform | A content decision, not a mechanical one. Gated separately |
| 5 | Hygiene | all five | Only after the merges prove which branches are contained |
| 6 | Evidence bundle | all five | The record |

## Step 0 — Preflight (read-only)

Run this once per repository. **Change only `PROD_SHA`** between runs, from the table below. Do not run it in a repository whose `PROD_SHA` row says `none`.

```bash
sha() { git rev-parse --verify -q "$1" 2>/dev/null || echo UNRESOLVED; }
DB()  { git symbolic-ref refs/remotes/origin/HEAD --short 2>/dev/null | sed 's#^origin/##' | grep . || echo main; }

choose_target() {
  PS="$1"; BASE="$2"; BEST=""; BESTN=""
  for b in $(git for-each-ref --format='%(refname:short)' refs/remotes/origin | grep -v '^origin/HEAD$'); do
    git merge-base --is-ancestor "$PS" "$b" 2>/dev/null || continue
    git merge-base --is-ancestor "$b" "$BASE" 2>/dev/null && continue
    N=$(git rev-list --count "$BASE..$b" 2>/dev/null); [ -n "$N" ] || continue
    if [ -z "$BESTN" ] || [ "$N" -lt "$BESTN" ]; then BEST="$b"; BESTN="$N"; fi
  done
  [ -z "$BEST" ] && echo "NONE|0" || echo "$BEST|$BESTN"
}

dry_merge() {
  OUT=$(git merge-tree --write-tree "$1" "$2" 2>&1); RC=$?
  if [ "$RC" -eq 0 ]; then echo "CLEAN"
  else echo "CONFLICTS"; echo "$OUT" | grep -E '^CONFLICT' | head -10 | sed 's/^/        /'; fi
}

# ---- STEP 0: PREFLIGHT (read-only) -------------------------------------
echo "############ PREFLIGHT — $(basename "$PWD") ############"
D=$(DB); BASE="origin/$D"
echo "repo=$(basename "$PWD")  default=$D  main_local=$(sha "$D" | cut -c1-12)  origin_main=$(sha "$BASE" | cut -c1-12)"
echo "dirty_tracked=$(git status --porcelain --untracked-files=no | wc -l | tr -d ' ')"
case "$PROD_SHA" in
  ""|none) echo "prod_sha=NOT RECORDED — this repo has no production reconciliation in this packet"; exit 0;;
esac
if ! git cat-file -e "$PROD_SHA^{commit}" 2>/dev/null; then
  echo "prod_sha=$PROD_SHA COMMIT NOT PRESENT — shallow clone? STOP and report."; exit 0
fi
PS=$(git rev-parse "$PROD_SHA^{commit}")
echo "prod_sha_full=$PS"
if git merge-base --is-ancestor "$PS" "$BASE" 2>/dev/null; then
  echo "parity=ALREADY ON $BASE — nothing to reconcile for production parity"; exit 0
fi
echo "parity=production commit is NOT on $BASE"
read -r TARGET TARGETN <<< "$(choose_target "$PS" "$BASE" | tr '|' ' ')"
echo "chosen_target=$TARGET  extra_commits=$TARGETN"
echo "  rule: the branch containing the production commit, with the fewest extra commits"
echo "  rejected (contain the production commit but are longer):"
for b in $(git for-each-ref --format='%(refname:short)' refs/remotes/origin | grep -v '^origin/HEAD$'); do
  git merge-base --is-ancestor "$PS" "$b" 2>/dev/null || continue
  git merge-base --is-ancestor "$b" "$BASE" 2>/dev/null && continue
  [ "$b" = "$TARGET" ] && continue
  echo "    $b  extra=$(git rev-list --count "$BASE..$b")"
done
if [ "$TARGET" = "NONE" ]; then echo "VERDICT=NO TARGET — production commit is on no branch. STOP and report."; exit 0; fi
echo "ff_possible=$(git merge-base --is-ancestor "$BASE" "$TARGET" 2>/dev/null && echo yes || echo no)"
echo -n "dry_merge="; dry_merge "$BASE" "$TARGET"
echo "net_change=$(git diff --shortstat "$BASE"..."$TARGET")"
echo "files_touched=$(git diff --name-only "$BASE"..."$TARGET" | wc -l | tr -d ' ')"
git diff --name-only "$BASE"..."$TARGET" | head -20 | sed 's/^/    /'
```

**The `PROD_SHA` values — the vault's record of what production runs**, from the tracker's evidence index. The right-hand column records what a measured run produced on 30 October, so a deviation is visible rather than absorbed:

| Repo | `PROD_SHA` | Source | What to expect |
|---|---|---|---|
| `academy-api` | `3b4c93b` | Releases 15 Oct; api unchanged 16 Oct | target `feat/org-dashboard`, 25 extra, `feat/org-analytics` (28) rejected — **measured 30 Oct, matches** |
| `academy-frontend` | `7421c03` | Releases 16 Oct, frontend v26 | target `feat/start-here-trim`, 30 extra. **`ff_possible=no` is expected** — main holds the PR #10 merge, the branch line is based on PR #10's head `531a645`. A true merge, and `cert_fix_retained=yes` must follow |
| `academy-platform` | `none` | main is production | preflight exits immediately |
| `academy-tutor` | `none` | main is production | preflight exits immediately |
| `academy-infra` | `none` | main is production | preflight exits immediately |

### STOP GATE after Step 0

Paste the output of all five runs. **Stop.** Do not continue if any of these is true:

- `dry_merge=CONFLICTS`
- `VERDICT=NO TARGET`
- `COMMIT NOT PRESENT`
- `chosen_target` differs from the target column above
- `dirty_tracked` is not `0`

Those five conditions are the packet saying its own assumption failed. A conflict discovered here costs a minute; the same conflict discovered mid-merge costs a working tree.

---

## Step 1 — Preserve the five branches that exist in one place only

Additive, non-destructive, and it must precede the merges — the branch lists get harder to read afterwards.

```bash
# api
cd /path/to/academy-api
for b in feat/c2-assessment-serving-scoring hotfix/a2-tutor-closed hotfix/d2-version-stamp; do
  echo "## $b"
  git rev-parse --abbrev-ref "$b" >/dev/null 2>&1 || { echo "   BRANCH GONE"; continue; }
  N=$(git rev-list --count "$b" --not --remotes=origin 2>/dev/null)
  echo "   unpushed_before=$N  tip=$(git rev-parse --short=12 "$b")"
  if [ "$N" != "0" ]; then git push -u origin "$b" && echo "   pushed"; fi
  echo "   unpushed_after=$(git rev-list --count "$b" --not --remotes=origin 2>/dev/null)"
done
```

```bash
# frontend
cd /path/to/academy-frontend
for b in hotfix/a1-coupon hotfix/a2-tutor-closed; do
  echo "## $b"
  git rev-parse --abbrev-ref "$b" >/dev/null 2>&1 || { echo "   BRANCH GONE"; continue; }
  N=$(git rev-list --count "$b" --not --remotes=origin 2>/dev/null)
  echo "   unpushed_before=$N  tip=$(git rev-parse --short=12 "$b")"
  if [ "$N" != "0" ]; then git push -u origin "$b" && echo "   pushed"; fi
  echo "   unpushed_after=$(git rev-list --count "$b" --not --remotes=origin 2>/dev/null)"
done
```

**Expect:** `unpushed_after=0` for each. Five pushes, five zeroes. Do not delete anything in this step, and do not merge these branches — two of them look like duplicates of work already shipped, and "looks like a duplicate" is settled by content, not by name.

### STOP GATE after Step 1

Paste the output. Stop.

---

## Step 2 — Reconcile api to production parity

Target: `3b4c93b`, reached via `feat/org-dashboard`. **`feat/org-analytics` stays outside** — it adds three commits on top, ending at the rolled-back `36e248e`.

The api working directory is currently checked out on `feat/org-analytics`, not `main` — expect `git status` to show that branch before you switch. A second worktree holds `3b4c93b` detached for production evidence; **leave it alone**, it is not part of this sequence.

```bash
cd /path/to/academy-api
echo "current_branch_before=$(git rev-parse --abbrev-ref HEAD)"   # expect feat/org-analytics
D=$(git symbolic-ref refs/remotes/origin/HEAD --short | sed 's#^origin/##'); [ -n "$D" ] || D=main
git fetch --all --prune --quiet
git switch -c chore/reconcile-main-to-production "origin/$D"
git merge --no-ff origin/feat/org-dashboard -m "merge: reconcile main to recorded production (api 3b4c93b via feat/org-dashboard)"
echo "merge_rc=$?"
echo "--- verify ---"
echo "prod_on_branch=$(git merge-base --is-ancestor $(git rev-parse 3b4c93b) HEAD && echo yes || echo no)"
echo "commits_added=$(git rev-list --count origin/$D..HEAD)"
echo "conflicted_files=$(git diff --name-only --diff-filter=U | wc -l | tr -d ' ')"
echo "--- test, if the suite runs locally (record the result either way) ---"
(npm test -- --run 2>&1 | tail -15) || echo "TESTS NOT RUN OR FAILED — record verbatim, do not fix in this step"
git push -u origin chore/reconcile-main-to-production && echo "pushed"
gh pr create --base "$D" --head chore/reconcile-main-to-production   --title "chore: reconcile main to recorded production (3b4c93b)"   --body "Brings main to the commit production is recorded as running. Target chosen mechanically: the branch containing 3b4c93b with the fewest extra commits (25), not the longest branch (28), because the longest ends at 36e248e, the REL3 candidate rolled back on 15 Oct. No deploy."
```

**Expect:** `prod_on_branch=yes`, `commits_added` non-zero, `conflicted_files=0`, PR opened.

**Rollback, if the merge is wrong after it is pushed:** `git revert -m 1 <merge-sha>` on `main` via a revert PR. Never `reset --hard` on a shared branch. This was rehearsed: revert restores the pre-merge tree exactly.

### STOP GATE after Step 2

Paste the output, including the test result verbatim. **Stop.** The PR is opened, not merged — the merge is a human act on GitHub, and it happens after you have read this output.

---

## Step 3 — Reconcile frontend

This one is different, and the difference is the point.

`main` at `a9aa8aa8` contains PR #10 (the certificate fix, merged 24 October). The branch containing production (`7421c03`, v26 of 16 October) may or may not contain it — the preflight's `ff_possible` line is the answer, and Step 3 is written to handle both. If it does not, this is a **true merge of two divergent lines**, not a catch-up:

- merging the stack into `main` keeps the certificate fix **and** brings the released work;
- it is the only direction that loses nothing.

Conflicts are plausible because both sides touched certificate and routing files. That is the gate.

```bash
cd /path/to/academy-frontend
D=$(git symbolic-ref refs/remotes/origin/HEAD --short | sed 's#^origin/##'); [ -n "$D" ] || D=main
git fetch --all --prune --quiet
git switch -c chore/reconcile-main-to-production "origin/$D"
OUT=$(git merge-tree --write-tree "origin/$D" origin/feat/start-here-trim 2>&1); RC=$?
echo "dry_merge_rc=$RC"
if [ "$RC" -ne 0 ]; then
  echo "CONFLICTS — STOP. Do not merge. Conflicted paths:"
  echo "$OUT" | grep -E '^CONFLICT' | head -20
else
  git merge --no-ff origin/feat/start-here-trim -m "merge: reconcile main with recorded production (frontend 7421c03 via feat/start-here-trim)"
  echo "merge_rc=$?"
  echo "prod_on_branch=$(git merge-base --is-ancestor $(git rev-parse 7421c03) HEAD && echo yes || echo no)"
  echo "cert_fix_retained=$(git merge-base --is-ancestor $(git rev-parse 531a645) HEAD && echo yes || echo no)"
  echo "commits_added=$(git rev-list --count origin/$D..HEAD)"
  echo "diverged_both_ways_check=$(git rev-list --left-right --count origin/$D...origin/feat/start-here-trim)"
  (npx tsc --noEmit 2>&1 | tail -10) || echo "TYPECHECK FAILED OR NOT RUN — record verbatim"
  git push -u origin chore/reconcile-main-to-production && echo "pushed"
  gh pr create --base "$D" --head chore/reconcile-main-to-production     --title "chore: reconcile main with recorded production (7421c03)"     --body "True merge of two divergent lines: main holds the certificate fix from PR #10 (24 Oct), the stack holds released v26 (16 Oct). Merges the stack in so nothing is lost. No deploy."
fi
```

> **Do not merge `feat/programme-catalogue` here, and do not merge it after this.** It is a sibling of the branch you are merging: 29 commits, containing 4 unreleased analytics commits, and its catalogue content was already shipped as REL5 (`4847314`, frontend v25) on the line you are merging now — under different SHAs. Merging both lines re-applies that content. It is listed as a decision in Step 4, not as work in Step 3.

**Expect:** `dry_merge_rc=0`, then `prod_on_branch=yes` and **`cert_fix_retained=yes`** — those two are the requirement, and they must hold whether the merge is a fast-forward or a true merge.

`diverged_both_ways_check` reporting **both numbers non-zero** is the signature of a true merge and should be reported, not smoothed over. `0 N` means it was a fast-forward and PR #10 was already inside the stack. Either is acceptable; what is not acceptable is `cert_fix_retained=no`, which would mean the certificate fix was dropped.

If `dry_merge_rc` is non-zero: **stop, paste the conflicted paths, and wait.** Do not hand-resolve a merge between a certificate fix and a released stack without someone deciding what the combined behaviour should be.

### STOP GATE after Step 3

Paste the output. Stop.

---

## Step 4 — The decisions this packet does not make

Eight branches remain outside `main` after Steps 2 and 3, plus two open platform PRs. Each is a decision. **None is a merge this packet may perform**, and the reason is the same in every case: the choice depends on what the content should be, not on what git says is possible.

**Platform's two open PRs** — `main` already matches production there, so nothing is stranded; these change what learners see:

1. **PR #12** `feat/items-tier1-reconcile` — 7 commits, 56 files. B-31 records that its validator gate fails until the 0098 changes are synced, so it may not be mergeable as it stands.
2. **PR #9** `fix/e09-learner-segment-headings` — 1 commit. Re-check after #12: both touch seeded content.

**The frontend pair** — `feat/programme-catalogue` (29) and `feat/auth-visual-redesign` (11):

- `programme-catalogue` holds 4 unreleased analytics commits (`ee9bc10`, `9aa6784`, `8335088`, `9ecbcdf`) on top of `org-dashboard`. The catalogue part already shipped as REL5. **What is genuinely unshipped is the analytics work** — so the decision is *"do we still want C-21/C-22?"*, and if yes the right move is a fresh branch off the new `main` carrying just those four, not a merge of the whole line.
- `auth-visual-redesign` is 11 commits of visual work based before PR #10. It is the only explicit redesign attempt in the estate. **Read it before the frontend redesign is scoped** — if it was rejected, that is knowledge the redesign needs.

**The cross-repository pair** — `feat/c00-org-contracts` on api (2) and frontend (2), both based on older mains. Merge both or neither; one half alone is worse than neither.

**api's two stragglers** — `feat/org-analytics` (28) ends at the rolled-back `36e248e`, so the three commits above production stay out until someone decides on REL3. `fix/admin-students-auth-response-shape` (1 commit, `0de37b7`) has no recorded intent anywhere in the tracker; establish why it exists before deciding.

```bash
# api
cd /path/to/academy-api
for b in feat/org-analytics feat/c00-org-contracts fix/admin-students-auth-response-shape; do
  printf '%-45s %s\n' "$b" "$(git log --oneline -1 "origin/$b" 2>/dev/null)"
done
# frontend
cd /path/to/academy-frontend
for b in feat/programme-catalogue feat/auth-visual-redesign feat/c00-org-contracts; do
  printf '%-45s %s\n' "$b" "$(git log --oneline -1 "origin/$b" 2>/dev/null)"
done
```

```bash
cd /path/to/academy-platform
gh pr view 12 --json number,title,mergeable,mergeStateStatus,files -q '"#12 " + .mergeable + " " + .mergeStateStatus + " files=" + (.files|length|tostring)'
gh pr view 9  --json number,title,mergeable,mergeStateStatus,files -q '"#9  " + .mergeable + " " + .mergeStateStatus + " files=" + (.files|length|tostring)'
```

**Expect:** `MERGEABLE` / `CLEAN` for both, or a stated reason why not. `UNKNOWN` means GitHub has not finished computing — re-run before concluding anything.

### STOP GATE after Step 4

Paste the output. **Stop.** The decision to merge content PRs is yours; this packet only surfaces their state.

---

## Step 5 — Hygiene, only after the merges land

Deletion here is guarded by ancestry checks. `git branch -d` refuses to delete an unmerged branch — that refusal is a feature, and any branch it refuses stays.

```bash
for r in /path/to/academy-api /path/to/academy-frontend /path/to/academy-platform /path/to/academy-tutor /path/to/academy-infra; do
  echo "########## $(basename "$r")"
  ( cd "$r" || exit
    D=$(git symbolic-ref refs/remotes/origin/HEAD --short 2>/dev/null | sed 's#^origin/##'); [ -n "$D" ] || D=main
    git fetch --all --prune --quiet
    echo "-- merged local branches (deletable) --"
    git branch --merged "$D" --format='%(refname:short)' | grep -vx "$D" | while read -r b; do
      if git merge-base --is-ancestor "$b" "origin/$D"; then git branch -d "$b" && echo "   deleted $b"; else echo "   KEPT $b (not in origin/$D)"; fi
    done
    echo "-- remote branches merged into $D (deletable on origin) --"
    git for-each-ref --format='%(refname:short)' refs/remotes/origin | grep -v -E "^(origin/HEAD|origin/$D)$" | while read -r b; do
      git merge-base --is-ancestor "$b" "origin/$D" 2>/dev/null && echo "   MERGED-ON-ORIGIN: ${b#origin/}"
    done
    echo "-- stale worktrees --"
    git worktree list
    git worktree prune -v
    echo "-- stashes (subjects only) --"
    git stash list
  )
done
```

**Expect:** a list of `deleted` lines, a `MERGED-ON-ORIGIN` list, and any `KEPT` lines — **a `KEPT` line is a finding, not a failure.** Delete remote branches only from the `MERGED-ON-ORIGIN` list, one at a time, with `git push origin --delete <name>`, and not in the same turn as anything else.

**Never remove `/Users/ag/Desktop/P-ENG05-F7v2-evidence/api-3b4c93b`.** That worktree holds `3b4c93b` detached — the api production SHA — and is the evidence checkout for everything recorded about api v19/v21. `git worktree prune` only drops records for directories that are already gone; it will not delete this. Do not run `git worktree remove` against it.

**Worktrees and stashes are not deleted by this step.** `prune` only removes administrative records for worktrees whose directories are already gone. A live stale worktree (`rel5-fe`, `platform-release`) holds files and must be removed with `git worktree remove <path>` after you have confirmed nothing uncommitted lives there. The api stash is unexamined; look at it with `git stash show -p` before dropping anything.

### STOP GATE after Step 5

Paste the output. Stop.

---

## Step 6 — Evidence bundle

```
=== BUNDLE BUILD-BR-003 ===
1  PREFLIGHT      per repo: origin_main, prod_sha, parity, chosen_target, extra_commits, ff_possible, dry_merge, dirty_tracked
2  TARGET RULE    confirm the chosen target was the shortest containing branch; name the rejected longer branches
3  STEP 1         per branch: tip, unpushed_before, pushed, unpushed_after (all must be 0)
4  STEP 2 API     merge_sha, prod_on_branch, commits_added, conflicted_files, test result verbatim, PR number
5  STEP 3 FE      dry_merge_rc, merge_sha, prod_on_branch, cert_fix_retained, diverged_both_ways, typecheck result, PR number
6  STEP 4 PLATFORM PR #12 and #9 mergeable/mergeStateStatus; decision taken; not merged unless stated
7  STEP 5         per repo: deleted count, KEPT list, MERGED-ON-ORIGIN list, worktrees, stashes
8  MAIN NOW       per repo: origin/main sha after this packet, and whether it equals recorded production
9  ROLLBACKS      per repo: the merge sha and the revert command that undoes it
10 NOT DONE       nothing deployed; no environment touched; org-analytics still outside main by design
11 DEVIATIONS     <anything this packet did not predict>
12 CONTRADICTIONS <where a repo disagreed with the Expected lines>
=== END BUNDLE BUILD-BR-003 ===
```

## Expected end state

| Repo | After this packet | Deployed |
|---|---|---|
| api | `main` contains `3b4c93b` = production parity. `feat/org-analytics` still outside (3 commits, ends at rolled-back `36e248e`) | unchanged |
| frontend | `main` contains the released stack **and** the certificate fix — ahead of production in one respect, level in others | unchanged |
| platform | unchanged unless you chose to merge PR #12 / #9 | unchanged |
| tutor, infra | untouched | unchanged |

**Nothing is deployed by this packet.** The gap that remains afterwards is the one B-15 describes: the frontend cannot prove what it is running. That is the next packet, and it is a code change, not a merge.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.1 | 2026-10-30 | Revised after `RECON-BR-002` measured the topology. Adds the measured branch lines and the frontend fork; a table naming the eight branches this packet deliberately leaves outside main and where each is handled; the api checkout note (working directory is on `feat/org-analytics`) and the instruction not to touch the `3b4c93b` evidence worktree; a guard against merging `programme-catalogue`, whose catalogue content already shipped as REL5 under different SHAs and would be re-applied; and Step 4 broadened from two platform PRs to the full set of content decisions. Merge targets are unchanged and now carry the values a measured run produced. | masterpod (Strategy & Capital) |
| v1.0 | 2026-10-30 | First write packet in the sequence. Merges by a mechanical rule — the branch containing the recorded production commit with the fewest extra commits — rather than by branch length, because the longest api branch ends in a release that was rolled back. Seven rules adapted for a packet that writes: one step per turn, never deploy, never rewrite history, never delete without an ancestry proof, stop on conflict. Every step has a rehearsed rollback; the revert path was tested and restores the pre-merge tree exactly. | masterpod (Strategy & Capital) |
