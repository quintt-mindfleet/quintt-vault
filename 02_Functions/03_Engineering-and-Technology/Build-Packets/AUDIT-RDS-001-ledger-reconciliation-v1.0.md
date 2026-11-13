# Read-Only Ledger Reconciliation Audit — RDS Cutover Precondition

> **Purpose:** Verify that the production Supabase migration ledger has been reconciled against
> the migration chain on disk. This is a **precondition for the RDS cutover (N-576)**.
> **Read-only** — no writes, no pushes, no deploys.

---

## What was already done (for context)

- **13 Oct:** B-27 — ledger read, highest recorded version was `0061`
- **30 Oct:** N-228 — ledger stops at `0061`, chain runs to `0101` on disk
- **3 Nov:** N-233 — after an apply, ledger head became `20261103190953` (timestamped)
- **6 Nov:** N-365 — two files numbered `0101` found on disk (chain defect)
- **7 Nov:** N-212 resolved — `supabase db reset` rebuilds from zero, 104 migrations, 0 failures
- **The Founder states Phase 1 was already completed.** This audit verifies it.

---

## What to do

### Step 1 — Read the production ledger

Run this SQL against the production Supabase project (`dqveqtiypwbgvwromfhd`):

```sql
SELECT version, name FROM supabase_migrations.schema_migrations ORDER BY version;
```

Record: total row count, the head version, and the full list.

### Step 2 — List migration files on disk

In the `academy-platform` repository, list all files in `supabase/migrations/`:

```bash
ls -1 supabase/migrations/
```

Record: total file count, the head filename, and the full list.

### Step 3 — Compare

Build two lists:

1. **Ledger versions** (from Step 1)
2. **Disk filenames** (from Step 2, strip the `.sql` extension and any leading timestamp)

Compare them and report:

| Check | Expected | Result |
|---|---|---|
| Ledger row count | ≥ 60 | ? |
| Disk file count | ≥ 100 | ? |
| Ledger head | A version string | ? |
| Disk head | A filename | ? |
| Missing from ledger but on disk | Migrations applied without recording | ? |
| Missing from disk but in ledger | Migrations recorded but file absent | ? |
| Duplicate version numbers on disk | None (N-365 defect) | ? |
| Timestamped vs numbered schemes | Both present (N-233) | ? |

### Step 4 — Verify content presence

Check that the production database actually contains the content from the later migrations:

```sql
-- Assessment items (0092-0097 loaders)
SELECT count(*) FROM assessment_items;

-- Callouts in learner_content (0100 migration)
SELECT count(*) FROM learner_content WHERE callout IS NOT NULL;

-- Self-paced activities (0101)
SELECT count(*) FROM self_paced_activities;

-- Two programmes (20261104141849)
SELECT count(*) FROM programmes;

-- Offers table (20261105003858)
SELECT count(*) FROM offers;
```

### Step 5 — Report

Write a single paragraph:

- **Ledger head:** [version]
- **Disk head:** [filename]
- **Reconciliation status:** [RECONCILED / GAPS FOUND / UNCLEAR]
- **Gaps found:** [list or "none"]
- **Content verification:** [all present / some missing / not checked]
- **Ready for RDS cutover:** [YES / NO / NEEDS WORK]

---

## Rules

- **Read-only.** No `psql -f`, no `supabase db push`, no `supabase migration up`, no writes.
- If `supabase db reset` is needed to verify the chain, that is a **separate action** — flag it but do not run it.
- Do not fix anything. This is an audit, not a repair.
- Report facts, not opinions.
