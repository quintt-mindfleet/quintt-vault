---
title: "RECON-BR-007 — may platform PRs #12 and #9 merge, and what the items validator can actually prove"
type: audit
status: living
version: v1.0
last_updated: 2026-10-30
owner: Founder
classification: internal
agent_scope: internal-exclude
repository: academy-platform
changes_repository: false
estimated_minutes: 25
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/RECON-BR-007-content-authority-pr-12-v1.0.md"
tags: [recon, read-only, content, items, merge-decision]
related:
  - "[[BUILD-CI-006-migration-chain-reproducible-v1.0]]"
  - "[[BUILD-BR-003-reconciliation-sequence-v1.0]]"
  - "[[Branch-Reconciliation-Results-2026-10-30-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
---

# RECON-BR-007 — the items validator passed, and that is not the same as B-31 being closed

The validator was run on `academy-platform`: **150 items across 10 files, 0 rejects, exit 0.** All ten Tier 1 lessons (`WS-T1-S01` … `S10`, 15 items each) pass.

`B-31` says the md5 gate **fails on S09 and S10** until `0098`'s changes are synced into the items `_src`, the Tier 1 S10 item jsonl and the manifest. It did not fail.

Three things have to be true before that contradiction is resolved, and one of them is a problem in the run itself.

## The contradiction that comes first

The same message says **"still pending from before: merging platform PR #13"** — and an earlier message said **platform PR #13 merged.**

Both cannot be true, and the difference changes everything below: if `#13` is unmerged, the `0098` fix lives only on `fix/0083-s10-precondition`, and the validator was run against a tree that `main` does not contain. If `#13` is merged, `main` carries it and the validator was run against something close to what will ship.

**Resolve this before interpreting anything else.** Step 0 does it.

## The finding that survives either outcome

The validator's md5 check is **manifest-based**:

```
validate-items.ts:256
  if (item.lesson_content_md5 !== lesson.md5)   // lesson <- _manifest.json
```

It compares each item's `lesson_content_md5` against **`_manifest.json`'s** recorded md5. It does **not** recompute a hash from `_src`, and it does **not** read the migration chain.

So a green run proves: *items agree with the manifest.*

It does not prove: *the manifest agrees with the lesson content*, and it cannot see *what the migrations set*. `B-31`'s own remedy — "synced into the items `_src`, the Tier 1 S10 item jsonl **and the manifest**" — names three artefacts, and the gate covers one relationship between two of them.

**A green validator therefore cannot answer the question this packet exists for.** That is not a reason to distrust it; it is a reason not to let it stand in for a decision it cannot make.

## RULES

1. **READ-ONLY.** No merge, no branch change, no edit, no deploy.
2. **One step per turn.** Run Step 0, paste, stop.
3. **NO SECRETS.**
4. **VERBATIM.** Redact tokens and remote URLs.
5. **Do not merge `#12` or `#9` on this packet's output alone** — Step 3 produces a decision, not a merge.

---

## Step 0 — Resolve the contradiction, and pin the ref the validator ran against

```bash
cd /path/to/academy-platform
git fetch --all --prune --quiet
echo "=== is platform PR #13 actually merged? ==="
gh pr view 13 --json number,state,mergedAt,mergeCommit,headRefName \
  -q '"#\(.number) state=\(.state) mergedAt=\(.mergedAt // "-") merge=\(.mergeCommit.oid // "-") head=\(.headRefName)"'
echo
echo "=== does origin/main contain the 0098 fix? ==="
echo "main = $(git rev-parse origin/main)"
git log --oneline -3 origin/main
echo "--- 0098 on main: does it still contain the hardcoded id? ---"
git show origin/main:supabase/migrations/0098_t1_wording_reconcile.sql 2>/dev/null | grep -nE "cd0bf5c5|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}" | head -5 || echo "no id literal on main — fix is present"
echo "--- and on the fix branch ---"
git show fix/0083-s10-precondition:supabase/migrations/0098_t1_wording_reconcile.sql 2>/dev/null | grep -nE "cd0bf5c5|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}" | head -5 || echo "no id literal on branch"
```

```bash
cd /path/to/academy-platform
echo "=== which ref was the validator run against? current tree ==="
git rev-parse --abbrev-ref HEAD
git rev-parse HEAD
git status --porcelain | head -10
echo "=== item files present in this tree ==="
ls curriculum/items/ 2>/dev/null | head -20
```

### Interpretation

| `#13` state | The validator run means |
|---|---|
| **MERGED**, and main has no id literal in `0098` | the run is against effective-`main`. B-31's failure did not reproduce. Proceed to Step 1 |
| **OPEN / not merged** | the run was against a tree `main` does not contain. **Everything below is still worth doing, but `B-31` cannot be closed on it** — re-run on `origin/main` after `#13` merges |
| **no id literal on neither main nor branch** | the `0098` fix is somewhere else. Stop and say where |

### Step 0 output

```
PLATFORM_13   = merged <sha> | open | closed-unmerged
REF_RUN_ON    = <branch> @ <sha>
MAIN_0098_FIX = present | absent
B31_REPRODUCE = reproduced (S09/S10 reject) | did not reproduce
```

---

## Step 1 — Is the gate even wired into anything?

A content gate nobody runs automatically explains how S09/S10 could drift unnoticed — the same shape as `N-38` (no CI alerting) and `N-43` (notices discarded).

```bash
cd /path/to/academy-platform
echo "=== is validate-items referenced from CI? ==="
grep -rn "validate-items\|validate:items" .github/ package.json 2>/dev/null || echo "NOT REFERENCED FROM CI OR package.json"
echo
echo "=== what workflows exist ==="
ls .github/workflows/ 2>/dev/null
echo
echo "=== does the manifest carry an md5 per lesson? ==="
python3 - <<'PY'
import json,glob
paths = glob.glob('curriculum/items/**/_manifest.json', recursive=True)
print("manifests:", len(paths))
if paths:
    d = json.load(open(paths[0]))
    print("top-level keys:", list(d)[:10])
PY
```

**Expect** one of: the gate is invoked only by hand (record it as a finding — it means the gate has the same blind spot as everything else on this chain), or it is in a workflow whose scope excludes the items path.

---

## Step 2 — The only question the validator cannot answer: which side owns S09/S10?

`#12` is 56 files. Only some of them matter. `B-31` names S09 and S10, and `0098` is Tier 1 wording — so the decision is confined to the S09/S10 item content and its manifest entries.

```bash
cd /path/to/academy-platform
git fetch --all --prune --quiet
echo "=== what PR #12 changes, by area ==="
git diff --stat origin/main...origin/feat/items-tier1-reconcile | tail -20
echo
echo "=== only the files B-31 names ==="
git diff --name-only origin/main...origin/feat/items-tier1-reconcile \
  | grep -Ei "s09|s10|manifest|_src" || echo "NONE of S09/S10/manifest/_src change in this PR"
echo
echo "=== the S10 item content: does the branch differ from main? ==="
git diff origin/main...origin/feat/items-tier1-reconcile -- '*S10*' 'curriculum/items/*S10*' | head -60
```

**The decisive output is the second block.** Read it for which of these is true:

| Result | Meaning | Consequence |
|---|---|---|
| S09/S10/manifest **do not change** in `#12` | `#12` does not touch the rows `B-31` is about | `B-31` and `#12` are unrelated. `#12` may merge on its own merits; `B-31` stays open and separate |
| they **change**, and the new values match what the chain now produces | `#12` is the sync `B-31` asked for | `#12` **is** the fix. Merging it closes `B-31` |
| they **change**, and the new values differ from the chain | two authorities still disagree | **do not merge.** This is `N-30`'s shape — a second variant, not a reconciliation |

```bash
cd /path/to/academy-platform
echo "=== does the manifest's S10 md5 match the lesson source as it stands on main? ==="
git show origin/main:curriculum/items/_manifest.json 2>/dev/null | python3 -c "
import json,sys
d=json.load(sys.stdin)
rows = d if isinstance(d,list) else d.get('lessons', d)
for r in (rows if isinstance(rows,list) else []):
    if 'S10' in str(r.get('id','')) or 'S10' in str(r.get('lesson_id','')):
        print(r)
" 2>/dev/null || echo "manifest shape differs — print it by hand in the next step"
```

**If the manifest is keyed differently, print the S09/S10 rows verbatim in the bundle.** Do not guess a shape.

---

## Step 3 — The decision, as a table (this packet does not merge)

| Item | Merge when | Why |
|---|---|---|
| **platform `#12`** | Step 0 shows `#13` merged, **and** Step 2 shows S09/S10 either untouched or matching the chain | 56 files of seeded content landing on a chain that only became executable yesterday |
| **platform `#9`** | after `#12`, and only if Step 2's third row did not fire | it moves the same rows; `N-27`'
s "re-check after #12" still holds |
| **neither** | `#13` is unmerged, or two authorities disagree | resolve the authority first; a merge cannot reconcile content it cannot see |

**A merge is not the act that makes production correct.** `B-27`'s ledger is still at `0061`, and the next dispatch applies `0083`, `0086`, `0098` **and roughly 34 more** to production at once (`N-47`). Landing `#12` on top of that means three content changes arrive together, and if production then reads wrong, none of them can be attributed.

---

## Evidence bundle

```
=== BUNDLE RECON-BR-007 ===
0  PLATFORM_13   merged=<sha> | open | closed-unmerged
1  REF_RUN_ON    <branch> @ <sha> · dirty=<n files>
2  MAIN_0098     fix present=<y|n> · id literal on main=<y|n>
3  B31           reproduced=<y|n> · rejects=<n> · what B-31 predicted vs what happened
4  GATE WIRING   in CI=<y|n> · in package.json=<y|n> · how it is invoked=<command>
5  PR12 DIFF     56 files · S09/S10/manifest/_src touched=<y|n> · list
6  AUTHORITY     untouched | matches chain | disagrees  (pick one, with the evidence line)
7  RECOMMEND     merge #12 / hold / merge after X
8  NOT EXAMINED  whether production content is correct (md5 is manifest-only); B-27 ledger
=== END BUNDLE ===
```

## What the green run does and does not buy

It buys: **the items are internally consistent with their manifest, 150/150.** That is worth having and it is more than was known yesterday.

It does not buy: **knowledge that the manifest matches the lessons, or that either matches the migrations.** The gate compares one file to another file; the chain is a third. Yesterday's whole lesson was that a claim about the chain was accepted because it looked checked.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-30 | Initial packet. Written because the items validator returned 150/150 clean against `B-31`'s prediction of failure on S09/S10, the run's ref is ambiguous (a later message says platform `#13` is unmerged while an earlier one said merged), and the validator turns out to be manifest-consistency only — it cannot compare items to `_src` or to the migration chain, so it cannot settle whether `#12` is the sync `B-31` asked for or a second variant of the same content. | masterpod (Strategy & Capital) |
