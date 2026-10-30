---
title: "BUILD-CONTENT-008 — reconcile the snapshot to the chain, then gate it"
type: sop
status: living
version: v1.2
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

## Step 3 — Size the problem first, then triage (rewritten in v1.2)

Three items failed the assertion. **But those three are the ones a hand-written query happened to find** — nothing has ever measured the other 372.

And the surface matters: **two of the three are Tier 2**, and Tier 2 has no gate at all (`N-57`). This PR added 225 Tier 2 items as new files; the validator's default scan is still `tier1/*.jsonl`. So fixing three items and declaring the content grounded would be reassurance built on a query, not on a check.

**So: measure the whole set before deciding what `0099` should assert.** Two possible worlds, and they lead to different migrations:

| If the sweep finds… | `0099` should be… |
|---|---|
| 3 failures out of 375 | a **hard assertion** after the three are fixed |
| dozens across Tier 2 | a **report first**, then a gate once the content is repaired — a hard gate now would simply red the chain again |

### 3a — The sweep (read-only, all lessons, all items)

The md5 half is already known good (375/375). This measures the half nobody has:

```bash
cd /path/to/academy-platform
cat > /tmp/binding-sweep.sql <<'SQL'
-- Every approved item, scored on whether it quotes its lesson at all.
-- words_found/words_total is a proxy, not a verdict: a field-name quote
-- scores 0 even when the concept is taught. Read it as a ranking, then
-- look at the top of the list by hand.
select
  i.lesson_id,
  i.id                                as item_id,
  i.source_quote,
  (select count(*) from unnest(string_to_array(lower(i.source_quote), ' ')) w
    where length(w) > 4 and position(w in lower(l.learner_content)) > 0) as words_found,
  (select count(*) from unnest(string_to_array(lower(i.source_quote), ' ')) w
    where length(w) > 4)                                                as words_total
from public.assessment_items i
join public.lessons l on l.id = i.lesson_id
where i.status = 'approved'
order by words_found::numeric / greatest(words_total, 1), i.lesson_id
SQL
echo "run /tmp/binding-sweep.sql against the chain-built db (read-only)"
```

Read the **shape** of that list, not just the top:

- how many items score `0 / n`?
- are they spread across tiers, or concentrated in Tier 2?
- do they cluster in a few lessons? *A cluster is a lesson that was authored without items in view — one lesson fix, not dozens of item fixes.*

### 3b — The three known ones, read by hand

```bash
cd /path/to/academy-platform
echo "=== the three quotes, and whether the concept appears anywhere in the lesson ==="
grep -rn "approval_sla\|outside_authority\|approval_required_authority" supabase/migrations/*.sql | head -10
echo
echo "=== WS-T2-S06: is the MAP table in the lesson at all? ==="
grep -rn "MAP 4\|Risks are prioritised\|risks are prioritised" supabase/migrations/*.sql | head -10
```

**Read the ratio as the decision:**

| Result | Meaning | Action |
|---|---|---|
| `words_found ≈ words_total` | the concept **is** taught, quoted wrongly | fix the `source_quote` to a real passage |
| `words_found ≈ 0` | the item tests something the lesson never shows | **curriculum gap** — escalate to Strategy, do not fix in this packet |

```

```bash
cd /path/to/academy-platform
echo "=== the three quotes, and whether the concept appears anywhere in the lesson ==="
grep -rn "approval_sla\|outside_authority\|approval_required_authority" supabase/migrations/*.sql | head -10
echo
echo "=== WS-T2-S06: is the MAP table in the lesson at all? ==="
grep -rn "MAP 4\|Risks are prioritised\|risks are prioritised" supabase/migrations/*.sql | head -10
```

Then run a token-overlap check against the chain-built database — **keywords from the quote, not the whole quote.** The whole quote is a field name, so a substring test is the wrong instrument and always will be:

```bash
cd /path/to/academy-platform
cat > /tmp/triage.sql <<'SQL'
-- for each failing item, how much of its vocabulary appears in the lesson?
select i.id as item_id, i.lesson_id,
       md5(l.learner_content) as lesson_md5,
       (select count(*) from unnest(string_to_array(lower(i.source_quote), ' ')) w
         where length(w) > 4 and position(w in lower(l.learner_content)) > 0) as words_found,
       (select count(*) from unnest(string_to_array(lower(i.source_quote), ' ')) w
         where length(w) > 4) as words_total
  from public.assessment_items i
  join public.lessons l on l.id = i.lesson_id
 where i.id in ('b1552ab3', 'd0ca117e', 'fb0fbe68')
 order by words_found;
SQL
echo "run /tmp/triage.sql against the chain-built db (read-only)"
```

**Read the ratio as the decision:**

| Result | Meaning | Action |
|---|---|---|
| `words_found ≈ words_total` | the concept **is** taught, quoted wrongly | fix the `source_quote` to a real passage |
| `words_found ≈ 0` | the item tests something the lesson never shows | **curriculum gap** — escalate to Strategy, do not fix in this packet |

### 3c — Record the shape, not just the three

```
BINDING SWEEP   total=<n>  zero-score=<n>  <10% =<n>  by tier: T1=<n> T2=<n>
CLUSTERS        <lessons with >1 zero-score item>
THREE KNOWN     <item> -> taught-but-misquoted | not-taught (curriculum gap)
0099 SHAPE      hard assertion | report first, gate later
```

**`0099 SHAPE` is the real output of this step.** Everything before it is evidence for that one word.

---

## Step 4 — Add the assertion, with exceptions recorded if any remain

Only after Step 3. If all three are fixed, `0099` is a **hard** assertion with no exceptions — that is the goal.

```bash
cd /path/to/academy-platform
git switch -c chore/0099-global-item-binding origin/main
ls supabase/migrations/ | tail -3
```

```sql
-- Global binding assertion: every approved item must be bound to its lesson's
-- current text and must quote it. 0080-0087 assert this at insert; 0098 asserts
-- it for S09/S10; nothing asserts the whole set after all rewrites, so an edit
-- to a lesson body could orphan its items silently.
-- Measured 30 Oct: 375 items over 25 lessons, md5 all matching, 3 items failing
-- the quote test (WS-T2-S01 x2, WS-T2-S06 x1) -- resolved in this change.
-- Tracker N-51, N-53, N-54.
do $$
declare
  bad_items   int;
  bad_lessons int;
  total_lessons int;
begin
  select count(*) into total_lessons from public.lessons;

  select count(*) into bad_items
    from public.assessment_items i
    join public.lessons l on l.id = i.lesson_id
   where i.status = 'approved'
     and (i.lesson_content_md5 is distinct from md5(l.learner_content)
          or position(i.source_quote in l.learner_content) = 0);

  select count(distinct l.id) into bad_lessons
    from public.lessons l
    left join public.assessment_items i
      on i.lesson_id = l.id and i.status = 'approved'
   where i.id is null;

  if bad_items > 0 or bad_lessons > 0 then
    raise exception 'item binding failed: % approved items unbound or unquoted, % lessons with no approved items',
      bad_items, bad_lessons;
  end if;

  raise notice 'item binding OK: % lessons, all approved items bound and quoted', total_lessons;
end $$;
```

**If Step 3 escalated a curriculum gap instead of fixing it**, add a `where i.id not in (...)` clause with the ids and a comment naming the tracker row — and **assert the exception count does not grow**:

```sql
  -- Temporary exceptions: items testing content the lesson does not yet teach.
  -- Tracked as N-54. This list must shrink; it must never grow.
```

Then prove it on a chain build before pushing:

```bash
cd /path/to/academy-platform
echo "=== the assertion must pass on a fresh chain, or it re-reds api CI ==="
echo "re-run the local chain with init-test-db.ts, then:"
echo "grep for 'item binding OK' in the output"
```

---

## Step 5 — Repair the validator so it can fail

```bash
cd /path/to/academy-platform
sed -n '240,275p' curriculum/items/tools/validate-items.ts
echo "=== are loader md5s readable outside SQL? ==="
grep -rhn "md5(learner_content)\|lesson_content_md5=" supabase/migrations/008[0-9]*.sql | head -8
```

Three changes:

1. **manifest provenance** — Step 2 added it; confirm it is there and dated.
2. **check `_src` against the chain loader md5** — the relationship that can break. The loader md5s exist only as SQL literals today; **extract them to one data file consumed by both the migrations and the validator.** Do not retype them.
3. **keep the manifest comparison** as a secondary consistency check — it still catches JSONL/manifest drift within a checkout.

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

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.2 | 2026-10-30 | Steps 1-2 done (platform #12 merged `5beabcd`; S09/S10 regenerated to chain-final with `_meta` provenance). **Step 3 rewritten**: three known failures are a query result, not a measurement, and two of them sit in Tier 2 which no gate covers. Adds a full binding sweep whose output decides whether `0099` is a hard assertion or a report-then-gate. |
| v1.1 | 2026-10-30 | Step 0 run: **decision 2, do not add the assertion yet.** Overturns v1.0's own table — it compared artefacts across checkouts, so "10/10 differ" described two trees, not one. Corrected: `manifest == _src == JSONL` on any checkout; `main` is at the production snapshot, platform PR `#12` is at the loader md5, so `#12` **is** the Tier 1 reconciliation B-31 asked for. Second stop: the global assertion fails on three approved T2 items whose `source_quote` is a field name or outline fragment, not lesson prose — a grounding defect, possibly a curriculum gap. Steps rewritten: merge `#12`, regenerate S09/S10 to chain-final, triage the three items, then add `0099`. Harness note: local chain needs `supabase/ci/auth-stub.sql` for `auth.jwt()`. | masterpod (Strategy & Capital) |
| v1.0 | 2026-10-30 | Initial packet. Written after the md5 measurement showed the manifest is a frozen production snapshot and the validator compares JSONL to it. Promoted the chain's per-loader assertions to a global gate. Superseded by its own Step 0. | masterpod (Strategy & Capital) |
