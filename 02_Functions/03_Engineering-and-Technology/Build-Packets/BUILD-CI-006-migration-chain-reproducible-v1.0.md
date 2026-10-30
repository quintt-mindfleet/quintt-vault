---
title: "BUILD-CI-006 — make the migration chain reproducible end to end"
type: sop
status: living
version: v1.0
last_updated: 2026-10-30
owner: Founder
classification: internal
agent_scope: internal-exclude
repository: academy-platform, academy-api
changes_repository: true
estimated_minutes: 35
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-CI-006-migration-chain-reproducible-v1.0.md"
tags: [build-packet, ci, migrations, supabase, opencode]
related:
  - "[[BUILD-CI-005-make-api-ci-green-v1.0]]"
  - "[[RECON-BR-004-pr-check-diagnosis-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
---

# BUILD-CI-006 — make the migration chain reproducible

`BUILD-CI-005` fixed `0083`. The chain then advanced and failed at `0098` for **the same class of reason**: a migration that can only ever have worked in production.

That is the finding, and it is bigger than either file:

> **The migration chain has never been reproducible from zero.** `0098_t1_wording_reconcile.sql:28` hardcodes the assessment item id `cd0bf5c5-889d-4fb2-afc4-9eae8dec176a`, but `0087_items_load_s10.sql:14-17` inserts items with `gen_random_uuid()`. On a fresh database the id is different every run, so `0098`'s `count(*)` is 0 and its guard raises. The `UPDATE` statements at lines 30-31 target the same non-existent id — **they would silently update nothing even if the guard were relaxed.**

A migration that silently updates nothing is worse than one that raises. So the guard stays; the *lookup* changes.

## What this packet is not

`0083` is proven fixed — `0086` applied for the first time in history, which only happens if `0083` deferred. That result stands. This packet does not revisit it.

Nor does fixing `0098` make CI reproduce **production**. Those are different claims:

| Claim | Status after this packet |
|---|---|
| CI can build a database from the chain | **yes** |
| That database is the same as production's | **no — and it never was** |

Production holds `cd0bf5c5…`, and the chain cannot produce it. So production's rows came from something other than this chain — a seed, a script, or a manual insert. **That is `B-22` and `B-23` again,** now demonstrated on data rather than on a precondition. Do not let "CI green" be read as "reproducible production."

## RULES

1. **One step per turn.** Run Step 0, paste, stop.
2. **No deploy.** Never dispatch `platform-deploy`. Never run `supabase db push`. B-27: ledgers and the disabled workflow.
3. **No production writes.** Reads only, and only via a read-only connection.
4. **Never hardcode an id.** Not from production, not from a log. If a migration needs a row, locate it by business key.
5. **No secrets.** No keys, no connection strings with credentials.
6. **Stop on conflict** rather than improvising.

---

## Step 0 — Sweep for the class before fixing one instance (READ-ONLY)

There are now two confirmed instances of "works only in production". Fixing them one at a time, discovering the next at each CI run, is how this takes a week. **Sweep first.**

```bash
cd /path/to/academy-platform
echo "=== 1. hardcoded UUIDs anywhere in the migration chain ==="
grep -rnE "[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}" supabase/migrations/*.sql \
  | grep -v "^.*--" | head -40
echo
echo "=== 2. how many migrations contain one ==="
grep -rlE "[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}" supabase/migrations/*.sql | sort
```

```bash
cd /path/to/academy-platform
echo "=== 3. pre-state guards whose asserted value is a literal string ==="
grep -rn "raise exception" supabase/migrations/00[6-9]*.sql supabase/migrations/01*.sql 2>/dev/null | head -40
echo
echo "=== 4. which of those assert a value against a random or generated column ==="
grep -rln "gen_random_uuid" supabase/migrations/*.sql | sort
```

**What you are looking for:** every place a migration (a) names a specific row by id, or (b) asserts a value that only exists in a database someone hand-edited. Both are the same defect: **the file encodes the state of one particular database instead of a rule the chain guarantees.**

```bash
cd /path/to/academy-platform
echo "=== 5. does production's cert item match what 0087 would insert? (READ-ONLY) ==="
sed -n '10,22p' supabase/migrations/0087_items_load_s10.sql
echo "--- and what 0098 expects to find ---"
sed -n '20,40p' supabase/migrations/0098_t1_wording_reconcile.sql
```

**Compare the business key.** If `0087` sets a `lesson_id` and a `source_quote` for the item `0098` wants, then locating by those is safe. **If they do not match, stop** — the two files describe different rows, and no lookup will bridge them.

### Step 0 output

```
INSTANCES      = <n> migrations containing a hardcoded UUID: <list>
GUARD_CLASS    = <n> migrations asserting a literal value in a pre-state guard
0098_KEY_OK    = yes | no   (business key from 0087 matches what 0098 needs)
FIX_SET        = <the files this packet must change, in chain order>
```

**If `FIX_SET` is longer than `0098`, say so and stop** — the packet gets rewritten around the measured set rather than stretched to it.

---

## Step 1 — Fix `0098`: locate the row, do not name it

Reuse the platform branch if it is still open, or branch fresh from the fixed `0083`:

```bash
cd /path/to/academy-platform
git fetch --all --prune --quiet
git switch fix/0083-s10-precondition 2>/dev/null || git switch -c fix/0083-s10-precondition origin/main
git status --porcelain
echo "=== 0098 in full — read all of it before editing ==="
cat supabase/migrations/0098_t1_wording_reconcile.sql
```

The edit replaces the hardcoded id with a lookup on the key Step 0 validated, **keeps a guard**, and **fails loudly if the lookup is ambiguous**:

```sql
  -- 0087 inserts this item with gen_random_uuid(), so its id differs on every
  -- fresh database. 0098 previously named production's id directly, which no
  -- chain run can reproduce; the UPDATE below then silently matched nothing.
  -- Locate by business key instead, and refuse to proceed unless exactly one
  -- row matches. Tracker N-41, N-42.
  SELECT id INTO v_item
    FROM public.assessment_items
   WHERE lesson_id = <the same lesson id 0087 uses>
     AND source_quote = <the same quote 0087 uses>;

  IF v_item IS NULL THEN
    RAISE EXCEPTION '0098: cert item not found by business key (lesson_id=%, source_quote=%)',
      <lesson id>, <quote>;
  END IF;
```

Then the existing `UPDATE` uses `v_item`.

**Requirements on the result, checked by reading your own diff:**

- **exactly one row** matched, or it raises — a business key that matches two rows is not a key
- the guard **still raises** when the row is absent; do not relax it to a `NOTICE`
- **no id literal remains** in the file
- **idempotent**: running `0098` twice changes nothing the second time

```bash
cd /path/to/academy-platform
echo "=== no id literals left in 0098 ==="
grep -nE "[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}" supabase/migrations/0098_t1_wording_reconcile.sql || echo "clean"
git --no-pager diff -- supabase/migrations/0098_t1_wording_reconcile.sql
```

---

## Step 2 — Make the deferral notice visible (academy-api, small)

`0083`'s deferral was verified by `0086` applying, which is good evidence. But `init-test-db.ts` logs only `applied <file>` and errors — it never subscribes to Postgres notices, so `RAISE NOTICE` is discarded. **Every `RAISE NOTICE` in the chain is invisible today.** That is a verification gap of its own, and it will hide the next deferral.

```bash
cd /path/to/academy-api
git fetch --all --prune --quiet
git switch ci/verify-0083 2>/dev/null || git switch -c ci/verify-0083 origin/main
grep -n "console.log\|\.on(\|client\|query(" scripts/init-test-db.ts | head -30
```

Add a notice listener where the client is created:

```ts
  // Postgres NOTIFY/NOTICE messages are dropped unless a listener is attached.
  // The migration chain uses RAISE NOTICE to report deferrals and skips, so
  // without this the chain's own narration is invisible. Tracker N-43.
  client.on('notice', (msg) => {
    console.log('  notice: ' + (msg.message ?? msg));
  });
```

**Both edits are committed on their own branches and reviewed separately** — the platform fix is a migration change, the api change is test tooling. Do not bundle them.

---

## Step 3 — Prove the whole chain

The throwaway api branch already exists from `BUILD-CI-005`. Point it at the platform branch and run the chain:

```bash
cd /path/to/academy-api
git switch ci/verify-0083
grep -n "academy-platform" .github/workflows/ci.yml | head -3
git --no-pager diff -- .github/workflows/ci.yml
```

**Confirm the pinned ref is `fix/0083-s10-precondition`**, then push the notice change and let CI run:

```bash
cd /path/to/academy-api
git add scripts/init-test-db.ts
git commit -m "test(ci): surface Postgres notices from the migration chain"
git push
gh run list --branch ci/verify-0083 --limit 3 --json databaseId,conclusion,headSha \
  -q '.[] | "run=\(.databaseId) conclusion=\(.conclusion) sha=\(.headSha)"'
```

### The gate — four conditions, all required

| # | Condition | Meaning |
|---|---|---|
| 1 | `build-and-test` **green** | the chain reaches the end |
| 2 | log shows `applied 0086_s10_activity_fix2.sql` | `0083` deferred |
| 3 | log shows `notice: S10 already aligned by 0058` | the deferral fired *deliberately*, not by accident |
| 4 | log shows `applied 0098_t1_wording_reconcile.sql` | the lookup resolved |

**Condition 3 is the new one, and it is the reason Step 2 exists.** Without it a green run proves the chain finished, not that it finished the way we intended.

**If it is still red**, report the new failure with the same discipline as last time — class, file, line, and whether it predates. Do not extend the fix in the same turn.

---

## Step 4 — Land, then re-run api #8

```bash
cd /path/to/academy-platform
gh pr view --json number,title,mergeStateStatus -q '"platform PR #\(.number) \(.mergeStateStatus) — \(.title)"'
```

**Merge the platform PR by hand on GitHub. Do not deploy it.** Then clean up the throwaway branch, then re-run api:

```bash
cd /path/to/academy-api
gh pr list --head ci/verify-0083 --state all --json number -q '.[].number' | while read -r n; do gh pr close "$n" 2>/dev/null; done
git switch main 2>/dev/null || true
echo "--- after merging platform, re-run the PR #8 check ---"
gh pr checks 8
RUN_ID="PASTE_THE_ID_FROM_gh-run-list"
gh run rerun "$RUN_ID"
```

Green on `#8` → merge it. That is api production parity.

---

## Evidence bundle

```
=== BUNDLE BUILD-CI-006 ===
0  SWEEP       hardcoded-uuid migrations=<list> · guard-class=<list> · 0098_key_ok=<y|n>
1  FIX SET     <files changed, chain order>
2  0098        id_literals_remaining=<n, must be 0> · raises_when_absent=<y|n> · idempotent=<y|n>
3  NOTICE      listener added=<y|n> · sample line=<verbatim>
4  GATE        green=<y|n> · 0086_applied=<y|n> · notice_fired=<y|n> · 0098_applied=<y|n>
5  MERGED      platform PR #<n> merged=<y|n> · deployed=NO
6  API #8      build-and-test=< > · merged=<y|n> · merge=<sha>
7  NOT DONE    no deploy · no production write · CI does not reproduce production data
8  DEVIATIONS  <anything else that changed>
=== END BUNDLE ===
```

## What completion means, and what it does not

The chain builds a database from zero. That is what api CI needs, and it is the last thing between here and api parity.

It does **not** mean the chain reproduces production. Production's rows carry identifiers the chain cannot generate, which means production's data has a provenance the migrations do not describe. `B-22` and `B-23` remain the record of that, and this packet makes the gap visible rather than closing it.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-30 | Initial packet. Written after `0083`'s fix was proven — `0086` applied for the first time in history — and the chain advanced to fail at `0098` for the same class of reason: a hardcoded production id against a `gen_random_uuid()` insert. Sweeps the class before fixing the instance, replaces the id with a validated business-key lookup, adds notice capture so deferrals are visible, and gates on four conditions rather than green alone. | masterpod (Strategy & Capital) |
