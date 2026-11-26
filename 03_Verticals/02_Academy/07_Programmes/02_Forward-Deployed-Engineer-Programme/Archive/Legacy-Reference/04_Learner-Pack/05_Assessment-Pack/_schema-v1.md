---
name: Assessment-Pack schema v1
type: schema-contract
status: draft
version: v1.0
created: 2026-11-13
owner: masterpod
applies_to: BUILD-B2 (N-594)
---

# Assessment-Pack record schema — v1

This directory (`05_Assessment-Pack/`) holds the **machine-parseable item records** — one per authored item — that `tools/emit_items.py` reads to materialise rows in `assessment_items` + `assessment_item_keys`.

## Record = one YAML-filed item

Every FDE item banked in `02_Apparatus/Assessment-Bank/F{n}-Mastery-Bank-v1.0.md` gets a mirror file here, named `<item_id>.yml`, with exactly these keys:

| Key | RDS target | Notes |
|---|---|---|
| `item_id` | — (join key to keys row + traceability) | `F{strand}-U{unit}-{MCQ\|SA}-{nn}`; stable, never reused |
| `lesson_ref` | `lesson_id` (uuid) | resolved at emission against the B1 checksum register (`lesson_id ↔ md5(lc)`) |
| `type` | `type` | `multiple-choice` for emission waves in wave-1; `short-answer` records accepted but emission-held pending founder ruling + engine SA evidence |
| `stem` | `question` | text |
| `options` | `answer_schema` = `{options:[{key,text}, …]}` | exactly 4 elements, keys `A..D`, each object `{key,text}` (measured AG shape) |
| `key` | `assessment_item_keys.correct_option` | single letter `A..D`; **never present in emitted item content** (gate G3) |
| `canonical_answer` | `assessment_item_keys.canonical_answer` | SA only |
| `rationale` | `assessment_item_keys.rationale` | per-key rationale |
| `outcome_ref` | — | strand lesson-outcome id (traceability; not an RDS column) |
| `source_quote` | `source_quote` | **N-60 exact-and-contiguous** substring of the lesson's canon markdown; emit-time containment assert (gate G2) |
| `difficulty` | `difficulty` | vocabulary `easy|medium|hard` (measured AG) |
| `status` | `status` | emitted as `approved` (measured AG — all 375 live AG rows are `approved`) |

Emission sets `reviewed_by NULL` (system-review precedent), `reviewed_at=now()`, `batch_id='B2-20261113'`, and `lesson_content_md5 = md5(lc)` at **emission time** from the register (never hand-copied into records).

## Emission waves

- **Wave-1 (this build):** `type='multiple-choice'` records only. SA records ingest into the vault but are **emission-held** until the founder's MCQ-pure-vs-mixed ruling lands; wave-2 emits them only after engine-side SA rendering is evidenced.
- No renumbering of bank ids; new items extend the per-strand sequences (`F1-U1-MCQ-19`, …).

## Gates (packet §4) keyed to this schema

G1 per-lesson count ≥15 · G2 `source_quote` ⊆ lesson bytes (containment assert) · G3 key never in emitted content · G4 rollback-equivalence (one-transaction) · G5 A–D distribution report · G6 post-apply 0099-style binding assertion (DO raise on `lesson_content_md5` drift).
