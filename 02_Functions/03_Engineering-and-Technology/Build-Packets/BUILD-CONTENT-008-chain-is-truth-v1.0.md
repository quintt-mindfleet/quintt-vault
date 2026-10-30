---
title: "BUILD-CONTENT-008 — reconcile the snapshot to the chain, then gate it"
type: sop
status: complete
version: v1.7
last_updated: 2026-10-30
owner: Founder
classification: internal
agent_scope: internal-exclude
repository: academy-platform
changes_repository: true
estimated_minutes: 60
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-CONTENT-008-chain-is-truth-v1.0.md"
tags: [build-packet, content, items, md5, groundedness, opencode]
related:
  - "[[RECON-BR-007-content-authority-pr-12-v1.0]]"
  - "[[BUILD-CI-006-migration-chain-reproducible-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
---

# BUILD-CONTENT-008 — reconcile the snapshot to the chain, then gate it

Step 0 was run. It produced **two stop conditions**, and **overturned this packet's own table**. Decision is **2: reconcile `_src` before adding any assertion.**

## What v1.0 got wrong

v1.0 printed a table comparing `manifest`, `_src`, JSONL and chain-final side by side. **Those values came from different checkouts.** On any single checkout `manifest == _src == JSONL`; they only diverge *between* checkouts:

| Checkout | `_src` / JSONL / manifest | versus chain loader |
|---|---|---|
| **`main`** | all three agree, all 10 T1 at the **production snapshot** | **all 10 differ** |
| **`feat/items-tier1-reconcile` (platform PR #12)** | all three agree, all 10 **at the loader md5** | **all 10 equal** |

So the honest reading is: **the snapshot is internally consistent, and it is stale relative to the chain on `main` — but platform PR #12 is exactly the operation that fixes that.** v1.0 said "10/10 differ" as though it were one tree. It was not. That is the same error class as auditing a branch and calling it a release.

## The corrected picture

Measured on platform `main` at `caac804`:

```
CHAIN_SELF_OK    = yes        25/25 lessons, 375/375 items md5-matching
HEADER           = 10 T1 + 15 T2
SRC_VS_CHAIN     = differs on main · same on platform PR #12
ARTEFACTS
  S09  main 17d701c3  ·  PR #12 017e6533 (loader)  ·  chain final 2f71c2fd (0098)
  S10  main fa0e6b1b  ·  PR #12 576e06d4 (loader)  ·  chain final 37091c3b (0098)
```

**Platform PR #12 is the reconciliation `B-31` asked for** — for Tier 1, at loader level. It moves `_src` from production-snapshot to loader-aligned. It does **not** reach chain-final for S09/S10, because `0098` rewrites those two lessons *after* the loader runs. So `#12` is necessary and not sufficient.

## The second stop condition, which is a content defect not a gate defect

The proposed global assertion **would fail on three approved items.** Their md5 is correct; their `source_quote` is not a literal substring of the lesson text:

| Lesson | Item | Quote | `position()` |
|---|---|---|---|
| `WS-T2-S01` | `b1552ab3…` | `approval_required_authority: # for each: threshold, approver, approval_sla` | 0 |
| `WS-T2-S01` | `d0ca117e…` | `outside_authority: # explicit list, naming the function that owns each decision` | 0 |
| `WS-T2-S06` | `fb0fbe68…` | `MAP 4 \| Risks are prioritised \| \| MAP 5 \| Risks are documented` | 0 |

Read those strings. They are **field names and outline fragments**, not prose from a lesson. Two possibilities, and they are different problems:

- **the item quotes the wrong text** — a real passage supports the same answer, and the citation should point at it (an authoring fix, minutes)
- **the lesson does not teach this at all** — then the item tests something the learner was never shown (a **curriculum gap**, and Strategy's call, not Engineering's)

**Do not relax the assertion to make these pass.** Grounding is the only thing that makes an item an assessment rather than a quiz question from nowhere. Rule 4 did its job: it stopped a migration that would have re-redded the chain — and, separately, it surfaced three items that may be testing untaught content.

## RULES

1. **One step per turn.** Run Step 1, paste, stop.
2. **No deploy**, never dispatch `platform-deploy`. B-27: ledger at `0061`, workflow manual.
3. **No production writes.** All measurement against a chain-built local or CI database.
4. **No new assertion until every exception is either fixed or explicitly recorded.** An exception list that grows silently is worse than no list.
5. **No secrets.**
6. **Stop on conflict** rather than improvising.

### Harness note carried forward

The local chain needs `supabase/ci/auth-stub.sql` applied first — the image ships `auth.uid()` and `auth.email()` but not `auth.jwt()`. With the stub, `init-test-db.ts` applied all **96** migrations including `0098` cleanly. Recorded so the next person does not rediscover it (`N-55`).

---

## Step 1 — Confirm platform PR #12 touches only authoring files, then merge it

`#12` must not carry migrations. If it does, it changes what deploys and the analysis above no longer holds.

```bash
cd /path/to/academy-platform
git fetch --all --prune --quiet
echo "=== does #12 touch the chain? ==="
git diff --name-only origin/main...origin/feat/items-tier1-reconcile | grep -c "^supabase/migrations/" || echo "0 migrations"
echo "--- grouped ---"
git diff --name-only origin/main...origin/feat/items-tier1-reconcile | sed 's|/[^/]*$||' | sort | uniq -c | sort -rn | head -10
echo "=== and confirm the loader alignment it claims ==="
git diff --stat origin/main...origin/feat/items-tier1-reconcile | tail -3
```

**Expect `0 migrations`.** If it carries any, **stop** — that is a different review.

```bash
cd /path/to/academy-platform
gh pr view 12 --json number,state,mergeStateStatus,headRefName \
  -q '"#\(.number) \(.state) \(.mergeStateStatus) \(.headRefName)"'
```

Merge it by hand on GitHub. **No deploy is triggered** — this is authoring data, not a migration.

Then re-run the validator on the merged tree and record the number:

```bash
cd /path/to/academy-platform
git switch main 2>/dev/null; git pull --ff-only 2>/dev/null || true
./node_modules/.bin/tsx curriculum/items/tools/validate-items.ts 2>&1 | tail -5
```

**Expect still-green.** It will be — the validator compares JSONL to manifest, and `#12` moved both together. That is the circularity, not progress. Which is why Step 2 exists.

---

## Step 2 — Regenerate S09 and S10 to chain-final

After `#12`, nine of ten T1 lessons have `_src == loader == chain final`. The two `0098` rewrites do not: chain-final is `2f71c2fd` (S09) and `37091c3b` (S10).

```bash
cd /path/to/academy-platform
git switch -c chore/regenerate-s09-s10-from-chain origin/main
echo "=== what 0098 actually changes, so the regeneration is faithful ==="
sed -n '20,40p' supabase/migrations/0098_t1_wording_reconcile.sql
```

Extract the post-`0098` `learner_content` for S09 and S10 **from the chain-built database**, not by hand-editing:

```sql
-- chain-built database, read-only
select id, md5(learner_content) as md5, length(learner_content) as len
  from public.lessons
 where id in (select id from public.lessons where learner_content is not null)
   and md5(learner_content) in ('2f71c2fddd4504d4df329c70e253151a',
                                '37091c3b9fa24c1e773baf39fcdd72e7');
```

Then update the `_src` entries and the manifest to those two md5s, and **record provenance** while you are in the file:

```json
{
  "_meta": {
    "source": "supabase/migrations chain (0080-0098)",
    "chain_commit": "<sha of platform main after #12 and this commit>",
    "generated": "2026-10-30",
    "note": "Derived from the chain, not from production. Regenerate after any migration that changes lesson text."
  }
}
```

**This is the (b) you asked about — conditional on `(a)` landing first.** Regenerating *after* the global assertion exists means the assertion is what tells you when the snapshot goes stale. Regenerating before gives you a snapshot that is fresh today and undated tomorrow.

---

## Step 3 — Triage the three (rewritten again in v1.3, because the sweep failed)

### The sweep was a bad instrument, and it cost a round trip

v1.2 replaced "triage the three" with "measure all 375 first". That was right in instinct and wrong in execution.

```
approved=375 · min_ratio=1.0 · median=1.0 · under_0.9=0 · perfect=375
```

**Every item scored 1.0 — including the three that are provably ungrounded.** Bag-of-words overlap is trivially satisfied by any long lesson text: every word in `approval_required_authority: # for each: threshold, approver, approval_sla` does appear somewhere in `WS-T2-S01`. The measure cannot separate *concept taught* from *words scattered across a page*.

A measure that returns the same value for known-good and known-bad inputs is not a weak measure, it is **not a measure**. And the tell was available before the run: three labelled negatives existed and the instrument should have been tested against them first. `Self-test every verification harness before reporting` — a standing rule, broken here for the third time this session.

### The question was already answered, by the right instrument

The exact test is `position(source_quote in learner_content) = 0` — a literal substring test. Step 0 ran it over all 375 and found **exactly three failures**. That *was* the sweep. It is discriminative, because contiguity is what grounding means: a quote either appears in the text or it does not.

So the count is not unknown. It is **3 of 375**, and the remaining work is only the triage those three have always needed.

### 3a — RESULT: all three are whitespace, not curriculum

Run 30 Oct. **No curriculum gap.** The concept is taught in both lessons; the quotes were normalised when they were extracted.

| Item | Lesson text (exact) | Quote as stored |
|---|---|---|
| `S01 b1552ab3` | `approval_required_authority:` + **3 spaces** + `#` | 1 space |
| `S01 d0ca117e` | `outside_authority:` + **13 spaces** + `#` | 1 space |
| `S06 fb0fbe68` | row `MAP 4` **newline** row `MAP 5` | the two rows **joined with a pipe pair** |

The lessons carry an aligned outline — a name column padded to a fixed width, then `#`. The extraction collapsed the padding runs and joined line-wrapped rows. **Every one of the three cleared the length floor and the md5 check and failed only contiguity**, which is exactly the class the exact test exists to catch and the overlap sweep could never see.

Locations: the items load from **`0092_t2_items_load_s01_s06.sql`**, not `0096`/`0097` — `0096` loads S10–S12. Lesson text is in `0089_t2_rebuild_b1.sql` (S01) and `0090_t2_rebuild_b2.sql` (S06). So `N-58`'s rule holds — *the loader is the authority, the JSONL is derived* — but the file named there was wrong and is corrected.

### 3b — RESULT: there is no extractor. The normalisation is on the **read** side.

Searched. The lesson→JSONL extractor **does not exist in the repository**; `ba41804` added `_src` and the JSONL directly, with no generator.

What does exist:

| Component | What it does to `source_quote` |
|---|---|
| `scripts/e10/gen_t2_items_loader.py` | copies verbatim — no strip, no join, no replace |
| `scripts/e10/gen_items_loader.py` | copies verbatim |
| `validate-items.ts:91` | **`s.replace(/\s+/g, ' ').trim()`** — collapses every whitespace run to one space, before comparing |

So the finding inverts. **No authoring step damaged the quotes. The gate normalised them away.**

`norm()` is a *comparator*, applied to both sides before comparison. Feed it `outside_authority:` + 13 spaces and it becomes `outside_authority: ` — identical to the lesson after its own normalisation. **That is precisely why the JSONL gate is green on all three raw mismatches**: the whitespace they fail on is the whitespace `norm()` deletes.

Two consequences, and the second is the one that matters:

1. **Patching is correct.** No writer to fix. Patch the two JSONL files and `0092`.
2. **The JSONL gate can never catch this class.** Any whitespace-only grounding defect is invisible to it by construction — indefinitely, and silently. The chain's exact `position()` test is the only instrument that sees it. **This is `N-60`, rewritten: the defect is a lossy comparator, not a lossy generator.**

**Do not "fix" this by making the validator exact on its own.** `norm()` is doing something useful — it absorbs legitimately insignificant whitespace. The defect is that it absorbs *significant* whitespace too, and gives no signal when it does. Step 5 addresses that with a two-tier check: normalised for tolerance, **exact for grounding**, and an explicit report when the two disagree.

### 3b-bis — Regeneration path, and why we are not using it

`gen_t2_items_loader.py` reads `ITEMS_DIR = 'academy-platform-items/curriculum/items/tier2'` — the **worktree**, not the main checkout. Regenerating `0092` therefore means patching the worktree JSONL and running from the parent directory.

**Patch `0092` and the main-checkout JSONL directly instead.** Same value, one fewer moving part, and it keeps the change reviewable as a diff of three strings rather than a regenerated file.

---

### 3c — Verdict

```
BINDING COUNT   3 of 375 (exact substring test — discriminative)
b1552ab3        S01  -> MISQUOTED (whitespace: 3 spaces -> 1)
d0ca117e        S01  -> MISQUOTED (whitespace: 13 spaces -> 1)
fb0fbe68        S06  -> MISQUOTED (line-join: newline -> pipe pair)
0099 SHAPE      HARD ASSERTION — zero exceptions
EXTRACTOR       found | not found (see 3b)
```

**No exceptions are needed.** That is the goal state, and it means `0099` can assert over every lesson with no carve-outs — the first time this content has ever been checked as a whole.

---

## Step 4 — Apply the three quotes, then assert with no exceptions

### 4a — The exact strings, verified

Each was confirmed to occur literally in `_src`. Use them verbatim — the spacing is the content.

| Target | Length |
|---|---|
| `approval_required_authority:` + **3 spaces** + `# for each: threshold, approver, approval_sla` | 76 |
| `outside_authority:` + **13 spaces** + `# explicit list, naming the function that owns each decision` | 91 |
| row `MAP 4` + **newline** + row `MAP 5` | 66 |

**Do not substitute the `MAP 5` row alone** — 33 characters, below the validator's 40-char floor. The two-row quote is the shortest literal that clears it, which is why the original spanned both rows.

```bash
cd /path/to/academy-platform
git switch -c fix/t2-ungrounded-quotes origin/main
echo "=== where each quote lives: loader and snapshot ==="
grep -n "approval_required_authority\|outside_authority" supabase/migrations/0092_t2_items_load_s01_s06.sql | head -5
grep -n "MAP 4" supabase/migrations/0092_t2_items_load_s01_s06.sql | head -5
grep -n "approval_required_authority\|outside_authority" curriculum/items/tier2/WS-T2-S01.jsonl | head -5
grep -n "MAP 4" curriculum/items/tier2/WS-T2-S06.jsonl | head -5
```

Copy the passage out of the lesson **mechanically**, rather than retyping spaces — a mistyped run of 13 spaces is the same defect again:

```bash
cd /path/to/academy-platform
echo "=== extract the exact line from the lesson source, do not retype it ==="
grep -n "outside_authority:" supabase/migrations/0089_t2_rebuild_b1.sql | head -2
echo "--- and the MAP rows from the S06 lesson ---"
grep -n "MAP 4\|MAP 5" supabase/migrations/0090_t2_rebuild_b2.sql | head -4
```

**If the lesson text sits inside a dollar-quoted block or a JSON payload, print it with `sed -n '<n>p' … | cat -A` first** so the space runs are visible before you copy them.

**Both files must carry the same value.** Editing `0092` alone leaves the JSONL claiming the old quote; editing the JSONL alone changes nothing the chain will ever run.

### 4b — Verify by rebuilding the chain, not by reading the diff

```bash
cd /path/to/academy-platform
echo "=== rebuild locally (auth-stub first, per N-55) ==="
echo "apply supabase/ci/auth-stub.sql, then run init-test-db.ts"
echo "the run must print: applied 0092_t2_items_load_s01_s06.sql"
```

Then re-run the exact test — the one that found the three:

```bash
cd /path/to/academy-platform
cat > /tmp/binding-exact.sql <<'SQL'
select count(*) as bad
from public.assessment_items i
join public.lessons l on l.id = i.lesson_id
where i.status = 'approved'
  and (i.lesson_content_md5 is distinct from md5(l.learner_content)
       or position(i.source_quote in l.learner_content) = 0);
SQL
echo "run /tmp/binding-exact.sql against the rebuilt db; expect bad = 0"
```

**Expect `bad = 0`.** It was 3 before.

### 4b-bis — Confirm the JSONL and the loader agree

Patching two places by hand creates the exact divergence this packet is about. The chain reads `0092`; the gate reads the JSONL. Check they match **by value**, not by eye:

```bash
cd /path/to/academy-platform
echo "=== the three quotes as they now stand in the JSONL ==="
python3 - "$PWD" <<'PYEOF'
import json, os, sys
root = sys.argv[1]
for f in ['curriculum/items/tier2/WS-T2-S01.jsonl',
          'curriculum/items/tier2/WS-T2-S06.jsonl']:
    path = os.path.join(root, f)
    if not os.path.exists(path):
        print('missing', path); continue
    for line in open(path):
        i = json.loads(line)
        q = i.get('source_quote') or ''
        for pre in ('approval_required_authority:', 'outside_authority:', 'MAP 4'):
            if q.startswith(pre):
                print(os.path.basename(f), pre,
                      'spaces=', q.count(' '), 'newlines=', q.count('\n'), 'len=', len(q))
PYEOF
echo "--- and the same three in the loader, with whitespace made visible ---"
grep -o 'approval_required_authority:[^#]*#' supabase/migrations/0092_t2_items_load_s01_s06.sql | head -1 | cat -A | cut -c1-70
grep -o 'outside_authority:[^#]*#' supabase/migrations/0092_t2_items_load_s01_s06.sql | head -1 | cat -A | cut -c1-70
```

**The space counts must be identical in both places** — 3, 13, and a newline for the MAP pair. If they differ, one side was patched and the other was not, and the chain and the gate now hold different values for the same item.

### 4c — `0099`, hard assertion, no exceptions

```bash
cd /path/to/academy-platform
git switch -c chore/0099-global-item-binding origin/main
ls supabase/migrations/ | tail -3
```

```sql
-- Every approved item must be bound to its lesson's current text and must
-- quote it. 0080-0087 assert this at insert; 0098 asserts it for S09/S10;
-- nothing asserts the whole set after all rewrites.
-- Measured 30 Oct: 375 items over 25 lessons, md5 all matching, 3 items
-- failing only contiguity (WS-T2-S01 x2, WS-T2-S06 x1) -- all three were
-- whitespace normalised during quote extraction and are fixed in the same
-- change. No exceptions remain. Tracker N-51, N-53, N-59, N-60.
do $$
declare
  bad_items     int;
  empty_lessons int;
  total_lessons int;
begin
  select count(*) into total_lessons from public.lessons;

  select count(*) into bad_items
    from public.assessment_items i
    join public.lessons l on l.id = i.lesson_id
   where i.status = 'approved'
     and (i.lesson_content_md5 is distinct from md5(l.learner_content)
          or position(i.source_quote in l.learner_content) = 0);

  select count(distinct l.id) into empty_lessons
    from public.lessons l
    left join public.assessment_items i
      on i.lesson_id = l.id and i.status = 'approved'
   where i.id is null;

  if bad_items > 0 or empty_lessons > 0 then
    raise exception 'item binding failed: % approved items unbound or unquoted, % lessons with no approved items',
      bad_items, empty_lessons;
  end if;

  raise notice 'item binding OK: % lessons, all approved items bound and quoted', total_lessons;
end $$;
```

**No `not in (...)` carve-out.** If you find yourself adding one, the fix in 4a did not take.

Then prove it before pushing — a failing `0099` re-reds api CI:

```bash
cd /path/to/academy-platform
echo "rebuild with 0099 present; expect the NOTICE and a clean apply"
```

---

## Step 4d — Landing order, and the check that was wrong

`0099` refuses to build against a `main` that still holds the collapsed quotes — correctly. Two authoring branches have to reach `main` first: the quote fix (`fix/t2-ungrounded-quotes`, `8286853`) and the S09/S10 regeneration (platform PR #14).

### The check this packet got wrong (v1.6)

Step 1 used:

```bash
BRANCH="origin/feat/items-tier1-reconcile"   # or any branch under test
git diff --name-only "origin/main...$BRANCH" | grep -c "^supabase/migrations/"
```

and treated `0` as "carries no migrations". **That conflates two different things:**

- **adding** a migration — a new file in `supabase/migrations/` — which changes the chain length and what deploys
- **editing** an existing migration — which changes neither, but does change what the chain produces

The quote fix **edits** `0092`. Counted by that check it prints `1`, and the instruction "both must print 0" then blocks a change the packet itself prescribed. The check was imported from Step 1's context (where PR #12 genuinely added nothing) and reused without asking whether the question was the same.

**The right check asks for the change type, not the directory:**

```bash
cd /path/to/academy-platform
git fetch --all --prune --quiet
for b in fix/t2-ungrounded-quotes chore/regenerate-s09-s10-from-chain; do
  echo "=== $b"
  git diff --name-status "origin/main...origin/$b" -- supabase/migrations/ || echo "  no migration changes"
done
```

- `A` — **added**. This changes the chain. Requires the fix-site gate: is the file released? If added after `0061` it is unreleased, so it is ordinary work; if it renumbers or reorders released files, stop.
- `M` — **modified**. Changes what the chain produces without changing its length. Safe **only if the file is unreleased.**
- nothing — authoring data only.

**The real gate is not "does it touch `supabase/migrations/`". It is "is the file it touches already applied in production."** `B-27` puts the ledger at `0061`; `0092` is far above it, so editing `0092` is the same class of act as editing `0083` was in `BUILD-CI-005` — ordinary work on unreleased code.

That is exactly what Step 4a prescribed: *"Both files must carry the same value"* — the loader **and** the JSONL. A JSONL-only split would have left the chain holding the old quotes and `0099` unreachable.

### 4d-0 — Verify a PR is mergeable for the right reason

```bash
cd /path/to/academy-platform
gh pr list --state open --json number,title,headRefName,mergeStateStatus,statusCheckRollup \
  -q '.[] | "#\(.number) \(.mergeStateStatus) \(.headRefName) — \(.title)"'
```

`UNSTABLE` with a **pending** check is not a failure; wait for it to finish. `UNSTABLE` with a **failing** check is. Read `statusCheckRollup`, do not infer from the word.

```bash
cd /path/to/academy-platform
gh pr checks 15 2>&1 | head -10
```

Merge only on green or on a recorded, explicit exception. Never on a pending check.

---

## Step 5 — Repair the validator so it can fail (rewritten in v1.5)

`validate-items.ts:91` is `s.replace(/\s+/g, ' ').trim()`, applied to both sides of every comparison. It is why the gate is green on all three raw mismatches. It absorbs legitimately insignificant whitespace, and **significant whitespace too, with no signal**.

The fix is not "make it exact". An exact-only comparator would be brittle in the other direction and would report these three as content errors rather than formatting ones. **Two tiers, and the disagreement between them is the signal:**

| Tier | Comparison | On failure |
|---|---|---|
| **Tolerant** | normalised, as today | existing reject behaviour — unchanged |
| **Strict** | byte-exact `includes()` of `source_quote` in the lesson `_src` | **report, not reject** — a count and a list |

A strict failure with a tolerant pass is **exactly the whitespace class**: format drift, authoring noise, fixable in a minute. A strict failure *and* a tolerant failure is a real content mismatch. Splitting them means the tool says which.

```bash
cd /path/to/academy-platform
git switch -c fix/validator-two-tier-contiguity origin/main
sed -n '85,95p' curriculum/items/tools/validate-items.ts
sed -n '250,270p' curriculum/items/tools/validate-items.ts
```

```ts
// norm() is a comparator, and it is lossy: it collapses whitespace runs on
// both sides, so a quote that differs from its lesson only in spacing passes
// silently. Three Tier 2 items shipped that way (WS-T2-S01 x2, WS-T2-S06 x1)
// and were found only by the chain's exact position() assertion.
// Keep norm() for tolerance; add an exact test whose failures are REPORTED
// rather than rejected, because "differs only in whitespace" is a different
// problem from "differs in content" and the author needs to know which.
```

Three changes:

1. **manifest provenance** — Step 2 added `_meta`; confirm it is there and dated.
2. **strict contiguity, reported** — exact `lessonText.includes(item.source_quote)` against `_src`, counted and listed **separately from rejects**. A strict count above zero must **not** fail the build on day one: it prints and exits 0, so the number is visible without the build going red while it is worked down. Once it reaches zero, flip it to a hard failure in a later change and say so in the commit.
3. **keep the manifest comparison** as a secondary consistency check — it still catches JSONL/manifest drift within a checkout.

Also widen the default scan to `tier2/*.jsonl` (`N-57`), or the strict tier never sees the tier that produced all three failures.

```bash
cd /path/to/academy-platform
echo "=== after the change: what is the strict count on the merged tree? ==="
./node_modules/.bin/tsx curriculum/items/tools/validate-items.ts 2>&1 | tail -12
```

---

## Step 6 — Then platform PR #9

Only after `#12` merged, S09/S10 regenerated, and `0099` green. It moves the same seeded rows, so it is last by construction.

---

## Sequencing, and why it is this order

1. **`#12`** → T1 `_src` reaches loader parity *(merges: authoring files only)*
2. **S09/S10 regeneration** → T1 reaches chain-final parity
3. **three-item triage** → decides hard vs transitioning assertion
4. **`0099`** → the chain asserts grounding over every lesson
5. **validator repair** → the items gate stops being circular
6. **`#9`** → last, moves the same rows

`B-27`'s ledger is still at `0061`; the next dispatch applies `0083`, `0086`, `0098`, `0099` and ~34 more to production at once (`N-47`). Every content change merged before that dispatch arrives together and becomes unattributable — which is why these stay separate commits, not one.

---

## Evidence bundle

```
=== BUNDLE BUILD-CONTENT-008 ===
0  MAIN        <sha> · chain self-check=<y|n> · lessons=<n> items=<n>
1  PR12 SCOPE  migrations=<n must be 0> · merged=<y|n>
2  REGEN       S09=<md5> S10=<md5> · provenance added=<y|n> · validator still green=<y|n>
3  TRIAGE      item -> words_found/words_total -> fixed|escalated
4  0099        added=<y|n> · exceptions=<n> · passes on fresh chain=<y|n> · notice=<verbatim>
5  VALIDATOR   checks src-vs-chain=<y|n> · loader md5s extracted=<y|n>
6  PR9         merged=<y|n>
7  NOT DONE    no deploy · no production write
8  DEVIATIONS  <anything else>
=== END BUNDLE ===
```

## What completion means

The items tree stops being a snapshot of production and becomes a **derived artefact of the chain**, with provenance that shows its age. The chain asserts grounding across all 25 lessons rather than the two that were audited by hand. The items validator checks a relationship that can fail.

It does **not** mean production content is correct. `B-27`'s ledger is still at `0061`; production's rows carry md5s the chain cannot generate (`N-44`). This packet makes the **repository** honest about its own content. What production holds remains a separate question — and the 3 ungrounded items, if they turn out to be curriculum gaps, are a **teaching** defect rather than an engineering one.

## Outcome

**Complete, 30 Oct.** The chain asserts its own content, and the items tree derives from it.

| Step | Result |
|---|---|
| 1 | platform PR #12 merged `5beabcd` — 0 migrations, T1 `_src` to loader parity |
| 2 | S09/S10 regenerated to chain-final, `_meta` provenance (`92b33b0`) |
| 3 | three ungrounded items diagnosed as **whitespace**, not curriculum |
| 4a | three quotes restored in the loader **and** the JSONL (`8286853`) |
| 4b | chain rebuilt from zero — `bad = 0`, was 3 |
| 4d | quote fix and S09/S10 regen merged (`80c69e5`, `1c96ab5`) |
| 4c | `0099_global_item_binding.sql` merged `8f16ce8` — PR #16 |
| — | fresh chain **97 migrations**, `bad_items = 0`, `empty_lessons = 0`, `total_lessons = 25` |

`0099` carries **no exceptions**. It is the first assertion covering Tier 2, and all three failures were in Tier 2.

### What is not done, and should not be read as done

1. **The JSONL validator is still circular** (`N-60`). It compares the snapshot to the manifest and normalises whitespace on both sides, so it cannot detect this class on its own. The chain can. Step 5 of this packet is the repair, and it is still owed.
2. **The notice gap is wider than recorded** (`N-43`): the platform's local rebuild discards NOTICEs too. `0099`'s success message was invisible until the DO block was re-run through `psql`. Both chains narrate into a void.
3. **Production is unchanged.** B-27's ledger is still at `0061`; a deploy would apply ~37 migrations including `0099` at once (`N-47`).

### The lesson, in one line

Every defect in this packet came from **a claim nobody had executed**: the gate that agreed with its own snapshot, the assertion that was never written, the invariant stated in a comment. The chain is the only artefact here that fails when it is wrong.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.7 | 2026-10-30 | **Complete.** `0099` merged `8f16ce8` (PR #16): chain 97 migrations, item binding asserted over 25 lessons, no exceptions, `bad_items=0`. Adds an Outcome section recording what done means and the three things it does not: the JSONL validator is still circular, the notice gap covers both repositories, production is unchanged. |
| v1.6 | 2026-10-30 | Adds Step 4d. The landing-order check from Step 1 (`grep -c "^supabase/migrations/"`) was reused for the quote fix and produced the wrong verdict: it counts an **edit** to an unreleased migration the same as **adding** one. The quote fix edits `0092`, which Step 4a prescribed — the loader is the authority, so a JSONL-only change leaves the chain holding the old quotes and `0099` unreachable. The gate is not "touches migrations" but "is the touched file already applied in production" (B-27: ledger at `0061`). Also records that `UNSTABLE` with a pending check is not a failure. |
| v1.5 | 2026-10-30 | Step 3b run: **the extractor does not exist** — `ba41804` added `_src` and the JSONL with no generator, and both loader compilers copy `source_quote` verbatim. The normalisation is `validate-items.ts:91` `norm()`, a **read-side comparator**, which is exactly why the JSONL gate is green on all three raw mismatches. `N-60` rewritten: a lossy comparator, not a lossy generator. Patching is therefore correct, and Step 5 replaces "make it exact" with a two-tier check — normalised for tolerance, exact for grounding. |
| v1.4 | 2026-10-30 | Step 3 run: **all three are whitespace, not a curriculum gap.** S01 quotes collapse 3 and 13 spaces to 1; S06 joins two wrapped table rows. So `0099` can be a **hard assertion with zero exceptions.** Adds the systemic finding: a normalisation step in the quote extractor is lossy, so hand-fixing three strings will be re-broken at the next authoring pass; Step 3b locates it. Corrects `N-58` file: the items load from `0092`, not `0096`/`0097`. |
| v1.3 | 2026-10-30 | The v1.2 sweep was run and **failed as an instrument**: bag-of-words overlap scored 1.0 for all 375 items including the three provably ungrounded ones, because any long lesson shares the vocabulary. A measure that returns the same value for known-good and known-bad inputs is not a measure, and three labelled negatives were available to test it against beforehand. The exact substring test had already answered the question in Step 0: **3 of 375.** Step 3 reverts to triage, adds the rule that a Tier 2 quote fix must land in loaders `0096`/`0097` (the JSONL is derived), and requires reading the supporting passage rather than scoring. |
| v1.2 | 2026-10-30 | Steps 1-2 done (platform #12 merged `5beabcd`; S09/S10 regenerated to chain-final with `_meta` provenance). **Step 3 rewritten**: three known failures are a query result, not a measurement, and two of them sit in Tier 2 which no gate covers. Adds a full binding sweep whose output decides whether `0099` is a hard assertion or a report-then-gate. |
| v1.1 | 2026-10-30 | Step 0 run: **decision 2, do not add the assertion yet.** Overturns v1.0's own table — it compared artefacts across checkouts, so "10/10 differ" described two trees, not one. Corrected: `manifest == _src == JSONL` on any checkout; `main` is at the production snapshot, platform PR `#12` is at the loader md5, so `#12` **is** the Tier 1 reconciliation B-31 asked for. Second stop: the global assertion fails on three approved T2 items whose `source_quote` is a field name or outline fragment, not lesson prose — a grounding defect, possibly a curriculum gap. Steps rewritten: merge `#12`, regenerate S09/S10 to chain-final, triage the three items, then add `0099`. Harness note: local chain needs `supabase/ci/auth-stub.sql` for `auth.jwt()`. | masterpod (Strategy & Capital) |
| v1.0 | 2026-10-30 | Initial packet. Written after the md5 measurement showed the manifest is a frozen production snapshot and the validator compares JSONL to it. Promoted the chain's per-loader assertions to a global gate. Superseded by its own Step 0. | masterpod (Strategy & Capital) |
