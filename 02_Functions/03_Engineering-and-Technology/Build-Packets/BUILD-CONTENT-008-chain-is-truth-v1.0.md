---
title: "BUILD-CONTENT-008 — the chain is the truth: make the items gate check something real"
type: sop
status: living
version: v1.0
last_updated: 2026-10-30
owner: Founder
classification: internal
agent_scope: internal-exclude
repository: academy-platform
changes_repository: true
estimated_minutes: 45
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-CONTENT-008-chain-is-truth-v1.0.md"
tags: [build-packet, content, items, md5, migrations, opencode]
related:
  - "[[RECON-BR-007-content-authority-pr-12-v1.0]]"
  - "[[BUILD-CI-006-migration-chain-reproducible-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
---

# BUILD-CONTENT-008 — the chain is the truth

`RECON-BR-007` asked which artefact owns S09/S10 content. It is answered, and the answer is not the one `B-31` assumed.

**Measured:**

| Lesson | manifest / `_src` / JSONL | chain loader (0080–0087) | chain final |
|---|---|---|---|
| S01–S08 | manifest differs from `_src`+JSONL on all 10 | differs from manifest | **= loader** |
| S09 | `17d701c3…` | `017e6533…` | **`2f71c2fd…`** (0098) |
| S10 | `fa0e6b1b…` | `576e06d4…` | **`37091c3b…`** (0098) |

`10/10 differ.` The manifest is a **frozen production snapshot** — its own header says so: `source: lessons.content (production…)`. The validator compares JSONL md5 to that snapshot (`validate-items.ts:256`), so it is **circular**: it asks whether the derived file agrees with the stale file, and never asks either of them about the chain.

## What this changes

`B-31` said: *"the md5 gate fails on S09/S10 until the 0098 changes are synced into the items `_src`, the jsonl and the manifest."*

**The direction is inverted.** The `_src`/JSONL/manifest are an **authoring snapshot of production's text**. The chain now produces different, audited text. So:

- the snapshot must be **regenerated from the chain**, not the chain conformed to the snapshot
- the items validator is checking a relationship that cannot detect the drift that actually matters
- a PASS on it is not evidence about what any environment contains

Meanwhile **the real gate already exists and already passes**: the chain itself. `0080–0087` abort unless `md5(learner_content)` equals the audited loader md5, then insert the items carrying that md5. `0098` rewrites S09/S10, sets the item md5 to the new lesson md5, and then asserts for all 15 items that `lesson_content_md5 = md5(learner_content)` **and** `position(source_quote in learner_content) > 0`. Run `40980375753` is green.

So the items repo's gate is decorative and the migration chain's gate is load-bearing. This packet promotes the second and retires the illusion of the first.

## The one thing still unmeasured

The table shows `_src`+JSONL agreeing with each other and disagreeing with the manifest, and `chain final = chain loader`. It does **not** show whether **`_src` equals the chain loader**.

That gap decides Step 2's shape, so Step 0 measures it and nothing else is assumed.

- if `_src == chain loader` → `_src` is already faithful. The fix is a validator that compares `_src` to the chain, and a manifest regenerated from it.
- if `_src != chain loader` → **three** versions of the same lesson text exist, and the JSONL is a fourth claim. Stop and report; that is a content-reconciliation job, not a gate fix.

## RULES

1. **One step per turn.** Run Step 0, paste, stop.
2. **No deploy**, never dispatch `platform-deploy`. B-27: ledger at `0061`, workflow manual.
3. **No production writes.** All measurement happens against a chain-built local or CI database.
4. **A new migration must not be added until Step 0 shows the assertion would pass.** A migration that raises on some lesson re-reds the chain and we are back where we started.
5. **No secrets.**
6. **Stop on conflict** rather than improvising.

---

## Step 0 — Measure the missing relationship (READ-ONLY)

### 0a — Build the chain's own database, locally

```bash
cd /path/to/academy-platform
git fetch --all --prune --quiet
git switch main 2>/dev/null || git switch -c tmp/measure origin/main
git pull --ff-only 2>/dev/null || true
echo "HEAD = $(git rev-parse --short HEAD)"
grep -n "md5" supabase/migrations/0098_t1_wording_reconcile.sql | head -8
```

Then run the chain against a disposable Postgres — **follow whatever `scripts/init-test-db.ts` in academy-api already does**, since that is the known-good path (`40980375753`). If a local Postgres is unavailable, use that script's container and point it at this checkout.

```bash
cd /path/to/academy-platform
echo "=== what text does the chain end up asserting? ==="
sed -n '36,42p' supabase/migrations/0098_t1_wording_reconcile.sql
```

### 0b — the decisive comparison

Run this against the chain-built database. **Read-only.** Adjust the lesson-id join to the schema's actual column names — print them first rather than guessing:

```bash
cd /path/to/academy-platform
echo "=== schema first: do not guess column names ==="
grep -rn "CREATE TABLE.*lessons\|CREATE TABLE.*assessment_items" supabase/migrations/*.sql | head -5
```

```sql
-- chain-built database, read-only
-- loads: what md5 the loader recorded for each lesson's items
-- final: what md5 those items carry after 0098
select l.id                                as lesson_id,
       md5(l.learner_content)              as chain_text_md5,
       min(i.lesson_content_md5)           as item_md5,
       count(*)                            as items,
       count(*) filter (where i.lesson_content_md5 = md5(l.learner_content)) as matching
  from public.lessons l
  join public.assessment_items i on i.lesson_id = l.id
 group by l.id, md5(l.learner_content)
 order by l.id;
```

**Expect every row `matching = items`.** For S09/S10 that is exactly `0098`'s own assertion; for S01–S08 the loader asserted it at insert. If any row disagrees, **stop** — the chain is not internally consistent and no gate should be built on top of it.

### 0c — and the direction nobody has checked: `_src` versus the chain

```bash
cd /path/to/academy-platform
echo "=== where does _src live, and what md5 does it claim? ==="
ls curriculum/items/ | head
grep -rln "lesson_content_md5" curriculum/items/ | head -20
echo
echo "=== the S10 claim in each artefact, side by side ==="
grep -rn "37091c3b9fa24c1e773baf39fcdd72e7" curriculum/ 2>/dev/null | head -5 || echo "chain-final S10 md5 appears NOWHERE in the items tree"
grep -rn "fa0e6b1b" curriculum/ 2>/dev/null | head -3 || echo "manifest S10 md5 not found by that prefix"
```

### Step 0 output

```
PLATFORM_MAIN   = <sha>  (must contain the 0083 defer and the 0098 fix)
CHAIN_SELF_OK   = yes | no      (every lesson: matching == items)
LESSONS_CHECKED = <n>
SRC_VS_CHAIN    = same | differs | unknown
ARTEFACTS       = <which trees hold which md5 for S09/S10>
DECISION        = 1 (gate the chain) | 2 (reconcile _src first)
```

**`SRC_VS_CHAIN = differs` or `unknown` → stop.** Do not proceed to Step 1. Say which artefacts disagree and where.

---

## Step 1 — Promote the chain's gate to cover every lesson

Only if `CHAIN_SELF_OK = yes` **and** `SRC_VS_CHAIN = same`.

The chain asserts per-loader at insert, and `0098` asserts S09/S10 at the end. Nothing asserts the whole set **after** all rewrites. A later migration that edits a lesson body without updating its items would pass unnoticed.

```bash
cd /path/to/academy-platform
git switch -c chore/0099-global-item-binding origin/main
ls supabase/migrations/ | tail -5
```

Create `0099_global_item_binding.sql`:

```sql
-- Global binding assertion: every approved item must be bound to its lesson's
-- current text, and must quote it. 0080-0087 assert this at insert and 0098
-- asserts it for S09/S10, but nothing checks the whole set after all rewrites,
-- so a later edit to a lesson body could silently orphan its items.
-- Derived from a measured run: see BUILD-CONTENT-008. Tracker N-51, N-53.
do $$
declare
  bad_lessons int;
  bad_items   int;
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
    raise exception
      'item binding failed: % approved items unbound or unquoted, % lessons with no approved items',
      bad_items, bad_lessons;
  end if;

  raise notice 'item binding OK: % lessons, all approved items bound and quoted', total_lessons;
end $$;
```

**Read the two counters before committing.** If `total_lessons` is not the number of lessons Step 0 checked, the join is wrong — fix the query, not the threshold.

```bash
cd /path/to/academy-platform
git --no-pager diff --stat
git add supabase/migrations/0099_global_item_binding.sql
git commit -F - <<'MSG'
feat(migrations): assert item binding globally, not per-loader

0080-0087 assert md5(learner_content) at insert; 0098 asserts it for
S09/S10. Nothing asserts the whole set after all rewrites, so a later
edit to a lesson body could orphan its items silently.

Asserts every approved item is bound to its lesson's current text and
quotes it, and that no lesson has zero approved items.

Measured before writing: every lesson already satisfies this on main.
MSG
git push -u origin chore/0099-global-item-binding
```

---

## Step 2 — Fix the validator so it can fail

The circularity is the defect, not the manifest's staleness. `validate-items.ts:256` compares JSONL to a frozen snapshot; neither side knows about the chain.

```bash
cd /path/to/academy-platform
sed -n '240,275p' curriculum/items/tools/validate-items.ts
echo "=== where the manifest comes from ==="
python3 -c "import json;d=json.load(open('curriculum/items/_manifest.json'));print(d.get('_meta') or list(d)[:6])" 2>/dev/null || head -20 curriculum/items/_manifest.json
```

**Two changes, in this order:**

1. **Record provenance in the manifest.** Its header currently says `source: lessons.content (production…)` — a snapshot with no date and no commit. Make it say which commit of the chain it was derived from and when. A snapshot that cannot be dated cannot be known to be stale.
2. **Add the check it should have had**: every item's `lesson_content_md5` must equal the **chain loader's** md5 for that lesson. That is the relationship that can actually break. Keep the manifest comparison as a secondary consistency check.

```bash
cd /path/to/academy-platform
echo "=== are the loader md5s machine-readable, or only inside SQL? ==="
grep -rhn "md5(learner_content)\|lesson_content_md5=" supabase/migrations/008[0-7]*.sql | head -8
```

**If the audited md5s exist only as literals inside migrations, extract them to a data file the validator can read** — one source, two consumers. Do not retype them; a transcription error here reintroduces exactly the class of bug this packet is about.

---

## Step 3 — Regenerate the snapshot, and only then judge PR #12

```bash
cd /path/to/academy-platform
echo "=== does PR #12 touch S09/S10 or the manifest? ==="
git fetch --all --prune --quiet
git diff --name-only origin/main...origin/feat/items-tier1-reconcile | grep -Ei "s09|s10|manifest|_src" || echo "NOT TOUCHED"
git diff --stat origin/main...origin/feat/items-tier1-reconcile | tail -3
```

Regeneration is a **separate commit from #12's merge**, so that "the snapshot was refreshed" and "56 files of content arrived" remain attributable apart.

**Order:**

1. `0099` merged → the chain's gate covers every lesson
2. manifest regenerated from the chain, with provenance → validator stops being circular
3. validator checks `_src` → chain loader
4. **then** judge `#12`: merge it, or regenerate it from the chain first, depending on whether its S09/S10 rows match chain-final text
5. **then** `#9`

`B-27`'s ledger is still at `0061`, so the next dispatch applies `0083`, `0086`, `0098`, `0099` **and ~34 more** to production at once (`N-47`). Every content change landed before that dispatch arrives together and becomes unattributable.

---

## Evidence bundle

```
=== BUNDLE BUILD-CONTENT-008 ===
0  MAIN        <sha> · contains 0083 defer=<y|n> · 0098 fix=<y|n>
1  CHAIN SELF  lessons=<n> · all matching=<y|n> · exceptions=<list>
2  SRC V CHAIN same | differs | unknown · evidence=<line>
3  ARTEFACTS   S09: manifest=< > src=< > jsonl=< > chain=< > · S10: idem
4  0099        added=<y|n> · notices=<n> · applied clean=<y|n>
5  VALIDATOR   provenance added=<y|n> · now checks src-vs-chain=<y|n> · still circular=<y|n>
6  PR12        S09/S10/manifest touched=<y|n> · merged=<y|n>
7  NOT DONE    no deploy · no production write · snapshot regenerated=<y|n>
8  DEVIATIONS  <anything else>
=== END BUNDLE ===
```

## What completion means

The migration chain remains the single authority for lesson and item text, and now **asserts that authority over every lesson rather than the two that were audited by hand.** The items repo stops claiming to validate content it cannot see, and the manifest carries the provenance that would have told us it was stale.

It does **not** mean production content is correct. `B-27`'s ledger is still at `0061`, and production's rows carry identifiers and md5s the chain cannot generate (`N-44`). This packet makes the repository's own gate trustworthy; it does not reopen the question of what production contains.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-30 | Initial packet. Written after the md5 measurement showed the manifest is a frozen production snapshot and the validator compares JSONL to it — circular, so a PASS says nothing about any environment. `B-31`'s premise is inverted: the snapshot derives from the chain, not the reverse. Promotes the chain's existing per-loader assertions to a global post-chain gate, repairs the validator to check a relationship that can break, and sequences snapshot regeneration before PR #12 is judged. | masterpod (Strategy & Capital) |
