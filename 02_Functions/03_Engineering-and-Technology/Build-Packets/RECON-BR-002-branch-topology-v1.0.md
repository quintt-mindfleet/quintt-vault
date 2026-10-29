---
title: "RECON-BR-002 — branch topology, merge cost and production reconciliation"
type: audit
status: living
version: v1.0
last_updated: 2026-10-30
owner: Founder
classification: internal
agent_scope: internal-exclude
repository: all five academy repositories
changes_repository: false
estimated_minutes: 15
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/RECON-BR-002-branch-topology-v1.0.md"
tags: [recon, read-only, branches, merge, opencode]
related:
  - "[[AUDIT-BR-001-branch-reconciliation-v1.0]]"
  - "[[Audit-Packet-Standard-v1.0]]"
  - "[[Branch-Reconciliation-Results-2026-10-30-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
---

# RECON-BR-002 — branch topology, merge cost and production reconciliation

> **READ-ONLY (Rule 1).** No merge, no delete, no checkout, no push.

`AUDIT-BR-001` established **how many** branches sit outside `main`. It did not establish **how they relate**, and that turns out to decide the whole recovery:

- If the branches are independent, catching `main` up needs one merge each, and the order matters.
- If they are a **stack** — each built on the last — merging the top of the stack brings every branch below it, and merging any of the lower ones is wasted work or a future conflict.

The first audit also found that **the commits the tracker records as production are not on `main` at all.** This packet establishes which branches carry them, and therefore what "make main match production" would actually require.

## What this packet answers

1. **The topology** — the ancestry matrix among every branch outside `origin/main`, and which branches are the **maximal tips** (not an ancestor of any other). A maximal tip is a merge candidate; a non-maximal branch is already contained in one.
2. **The merge cost** — for each maximal tip, the net change against `origin/main`: files touched, insertions, deletions, and the commit list. This is what a merge would actually land.
3. **Production reconciliation** — for each SHA the vault records as running in production, whether it is on `origin/main`, which branches contain it, and how far it sits from `main`.
4. **The at-risk set** — local branches whose commits exist on no origin ref, with what each would change and whether its commit subjects already appear on `main`.

## RULES

1. **READ-ONLY.** No checkout, switch, merge, rebase, reset, push, branch delete, stash pop, or file edit.
2. **ONE DECLARED EXCEPTION: `git fetch --all --prune`.** See `AUDIT-BR-001` Rule 2 — an unfetched clone answers the question in the wrong direction.
3. **NO SECRETS.** Never print a remote URL, a `.env` value, or `git config --list`.
4. **VERBATIM OUTPUT.** `UNRESOLVED`, `(no tips)` and `COMMIT NOT PRESENT` are results, not failures.
5. **NO FIXES.** This packet recommends nothing. The merge plan is written from its output, separately, and executed by yet another packet.
6. **ALL FIVE REPOSITORIES IN ONE RUN.** A four-repo answer reads like a five-repo one.

---

## Step 1 — Where the window is

```bash
date -u; whoami; hostname; pwd; git --version
ls -d "$HOME"/academy-* /home/user/academy-* /workspace/academy-* 2>/dev/null | sort -u
command -v gh >/dev/null 2>&1 && gh --version | head -1 || echo "gh ABSENT"
```

**Expect five roots.** If fewer, set `REPOS=` explicitly inside the Step 2 block; do not proceed on a subset.

---

## Step 2 — Topology, merge cost, at-risk, and everything else that holds state

Paste once. One section per repository.

```bash
sha() { git rev-parse --verify -q "$1" 2>/dev/null || echo UNRESOLVED; }

topology() {
  DB=$(git symbolic-ref refs/remotes/origin/HEAD --short 2>/dev/null | sed 's#^origin/##'); [ -n "$DB" ] || DB=main
  BASE="origin/$DB"
  CAND=$(git for-each-ref --format='%(refname:short)' refs/remotes/origin | grep -v -E "^(origin/HEAD|origin/$DB)$")
  echo "--- branches outside $BASE ---"
  for b in $CAND; do
    N=$(git rev-list --count "$BASE..$b" 2>/dev/null)
    if [ -n "$N" ] && [ "$N" != "0" ]; then echo "$b | unique=$N"; fi
  done
  echo "--- ancestry among those branches (A is-ancestor-of B) ---"
  for a in $CAND; do
    for b in $CAND; do
      [ "$a" = "$b" ] && continue
      if git merge-base --is-ancestor "$a" "$b" 2>/dev/null; then echo "$a  IS-ANCESTOR-OF  $b"; fi
    done
  done
  echo "--- maximal tips (not an ancestor of any other branch) = merge candidates ---"
  for a in $CAND; do
    MAX=yes
    for b in $CAND; do
      [ "$a" = "$b" ] && continue
      git merge-base --is-ancestor "$a" "$b" 2>/dev/null && MAX=no
    done
    if [ "$MAX" = yes ]; then
      N=$(git rev-list --count "$BASE..$a" 2>/dev/null)
      if [ -n "$N" ] && [ "$N" != "0" ]; then echo "TIP: $a | unique=$N | tip_sha=$(sha "$a" | cut -c1-12)"; fi
    fi
  done
}

per_tip() {
  DB=$(git symbolic-ref refs/remotes/origin/HEAD --short 2>/dev/null | sed 's#^origin/##'); [ -n "$DB" ] || DB=main
  BASE="origin/$DB"
  for t in "$@"; do
    echo "## MERGE COST — $t"
    echo "   net_change=$(git diff --shortstat "$BASE"..."$t" 2>/dev/null)"
    echo "   files:"; git diff --name-only "$BASE"..."$t" 2>/dev/null | head -25 | sed 's/^/     /'
    echo "   commits (newest 5):"; git log --oneline -5 --no-decorate "$BASE..$t" 2>/dev/null | sed 's/^/     /'
    echo "   merge_base_with_$DB=$(git merge-base "$BASE" "$t" 2>/dev/null | cut -c1-12)"
  done
}

at_risk() {
  DB=$(git symbolic-ref refs/remotes/origin/HEAD --short 2>/dev/null | sed 's#^origin/##'); [ -n "$DB" ] || DB=main
  for B in $(git for-each-ref --format='%(refname:short)' refs/heads); do
    N=$(git rev-list --count "$B" --not --remotes=origin 2>/dev/null)
    [ -z "$N" ] && continue
    [ "$N" = "0" ] && continue
    echo "## AT-RISK — $B | not_on_any_origin_ref=$N | tip=$(sha "$B" | cut -c1-12)"
    echo "   commits:"; git log --oneline -5 --no-decorate "$B" --not --remotes=origin 2>/dev/null | sed 's/^/     /'
    echo "   would_change_origin/main: $(git diff --shortstat "origin/$DB" "$B" 2>/dev/null)"
    echo "   files: $(git diff --name-only "origin/$DB" "$B" 2>/dev/null | head -10 | tr '\n' ' ')"
    echo "   subject_match_in_origin/main:"
    for c in $(git log --format='%H' "$B" --not --remotes=origin 2>/dev/null | head -5); do
      SUBJ=$(git log -1 --format='%s' "$c")
      if git log "origin/$DB" --format='%s' | grep -qxF "$SUBJ"; then echo "     ALREADY-ON-MAIN-BY-SUBJECT: $SUBJ"; else echo "     ONLY-HERE: $SUBJ"; fi
    done
  done
}

run_all() {
  echo "=== DATE / HOST ==="; date -u; whoami; hostname
  ROOTS="${REPOS:-$(ls -d "$HOME"/academy-* /home/user/academy-* /workspace/academy-* 2>/dev/null | sort -u)}"
  echo "=== REPOS ==="; for r in $ROOTS; do [ -d "$r/.git" ] && echo "$r | git" || echo "$r | NOT GIT"; done
  echo "=== FETCH (only state-touching command) ==="
  for r in $ROOTS; do [ -d "$r/.git" ] || continue; ( cd "$r" && git fetch --all --prune --quiet; echo "$(basename "$r") fetch_rc=$?" ); done
  for r in $ROOTS; do
    [ -d "$r/.git" ] || continue
    ( cd "$r"
      echo; echo "########## $(basename "$r") ##########"
      echo "default=$(git symbolic-ref refs/remotes/origin/HEAD --short 2>/dev/null | sed 's#^origin/##')"
      if [ "$(sha "origin/$DB")" = UNRESOLVED ] 2>/dev/null; then :; fi
      topology
      echo "--- merge cost for maximal tips ---"
      DB=$(git symbolic-ref refs/remotes/origin/HEAD --short 2>/dev/null | sed 's#^origin/##'); [ -n "$DB" ] || DB=main
      TIPS=""
      CAND=$(git for-each-ref --format='%(refname:short)' refs/remotes/origin | grep -v -E "^(origin/HEAD|origin/$DB)$")
      for a in $CAND; do
        MAX=yes
        for b in $CAND; do [ "$a" = "$b" ] && continue; git merge-base --is-ancestor "$a" "$b" 2>/dev/null && MAX=no; done
        [ "$MAX" = yes ] && TIPS="$TIPS $a"
      done
      [ -n "$TIPS" ] && per_tip $TIPS || echo "   (no tips)"
      echo "--- at risk ---"
      at_risk
      echo "--- worktrees ---"; git worktree list | sed 's/^/   /'
      echo "--- stashes (subjects only) ---"; git stash list | sed 's/^/   /'
      echo "--- refs/original (history-rewrite residue) ---"; git for-each-ref refs/original --format='   %(refname) %(objectname:short=12)' || true
      echo "--- dirty tracked changes ---"; git status --porcelain --untracked-files=no | head -20
      echo "--- untracked count / sample ---"; echo "   count=$(git status --porcelain --untracked-files=all | grep -c '^??')"; git status --porcelain --untracked-files=all | grep '^??' | head -8 | sed 's/^/   /'
    )
  done
}

# Production reconciliation for the SHAs the vault records, per repository.
prod_check() {
  printf '%s\n' "$PROD" | while IFS='|' read -r R S; do
    [ -n "$R" ] || continue
    for r in ${REPOS:-$(ls -d "$HOME"/academy-* /home/user/academy-* /workspace/academy-* 2>/dev/null | sort -u)}; do
      [ "$(basename "$r")" = "$R" ] || continue
      ( cd "$r" || exit
        DB=$(git symbolic-ref refs/remotes/origin/HEAD --short 2>/dev/null | sed 's#^origin/##'); [ -n "$DB" ] || DB=main
        echo "## $R production=$S"
        if ! git cat-file -e "$S^{commit}" 2>/dev/null; then echo "   COMMIT NOT PRESENT in this clone (shallow, or different repo)"; exit; fi
        if git merge-base --is-ancestor "$S" "origin/$DB" 2>/dev/null; then echo "   ON origin/$DB: yes"; else echo "   ON origin/$DB: NO — production runs unmerged code"; fi
        echo "   contained_by:"; git branch -a --contains "$S" 2>/dev/null | sed 's/^/     /' | head -12
        echo "   distance origin/$DB..that_sha = $(git rev-list --count "origin/$DB..$S" 2>/dev/null)"
      )
    done
  done
}

run_all
echo
echo "=== PRODUCTION RECONCILIATION (SHAs as recorded in the vault, 15-16 Oct 2026) ==="
PROD="academy-api|3b4c93b
academy-frontend|7421c03
academy-tutor|12cb74f
academy-platform|1d10c56
academy-infra|1f0ddf8"
prod_check
echo "=== COMBINED SUMMARY ==="
echo "repo | main_sha | prod_sha | prod_on_main | merge_candidates | at_risk_branches"

```

**Reading it:**

| Output | Meaning |
|---|---|
| `IS-ANCESTOR-OF` lines | The stack. If `A IS-ANCESTOR-OF B` for every pair except one, the branches are linear and only the last is a real merge candidate |
| `TIP:` lines | The merge candidates. Everything below a tip is already inside it |
| `net_change` / `files` | Exactly what a merge of that tip would land on `origin/main` today |
| `AT-RISK` | A local branch holding commits on no origin ref — the only state in this audit that exists in one place |
| `ALREADY-ON-MAIN-BY-SUBJECT` | **A hint, not a verdict.** Subject matching says a commit with that message exists on `main`; it does not say the content is identical. The `would_change_origin/main` line is the evidence — if it is non-empty, the branch would still change the tree even though its subject matches |
| `refs/original` | History-rewrite residue. If present, any SHA recorded before that rewrite may no longer resolve |
| `worktrees` | Extra checkouts. A stale worktree holds a branch's files on disk and is a common source of "I already merged that" |

---

## Step 3 — Production reconciliation

The vault records these as what runs in production. The SHAs are from the tracker's evidence index (15–16 October 2026). **Update them here if the tracker has moved** — the rule is that this list must match the vault, not that it must match anything else.

```bash
PROD="academy-api|3b4c93b
academy-frontend|7421c03
academy-tutor|12cb74f
academy-platform|1d10c56
academy-infra|1f0ddf8"

echo "repo + production SHA as recorded in the vault (15-16 Oct 2026):"
echo "$PROD" | sed 's/^/  /'
echo
echo "$PROD" | while IFS='|' read -r R S; do
  [ -n "$R" ] || continue
  D=""
  for c in $(ls -d "$HOME"/academy-* /home/user/academy-* /workspace/academy-* 2>/dev/null | sort -u); do
    [ "$(basename "$c")" = "$R" ] && D="$c"
  done
  if [ -z "$D" ]; then echo "## $R — REPO NOT FOUND"; continue; fi
  ( cd "$D" || exit
    DB=$(git symbolic-ref refs/remotes/origin/HEAD --short 2>/dev/null | sed 's#^origin/##'); [ -n "$DB" ] || DB=main
    echo "## $R  production=$S  default=$DB"
    if ! git cat-file -e "$S^{commit}" 2>/dev/null; then
      echo "   COMMIT NOT PRESENT in this clone — shallow clone, or the SHA belongs to another repository"
      exit
    fi
    FULL=$(git rev-parse "$S^{commit}")
    echo "   full_sha=$FULL"
    if git merge-base --is-ancestor "$FULL" "origin/$DB" 2>/dev/null; then
      echo "   on_origin_$DB=YES"
    else
      echo "   on_origin_$DB=NO — production is running code that is not on $DB"
    fi
    echo "   distance_$DB..prod=$(git rev-list --count "origin/$DB..$FULL" 2>/dev/null)"
    echo "   contained_by:"
    git branch -a --contains "$FULL" 2>/dev/null | sed 's/^/     /' | head -12
  )
done
```

**Expect** that at least one production SHA is **not** on `origin/main` and is carried by a feature branch. That is the condition this whole sequence exists to fix, and the `distance` line is the size of the fix.

If a row prints `COMMIT NOT PRESENT`, the clone is shallow or the repository is different from the one the SHA came from. Say so in the bundle; do not substitute a different SHA.

---

## Step 4 — Absence checks

Two things should be absent once the plan is executed. This step records them as they are **now**, so the merge plan has a baseline to beat.

```bash
for r in $(ls -d "$HOME"/academy-* /home/user/academy-* /workspace/academy-* 2>/dev/null | sort -u); do
  [ -d "$r/.git" ] || continue
  ( cd "$r" || exit
    DB=$(git symbolic-ref refs/remotes/origin/HEAD --short 2>/dev/null | sed 's#^origin/##'); [ -n "$DB" ] || DB=main
    echo "##### $(basename "$r")  default=$DB"
    SANE=$(git rev-list --count "origin/$DB..origin/$DB" 2>/dev/null); echo "self_check(should be 0)=$SANE"
    TIPS=""
    CAND=$(git for-each-ref --format='%(refname:short)' refs/remotes/origin | grep -v -E "^(origin/HEAD|origin/$DB)$")
    N_TIPS=0
    for a in $CAND; do
      MAX=yes
      for b in $CAND; do [ "$a" = "$b" ] && continue; git merge-base --is-ancestor "$a" "$b" 2>/dev/null && MAX=no; done
      if [ "$MAX" = yes ]; then N=$(git rev-list --count "origin/$DB..$a"); [ "$N" = "0" ] || { N_TIPS=$((N_TIPS+1)); TIPS="$TIPS $a"; }; fi
    done
    echo "merge_candidates=$N_TIPS  [$TIPS ]"
    if [ "$N_TIPS" -le 1 ]; then echo "ABSENCE 1 — single or no merge candidate: catching main up is one operation"; else echo "ABSENCE 1 — $N_TIPS independent tips: divergent work, needs a decision, not a merge"; fi
    RISK=0
    for B in $(git for-each-ref --format='%(refname:short)' refs/heads); do N=$(git rev-list --count "$B" --not --remotes=origin); [ "$N" = "0" ] || { RISK=$((RISK+1)); }; done
    if [ "$RISK" = 0 ]; then echo "ABSENCE 2 CLEAN — no local branch holds unpushed commits"; else echo "ABSENCE 2 — $RISK local branches hold commits on no origin ref"; fi
  )
done
```

---

## Step 5 — Evidence bundle

```
=== BUNDLE RECON-BR-002 ===
1  ENVIRONMENT   <date -u> · <whoami> · <hostname> · git <version>
2  REPOS         <n> = <paths>   (must be 5)
3  FETCH         per repo: fetch_rc=<0|n>
4  TOPOLOGY      per repo: the IS-ANCESTOR-OF frontier in one line, e.g. "linear: org-frontend < org-dashboard < org-analytics < release < start-here-trim"
5  TIPS          per repo: each maximal tip, unique_commits, tip_sha
6  MERGE COST    per tip: files touched, insertions/deletions, commit count, merge_base
7  PRODUCTION    per repo: prod_sha | on origin/main yes/no | contained_by (branches) | distance from main
8  AT RISK       per repo: branch, unique commits, would_change_origin/main, subjects ONLY-HERE vs ALREADY-ON-MAIN
9  STATE HOLDERS per repo: worktrees (path + branch), stash count, refs/original present, dirty tracked files, untracked count
10 ABSENCE 1     per repo: merge_candidates=<n> and the verdict line
11 ABSENCE 2     per repo: CLEAN or the count of local branches holding unpushed commits
12 DEVIATIONS    <anything this packet did not ask for>
13 NOT EXAMINED  whether the tips build or pass CI; whether production behaviour matches the code; migration state
14 CONTRADICTIONS <where a repo disagrees with the vault's recorded state>
=== END BUNDLE RECON-BR-002 ===
```

**Never include:** a remote URL with a token, any `.env` value, or `git config --list`.

---

## Why this is a separate packet from the merge

The merge plan cannot be written until three things are known, and all three come out of this run: **which tip is the real candidate** (topology), **what each candidate lands** (merge cost), and **which code production is actually running** (reconciliation). Writing the plan first would mean guessing at those, and a merge plan built on a guessed topology is how a stack gets merged out of order and silently drops the middle.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-30 | Initial packet. Follows `AUDIT-BR-001`, which counted the branches but not their relationships. Establishes the ancestry matrix and the maximal tips, the net change each candidate would land on main, the at-risk local branches with subject-versus-content evidence, the state holders a merge can disturb (worktrees, stashes, rewrite residue, dirty trees), and the production reconciliation: for every SHA the vault records as running, whether it is on main and which branch carries it. | masterpod (Strategy & Capital) |
