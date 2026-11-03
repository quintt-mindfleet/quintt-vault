---
title: "BUILD-CONTENT-018 — The sixteen lessons need a heading, not a rewrite"
type: build-packet
status: active
version: v1.0
date: 2026-11-03
owner: Engineering
classification: internal
agent_scope: internal-exclude
changes_repository: false
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-CONTENT-018-sixteen-activity-headings-v1.0.md"
tags: [content, activity, migration, lane-1, criterion-4]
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

Each row is one section to insert. **`match_title` is the heading text, verbatim.**

| # | Lesson | Heading to add (`## …`) |
|---|---|---|
| 1 | T1-S10 | `Activity 1 — <read from frontmatter>` |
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

**T1-S10 must be read first** — it is the only Tier 1 lesson in the set and its `match_title` was not queried in this pass. **Do not assume it follows the pattern.**

---

## 4 — Where the section goes

**Not at the end.** A learner reads the block, then does the activity — so the section belongs **after the block it examines, before `## Session close`**.

**Placement rule, in order of preference:**

1. **After the last `## Hour 2 …` / `## Block …` section** it examines.
2. **Immediately before `## Session close`** if the structure is ambiguous.
3. **Never inside `## Appendix …`** — that is reference material, not a stage of the lesson.

**Every one of the 16 has a `## Session close` heading, so rule 2 always has an answer.** That matters: it makes the migration mechanical even when the pedagogy is ambiguous.

---

## 5 — The migration

**File:** `supabase/migrations/0102_activity_sections_tier2.sql`

**Sixteen `UPDATE public.lessons SET content = …` statements, each appending one section. One per lesson, addressed by `(module.sequence, lesson.sequence)` — never by title**, because titles contain an em dash and `WS-T1-S10 — …` has been retyped wrong before.

**Shape per lesson:**

```sql
-- T2-S06 — NIST AI RMF
UPDATE public.lessons l
SET content = replace(
      l.content,
      E'\n## Session close',
      E'\n## Activity 1 — The credit assessment MAP output\n\n'
      '<one short paragraph derived from that activity''s guidance>\n'
      E'\n## Session close'
    )
FROM public.modules m
WHERE m.id = l.module_id
  AND m.sequence = 2 AND l.sequence = 6
  AND l.content LIKE '%## Session close%'
  AND l.content NOT LIKE '%## Activity 1 —%';
```

**The two guards are not decoration:**

- `AND l.content LIKE '%## Session close%'` — **if the anchor string is absent, `replace()` is a no-op and the statement would silently succeed.** A migration that reports success without changing anything is the exact failure this programme keeps finding.
- `AND l.content NOT LIKE '%## Activity 1 —%'` — **makes the migration idempotent.** Re-running must not insert a second section.

**And the verification must count, not assume:**

```sql
select m.sequence, l.sequence,
       (l.content LIKE '%## Activity 1 —%') as has_activity_heading,
       length(l.content) as chars
from public.lessons l join public.modules m on m.id = l.module_id
order by m.sequence, l.sequence;
```

**Expect 16 rows flipping to `true`.** Nothing else should change.

---

## 6 — What this does NOT fix

**Adding the heading makes the form appear. It does not make the answer persist.**

Three separate failures remain, in order:

| # | Missing | Owner | State |
|---|---|---|---|
| 1 | ~~A table~~ | lane 1 | **DONE** — `activity_submissions` live, smoke-tested |
| 2 | An endpoint | lane 2 | **written, uncommitted** — 3 files, 12-case harness green |
| 3 | A front end that calls it | lane 3 | **not started** — `ActivitySegment.tsx:84` calls `onContinue`, not `fetch` |
| 4 | The heading that reveals the form | lane 1 | **this packet** |

**Criterion 4 passes only when all four are true.** Stating them together is the only way to avoid the trap this programme has hit repeatedly: a component built, deployed and never exercised reading as complete.

---

## 7 — Done means

- **`0102` exists**, 16 statements, each with the anchor guard and the idempotency guard.
- **Applied to production**, and the verification query reports **16 `true`**.
- **`length(content)` grew for those 16 rows and no others.**
- **A Tier 2 lesson opened in the browser shows a fillable form** — verified by eye, not by query. **The heading existing and the form rendering are different claims.**
- **No `self_paced_activities` changed. No `activity_content` touched. No frontend change.**
