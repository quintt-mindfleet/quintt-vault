---
title: "AUDIT-BR-001 — branch reconciliation across all five academy repositories"
type: audit
status: living
version: v1.0
last_updated: 2026-10-30
owner: Founder
classification: internal
agent_scope: internal-exclude
repository: academy-api, academy-frontend, academy-platform, academy-tutor, academy-infra
changes_repository: false
estimated_minutes: 15
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/AUDIT-BR-001-branch-reconciliation-v1.0.md"
tags: [audit, read-only, branches, git, opencode]
related:
  - "[[Audit-Packet-Standard-v1.0]]"
  - "[[Audit-Results-2026-10-30-Academy-Repos-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
---

# AUDIT-BR-001 — branch reconciliation, all five repositories

> **This packet changes no branch, no commit and no file. It is READ-ONLY (Rule 1), with one declared exception in Rule 2.**

This runs in an **opencode window that can see all five repositories at once**, so a single paste answers one question across the whole estate:

> **Is `main`, in every repository, the newest true state — and if not, exactly what is sitting outside it?**

## Two different questions, both asked here

The phrase "main is up to date" hides a distinction, and the two halves have different fixes:

1. **Is local `main` the same as `origin/main`?** If not, the checkout is stale and a `git pull` fixes it. Harmless.
2. **Does `origin/main` contain the work that exists on other branches?** If not, real work is stranded. That is the dangerous case, and it is why branches get forgotten.

The packet answers (1) with `SYNC` and `ahead_behind`, and (2) with `in_base` per branch plus a list of commits that exist only outside `origin/main`.

## RULES — read before running anything

1. **READ-ONLY.** No checkout, no switch, no `git merge`, no `git rebase`, no `git reset`, no `git push`, no `git branch -d/-D`, no `git stash pop`, no file edits. If a step appears to need one, stop and report the step.
2. **ONE DECLARED EXCEPTION: `git fetch --all --prune`.** Without it the question cannot be answered — a checkout that has not fetched will report a stale `origin/main` as if it were current, and the whole audit becomes wrong in the direction that matters. Fetch moves no branch, touches no working file, and writes only remote-tracking refs. `--prune` removes remote-tracking refs for branches already deleted on origin, so a deleted branch cannot be reported as live. **Nothing else in this packet touches state.**
3. **NO SECRETS.** Never print a remote URL containing a credential. The commands below redact nothing because they never print URLs — if you add `git remote -v`, pipe it through the redaction shown in Step 1.
4. **VERBATIM OUTPUT.** Print each section as produced. Do not summarise. The `UNRESOLVED` and `n/a` lines are results, not errors.
5. **NO FIXES, NO ADVICE.** Report the state. The instruction to merge, delete or reconcile comes later, as its own packet, after this one is read.
6. **RUN IT ONCE, FOR ALL FIVE REPOS.** The script discovers repository roots itself. If it finds the wrong set, set `REPOS` explicitly, as shown in Step 2.

---

## Step 1 — Where the window is, and what it can see

```bash
date -u; whoami; hostname; pwd
echo "--- candidate repo roots ---"
ls -d "$HOME"/academy-* /home/user/academy-* /workspace/academy-* /workspaces/academy-* 2>/dev/null | sort -u
echo "--- git version ---"
git --version
echo "--- gh available? (names only, no auth dump) ---"
command -v gh >/dev/null 2>&1 && gh --version | head -1 || echo "gh ABSENT — Step 3 will be skipped"
```

**Expect:** five roots, one per repository. If fewer appear, name the paths explicitly in `REPOS` before Step 2 — do not audit a subset and present it as the estate.

---

## Step 2 — The reconciliation, all repositories in one pass

Paste this block once. It fetches, then prints one section per repository.

```bash
sha() { git rev-parse --verify -q "$1" 2>/dev/null || echo UNRESOLVED; }

check_repo() {
  echo "########## REPO: $(basename "$1") ##########"
  echo "--- identity ---"
  echo "path=$(pwd)"
  echo "on_branch=$(git rev-parse --abbrev-ref HEAD 2>/dev/null)"
  echo "head=$(sha HEAD)"
  DB=$(git symbolic-ref refs/remotes/origin/HEAD --short 2>/dev/null | sed 's#^origin/##')
  [ -n "$DB" ] || DB=main
  echo "default_branch=$DB"
  echo "dirty_files=$(git status --porcelain | wc -l | tr -d ' ')"
  echo "stashes=$(git stash list | wc -l | tr -d ' ')"
  echo "worktrees=$(git worktree list | wc -l | tr -d ' ')"

  echo "--- $DB vs origin/$DB ---"
  L=$(sha "$DB"); O=$(sha "origin/$DB")
  RH=$(git ls-remote origin "refs/heads/$DB" 2>/dev/null | cut -f1); [ -n "$RH" ] || RH=UNREADABLE
  echo "local_$DB=$L"
  echo "origin_tracking=$O"
  echo "origin_actual=$RH"
  if [ "$L" = UNRESOLVED ] || [ "$O" = UNRESOLVED ]; then
    echo "SYNC=n/a (local $DB missing)"
    echo "ahead_behind=n/a"
  else
    if [ "$L" = "$O" ]; then echo "SYNC=same"; else echo "SYNC=DIFFERENT"; fi
    echo "ahead_behind=$(git rev-list --left-right --count "$DB...origin/$DB" | tr '\t' ' ')"
  fi
  if [ "$O" = "$RH" ]; then echo "tracking_vs_remote=current"; else echo "tracking_vs_remote=STALE"; fi

  echo "--- all branches ---"
  git for-each-ref --format='%(refname:short)|%(objectname:short=12)|%(committerdate:short)' \
      refs/heads refs/remotes/origin 2>/dev/null \
    | grep -v -E '^(origin/HEAD|HEAD)' | grep -v -E '^origin/origin/' \
    | while IFS='|' read -r B S D; do
        case "$B" in origin/*) BASE="origin/$DB";; *) BASE="$DB";; esac
        if [ "$(sha "$BASE")" = UNRESOLVED ]; then M=n/a; A=n/a
        else
          if git merge-base --is-ancestor "$B" "$BASE" 2>/dev/null; then M=yes; else M=no; fi
          A=$(git rev-list --count "$BASE..$B" 2>/dev/null)
        fi
        echo "$B | $S | $D | in_base=$M | unique_commits=$A"
      done

  echo "--- local branches with commits on no origin ref (AT RISK if any) ---"
  RISK=0
  for B in $(git for-each-ref --format='%(refname:short)' refs/heads); do
    N=$(git rev-list --count "$B" --not --remotes=origin 2>/dev/null)
    if [ -z "$N" ]; then echo "$B | count=UNREADABLE"; RISK=1
    elif [ "$N" != "0" ]; then echo "$B | not_on_any_origin_ref=$N"; RISK=1; fi
  done
  if [ "$RISK" = 0 ]; then echo "NONE — every local branch tip exists on an origin ref"; fi

  echo "--- commits on branches NOT in origin/$DB (what is actually pending) ---"
  git for-each-ref --format='%(refname:short)' refs/remotes/origin | grep -v -E "^(origin/HEAD|origin/$DB)$" | while read -r B; do
    N=$(git rev-list --count "origin/$DB..$B" 2>/dev/null)
    if [ -n "$N" ] && [ "$N" != "0" ]; then
      echo "## $B ($N commits not in origin/$DB)"
      git log --oneline -5 --no-decorate "origin/$DB..$B" 2>/dev/null | sed 's/^/   /'
    fi
  done

  echo "--- local branches already merged into $DB (safe to delete) ---"
  if [ "$(sha "$DB")" = UNRESOLVED ]; then echo "UNRESOLVED — no local $DB"
  else
    M_L=$(git branch --merged "$DB" --format='%(refname:short)' | grep -vx "$DB")
    if [ -z "$M_L" ]; then echo "none"; else echo "$M_L"; fi
  fi
  echo
}

run_all() {
  echo "=== DATE ==="; date -u
  echo "=== HOST ==="; whoami; hostname
  echo "=== REPOS ==="
  ROOTS="${REPOS:-$(ls -d "$HOME"/academy-* /home/user/academy-* /workspace/academy-* 2>/dev/null | sort -u)}"
  if [ -z "$ROOTS" ]; then echo "NO REPO ROOTS FOUND — set REPOS"; return; fi
  for r in $ROOTS; do
    if [ -d "$r/.git" ]; then echo "$r | git repo | will check"; else echo "$r | NOT A GIT REPO | skipped"; fi
  done
  echo "=== FETCH (the only state-touching command) ==="
  for r in $ROOTS; do
    [ -d "$r/.git" ] || continue
    ( cd "$r" && echo "--- $(basename "$r") ---" && git fetch --all --prune --quiet; echo "fetch_rc=$?" )
  done
  echo
  for r in $ROOTS; do
    [ -d "$r/.git" ] || continue
    ( cd "$r" && check_repo "$r" )
  done
  echo "=== COMBINED SUMMARY (fill from the blocks above) ==="
  echo "repo | main_sha | origin_main_sha | sync | branches_total | not_merged | at_risk | deletable"
}

run_all
```

**How to read the four verdict lines per repository:**

| Line | Meaning | What it settles |
|---|---|---|
| `SYNC` | local `main` versus `origin/main` | `same` means the checkout is current; `DIFFERENT` means pull before judging anything |
| `ahead_behind` | `<ahead> <behind>` of local `main` against `origin/main` | `0 0` is current. `0 N` means the checkout is behind and must fetch/pull. `N 0` means local main has commits that were never pushed — that is at-risk work |
| `tracking_vs_remote` | `origin/main` as recorded locally, versus `main` as it actually is on the server | `STALE` here means the fetch did not reach the server or the ref is out of date — treat the whole repo block with suspicion |
| `in_base` per branch | whether the branch tip is an ancestor of `origin/main` | `yes` = merged. `no` = **stranded work**, and `unique_commits` says how much |

**If the discovery misses a repository**, put the paths in `REPOS` before the closing `run_all` line of the same block — the script reads it and skips discovery entirely:

```bash
# Inside the Step 2 block, replace the ROOTS= line with this line, using your real paths:
REPOS="/path/to/academy-api /path/to/academy-frontend /path/to/academy-platform /path/to/academy-tutor /path/to/academy-infra"
```

Either way, **all five must appear in the output**. A block that reports four repositories is not a partial success; it is an incomplete answer that reads like a complete one.

---

## Step 3 — Open pull requests (read-only, tolerant of no auth)

**Expect:** this step to fail harmlessly if `gh` is not authenticated. A failure here is not a finding.

```bash
for r in $(ls -d "$HOME"/academy-* /home/user/academy-* /workspace/academy-* 2>/dev/null | sort -u); do
  [ -d "$r/.git" ] || continue
  echo "##### $(basename "$r")"
  if ! command -v gh >/dev/null 2>&1; then echo "gh ABSENT — skipped"; continue; fi
  ( cd "$r" && gh pr list --state open --limit 30 --json number,title,headRefName,baseRefName,createdAt 2>&1 | head -40 )
done
```

---

## Step 4 — Cross-repository correlation

Several pieces of work span two repositories — an API change and its frontend consumer, a tutor contract and the relay that calls it. A branch merged on one side and not the other is the failure this step exists to catch.

```bash
echo "repo|branch|tip_sha|date"
for r in $(ls -d "$HOME"/academy-* /home/user/academy-* /workspace/academy-* 2>/dev/null | sort -u); do
  [ -d "$r/.git" ] || continue
  ( cd "$r" && git for-each-ref --format="%(refname:short)|%(objectname:short=12)|%(committerdate:short)" refs/remotes/origin 2>/dev/null | grep -v '^origin/HEAD' | sed "s#^#$(basename "$r")|#" )
done
```

**Expect:** the same SHA-pairs to appear twice when a change shipped on both sides. The vault has a recorded case of exactly this risk: B-25 records production running branches that were not on `main` — api PR #7 (`fix/certificate-name-and-title`, `3221a12`), frontend PR #10, platform PR #12 (`feat/items-tier1-reconcile`, `3ac1053`). Frontend #10 has since merged at `a9aa8aa8`. **The other two are the ones to look for.**

---

## Step 5 — The absence checks

Two things should be absent. Both are printed by earlier steps; this step repeats them narrowly so a clean result is unambiguous.

```bash
for r in $(ls -d "$HOME"/academy-* /home/user/academy-* /workspace/academy-* 2>/dev/null | sort -u); do
  [ -d "$r/.git" ] || continue
  ( cd "$r" || exit
    echo "##### $(basename "$r")"
    DB=$(git symbolic-ref refs/remotes/origin/HEAD --short 2>/dev/null | sed 's#^origin/##'); [ -n "$DB" ] || DB=main
    A=$(git rev-list --count "origin/$DB..origin/$DB" 2>/dev/null); echo "self_check(should be 0)=$A"
    STRAY=$(git for-each-ref --format='%(refname:short)' refs/remotes/origin | grep -v -E "^(origin/HEAD|origin/$DB)$" | while read -r B; do N=$(git rev-list --count "origin/$DB..$B"); [ "$N" = "0" ] || echo "$B"; done)
    if [ -z "$STRAY" ]; then echo "ABSENCE 1 CLEAN — no branch carries commits outside origin/$DB"; else echo "ABSENCE 1 — branches outside origin/$DB:"; echo "$STRAY" | sed 's/^/   /'; fi
    RAW=$(for B in $(git for-each-ref --format='%(refname:short)' refs/heads); do N=$(git rev-list --count "$B" --not --remotes=origin 2>/dev/null); [ "$N" = "0" ] || echo "$B"; done)
    if [ -z "$RAW" ]; then echo "ABSENCE 2 CLEAN — no local branch holds unpushed commits"; else echo "ABSENCE 2 — local work exists on no origin ref:"; echo "$RAW" | sed 's/^/   /'; fi
  )
done
```

**Absence 1** is the real answer to "is main current": if it is clean in every repository, nothing is stranded. **Absence 2** catches the worst case — work that exists only on this machine.

---

## Step 6 — Evidence bundle

Fill each line from the output already printed. Five rows, one per repository, then the estate verdict.

```
=== BUNDLE AUDIT-BR-001 ===
1  ENVIRONMENT   <date -u> · <whoami> · <hostname> · git <version> · gh <present|absent>
2  REPOS FOUND   <n> = <paths>   (must be 5; state explicitly if fewer)
3  FETCH         per repo: fetch_rc=<0|n>   (a non-zero rc is a finding, not a failure to hide)
4  SYNC TABLE    repo | local_main | origin_tracking | origin_actual | SYNC | ahead_behind | tracking_vs_remote
5  BRANCHES      per repo: total | merged_into_origin_main | not_merged | names of not_merged
6  PENDING WORK  per repo: each branch not in origin/main, with its unique_commits count and the commit subjects printed
7  AT RISK       per repo: local branches whose commits exist on no origin ref (Absence 2). "NONE" or the list
8  DELETABLE     per repo: local branches already merged into main
9  OPEN PRS      per repo: number, head, base, title — or "gh unavailable"
10 CORRELATION   <pairs that appear in two repositories, or "none observed">
11 ABSENCE 1     per repo: CLEAN, or the list of branches with commits outside origin/main
12 ABSENCE 2     per repo: CLEAN, or the list of local branches holding unpushed commits
13 DEVIATIONS    <anything this packet did not ask for that you noticed>
14 NOT EXAMINED  whether merged code runs in production; deployed release versions; database migration state; CI results
15 CONTRADICTIONS <where a repo disagrees with the vault's recorded state below>
=== END BUNDLE AUDIT-BR-001 ===
```

**Never include:** a remote URL with a token, a `.env` value, a deploy key, or the output of `git config --list`.

### The vault's recorded state, so you can spot drift

Recorded on 15–30 October 2026, from the tracker and the five audit bundles:

| Repo | Recorded production or last-known state |
|---|---|
| academy-api | production **v19 `3b4c93b`**; the audit ran at v11 `d29eec5` |
| academy-tutor | **v12 `12cb74f`** |
| academy-frontend | production **v22**; main at `a9aa8aa8` (PR #10 merged 24 Oct) |
| academy-platform | main **`1d10c56`**; PR #12 `feat/items-tier1-reconcile` at `3ac1053` still draft |
| academy-infra | last known **`1f0ddf8`** (24 September) |

Anything newer than these is expected and is not a contradiction — record it as drift with the date, so the tracker can move forward.

---

## What the vault does with this

A clean result across all five is the precondition for every later build packet: no build work should start on a repository whose `main` is behind, and no merge should produce a `main` that drops what a branch held. Where absence 1 fails, the next packet is a merge plan naming exactly which branch, which commits, and what the merge would collide with. Where absence 2 fails, the first action is a push, not a merge — unpushed work is the only state in this audit that exists in exactly one place.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-30 | Initial packet. Separates the two meanings of "main is up to date" — checkout staleness, which is harmless, and stranded work, which is not — and answers both per repository in one pass across all five. Declares `git fetch --all --prune` as the single state-touching exception and justifies it: an unfetched checkout reports a stale comparison in the one direction that produces false reassurance. Prints `UNRESOLVED` rather than a plausible-looking SHA when a ref does not exist, because a fabricated-SHA output is worse than a missing one. Includes two absence checks: no branch with commits outside `origin/main`, and no local branch holding commits on no origin ref. | masterpod (Strategy & Capital) |
