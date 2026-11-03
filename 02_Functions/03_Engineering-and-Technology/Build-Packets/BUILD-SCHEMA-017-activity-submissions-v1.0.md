---
title: "BUILD-SCHEMA-017 — activity_submissions: the table that does not exist"
type: build-packet
status: active
version: v1.0
date: 2026-11-03
owner: Engineering
classification: internal
agent_scope: internal-exclude
changes_repository: false
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-SCHEMA-017-activity-submissions-v1.0.md"
tags: [schema, migration, activity, assessment, rls, lane-1]
related:
  - "[[academy-platform-completion-tracker]]"
  - "[[Platform-Completion-Definition-2026-11-03-v1.0]]"
  - "[[BUILD-MERGE-016-verify-main-v1.0]]"
---

# BUILD-SCHEMA-017 — `activity_submissions`

**Lane 1 · `academy-platform` · migration `0101`.** This is the top correctness item in the programme: **criterion 4 — "assessment returns feedback, not a silent save"** — currently fails outright.

---

## 1 — What the read-only audit established

Measured on `main` at **`63e2979`**, chain **98 files**, head **`0100_demo_callouts_s01_s03.sql`**.

| Fact | Evidence |
|---|---|
| **Activities are defined in the database, as JSONB** | `lessons.frontmatter → self_paced_activities[]`, each with `match_title`, `type`, `guidance`, `completion_rule`, `fields[]` |
| **Each field carries its own schema** | `fields[].id`, `.label`, `.instruction`, `.type` (`textarea` / `text` / `select` / `checklist`), `.required`, `.placeholder`, `.options[]` |
| **No table stores a response to any of it** | Only `assessment_attempts` (keyed to `assessment_items.id`), `assessment_draws`, `assessment_item_keys`, `capstone_submissions` |
| **`assessment_attempts.answer text` exists but cannot serve** | It hangs off `item_id → assessment_items`, the quiz bank. An activity *field* has no row there |

**So the front end renders the form from `frontmatter`, submits, shows the lesson advancing, and nothing is written.** `progress` records that a lesson was completed — not what the learner wrote. **N-185, proven from source.**

---

## 2 — The design, and the one decision inside it

**Two candidate shapes.** The choice is the whole design:

| Shape | Rows per activity | Consequence |
|---|---|---|
| **A — one row per field** (`field_id` in the key) | 4–8 | Per-field autosave; partial drafts survive. **But "activity complete" becomes a count across rows**, and a failed submit leaves half an activity recorded as done |
| **B — one row per activity, answers as JSONB** | 1 | **Submit is atomic.** `status` + `submitted_at` are one fact, not a derived one. Matches the frontmatter shape it mirrors |

**Take B.** The failure this table exists to fix is *"the learner pressed submit and nothing persisted."* **A shape where "submitted" is a single column cannot half-succeed**, and `completion_rule` in the frontmatter is already an activity-level rule, not a field-level one.

**Per-field drafts still work** — save the same row repeatedly with `status = 'draft'`. What is lost is per-field *partial* persistence across a page reload, which the current UI does not offer anyway.

### The key is the one genuinely risky part

`self_paced_activities[]` carries **`match_title`, a display string** — *"Activity 1 — The gap exercise"* — and **no `id`**. A title is not a key: retitling an activity orphans every submission against it, silently.

**Decision taken:** `activity_key` is stored as `text`, populated from a **slug of `match_title`**, and treated as **immutable once written**. The front end must derive the same slug for lookup.

**And recorded as debt, not hidden:** the durable fix is an explicit `"id"` on each activity in the frontmatter seed. **That is a content change across the 9 authored lessons and does not belong in this migration**, which must stay a pure additive schema change on the critical path. **Slug now, ids when there is a quiet hour.**

---

## 3 — The migration, exactly

**File:** `supabase/migrations/0101_activity_submissions.sql`

```sql
-- 0101: persistence for learner responses to lesson activities.
--
-- Why this exists: activities have been authored in
-- lessons.frontmatter->self_paced_activities since 0041/0042, and rendered by
-- the learner front end since then. Nothing has ever stored a response.
-- progress rows record that a lesson was completed, not what the learner wrote.
-- assessment_attempts cannot serve: its answer column hangs off item_id, i.e.
-- the quiz item bank, and an activity field has no item row.
--
-- Shape: one row per (user, lesson, activity). answers is jsonb keyed by the
-- field id from frontmatter. submit is atomic, which is the point - "did the
-- learner submit" is a column, not something derived from a row count.

CREATE TABLE IF NOT EXISTS public.activity_submissions (
  id            uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  tenant_id     uuid NOT NULL REFERENCES public.tenants(id)  ON DELETE CASCADE,
  user_id       uuid NOT NULL REFERENCES public.users(id)    ON DELETE CASCADE,
  lesson_id     uuid NOT NULL REFERENCES public.lessons(id)  ON DELETE CASCADE,

  -- slug of frontmatter self_paced_activities[].match_title.
  -- Treat as IMMUTABLE once written: retitling an activity orphans its
  -- submissions. The durable fix is an explicit id in the frontmatter seed.
  activity_key  text NOT NULL,
  activity_type text,

  -- { "<field_id>": <string | string[]> } mirroring fields[].id
  answers       jsonb NOT NULL DEFAULT '{}'::jsonb,

  status        text NOT NULL DEFAULT 'draft'
                CHECK (status IN ('draft', 'submitted')),

  -- Canonical feedback. completion_rule is authored per activity; for the
  -- self-paced activities there is no automated grading, and the schema
  -- must not imply there is. Populated by whatever the product decides
  -- later; nullable so this migration does not require that decision.
  feedback      jsonb,
  score         numeric,

  revision      integer NOT NULL DEFAULT 1,
  submitted_at  timestamptz,
  created_at    timestamptz NOT NULL DEFAULT now(),
  updated_at    timestamptz NOT NULL DEFAULT now(),

  CONSTRAINT activity_submissions_unique
    UNIQUE (user_id, lesson_id, activity_key),

  -- a submitted row must carry a submission time
  CONSTRAINT activity_submissions_submitted_at
    CHECK (status <> 'submitted' OR submitted_at IS NOT NULL)
);

CREATE INDEX IF NOT EXISTS activity_submissions_lesson_user_idx
  ON public.activity_submissions (lesson_id, user_id);

CREATE INDEX IF NOT EXISTS activity_submissions_tenant_submitted_idx
  ON public.activity_submissions (tenant_id, submitted_at DESC);

ALTER TABLE public.activity_submissions ENABLE ROW LEVEL SECURITY;

-- Learner reads their own; trainer and admin read within the tenant.
CREATE POLICY activity_submissions_select_policy ON public.activity_submissions
  FOR SELECT USING (
    tenant_id = public.current_tenant_id() AND
    (user_id = public.current_user_id() OR public.is_trainer() OR public.is_admin())
  );

-- Learner writes their own, in their own tenant.
CREATE POLICY activity_submissions_insert_policy ON public.activity_submissions
  FOR INSERT WITH CHECK (
    tenant_id = public.current_tenant_id() AND
    user_id = public.current_user_id()
  );

-- Learner updates their own (draft autosave, and draft -> submitted).
CREATE POLICY activity_submissions_update_policy ON public.activity_submissions
  FOR UPDATE USING (
    tenant_id = public.current_tenant_id() AND
    user_id = public.current_user_id()
  ) WITH CHECK (
    tenant_id = public.current_tenant_id() AND
    user_id = public.current_user_id()
  );

GRANT SELECT, INSERT, UPDATE ON public.activity_submissions TO authenticated;
GRANT ALL ON public.activity_submissions TO service_role;

-- updated_at maintenance, matching the pattern used by the rest of the chain
CREATE OR REPLACE FUNCTION public.activity_submissions_touch()
RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  NEW.updated_at = now();
  IF NEW.status = 'submitted' AND OLD.status <> 'submitted' THEN
    NEW.submitted_at = COALESCE(NEW.submitted_at, now());
  END IF;
  RETURN NEW;
END $$;

DROP TRIGGER IF EXISTS activity_submissions_touch_trg ON public.activity_submissions;
CREATE TRIGGER activity_submissions_touch_trg
  BEFORE UPDATE ON public.activity_submissions
  FOR EACH ROW EXECUTE FUNCTION public.activity_submissions_touch();
```

---

## 4 — Why each part is there, in one line each

- **`tenant_id` from `tenants`, not `organisations`** — matches `assessment_attempts`; the org schema (`0056`) is a separate axis and joining them here would invent a relationship the product does not have.
- **`UNIQUE (user_id, lesson_id, activity_key)`** — resubmission is an update, not a second row. Without this, "the latest answer" becomes a query with a `DISTINCT ON`, and the first bug is a learner seeing two answers.
- **`CHECK (status <> 'submitted' OR submitted_at IS NOT NULL)`** — makes an un-submittable state unrepresentable. A `submitted` row with no time is exactly the silent-save bug in a new costume.
- **`feedback` nullable** — the migration must not force a decision about *what* feedback is. Criterion 4 needs feedback to be **possible and stored**, and this makes it possible without pre-empting the product decision.
- **`is_trainer()` / `is_admin()` reused** — the existing helpers, not new ones. A second authorisation vocabulary is how two screens disagree about who can see what.
- **`GRANT ... TO authenticated` on UPDATE but no DELETE** — a learner can edit their answer; a learner deleting a submission is not a feature, and if it becomes one it should be a soft delete with a reason.

---

## 5 — The count that changes, and the document that is now stale

**`BUILD-LOCAL-012` states "expect 97"** for a chain built from zero. That number is now **98** (`0100` was added on 3 November), and becomes **99** after this migration.

**Do not chase the discrepancy when a `supabase db reset` reports 98 or 99 — the expectation is stale, not the chain.** Correcting `BUILD-LOCAL-012` is a documentation edit, not part of this packet.

---

## 6 — Relay to lane 1

**Step 1 — create the file. One file. Nothing else.**

```
TASK: add one migration file. Do not modify any existing file. Do not change the
front end, the API, or any seed. Do not run `supabase db push`.

Create: supabase/migrations/0101_activity_submissions.sql

[paste the SQL from §3 verbatim]

Then report:
  1. ls supabase/migrations/*.sql | wc -l        (expect 99)
  2. ls supabase/migrations/*.sql | sort | tail -2
  3. The full text you wrote, so I can diff it against the spec.

Do NOT build the chain yet, and do NOT push. Report and stop.
```

**Step 2 — verification, only after step 1's text is confirmed:**

```
Now build the chain from zero and prove this migration applies:

  supabase db reset
  psql "$(supabase status -o env | grep DB_URL | cut -d= -f2-)" -Atc \
    "select count(*) from supabase.migrations" 2>/dev/null || \
  psql "$(supabase status -o env | grep DB_URL | cut -d= -f2-)" -Atc \
    "select count(*) from supabase_migrations.schema_migrations;"

  psql "$(supabase status -o env | grep DB_URL | cut -d= -f2-)" -Atc \
    "select column_name, data_type from information_schema.columns
      where table_name='activity_submissions' order by ordinal_position;"

  psql "$(supabase status -o env | grep DB_URL | cut -d= -f2-)" -Atc \
    "select polname from pg_policy where polrelid='public.activity_submissions'::regclass;"

  psql "$(supabase status -o env | grep DB_URL | cut -d= -f2-)" -Atc \
    "select tgname from pg_trigger where tgrelid='public.activity_submissions'::regclass
      and not tgisinternal;"

Report all four outputs raw. Then stop - do not push.
```

**Expect:** migration count **99**, 12 columns, **3 policies**, **1 trigger**.

---

## 7 — Done means

- **`0101_activity_submissions.sql` exists** and is the only new file.
- **The chain builds from zero** and reports **99** migrations.
- **The table has 12 columns, 3 RLS policies, 1 trigger**, verified by query — not by reading the file back.
- **Nothing pushed**, nothing changed in any other repository.
- **The front end and API are untouched.** They get their own packets, and they get them **after** this lands, so neither invents the shape.
