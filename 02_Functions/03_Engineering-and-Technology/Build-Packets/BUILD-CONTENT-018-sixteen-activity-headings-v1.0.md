---
title: "BUILD-CONTENT-018 — The sixteen lessons need a heading, not a rewrite"
type: build-packet
status: active
version: v1.2
date: 2026-11-03
owner: Engineering
classification: internal
agent_scope: internal-exclude
changes_repository: false
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-CONTENT-018-sixteen-activity-headings-v1.0.md"
tags: [content, activity, migration, lane-platform, criterion-4]
related:
  - "[[academy-platform-completion-tracker]]"
  - "[[BUILD-SCHEMA-017-activity-submissions-v1.0]]"
  - "[[Platform-Completion-Definition-2026-11-03-v1.0]]"
---

# BUILD-CONTENT-018 — the sixteen lessons need a heading, not a rewrite

**Two lanes read their own code and database. The result is that the 16-lesson gap is neither authoring nor rendering — it is a missing markdown heading, and the activity definitions behind it are complete.**

---

## 1 — What the two lanes established

**Frontend lane (read-only, file:line):**

| Question | Answer |
|---|---|
| Does the player read `activity_content`? | **No.** Only declared on the API response type (`client.ts:284`). **The column is dead to the player.** |
| What does it read instead? | **`lesson.content`**, parsed into segments by `src/lib/lesson-segments.ts:93–117`; activities matched by title at `:100` |
| Is there a gate on `activity_content`? | **No.** The gate is `active.kind === 'activity' && segmentContent` (player `:153`) — on the *parsed segment*, from `lesson.content` |
| Does anything write a learner response? | **No.** "Submit activity" calls `onContinue` (`ActivitySegment.tsx:84`) → `next()` (`player:143`) → **advances the segment. Responses live in React state and die on navigation.** |

**So the front end has never had a submit path. The button that says "Submit activity" is a Next button.**

**Database lane (queries against production):**

- `frontmatter.segments` is a **table of contents** (`title`, `minutes`) — **no `kind`, no schema**. It is not what the player parses.
- `frontmatter.self_paced_activities` **is** the schema, and it exists in **23 of 25 lessons**.
- **`lesson.content` markdown headings are the segments.** In `T1-S06` they read `## Activity 1 — First Three Stages Gap-Finder Exercise` and `## Activity 2 — Full Lifecycle Gap Analysis` — **matching its `match_title` values.**
- **In `T2-S06` the headings are** `## Hour 1 — Block 1: …`, `## Hour 2 — Case Study 2.1: AI Risk Mapping for a Complex Deployment`, … — **no heading starts with `Activity`, and the `match_title` (`"Activity 1 — The credit assessment MAP output"`) appears nowhere in the content.**
- Same shape in all fifteen Tier 2 lessons: **`match_title` = `Activity 1 — <X>`; no `## Activity 1 — <X>` heading.**

---

## 2 — Therefore the fix, stated exactly

> **For each of the 16 lessons, add a `## Activity 1 — <match_title>` section to `lesson.content`. The field schema already exists and needs no change.**

The parser will then find the segment, mark it `kind: 'activity'`, and attach the matching `self_paced_activities` entry as its schema — **because the title matches.**

**What is genuinely missing, and must be written: the prompt prose between the heading and the fields.** The `self_paced_activities` entry carries `guidance` and per-field `instruction`, which the form renders — **but a reader needs a sentence telling them what they are about to do.** That is one short paragraph per lesson, derived from `guidance`, not invented.

**What is NOT needed:** new activity design, new fields, new JSONB, or any change to `activity_content`.

---

## 3 — The mapping, from the live database

Each row is one section to insert. **`match_title` is the heading text, verbatim** — the parser matches on it.

| # | Lesson | Heading to add (`## …`) |
|---|---|---|
| 1 | T1-S10 | `Activity 1 — Self-paced practice` |
| 2 | T2-S01 | `Activity 1 — Persona authority specification` |
| 3 | T2-S02 | `Activity 1 — The dispatch optimisation Draft` |
| 4 | T2-S03 | `Activity 1 — The budget runaway scenario` |
| 5 | T2-S04 | `Activity 1 — The financial crisis risk priority battle` |
| 6 | T2-S05 | `Activity 1 — The Veridian Insurance chatbot threat model` |
| 7 | T2-S06 | `Activity 1 — The credit assessment MAP output` |
| 8 | T2-S07 | `Activity 1 — Finova Credit's Annex IV documentation architecture` |
| 9 | T2-S08 | `Activity 1 — The architectural stability assessment` |
| 10 | T2-S09 | `Activity 1 — Defending a category claim under pressure` |
| 11 | T2-S10 | `Activity 1 — Sequencing eight pillars in twelve months` |
| 12 | T2-S11 | `Activity 1 — Designing consent for five purposes` |
| 13 | T2-S12 | `Activity 1 — Classifying a credit scoring AI` |
| 14 | T2-S13 | `Activity 1 — Classifying a health insurance underwriting AI` |
| 15 | T2-S14 | `Activity 1 — Choosing your pathway and scoping your capstone` |
| 16 | T2-S15 | `Activity 1 — Rehearsing your defence` |

**T1-S10 is now read, not assumed** (v1.0 said to verify it first): `match_title` = **`Activity 1 — Self-paced practice`**, and `activity_content` is empty while all fifteen Tier 2 lessons have one. So T1-S10 is genuinely the sixteenth bare lesson, not an omission from the count.

---

## 4 — Where the section goes — CORRECTED, the anchor rule was wrong

**v1.0 said: "every one of the 16 has a `## Session close` heading, so rule 2 always has an answer."**

**That was false, and the lane's STOP condition caught it.** Measured on production:

| Lesson | Last level-1/2 heading | Has `## Appendix` |
|---|---|---|
| **T1-S10** | **`## Programme close`** — **there is no `## Session close`** | no |
| T2-S01–S04, S08–S15 | `## Session close` | no |
| **T2-S05, S06, S07** | `## Session close` | **yes** |

**The guard was written as an exact string and the document was written as an assumption.** T1-S10 has a close section; it calls it something else. **A migration gated on `'%## Session close%'` would have silently skipped T1-S10 and reported sixteen successes** — the exact silent-success failure this programme keeps finding.

**Corrected anchor rule, in order:**

1. **`## Appendix`** if present → insert **before** it. Reference material is not a stage of the lesson, and an activity belongs after the last block it examines. **Affects S05, S06, S07 only.**
2. **`## Session close`** → insert before it. **Fourteen lessons.**
3. **`## Programme close`** → insert before it. **T1-S10.**

**Ordering matters in the `T1-S06` precedent:** its headings run `## Block 7 …` → `## Activity 2 …` → `## Comprehension check` → `## Session close and bridge`. **So an activity sits before the close, after the blocks** — which is what all three anchors produce.

**And the rule stays mechanical:** every one of the 16 has *one* of the three anchors, verified, so no lesson needs human placement judgement.

---

## 5 — The migration — derived, not hand-written

**File:** `supabase/migrations/0102_activity_sections_tier2.sql`

**v1.0 proposed sixteen `UPDATE`s with a hand-written paragraph each.** That was wrong for a reason worth stating: **it would author sixteen paragraphs of prose two days before an event, none of them reviewed, some of them inevitably disagreeing with the form they introduce.**

**The paragraph already exists.** Each activity carries `guidance`, written for exactly this purpose and already reviewed when the lesson was built. **The migration derives the section from it.**

```sql
-- 0102: reveal the activity forms that already exist.
--
-- The definitions are in frontmatter.self_paced_activities and have been since
-- 0042. The player segments lesson.content by markdown headings and matches an
-- activity by title, so the form appears only where a '## <match_title>' heading
-- exists. Sixteen lessons have the definition and no heading.
--
-- The prompt paragraph is DERIVED from each activity's own guidance field, not
-- authored here: it is already written, already reviewed, and cannot drift from
-- the form it introduces.

DO $$
DECLARE
  r       record;
  acts    jsonb;
  a       jsonb;
  i       int;
  block   text;
  anchor  text;
  newc    text;
  changed int := 0;
  skipped text[] := ARRAY[]::text[];
  label   text;
BEGIN
  FOR r IN
    SELECT l.id, l.content, l.frontmatter,
           m.sequence AS mod_seq, l.sequence AS les_seq
      FROM public.lessons l
      JOIN public.modules m ON m.id = l.module_id
     ORDER BY m.sequence, l.sequence
  LOOP
    label := r.mod_seq || '-' || r.les_seq;
    acts  := coalesce(r.frontmatter -> 'self_paced_activities', '[]'::jsonb);

    IF jsonb_typeof(acts) <> 'array' OR jsonb_array_length(acts) = 0 THEN
      CONTINUE;                                  -- nothing defined; not our 16
    END IF;

    -- idempotency: already revealed
    IF r.content ~* '(?n)^##[[:space:]]+Activity' THEN
      skipped := skipped || (label || ':already-has-activity');
      CONTINUE;
    END IF;

    -- anchor, in order of preference
    IF r.content ~ '(?n)^##[[:space:]]+Appendix' THEN
      anchor := E'\n## Appendix';
    ELSIF r.content ~ '(?n)^##[[:space:]]+Session[[:space:]]+close' THEN
      anchor := E'\n## Session close';
    ELSIF r.content ~ '(?n)^##[[:space:]]+Programme[[:space:]]+close' THEN
      anchor := E'\n## Programme close';
    ELSE
      skipped := skipped || (label || ':no-anchor');
      CONTINUE;
    END IF;

    block := '';
    FOR i IN 0 .. jsonb_array_length(acts) - 1 LOOP
      a := acts -> i;
      block := block
        || E'\n## ' || coalesce(a ->> 'match_title', 'Activity ' || (i + 1)) || E'\n\n'
        || coalesce(nullif(btrim(a ->> 'guidance'), ''), E'Complete the fields below.\n')
        || E'\n';
    END LOOP;

    newc := replace(r.content, anchor, block || anchor);

    IF newc = r.content THEN
      skipped := skipped || (label || ':replace-was-noop');
      CONTINUE;
    END IF;

    UPDATE public.lessons SET content = newc WHERE id = r.id;
    changed := changed + 1;
  END LOOP;

  RAISE NOTICE '0102: % lessons updated; skipped: %', changed, array_to_string(skipped, ', ');
END $$;
```

### Four details that are load-bearing

- **`(?n)` not `(?m)`.** Postgres uses **ARE**, where the newline-sensitive flag is **`n`**; `(?m)` is PCRE and **fails to compile**. A packet copied from a regex habit would have produced a migration that errors on the first `UPDATE` — or worse, one that silently never matches if the flag were dropped.
- **`~*` for the idempotency check**, because a lesson elsewhere might use `## activity` in lower case and a case-sensitive guard would insert a second section.
- **`replace()` on `E'\n## Appendix'`**, including the leading newline — so `## Appendix…` cannot be matched mid-sentence and the insertion lands at a line start.
- **`IF newc = r.content THEN … CONTINUE`** — because **if the anchor string is not found by `replace()`, nothing happens and the statement still succeeds.** That is the silent-success failure, and it is now impossible: a no-op is counted as a skip and reported.

### Pre-flight, before writing the file

```sql
-- predict the effect. Expect changed = 16, skipped = 9 (7 already-have + S01/S02 no-definition)
select
  count(*) filter (where js > 0 and c !~* '(?n)^##[[:space:]]+Activity') as would_change,
  count(*) filter (where js > 0 and c  ~* '(?n)^##[[:space:]]+Activity') as already_has,
  count(*) filter (where js = 0) as no_definition
from (
  select jsonb_array_length(coalesce(frontmatter->'self_paced_activities','[]'::jsonb)) as js,
         content as c
  from public.lessons
) x;
```

### Verification, after

```sql
select m.sequence as mod, l.sequence as les,
       (l.content ~* '(?n)^##[[:space:]]+Activity') as has_activity_heading,
       length(l.content) as chars
  from public.lessons l join public.modules m on m.id = l.module_id
 order by m.sequence, l.sequence;
```

**Expect exactly 16 rows flipping to `true`, and `chars` growing on those 16 and no others.** Then confirm one end to end:

```sql
select substring(content from '(?n)^##[[:space:]]+Activity[^\n]*') as heading,
       length(content) as chars
  from public.lessons l join public.modules m on m.id = l.module_id
 where m.sequence = 2 and l.sequence = 6;
```

**Expect `## Activity 1 — The credit assessment MAP output`** for T2-S06.

---

## 6 — The gap register — everything standing between here and frontend work

**The Founder's instruction: close every gap first, then do the front end.** This is the list, so "every gap" is countable rather than a feeling.

| # | Gap | Lane | State |
|---|---|---|---|
| **G1** | `0101_activity_submissions.sql` sits on an `arena/*` branch, not `main` | **Lane Platform** | commit exists (`bd948a5`); **PR not opened** |
| **G2** | The activity endpoints sit on an `arena/*` branch, not `main` | **Lane API** | commit exists (`51fce1d`); **PR not opened** |
| **G3** | The table is not in the repo's chain as applied truth | **Lane Platform** | **applied to production directly**; the file is the record |
| **G4** | 16 lessons have no `## Activity` heading, so no form renders | **Lane Platform** | **this packet, `0102`** |
| **G5** | `T1-S01` and `T1-S02` render a prose activity with **zero fields** — nothing to answer, no response possible | **Lane Platform** | **not in any packet yet** |
| **G6** | The front end has no submit path — "Submit activity" advances the segment | **Lane Frontend** | after G1–G5 |

**G5 is the one nobody has scoped.** Two lessons in Tier 1 — the first two a learner ever opens — have a display-only activity. **They are not part of the 16** because they have no `self_paced_activities` at all. **Closing "every gap" without naming them would leave the first two lessons of the programme as the only ones in the whole course with nothing to do.**

---

## 7 — Done means

- **`0102` exists**, derived from `guidance`, with the anchor fallback chain and the no-op detector.
- **Pre-flight reports `would_change = 16`.**
- **Applied to production**, notice line reports **16 updated**, and the skip list names **S01, S02 (no definition)** plus the 7 already-revealed lessons.
- **Verification reports 16 `true`**, and `chars` grew on those 16 only.
- **T2-S06's heading reads `## Activity 1 — The credit assessment MAP output`.**
- **No `self_paced_activities` changed. No `activity_content` touched. No frontend change.**
- **A Tier 2 lesson opened in the browser shows a fillable form — verified by eye.** The heading existing and the form rendering are different claims, and this programme has been burned by the difference.


---

## 8 — RESULTS, 3 November — applied and verified

**Pre-flight, run by Lane Platform against production:** `would_change 16 · already_has 7 · no_definition 2 · missing_anchor 0 · total 25`. **Row count 16.** The four anchors per lesson matched §4 exactly: **T1-S10 `has_programme_close = true, has_session_close = false`** — the case v1.0 got wrong — and **S05/S06/S07 `has_appendix = true`**.

**Applied via connector** (rolls back on failure, records in the ledger).

**Verified after, by query:**

| Check | Result |
|---|---|
| Lessons with an Activity heading | **25 of 25** |
| Placements inserted | **16** |
| Duplicates | **none** — 16 lessons hold exactly one Activity heading, 9 hold two |
| T2-S06 order | `## Hour 3 …` → **`## Activity 1 — The credit assessment MAP output`** → `## Appendix …` → `## Session close` |
| T1-S10 | inserted before **`## Programme close`** — the anchor v1.0 would have missed |
| Paragraph provenance | T2-S06's paragraph is its own `guidance` field, verbatim |

**The anchor order did real work, not just defensive work.** In S05–S07 a `## Session close`-gated insert would have placed the activity **after the appendix** — reference material a learner reads last. The measured order put it where the lesson actually ends its teaching, and it was the right call for a reason the v1.0 packet could not have given.

**`(?n)` compiled on first attempt.** Had it been `(?m)`, the DO block would have errored; had the flag been dropped, `^` would match only at string start and **sixteen lessons would have been skipped as `already-has-activity`, reported as a clean run.**

### What this does NOT mean

**`has_activity_heading = true` for all 25 is now true and misleading (N-250).**

- **23 lessons:** the heading matches a `self_paced_activities` entry → parser attaches the schema → **a fillable form renders.**
- **`T1-S01` and `T1-S02`:** a `## Activity` heading with prose and **no definition** → **nothing to answer.** The heading is real; the form is not.

**A single boolean across the curriculum now reads as uniform success.** Any future audit must count **headings that match a definition**, not headings — the same defect as the "9 activities" figure, in a new column. **G5 stays open because of this, not despite it.**

### And criterion 4 now fails in a louder way

**Table** live · **endpoint** committed but unmerged · **headings** live · **submit call** absent.

**A learner opening a Tier 2 lesson today sees a fillable form, types an answer, presses Submit, and the lesson advances with the answer going nowhere.** Before this migration the form did not appear; **now it appears and lies.**

**That is a worse demo and a better problem** — the failure is now one the Founder can show in ten seconds rather than one only the database can prove.
