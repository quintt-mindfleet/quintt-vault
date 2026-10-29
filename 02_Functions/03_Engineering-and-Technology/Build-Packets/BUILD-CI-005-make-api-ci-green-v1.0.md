---
title: "BUILD-CI-005 — make api CI green without rewriting an applied migration"
type: sop
status: living
version: v1.0
last_updated: 2026-10-30
owner: Founder
classification: internal
agent_scope: internal-exclude
repository: academy-platform, academy-api
changes_repository: true
estimated_minutes: 40
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-CI-005-make-api-ci-green-v1.0.md"
tags: [build-packet, ci, migrations, supabase, opencode]
related:
  - "[[RECON-BR-004-pr-check-diagnosis-v1.0]]"
  - "[[BUILD-BR-003-reconciliation-sequence-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
---

# BUILD-CI-005 — make api CI green

`RECON-BR-004` found that api PR #8 is red for a reason that has nothing to do with the merge: `academy-api`'s CI checks out **`quintt-ai/academy-platform` at `ref: main`** and applies that migration chain to a fresh database. Since 13 October that chain raises at `0083_s10_activity_fix.sql:9`, so **every api PR run has been red for 17 days** — including PR #7, which predates the reconciliation entirely.

This packet makes it green. It is the only step in the sequence that changes code rather than refs.

## The one thing that must not happen

The tempting fix is to edit `0083` so it stops raising. **That is only safe if `0083` has never been applied to production** — and this vault contains a specific claim that it has not:

> **B-27:** the production migration ledger ends at **0061**.

If that is true, `0083` sits in the 0062–0098 range that production has never run, and editing it is ordinary work on unreleased code. **If it is false**, `0083` is an applied migration, its guard is protecting a real production pre-state, and rewriting it would leave production and the repository describing different things while `platform-deploy` — still disabled — is the only thing that could reconcile them.

**So Step 0 decides the fix site. Do not skip it, and do not guess.**

## RULES

1. **One step per turn.** Run Step 0, paste, stop.
2. **NEVER dispatch `platform-deploy`**, and never run `supabase db push` against production. B-27: the ledger is behind, the workflow is manually disabled, and a dispatch applies every missing migration including `0088`.
3. **No production writes of any kind in this packet.** Reading is fine; writing is not.
4. **Do not edit a migration that Step 0 places in production.** If it does, stop and report — the fix site moves to Step 1B.
5. **No secrets.** `SUPABASE_SERVICE_ROLE_KEY` and friends must never be printed or committed.
6. **Stop on conflict** rather than improvising.

---

## Step 0 — Decide the fix site (READ-ONLY)

```bash
cd /path/to/academy-platform
echo "=== 0083 in full ==="
cat supabase/migrations/0083_s10_activity_fix.sql
echo
echo "=== what creates the S10 row, in chain order ==="
ls supabase/migrations/ | head -100
echo "--- every migration mentioning the activity table or S10 ---"
grep -ln "learner_content\|match_title\|S10" supabase/migrations/*.sql | sort | tail -20
```

**Read the output for one thing:** which migration inserts S10's row, and what `match_title` it gives it. `0083` raises unless the value is `'Self-paced practice'`. The question is whether the chain ever produces that value.

```bash
cd /path/to/academy-platform
echo "=== does the chain ever produce the expected pre-state? ==="
grep -rn "Self-paced practice" supabase/migrations/ || echo "NOT PRODUCED ANYWHERE IN THE CHAIN"
echo
echo "=== which migration owns the S10 row ==="
grep -ln "s10\|S10" supabase/migrations/*.sql | while read -r f; do
  echo "--- $f"; grep -n "match_title" "$f" | head -5
done
```

**Interpretation — this is the decision:**

| Finding | Fix site |
|---|---|
| Some earlier migration inserts S10 with `match_title = 'Self-paced practice'`, yet `0083` still fails | The row is **changed between** the insert and `0083`. Find what changes it. Fix that, not `0083` |
| No migration produces `'Self-paced practice'` | `0083`'s guard describes a state the chain cannot reach. The guard is wrong — see Step 1A |
| `0083` has been applied to production | **STOP.** Fix site is Step 1B, not 1A |

```bash
cd /path/to/academy-platform
echo "=== has 0083 reached production? three independent checks ==="
echo "--- 1. deploy workflow history ---"
gh run list --workflow=platform-deploy.yml --limit 5 2>&1 | head -8
echo "--- 2. any record of an applied 0083 ---"
grep -rn "0083" .github/ scripts/ docs/ 2>/dev/null | head -10 || echo "no reference"
echo "--- 3. what B-27 says the ledger reaches ---"
git log --oneline -1 -- supabase/migrations/0083_s10_activity_fix.sql
git log --format='%h %ci %s' -1 2f25bae 2>/dev/null || echo "2f25bae not found locally"
```

**Expect from check 1:** no successful `platform-deploy` dispatch since 13 Oct. Combined with B-27's `0061` ledger, that is the evidence that `0083` has never run in production. **If a successful deploy exists after 13 Oct, treat `0083` as applied and use Step 1B.**

### Step 0 output

```
FIX_SITE   = 1A (rewrite 0083) | 1B (seed in api CI)
EVIDENCE   = <which check settled it>
CHAIN_VALUE= <what match_title the chain actually gives S10>
0083_APPLIED_TO_PROD = yes | no | unknown
```

**If `0083_APPLIED_TO_PROD=unknown` — stop. Do not proceed on a guess.**

---

## Step 1A — Fix `0083` to match the chain (only if Step 0 said so)

```bash
cd /path/to/academy-platform
git fetch --all --prune --quiet
git switch -c fix/0083-s10-precondition origin/main
sed -n '1,20p' supabase/migrations/0083_s10_activity_fix.sql
```

Now edit `0083` so the guard matches what the chain actually produces. Two acceptable shapes:

**Preferred — assert the real chain value:**

```sql
-- The chain (0081/0082) gives S10 the title below. This guard previously
-- asserted 'Self-paced practice', which no committed migration produces, so a
-- fresh database could never get past this file. api CI runs this chain, and
-- was red from 13 Oct to 30 Oct as a result. See tracker N-35.
do $$
begin
  if not exists (
    select 1 from public.learner_content
     where content_key = 'S10' and match_title = '<the value Step 0 found>'
  ) then
    raise exception 'S10 pre-state mismatch: expected %',
      '<the value Step 0 found>';
  end if;
end $$;
```

**Acceptable — make it idempotent, so a re-run is a no-op rather than an error:**

```sql
do $$
begin
  if exists (
    select 1 from public.learner_content
     where content_key = 'S10' and match_title = 'Self-paced practice'
  ) then
    raise notice 'S10 already in target state; nothing to do';
    return;
  end if;
end $$;
```

Do **not** delete the guard outright. Its job is to stop a mis-ordered chain from silently rewriting the wrong row. Keep the assertion; change what it asserts.

```bash
cd /path/to/academy-platform
echo "=== syntax + diff ==="
git --no-pager diff --stat
git --no-pager diff -- supabase/migrations/0083_s10_activity_fix.sql | head -60
```

---

## Step 1B — Seed the pre-state in api CI (only if `0083` is applied in production)

This is the honest alternative: leave `0083` frozen, and teach api's harness to create the state production already has.

```bash
cd /path/to/academy-api
git fetch --all --prune --quiet
git switch -c ci/seed-s10-precondition origin/main
sed -n '40,95p' .github/workflows/ci.yml
```

**Read those lines before editing them.** Find where migrations are applied, and what runs immediately after. Then add a seed step **before** the migration step, with a comment that names the reason:

```yaml
      # Production's S10 row predates any committed migration (tracker B-22,
      # B-23, N-35). 0083 asserts that pre-state and cannot be satisfied from a
      # fresh chain alone. This seeds it so the chain applies as production did.
      # Do not "fix" 0083 instead: it is an applied migration.
      - name: Seed S10 pre-state
        run: psql "$DATABASE_URL" -f .github/ci/seed_s10_precondition.sql
```

with `.github/ci/seed_s10_precondition.sql` inserting the row **only if absent** (`on conflict do nothing`). Never use a bare `insert`.

---

## Step 2 — Prove the fix before it reaches `main`

api CI pins `quintt-ai/academy-platform` at `ref: main`, so a platform **branch** is never tested. That is what makes a platform fix unverifiable in isolation — and it is worth seeing directly, because it will bite again.

```bash
cd /path/to/academy-platform
git add -A supabase/migrations/0083_s10_activity_fix.sql
git commit -F - <<'MSG'
fix(migrations): 0083 asserted a pre-state no committed migration produces

0083 raised unless learner_content.S10.match_title equalled
'Self-paced practice'. The chain (0081/0082) never sets that value, so a
fresh database could not get past this file. academy-api's CI applies this
chain on every run, so every api PR has been red since 13 Oct — including
PR #7, which predates the reconciliation.

Asserts the value the chain actually produces instead. The guard is kept:
it still stops a mis-ordered chain from rewriting the wrong row.
MSG
git push -u origin fix/0083-s10-precondition
gh pr create --base main --head fix/0083-s10-precondition \
  --title "fix(migrations): 0083 asserted a pre-state no committed migration produces" \
  --body "api CI applies this chain on every run and has been red since 13 Oct because of it. Fixes the guard rather than removing it. No deploy."
```

Now prove it from the api side, without merging to platform `main`:

```bash
cd /path/to/academy-api
git switch -c ci/verify-0083 origin/main
grep -n "academy-platform" .github/workflows/ci.yml | head -5
# change ONLY the ref on the checkout line to: ref: fix/0083-s10-precondition
sed -i.bak 's|ref: main|ref: fix/0083-s10-precondition|' .github/workflows/ci.yml
git --no-pager diff -- .github/workflows/ci.yml
git add .github/workflows/ci.yml
git commit -m "ci: temporary — verify platform fix/0083-s10-precondition (revert after)"
git push -u origin ci/verify-0083
gh run list --branch ci/verify-0083 --limit 2
```

**Expect:** a green `build-and-test`. If it is green, the fix is proven and the api branch has done its job.

```bash
cd /path/to/academy-api
gh run list --branch ci/verify-0083 --limit 2 --json databaseId,conclusion,headSha \
  -q '.[] | "run=\(.databaseId) conclusion=\(.conclusion) sha=\(.headSha)"'
```

**Then delete it** — it must never merge:

```bash
cd /path/to/academy-api
gh pr list --head ci/verify-0083 --state all --json number -q '.[].number' | while read -r n; do gh pr close "$n"; done
git push origin --delete ci/verify-0083
git switch main
git branch -D ci/verify-0083 2>/dev/null || true
echo "verify_branch_removed=yes"
```

---

## Step 3 — Land it, then re-run api #8

```bash
cd /path/to/academy-platform
gh pr view --json number,title,mergeStateStatus -q '"PR #\(.number) \(.mergeStateStatus) — \(.title)"'
```

**Merge that PR by hand on GitHub. Do not deploy it.** Then:

```bash
cd /path/to/academy-api
gh run list --workflow=ci.yml --branch chore/reconcile-main-to-production --limit 3
# after merging platform, re-run the PR #8 check:
gh pr checks 8
RUN_ID="PASTE_THE_ID_FROM_THE_LIST_ABOVE"
gh run rerun "$RUN_ID"
```

**Expect `build-and-test` green on #8.** Then merge #8 — and that is api production parity, the thing `BUILD-BR-003` set out to do.

**If it is still red**, the migration was not the only cause. Stop and report the new failure; do not merge on an exception.

---

## Evidence bundle

```
=== BUNDLE BUILD-CI-005 ===
0  FIX SITE   1A | 1B · evidence=< > · chain_value=< > · 0083_in_prod=<yes|no|unknown>
1  ROOT CAUSE <what 0083 asserted vs what the chain produces>
2  PLATFORM PR #<n> <MERGEABLE|...> | merged=<y|n> | deployed=NO
3  PROOF      api ci/verify-0083 run=<id> conclusion=< > · branch deleted=<y|n>
4  API #8     build-and-test=< > run=<id>
5  MERGED     api #8 merged=<y|n> · merge=<sha>
6  NOT DONE   no deploy · no production write · no migration applied
7  DEVIATIONS <anything else that changed>
=== END BUNDLE ===
```

## What completion means

When this packet closes, api CI is green, `main` carries production, and `BUILD-BR-003` Step 5 hygiene can run against a `main` that both repositories actually share with production.

It does **not** mean api is deployed. Production runs whatever it ran before, and the gap between `main` and production is closed by a deploy packet, not by this one.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-30 | Initial packet. Written after `RECON-BR-004` established that api CI is red for a platform-side reason that predates the reconciliation: `0083` asserts a pre-state the chain cannot produce, and api CI pins platform `main` on every run. Gates the fix site on whether `0083` has ever reached production, since rewriting an applied migration and rewriting an unreleased one are different acts. | masterpod (Strategy & Capital) |
