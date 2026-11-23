---
title: "BUILD-B2 — FDE Assessment Item Bank"
version: v1.3
date: 2026-11-13
needs: "N-594 (Plan Workstream B row B2: pool ≥ 15/lesson D23 · D24 AG-as-SME · quotes exact-and-contiguous N-60 · global binding extended to FDE N-53)"
depends: "B1 closed (36 lessons live on RDS+local); debris map schema facts; Plan rows B2/D23/D24; Canon N-60/N-53"
status: SCOPED (recon vault-side complete; P0 probe out for founder run)
agent: arena-agent-strand (vault-side); founder-local runner applies
tags: [fde, packet, assessment, N-594, D23, migration]
---

# BUILD-B2 — FDE Assessment Item Bank

**One line:** every FDE lesson gains a machine-bound assessment pool of **≥15 items** — 240 authored items already exist in the five
Mastery Banks (8/lesson), so ≥300 more are authored vault-side through the same machinery B1 proved:
hash-locked records → deterministic emission → one-transaction migration → counted verification.

## §1 Recon findings (13-Nov, vault-side — all read, not assumed)

| # | Finding | Evidence |
|---|---|---|
| F1 | Five strand Mastery Banks exist fully authored: `02_Apparatus/Assessment-Bank/F{1..5}-Mastery-Bank-v1.0.md`, 29–56 KB each | directory listing |
| F2 | Bank shape: `F{strand}-U{unit}-{MCQ\|SA}-{nn}` ids; 18 MCQ + 6 SA per unit; rationale line under each key; per-§5 coverage matrix maps **6 MCQ + 2 SA = 8 to every lesson** | F1 bank §1–§5 |
| F3 | Item doctrine authored at bank level: distractors = plausible misreadings; A–D balance (defect O-F1-03 recorded, not concealed); SA formative-only, canonical_answer revealed post-submit (AE-D4); answer keys leak-proof via delivery stripping (AE-D5); items must trace to a SMART learning outcome — off-outcome items were REMOVED at authoring | F1 bank §1, §5, changelog |
| F4 | D23 target: **≥15 items/lesson** → per unit 45 → **36 lessons = 540 items minimum**; banks supply 240 → **≥300 new items to author** (new items extend the SAME conventions: same id scheme continuing the nn sequence, distractor doctrine, outcome-traced) | Plan B2 row + F2 |
| F5 | N-60: every item carries a **`source_quote`** that is exact-and-contiguous in its canon chapter's learner-facing body — verifier can substring-assert containment | Plan B2 row; BE-068-era doctrine |
| F6 | Target tables measured (B1 debris map): `assessment_items` (uuid id, lesson_id), `assessment_item_keys` (`item_id`-keyed: correct_option / canonical_answer / rationale; NO surrogate id), `assessment_attempts` holder (CASCADE) | Results §4 event 2abc |
| F7 | Full column detail of `assessment_items` on the living AG rows NOT yet measured → probe P0 (below); until it lands, nothing is INSERT-designed | this packet |
| F8 | N-53: `global_item_binding` assertion table exists (0103-era? migration 0099 named `global_item_binding`) — FDE lessons must extend the binding chain: every lesson proven ≥15 bound items post-apply | Plan B2 row; P0.3 probe |

### §2a P0 results (founder PDF paste, quote-proof transit — new paste discipline noted)

| Block | Result |
|---|---|
| P0.1 `assessment_items` | 14 cols; NOT NULL sans default = `lesson_id, type, question, answer_schema(jsonb)`; `status` defaults `'draft'`; **`source_quote` + `lesson_content_md5` exist (nullable)** — N-60 is a schema citizen; `reviewed_by/at` + `batch_id` = the D24 SME-sign-off trail |
| P0.2 `assessment_item_keys` | 5 cols exactly as debris-map: `item_id, correct_option, canonical_answer, rationale, created_at(default)` |
| P0.3 `global_item_binding` | **0 rows — no such public table;** migration `0099_global_item_binding.sql` must create a differently-named object (view/fn/assertion) → resolve in P0b.2 |
| P0.4 AG per-lesson | **every one of 25 lessons carries exactly 15 items** — the D23 convention is LIVE, not aspirational |
| P0.5 parity | **ag_items = ag_keys = 375 — strict 1:1** |
| P0.6 | my defect (`coalesce(ks,-)` bare operator — DO never compiled; rc=3, runner stopped correctly) → fixed in `BUILD-B2-P0b-item-columns.sql` |

**P0b (shipped):** fixed per-column walk + binding-object name resolution + type distribution + quote/md5 fill rates, all AG-scoped.

## §2 Probes (read-only; founder-run; SQL-by-file doctrine)

`04_Learner-Pack/tools/BUILD-B2-P0-item-shape.sql` — column details (`assessment_items`, `assessment_item_keys`, `global_item_binding`),
AG per-lesson item counts (the living ≥15 convention — measured, not asserted), keys-vs-items population parity, and a per-column
population walk over the AG rows (types/lengths/jsonb key names only — zero item text crosses the wire; per-column EXCEPTION isolation).

**Stop conditions before any writing:** any AG lesson measured at 0 items while live (would contradict D23's convention and
needs a founder call on what the item engine actually consumes), any P0 contradiction of §1-F6.

### §2b P0b results (13-Nov; clean sweep, rc 0)

**§3's column contract is now fully measured**, not assumed:

| Datum | Value | Design consequence |
|---|---|---|
| `type` vocabulary | `multiple-choice` — **375/375 exclusive** (no SA exists on AG) | D24 ruling needed: FDE banks carry 60 SA; engine's SA rendering unproven. **Recommendation: DB pool = MCQ-pure** (type `multiple-choice`, `answer_schema={'options':[…]}`); SA authored INTO the vault records but emission-held until SA rendering is evidenced |
| `answer_schema` keys | `options` (only key observed) | emission shape exactly `{options:[A..D]}` |
| `lesson_content_md5` | 375/375 filled (32-char md5) | **N-51 native slot: B1 register's md5(lc) per lesson drops in verbatim** — items chain-pinned to lesson bytes |
| `source_quote` | 375/375 (avg ≈99 chars) | N-60 fill is AG-standard; FDE matches via emit-time containment assert (G2) |
| `status` / `reviewed_at` / `batch_id` / `difficulty` | 375/375; `status` ≈ 8 chars (≈`reviewed`); `reviewed_by` 0/375 (system-reviewed) | FDE items arrive `status='reviewed'`, `reviewed_at=now()`, `reviewed_by NULL`, `batch_id='B2-20261113'`; difficulty vocab probed next (P0c) |
| binding object | **`global_item_binding` does not exist on Aurora** (any schema-object named like it absent) | N-53's binding is likely an assertion FUNCTION/DO in 0099 — resolve by reading `supabase/migrations/0099_global_item_binding.sql` in the platform checkout (local file, no DB needed) |

**Residual micro-probe P0c (ships with this):** options element shape (text vs object), difficulty/status vocabularies, batch_id pattern — AG-scoped, measurement-only — plus the 0099 grep read alongside.

### §2c P0c results (13-Nov; rc 0) — emission contract fully measured

| Datum | Value | Consequence |
|---|---|---|
| `status` vocabulary | **`approved` — 375/375** (not 'reviewed') | FDE items emit `status='approved'` |
| `difficulty` | `easy 127 / medium 149 / hard 99` | vocab `{easy,medium,hard}`; tag per record at ingest |
| options shape | 4-element array, elements are objects `{key,text}` (exclusive, 375/375) | emitted `answer_schema={'options':[{key,text}×4]}` exactly |
| `batch_id` | `t{unit}-w{wave}-{yyyymmdd}` | FDE: `B2-{date}` per emission wave |

**(B) 0099 resolved (local read, no DB):** `0099_global_item_binding.sql` contains **no CREATE** — it is a pure `DO $$ … $$` assertion over `lessons`/`assessment_items` raising `'item binding failed: …'` on md5/quote drift. N-53 is **enforced at migration time, not by a persistent object**. → G6 = "an 0099-style assertion migration that passes at emission time"; B2 ships `BUILD-B2-G6-binding-assert.sql` in the same shape.

### §2d First bank-ingest proven (F1-U1 → F1.1.1)

`05_Assessment-Pack/` created with `_schema-v1.md` + `tools/ingest_F1U1_L1.py`; **8 records written, 6 emission-eligible, all quotes N-60-verified** against lesson bytes (whitespace-normalised containment — markdown hard-wraps don't defeat it). **NEW DEFECT O-F1-04 (recorded-not-concealed):** bank MCQ-02 (float) and MCQ-05 (subprocess) test distinctions absent from the lesson body — §5's "field notes" never shipped into the pack (`subprocess` grep: bank only). Records flagged `quote_gap: true`, emission-excluded; **B2 surplus-wave items cover the per-lesson count (G1) — and this defect class must be swept across all 240 banked items at ingestion** (ingest tool's containment assert is the detector).

## §3 Design contract (written against §1; P0 answers may adjust column lists but not these invariants)

1. **Vault records:** `03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/05_Assessment-Pack/<strand-dir>/<chapter-slug>.items.md` — one per lesson, machine-parseable blocks per item: `item_id`, `type`, `stem`, `options` (MCQ), `correct_option` | `canonical_answer`, `rationale`, `outcome_ref`, `source_quote`.
2. **Bank ingestion first** (240 items, authored-and-defect-logged, never silently rewritten), then **gap authoring** to reach 15/lesson — same conventions, same id scheme, continuing sequences (no renumbering ever).
3. **Split keeps AE-D5's contract:** `learner_content` never carries keys; keys live only in `assessment_item_keys`; emission cross-checks that no record's quote or stem leaks a key field into content columns.
4. **Emission:** `tools/emit_items.py` sibling of `emit_migration.py` — pinned uuid5 item ids, quote-containment + counts + distribution asserts inside the transaction, checksum register, D4-style readback file.
5. **Rollback:** DELETE by pinned ids (`assessment_item_keys` first, then `assessment_items`) — measured CASCADE-safe (attempts holder confirmed 0-refs on FDE rows pre-apply via probe).

## §4 Gates (all green or nothing applies)

- G1: 36/36 lessons with ≥15 items each (540+ total; ≥240 bank-ingested + authored tail).
- G2: quote containment — every `source_quote` is a substring of its canon chapter's body bytes (authoring-time AND emit-time double-check).
- G3: keys never in content columns (emit-time scan).
- G4: rollback-equivalence — DELETE-by-id reproduces the pre-apply state.
- G5: A–D distribution report per unit appended to the results (defects recorded, per O-F1-03 precedent — recorded, not concealed).
- G6: post-apply binding assertion per N-53 style — count(bound items)/lesson ≥15 on the live DB.

## §5 Rollback (sketch — refined at emission)

`DELETE FROM assessment_item_keys WHERE item_id IN (…pinned…); DELETE FROM assessment_items WHERE id IN (…pinned…);` — register in the packet's checksum file.

## §6 Sequence

P0 probe (founder) → strand-by-strand record authoring (F1→F5; each unit cell = bank ingest + gap items, ≤3-lesson bounded contexts) → gates G1–G3/G5 vault-side → emit → founder apply → D4 readback → Results doc + SME sign-off line (D24).

| Version | Date | Note | By |
|---|---|---|---|
| v1.3 | 2026-11-13 | P0c landed: status='approved', difficulty {e,m,h}, options = 4×{key,text}, batch `t{n}-w{m}-date`; 0099 = time-of-migration DO assertion (G6 shape settled). First ingest proven: 8 F1.1.1 records, defect O-F1-04 (2 bank items' distinctions never shipped in lesson body) recorded; ingest assert = sweep detector. |
| v1.2 | 2026-11-13 | P0b landed: items schema fully measured; `lesson_content_md5` is the chain-native slot (B1 register reuse); type vocabulary = multiple-choice only → **MCQ-pure recommendation, SA emission-held pending founder ruling**; binding object absent on RDS → local-file resolution. P0c micro-probe shipped. |
| v1.1 | 2026-11-13 | P0 landed (①-⑤): 15/lesson live across all 25 AG lessons; 375=375 item:key parity; items carry answer_schema jsonb + source_quote + md5 cols; binding object name unresolved → P0b. P0.6 one-char defect absorbed (mine). |
| v1.0 | 2026-11-13 | Packet scoped on vault-side recon (banks inventory, §5 coverage matrices, AE-D4/D5 conventions, D23 gap arithmetic 240→540+, target-table facts from the B1 debris map). P0 item-shape probe shipped for founder-run. | arena-agent-strand |
