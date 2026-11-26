---
title: "BUILD-B1 — FDE Learner-Content Pack into the Chain (36 lessons / 12 modules / 120 h)"
type: build-packet
programme: fde
workstream: B
lane: B1
tracker_row: N-593
status: authored-awaiting-pack-completion
version: v1.15
last_updated: 2026-11-13
owner: Founder (executor) / Arena agent (author)
classification: internal
related:
  - "[[fde-legacy-removal-and-history-index-v0.1|_Learner-Pack-Manifest-v1.0]]"
  - "[[fde-legacy-removal-and-history-index-v0.1|FDE-Programme-Blueprint-v1.0]]"
  - "[[Lesson-Module-Architecture-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[Academy-Phase2-Execution-Plan-v1.0]]"
tags: [fde, build-packet, B1, content-in-chain, migrations, aurora]
---

# BUILD-B1 — FDE Learner-Content Pack into the Chain

> Historical FDE source references in this document now link to the pre-removal Git snapshot. This pointer update does not amend the substantive content. See [[fde-legacy-removal-and-history-index-v0.1]].


> **Objective.** Land the FDE learner-content pack — **12 modules (`U1–U12`), 36 lessons,
> 7,200 minutes** — in the Aurora `academy_production` database as **one append-only chain
> migration**, sourced 1:1 from the vault pack at
> `03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/04_Learner-Pack/` (manifest: `_Learner-Pack-Manifest-v1.0.md`),
> and retire the static `fde-syllabus.ts` JSON (I-04) in favour of the DB-backed pack.
> Content-in-chain per N-200; activity shape per N-216; chain-is-truth per BUILD-CONTENT-008.
>
> **Executor: the Founder, locally.** `academy-platform` is not reachable from the agent's
> sandbox (host-restricted; verified 13-Nov). This packet is written so every step runs in the
> founder's own checkout and against the live estate `db.internal.quintt.co.in` (post-A3).

---

## §0 Fixed facts (banked this phase — do not re-derive)

| # | Fact | Source |
|---|---|---|
| F1 | Canon complete: **36/36 chapters** on disk, incl. the F5.3 trilogy (authored on the prior sprint branch, merged in PR #219, `71cf440`). Layer composition measured: A 18 / B 2 / C 16 = 50/6/44 — matches Blueprint §3.3 target and moat floor | B1 recon scan, manifest §4 |
| F2 | Every chapter: 200 min, 7 segments (hook / 4–5 content / one `Lab:` activity / closer "What You Now Know"), one activity segment whose title string matches its `##` heading exactly | scan, manifest §4 |
| F3 | Renderer binds sections to segments by heading text; activity schemas resolve via `self_paced_activities[].match_title` (normalized-equals heading) | Lesson-Module-Architecture §7.2, N-342 |
| F4 | A heading without a matching `match_title` renders as prose with nothing storable — the G5/N-246/N-250 defect class this pack must not re-introduce | N-216, N-246, N-250 |
| F5 | The AG estate's `frontmatter` JSONB field set: `match_title`, `type` (`classification` \| `scenario_analysis` \| `multi_part_response` \| `checklist`), `guidance`, `completion_rule`, `fields[]{id,label,instruction,type,required,placeholder[,options]}` | N-216 |
| F6 | **Chain-head caution, live:** `0101` collided twice; `0102_activity_sections_tier2` is applied but exists in no repository; BUILD-CATALOGUE-021 Part B.0 reserved `0104` and mandates *read the head before naming*. Next number must be read, not assumed | N-365, N-379 |
| F7 | `supabase db push` against this project is **forbidden** (ledger stops at `0061`; `0062–0100` applied unrecorded; push would re-apply) — every migration applies by paste-through-ledger-registered psql or the established apply route, never by bulk push | N-228 |
| F8 | Estate: API + tutor read Aurora `academy_production` @ `172.31.19.77` via `db.internal.quintt.co.in`; `programmes` row `fde` exists (CATALOGUE-021, smoke-verified in N-374) | Results docs, 13-Nov |
| F9 | `modules.programme`, `enrollments.program`, `payments.sku`, `certificates.program` checks all accept `'fde'` | N-373/N-374 |
| F10 | Recon defect corrected same-day: an early `find` showed 33 chapters vs Blueprint's 36-rooted count — root cause was a partially-materialized sandbox tree; registers/INDEX already listed all 36 (register lines F5.3.1–F5.3.3 PASS). Instrument lesson banked | this packet, §H |
| F11 | Canon defect, minor: F4.1.2 frontmatter lacks `sandbox_required`. Lab intro proves intent: *"60 minutes. Browser Python."* → value `pyodide` | manifest G6; §D7b |

---

## §1 What changes

| Surface | Change | Where |
|---|---|---|
| `modules` | +12 rows (`fde-u01`…`fde-u12`, `programme='fde'`, `order_index=week`, title/description per manifest §3) | one migration |
| `lessons` | +36 rows (learner_content + frontmatter JSONB from pack records; module binding by slug lookup) | same migration |
| hash gates | per-row content assertions at insert | same migration (DO blocks) |
| frontend | retire `fde-syllabus.ts`; `/programmes/fde` syllabus renders from API | frontend repo, §D6 |
| FDE canon | F4.1.2 one-key completion (`sandbox_required: pyodide`) | vault, §D7b |

Nothing else moves. No schema change. No auth change. No tutor change (reindex is N-616, after B1).

---

## §2 Phase 0 — probes (read-only; run all before any write)

> **v1.1 — run the probes from the committed file, never from a chat paste.** First P0 attempt (13-Nov) died in transit: the paste channel stripped every single quote (`table_name='lessons'` → `table_name=lessons`, `string_agg(k, ',')` separator destroyed, `->'segments'` keys lost) and psql sat on an unterminated continuation prompt; nothing executed. Probes now ship as `03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/04_Learner-Pack/tools/BUILD-B1-P0-probes.sql` — pulled with the repo, byte-exact. **Doctrine recorded: SQL never crosses chat paste.**
>
> **v1.1 — chain-head answered (repo side):** head = `20261106120000_me_analytics_foundations.sql`; `0101_activity_submissions` + `0102_activity_sections_tier2` + the strip as `20261104150000_learner_content_strip_vault_paths.sql` all present — the N-365 `0101` collision class is historically resolved and N-379's rename is confirmed in-tree. `0103`/`0104` never existed as files; the three newest migrations are date-prefixed, so **the B1 migration is named date-prefixed** (`YYYYMMDDhhmmss_fde_learner_content_pack.sql`, version string recorded in the ledger identically). P0.3's '01xx max+1' fallback is retired.

**P0.1 — column shapes.** Against `academy_production`:

```sql
SELECT ordinal_position, column_name, data_type, is_nullable
FROM information_schema.columns WHERE table_name = 'lessons' ORDER BY ordinal_position;
SELECT ordinal_position, column_name, data_type, is_nullable
FROM information_schema.columns WHERE table_name = 'modules' ORDER BY ordinal_position;
```

**P0.2 — living exemplar.** Dump the *actual* shape of one AI-Governance lesson row (headings
redacted from output; report keys + lengths only):

```sql
SELECT l.id, l.title, m.programme,
       length(l.learner_content) AS lc_len,
       (SELECT string_agg(k, ',' ORDER BY k) FROM jsonb_object_keys(l.frontmatter) k) AS fm_keys,
       jsonb_array_length(COALESCE(l.frontmatter->'segments','[]'::jsonb))  AS seg_n,
       jsonb_array_length(COALESCE(l.frontmatter->'self_paced_activities','[]'::jsonb)) AS act_n
FROM lessons l JOIN modules m ON m.id = l.module_id
WHERE m.programme = 'ai_governance' ORDER BY l.id LIMIT 1;
```

The insert statement is designed to the probe answers, not to this packet's assumptions. If the
probe contradicts the pack's frontmatter field list, **stop and report back** — do not adapt silently.

**P0.3 — chain head.** In the `academy-platform` checkout, current `main`:

```bash
ls supabase/migrations/ | sort | tail -8
git log --oneline -5 -- supabase/migrations/
```

The new migration takes `head+1`; if the head is ambiguous (date-prefixed vs `01xx` mix —
N-365/N-379), name it `0105_fde_learner_content_pack.sql` unless the head already exceeds that,
in which case `max+1` and note the deviation in the results doc.

**P0.4 — empty-surface check (idempotency precondition):**

```sql
SELECT count(*) AS fde_modules FROM modules WHERE programme='fde';
SELECT count(*) AS fde_lessons FROM lessons l JOIN modules m ON m.id=l.module_id WHERE m.programme='fde';
```

Both must be `0`. Non-zero → stop; the pack has already (partially) landed — reconcile instead of inserting.

**P0.5 — programmes anchor:** `SELECT slug FROM programmes WHERE slug='fde';` → exactly one row.

---

## §2b P0 findings (13-Nov eve) — reconcile probes P1.5a/b

> Probes ran clean from the committed file (runner: no-fabrication line held; merge-thrash resolved on fresh pull). **DB-side gates green:** `fde_modules=0`, `fde_lessons=0` (empty surface), `programmes.slug='fde'` present, ledger tail date-consistent. **P0.1 contradicts the original INSERT column design** (expected outcome of running probes): `lessons` exposes `content` + `hook_content`/`activity_content`/`session_closer_content`, with NOT NULL `frontmatter`/`learner_content`/`skill_tags`; living AG exemplar (WS-T2-S06, lc_len=17909) carries fm keys `layer,pillar,segments,self_paced_activities,tier,total_minutes` (seg_n=10, act_n=1).

> **Stop-and-reconcile engaged.** Before D2 emission, founder runs `04_Learner-Pack/tools/BUILD-B1-P1p5a-column-detail.sql` (full column detail incl. defaults + the NOT NULL list) and `…-P1p5b-column-content.sql` (per-column population on the living AG exemplar — lengths/prefixes only). The migration payload stays **2-column basis (`frontmatter`+`learner_content`)** with `skill_tags` defaulting `'{}'` unless the reconcile evidence shows a living convention; whether `content`/`*_content` co-populate is decided in the apply-time column-basis note written from P1.5 answers. This keeps the hash basis stable (manifest v1.1 table is fm/lc).

## §2c P1.5 results + column-basis decision (13-Nov night)

**P1.5a (rc 0)** — `lessons` 12 columns; NOT NULL without defaults = exactly `module_id, title, sequence` (`id`, `created_at`, `skill_tags` default).

**P1.5b (rc 3, self-recovered by founder)** — 25 AG living rows measured: Tier-1 lessons populate `hook_content`/`activity_content` (e.g. 573/1238, 362/2582 chars), Tier-2 carry empty hook/activity (len 0) with populated `session_closer_content` (900–2000); `frontmatter` 3–13 KB; `skill_tags` 20–31 chars (topic-shaped, e.g. `{nist,ai-rmf}` class). One probe line failed on evidence: `modules.name` → real column `title`. Script corrected in-vault (name→title); transcript retained as evidence. Modules observed columns: `id` (uuid), `title`, `programme`, `description`, `sequence` (+2 unprobed).

**Column-basis decision (the apply-time note, now decidable on evidence):**
- **Lessons INSERT basis:** `module_id, title, sequence, frontmatter, learner_content` — the three required columns + the two hash-locked payload surfaces.
- **Omitted, deliberately:** `id`/`created_at` (defaults); `skill_tags` (default `'{}'` — canon `tags:` are vault-classification tags, `canon/fde/strand-F1/layer-A/unit-U1/academy`, NOT the topic-shaped AG convention; no authored FDE skill taxonomy exists; inventing one inside a mechanical emission is barred. A later refinement migration can derive them from `frontmatter` if/when FDE skill tags are authored); `content`, `hook_content`, `activity_content`, `session_closer_content` (not uniformly load-bearing in the living rows — Tier-2 leaves hook/activity empty — and the pack deliberately bundles hook→activity→closer into `learner_content` + `frontmatter.segments[]` per manifest T1–T8; co-populating would fork the hash basis).
- **modules basis:** `title, programme, description, sequence` (+`slug fde-uNN` if P1.5c shows a slug column; `order_index` mention in earlier §design was an unverified assumption — reconciled by P1.5c-1).
- **Residual probes:** `BUILD-B1-P1p5c-modules-and-sequence.sql` (modules full detail + AG `lessons.sequence` convention — within-module vs global — before emission fixes `sequence` values).

**P1.5c (rc 0)** — `modules` 7 columns: `id` defaults `gen_random_uuid()`; must-supply = **`tenant_id, title, sequence`**; `created_at` defaults; `description` nullable; `programme` **defaults `'ai_governance'` → FDE inserts set `programme='fde'` explicitly**. Sequence convention confirmed **within-module 1..N** (Tier 1 = 1–10, Tier 2 = 1–15) → FDE lessons sequence 1..3 per module (3 lessons/unit). `skill_tags` = single-element array from a small curated vocabulary (AI Risk Literacy / AI Governance Frameworks / AI Regulation & Compliance / Cross-functional Governance) — confirms the omit decision: FDE has no authored entries in that controlled vocabulary and a mechanical emission must not coin them.

**Open requirement → P1.5d:** modules need `tenant_id`. Design decision: **resolve dynamically by slug at apply time** (`(SELECT id FROM tenants WHERE slug=…)` with count assert) because the same file runs on local postgres AND Aurora and `id` is `gen_random_uuid()` per environment — a hardcoded UUID fetched from one box can be wrong on the other. Probe `BUILD-B1-P1p5d-tenant-resolution.sql` (tenants shape + cardinality + slugs + AG single-tenant confirmation) decides dynamic-vs-fallback; founder already offered the UUID shape as fallback.

**D2 emission engine built and validated (armament stage).** `04_Learner-Pack/tools/emit_migration.py` emits the full-36 single migration + `BUILD-B1-D4-verify.sql` + a checksum register (pinned uuid5 module/lesson ids, md5(lc) table) into `04_Learner-Pack/migration/`. Validation results on a test emit (dummy slug; artefacts discarded, not committed): identical bytes across two runs (determinism); 12/36/36 insert counts; all 72 embedded frontmatter payloads parse as JSON; 36 md5 asserts + 36 jsonb-equality asserts; minutes recount 7,200 inside the file. Design finalisations written into the engine: modules have **no slug column** (P1.5c) → ids pinned deterministically `uuid5(NAMESPACE_URL, fde/unit/U{n} & fde/lesson/{cid})`, recorded in the register so rollback DELETE per §5 is exact; fm asserts use **jsonb semantic equality** (jsonb normalises key order — an offline md5 of the stored rendering isn't reproducible; `=` on jsonb is stronger); lc asserts use md5(text) which is byte-exact; fm is YAML→JSON at emission (PyYAML) with a manifest-hash cross-check before any write; ledger row inserted with `ON CONFLICT DO NOTHING` (keeps `db push` reconciliation clean on both environments). Scope per founder call: **full 36 in ONE migration** (strand-slicing rejected — ceremony is per-migration not per-row; AG-completion gating already stages learner exposure). 12 module titles provisionally signed via the same go-ahead; amendable at apply-review. **Final emit is one command pending P1.5d tenant answer only.**

**P1.5d landing + emitter ready (final pre-emit state).** P1.5d found: `tenants` = `id, name, created_at` — **no slug column; tenant_count = 3** (sandbox box is not single-tenant); d-3 errored as expected under ON_ERROR_STOP and d-4 never ran. Emitter updated: `--tenant-mode {slug,name,uuid}`; **name mode** resolves `SELECT id FROM tenants WHERE name='…'` with a cardinality zero-division guard CTE — environment-proof across local/RDS. Both modes' CTE syntax verified byte-for-byte (one repair absorbed during armament; line-level check now guards paren balance). Residual: which `name` the FDE rows must target = the tenant already carrying AG (`modules.tenant_id`), probed by `BUILD-B1-P1p5e-tenant-by-name.sql` (uniqueness check + minimal-exposure name read; d-4 gap subsumed). Fallback if names aren't unique: `--tenant-mode uuid` with the founder-pasted AG tenant UUID + assert. **This is the last gate on D2 emission.**

**D2 EMITTED (13-Nov night, P1.5e happy path).** Tenant resolved dynamically by name (`MindFleet Academy`, unique 3/3 per P1.5e-1) with cardinality zero-division guard. Artefacts committed: `04_Learner-Pack/migration/20261113160000_fde_learner_content_pack.sql` (1,078,470 bytes; single transaction), `migration/BUILD-B1-D4-verify.sql`, `migration/_checksum-register-20261113160000.md`. Emission verification: byte-identical re-emit (determinism); 36/36/36 inserts+md5+jsonb asserts; all 72 fm payloads JSON-valid; 7,200 minutes in-file; ledger row `'20261113160000','fde_learner_content_pack'` with ON CONFLICT. Operational note absorbed: sandbox ~/.local evicts between snapshots → PyYAML installed workspace-persistent at `/home/user/pylibs` (PYTHONPATH) — rerun-safe. Founder apply per §3 D3 (review header+module titles = the amendment window; then local + RDS).

**D3 gate-fire 1 (local, 13-Nov night) — worked as designed.** Local rehearsal DB stopped at the first precondition assert (`pre: fde modules not empty`): local carries a **stale syllabus-era FDE surface — fde_modules=13, fde_lessons=37, programmes.fde anchor ABSENT** (ledger head identical 20261106120000 → data divergence, not schema drift). Founder runner held the stop rule, verified the platform-chain copy hash-matches the KB copy (8ad5a3af…), asked instead of improvising. **Decision: RDS-first (the verified-clean acceptance surface); local rehearsal reset via a guarded cleanup file (asserts the exact 13/37/no-anchor state before any DELETE — provable no-op elsewhere) shipped as D3b awaiting two shape datums (`\d programmes` + `activity_submissions` lesson-FK check on local). `supabase db reset` rejected (would wipe AG dev fixtures for zero benefit).**

## §3 Build steps

**D1 — pack completeness gate (vault-side).** Run manifest §5 G1–G7. All boxes ticked or this
stops here. (At packet authoring: 1/36 records hashed — production cadence F1→F2→F3→F4→F5.)

**D2 — generate the migration (deterministic, reviewable).** Emitter contract:

- input: `04_Learner-Pack/**/*.pack.md` + manifest §3 module table;
- per module: `INSERT INTO modules (…, slug, title, programme, order_index, description) VALUES (…, 'fde-u01', …, 'fde', 1, …) RETURNING id` captured into a slug→id map (single transaction; `DO` block with variables is fine);
- per lesson: `INSERT INTO lessons (…, module_id, title, learner_content, frontmatter, …) VALUES (…, <idem>, $lc$…$lc$, <yaml→jsonb>, …)` — **dollar-quoted bodies**, frontmatter YAML converted to JSON *as-is* (no key additions/removals);
- per row immediately after insert: content assertion
  `ASSERT md5(learner_content-output) = '<computed>'` inside a `DO $$ … $$` — md5 because the
  chain's existing gate convention is md5 (N-51: `0080–0087`, `0098`); sha256 in the manifest is
  the human-diff basis;
- lessons ordered `week`-major then chapter-index; an `order_index` per module of 1..3;
- the whole file in **one transaction** (`BEGIN; … COMMIT;`) so a failed assert rolls everything back.

**D3 — apply.** Registered apply route only (F7). Capture: file name, row counts, assert results,
duration. Rollback artefact: §5 SQL saved alongside.

**D4 — verification (absolute, DB-level):**

```sql
-- counts
SELECT count(*) FROM modules WHERE programme='fde';                       -- 12
SELECT count(*) FROM lessons l JOIN modules m ON m.id=l.module_id WHERE m.programme='fde';  -- 36
-- order + minutes
SELECT m.order_index, m.title, count(l.id), sum((l.frontmatter->>'total_minutes')::int)
FROM modules m JOIN lessons l ON l.module_id=m.id
WHERE m.programme='fde' GROUP BY 1,2 ORDER BY 1;                          -- 12 rows, 3 lessons, 600 each
-- segment/activity conformity on three samples (first/middle/last)
SELECT l.title, jsonb_array_length(l.frontmatter->'segments') AS segs,
       l.frontmatter->'self_paced_activities'->0->>'match_title' AS match_title
FROM lessons l JOIN modules m ON m.id=l.module_id
WHERE m.programme='fde' AND l.title IN
 ('Python as an Integration Language','Embeddings and Retrieval','Handover and Retrospective');
-- hash spot-check against manifest (three rows, md5 vs token embedded in D2)
```

Then the manifest-hash sweep for all 36 (`md5(l.learner_content)` vs the D2 token table — any
mismatch = rollback and reconcile; chain-is-truth).

**D5 — renderer parse smoke (API-level, no auth surface invented):** `GET /v1/modules` for the
founder's own tenant once an FDE test enrollment exists — otherwise SQL-level D4 closes B1, and
**interactive learner verification defers to the frontend stage** (same doctrine as N-583's
carried citation gate; do not mint tokens to force an early check).

**D6 — retire `fde-syllabus.ts` (frontend repo):**
1. delete the static JSON module and its import; `/programmes/fde` syllabus renders from
   `/v1/modules?programme=fde` (or the established module-list call) with lesson titles from
   `/v1/modules/:id`;
2. acceptance: syllabus page shows 12 units / 36 lesson titles / 200-min badges, and the repo
   grep for `fde-syllabus` returns zero imports;
3. deploy as the next frontend release and close I-04's content-pack half in the tracker row.

**D7 — vault-side completions:**
a. registers/INDEX may reference pack + packet (done at authoring);
b. **F4.1.2 canon patch** (`sandbox_required: pyodide`, evidence F11) — one-key diff, then
   regenerate that record (or confirm the value if Founder judges otherwise);
c. tracker N-593 → DONE when D4 is green (D5/D6 ride the frontend stage).

---

> **v1.15 — PACKETS'S WORK EXECUTED END-TO-END (13-Nov).** Local lane green: D3b4's five guard NOTICEs matched the debris map exactly; counted deletes 372/372/37/13; anchor; migration COMMIT; D4 parity with RDS (12/36/7,200/seg7-act1-36); `progress` untouched (70). Gate-fire arc: D3 (empty-surface assert caught stale 13/37) → D3b (items layer found, 372) → D3b2 (keys layer found, 372) → D3b3 (walker id-assumption broke on `progress`; runtime table proven uninvolved by D3p2 map) → D3p/D3p2 (probe id-assumption caught by rc-masking comment) → D3b4 (map-derived final). All rounds: zero unintended writes, automatic rollbacks, named evidence. Only residual: D6 at frontend stage. **Packet closed as executed.**

> **v1.14 — map complete; D3b4 final.** D3p2 (fail-fast) mapped all 5 edges: every FK is CASCADE; debris = keys 372/items 372/lessons 37/modules 13; ZERO runtime refs (progress 70 untouched, submissions/attempts 0) → **no founder consent question needed**. D3b4: pre-asserts + per-holder drift-guard against the map + counted deepest-first deletes + runtime-untouched post-assert. Design note banked: schema's CASCADEs make blind deletes silent — the counted-explicit discipline is the counter.

> **v1.13 — probe v2:** D3p self-fired on a second id-less table (`assessment_item_keys`, keyed by item_id). D3p2 builds per-target stale-value sets on whichever column each FK references, isolates every dynamic count with EXCEPTION blocks, adds shape dumps for both id-less tables, runs ON_ERROR_STOP=1. Lesson banked: never assume surrogate `id` PKs in this schema's bridge tables.

> **v1.12 — layer 4 is runtime data.** D3b3's walker hit `progress(lesson_id)` (no `id` PK): ENUMERATION broke before the allow-list — clean rollback. Two lessons banked: ① the local stale surface is entangled with runtime tables (progress, possibly activity_submissions), which are user-scope deletions requiring explicit founder consent on counted numbers; ② the walker needs count-driven handling for id-less tables. D3p probe (read-only debris map incl. ondelete actions + has_id per holder) precedes D3b4; deletion scope then set on the map, founder-signed.

> **v1.11 — D3b3:** third FK layer (`assessment_item_keys.item_id`, 372) found by D3b2's guard (rollback, no writes). D3b3 = generalized closure walk: FK graph enumerated automatically, allow-list exact-count guard over the known 3-layer set, deepest-first deletes. Chain: D3b (13/37 guard) → D3b2 (items) → D3b3 (keys). Each fire = zero writes + a named report — the guard design working as intended.

> **v1.10 — post-apply:** Step A done — migration committed in `academy-platform` (`9312658`). D3b FK-guard fired on 372 stale `assessment_items` (designed refusal; no writes); D3b2 successor shipped with items-layer delete under exact-state asserts + FK-holder guards both levels. Local lane: D3b2 → migration → D4.

> **v1.9 — EXECUTED ON RDS (13-Nov).** §3 D3/D4 complete on Aurora: COMMIT rc 0; D4.1–D4.5 all green; D4.4 md5 cross-check vs emission register **36/36 PASS** (vault-side comparison; evidence in [[BUILD-B1-Results-20261113-v1.0]]). D3b local cleanup shipped (`04_Learner-Pack/migration/BUILD-B1-D3b-local-cleanup.sql` — exact-state asserts 13/37/no-anchor, generic FK-reference guard, anchor insert `status='draft'`; provable no-op on RDS). Remaining: platform-repo commit, D3b run + local apply, D6 at frontend stage.

## §4 Decision-points and stops

| Condition | Action |
|---|---|
| P0.1/P0.2 contradicts pack frontmatter shape | **Stop.** Report diff; do not adapt silently |
| P0.4 non-zero | **Stop.** Pack partially exists; reconcile route instead |
| Any hash assert fails during apply | Transaction rolls back (D2 design); investigate as content defect |
| `fde-syllabus.ts` is imported somewhere unexpected | Record, complete D6 fully, do not leave both live |

## §5 Rollback

```sql
BEGIN;
DELETE FROM lessons l USING modules m WHERE l.module_id=m.id AND m.programme='fde';
DELETE FROM modules WHERE programme='fde';
COMMIT;
```

Zero collateral: nothing else references fde lesson/module rows at this stage (B2 items land later;
no enrollments exist). Frontend: `git revert` the D6 commit restores the static syllabus. The
migration file itself is append-only history — never edited after apply (N-62).

## §6 Doctrine carried (unchanged)

- Content is authored as migrations in `academy-platform`; lane 1 owns authoring (N-200).
- `supabase db push` forbidden (F7); single-transaction apply with in-file asserts.
- No credential, token, or connection string crosses the relay — the env/discipline posture from Workstream A holds.
- Chain head is read, never assumed (F6).

## §7 Evidence expected back

One paste: P0 outputs (masked where identifiers appear), apply log (counts + asserts), D4 output
block, D6 grep evidence. Results doc `BUILD-B1-Results-<date>-v1.0.md` authored from it, mirroring
the A-lane pattern.

---

## Changelog

| v | Date | Change |
|---|---|---|
| v1.15 | 2026-11-13 | **CLOSED — executed end-to-end (RDS + local parity, D4 green ×2).** Gate-fire arc closed with D3b4; residual D6 → frontend stage. |
| v1.14 | 2026-11-13 | Debris map landed (all CASCADE, no runtime refs) → D3b4 shipped; consent gate dissolved. |
| v1.13 | 2026-11-13 | D3p self-fire absorbed (id-less keys table) → D3p2 shipped (no id assumptions; isolated holder probes). |
| v1.12 | 2026-11-13 | Layer-4 `progress` gate-fire absorbed; D3p debris-map probe shipped; D3b4 scope awaits founder call on runtime-row deletion. |
| v1.11 | 2026-11-13 | D3b2 guard-fire absorbed (keys layer) → D3b3 shipped (generic FK-closure walk + allow-list). |
| v1.10 | 2026-11-13 | Platform commit 9312658 done; D3b guard-fire absorbed → D3b2 shipped (372 stale items layer). |
| v1.9 | 2026-11-13 | **EXECUTED ON RDS — D3/D4 green, md5==register 36/36.** Results doc authored; D3b shipped; residuals: platform commit, D3b run, D6. |
| v1.8 | 2026-11-13 | D3 local gate-fire (stale 13/37 FDE surface on rehearsal DB) absorbed per design; decision RDS-first; guarded local cleanup = D3b pending two local shape datums; reset rejected. |
| v1.7 | 2026-11-13 | **D2 EMITTED:** `20261113160000_fde_learner_content_pack.sql` (+D4 +register) committed; tenant by name (MindFleet Academy, cardinality-guarded); determinism + structural suite green. Founder apply is the next and last human step pre-Results. |
| v1.6 | 2026-11-13 | P1.5d landed (tenants: id/name/created_at, 3 tenants, no slug) → emitter name-mode added + verified; CTE paren guard added after a splice-repair caught by line inspection; P1.5e shipped (name uniqueness + AG-carrier tenant name). Last gate on emission. |
| v1.5 | 2026-11-13 | D2 engine built+validated (deterministic double-emit, structural suite green, test artefacts discarded); uuid5-pinned ids; jsonb-equality fm asserts + md5 lc asserts; full-36 scope confirmed by founder; blocked solely on P1.5d tenant answer. |
| v1.4 | 2026-11-13 | P1.5c landed: modules need tenant_id/title/sequence; programme defaults ai_governance (set 'fde' explicitly); within-module sequence 1..N; skill_tags vocabulary controlled → omit stands. Tenant-id strategy: dynamic slug resolution (file runs on local + Aurora; uuid differs per environment); P1.5d probe shipped. |
| v1.3 | 2026-11-13 | P1.5a/b landed: column-basis decided (`module_id,title,sequence,frontmatter,learner_content`; hook/activity/session_closer/skill_tags omitted with rationale recorded); P1.5b script fixed (modules.name→title); P1.5c residual probe shipped. |
| v1.2 | 2026-11-13 | P0 landed clean; §3 column contradiction found per design → P1.5a/P1.5b reconcile probes committed; D2/D3 stay on `frontmatter`+`learner_content` basis pending column-basis note. |
| v1.1 | 2026-11-13 | P0 first-attempt transit failure absorbed (quotes stripped in paste → probes shipped as committed SQL file; doctrine: SQL-by-file). Chain-head probe answered from repo: date-prefix naming adopted; N-365 collision historically resolved, N-379 rename confirmed. |
| v1.0 | 2026-11-13 | Authored on completed recon: canon 36/36 (F5.3 trilogy confirmed in PR #219 merge — the day's 33-chapter read was a partial-tree artifact and is banked as instrument lesson F10); pack shape fixed to N-216/N-342/§7.2 evidence; executor = Founder (academy-platform sandbox-unreachable); pack production cadence F1→F5 with manifest gates G1–G7 before D2. |
