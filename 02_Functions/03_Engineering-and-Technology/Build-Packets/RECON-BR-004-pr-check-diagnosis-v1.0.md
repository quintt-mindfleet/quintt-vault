---
title: "RECON-BR-004 — why api PR #8 is blocked, and where PRs #9–#11 came from"
type: audit
status: living
version: v1.0
last_updated: 2026-10-30
owner: Founder
classification: internal
agent_scope: internal-exclude
repository: academy-api, academy-frontend
changes_repository: false
estimated_minutes: 10
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/RECON-BR-004-pr-check-diagnosis-v1.0.md"
tags: [recon, read-only, github, ci, findings]
related:
  - "[[BUILD-BR-003-reconciliation-sequence-v1.0]]"
  - "[[Recon-BR-002-Results-2026-10-30-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
---

# RECON-BR-004 — api PR #8 is blocked, and three PRs nobody asked for

> **READ-ONLY (Rule 1).** No merge, no close, no re-run, no comment, no branch change.

Two things happened that `BUILD-BR-003` did not predict:

1. **api PR #8 carries a failing status check** (`0/1`). The packet's stop gate covers `dry_merge` conflicts, not a red CI check, so it did not catch this — and our local run passed 325/325. The merge cannot proceed under build discipline until this is explained.
2. **Three new pull requests appeared in api within six minutes of the Step 1 pushes** — `#9` "C2-R2: start cooldown & daily cap…", `#10` "Merge remote-tracking branch 'origin/main' into hotfix/d2-version-stamp", `#11` "Merge branch 'main' into hotfix/a2-tutor-closed". Those titles are the **commit subjects** of exactly the three at-risk branches that Step 1 pushed. Step 1 runs `git push -u` and nothing else; it never calls `gh pr create`. Either an agent did more than the packet asked, or something else opened them.

Both need facts, not theories.

## RULES

1. **READ-ONLY.** No merge, close, edit, comment, approve, re-run, workflow dispatch, or branch change. `gh pr checks`, `gh pr view`, `gh run view` only.
2. **NO SECRETS.** No tokens, no remote URLs with credentials, no `.env`.
3. **VERBATIM.** Paste raw output. Redact any token that appears.
4. **DO NOT FIX.** A red check is diagnosed here, not repaired.
5. **ONE PASS, BOTH REPOS.**

---

## Step 1 — PR inventory: who opened what, and when

```bash
for r in /path/to/academy-api /path/to/academy-frontend; do
  echo "########## $(basename "$r")"
  ( cd "$r" || exit
    gh pr list --state all --limit 30 \
      --json number,title,headRefName,baseRefName,author,createdAt,isDraft,mergeStateStatus,state \
      -q '.[] | "\(.number) | \(.state) | \(.mergeStateStatus) | draft=\(.isDraft) | \(.headRefName) -> \(.baseRefName) | by \(.author.login) | \(.createdAt) | \(.title)"'
  )
done
```

**Expect:** `#8` by the account that ran the packet, and `#9`/`#10`/`#11` with an author and a timestamp. **The author and the timestamp are the answer to "who opened them"** — if they were created by the agent account in the same minute as the push, an agent did more than the packet specified; if they were created by you, it was manual.

---

## Step 2 — What check is failing on #8

```bash
cd /path/to/academy-api
echo "--- rollup ---"
gh pr view 8 --json number,title,headRefName,mergeStateStatus,statusCheckRollup \
  -q '"PR \(.number) \(.mergeStateStatus)\n" + (.statusCheckRollup[]? | "  \(.name // .context) | status=\(.status // "-") | conclusion=\(.conclusion // .state) | \(.detailsUrl // .targetUrl // "")")'
echo "--- checks (human view) ---"
gh pr checks 8 2>&1 | head -20
```

**Expect:** one check, failing, with a name that says what it tests. If the name is a workflow job, Step 3 gets its log.

---

## Step 3 — The failing log

```bash
cd /path/to/academy-api
gh pr checks 8 --json name,state,link 2>/dev/null | head -20
echo "--- recent runs on this branch ---"
gh run list --branch chore/reconcile-main-to-production --limit 5 2>&1 | head -10
echo "--- replace <RUN_ID> from the line above ---"
# gh run view <RUN_ID> --log-failed 2>&1 | tail -60
```

Paste the `run list` first. Then run the `run view --log-failed` with the real ID and paste the last 60 lines.

**Read the failure for its class** — the bundle needs one of these:

| Class | Signature |
|---|---|
| **Missing secret or config** | "context access might be invalid", empty env var, `secrets.X` unset |
| **Missing service** | connection refused, no database, `ECONNREFUSED` |
| **Genuine test failure** | an assertion, a failing test name |
| **Workflow does not run on this branch** | no run at all, and the red mark is a required-check placeholder |
| **Pre-existing breakage** | see Step 4 |

---

## Step 4 — Is the failure ours, or pre-existing?

This decides everything: if CI was already red before our branch, #8 is not the cause and the fix belongs somewhere else.

```bash
cd /path/to/academy-api
echo "--- main's last runs ---"
gh run list --branch main --limit 8 2>&1 | head -12
echo "--- PR #7 (2 weeks old, unrelated) ---"
gh pr checks 7 2>&1 | head -10
echo "--- any other open PR with the same red ---"
gh pr list --state open --json number,statusCheckRollup -q '.[] | "\(.number): " + ([.statusCheckRollup[]? | "\(.name // .context)=\(.conclusion // .state)"] | join(", "))'
```

**Expect one of two answers:**

- **main is green, PR #7 is green, only #8 is red** → the failure is caused by our merge. Stop and report; do not fix in this packet.
- **main is red, or #7 is red the same way** → the failure predates us. #8 is not at fault, and the merge decision becomes: wait for the repo's CI to be fixed, or merge with a recorded, explicit exception. **This packet does not decide that.**

---

## Step 5 — Confirm frontend actually merged

```bash
cd /path/to/academy-frontend
gh pr view 11 --json number,state,mergedAt,mergeCommit,headRefName,baseRefName \
  -q '"#\(.number) state=\(.state) mergedAt=\(.mergedAt // "-") merge=\(.mergeCommit.oid // "-") head=\(.headRefName) -> \(.baseRefName)"'
echo "--- main now ---"
git fetch --all --prune --quiet
git rev-parse origin/main
git log --oneline -3 origin/main
echo "prod_on_main=$(git merge-base --is-ancestor 7421c03 origin/main && echo yes || echo no)"
echo "cert_fix_on_main=$(git merge-base --is-ancestor 531a645 origin/main && echo yes || echo no)"
```

**Expect** `state=MERGED`, and **both** of the last two lines `yes`. If `cert_fix_on_main=no`, the merge dropped the certificate fix and that is a critical finding.

---

## Step 6 — Evidence bundle

```
=== BUNDLE RECON-BR-004 ===
1  ENVIRONMENT   <date -u> · whoami · hostname
2  PR INVENTORY  per repo: number | state | mergeStateStatus | draft | head->base | author | createdAt
3  ORIGIN Q      #9/#10/#11: author=<login> createdAt=<ts> — created by <agent|human|unknown>, evidence=<what>
4  CHECK #8      name=< > status=< > conclusion=< > url=< >
5  FAILURE CLASS <missing-secret|missing-service|test-failure|does-not-run|pre-existing>
6  FAILED LOG    <the last lines, verbatim>
7  IS IT OURS    main green? <y|n> · PR #7 green? <y|n> · verdict: <caused by our merge | pre-existing>
8  FRONTEND #11  state=< > mergedAt=< > mergeCommit=< >
9  FRONTEND MAIN prod_on_main=<y|n> cert_fix_on_main=<y|n>
10 DEVIATIONS    <anything else that changed>
11 NOT EXAMINED  whether the fix works; production behaviour; deploy state
=== END BUNDLE RECON-BR-004 ===
```

---

## What each outcome means for the sequence

| Outcome | Consequence |
|---|---|
| #8 red and **main green** | The merge itself breaks CI. Do not merge. The 47 files need a real review rather than a mechanical one |
| #8 red and **main also red** | Pre-existing. #8 is held by the repository's state, not by its content. Decide separately: fix CI first, or record an exception |
| #9/#10/#11 opened by an **agent** | The packet was executed with actions beyond its text. That is the more important finding of the two — the packet's value depends on it doing exactly what it says |
| Frontend #11 merged with both ancestors | Step 5 may run for frontend now; api waits |

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-30 | Initial packet. Written because `BUILD-BR-003` Step 2 reported a clean merge and a green local suite while GitHub showed `0/1` on the PR, and because three unrequested pull requests appeared within minutes of the Step 1 pushes. Diagnoses the check, classifies the failure, establishes whether it predates the branch, identifies who opened the extra PRs, and confirms the frontend merge retained both ancestors. | masterpod (Strategy & Capital) |
