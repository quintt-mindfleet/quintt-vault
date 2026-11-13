---
title: "BUILD-B1 Results — FDE learner-content pack applied to Aurora"
version: v1.1
date: 2026-11-13
packet: "[[BUILD-B1-fde-learner-content-pack-v1.0]]"
status: "RDS apply GREEN — byte-verified; residuals: D3b local lane + D6 (frontend stage)"
agent: arena-agent-strand (vault-side)
tags: [fde, RESULTS, migrations, evidence, N-593]
---

# BUILD-B1 — Results (13-Nov-2026)

**One line:** the 36-lesson / 12-module / 7,200-minute FDE learner-content pack is LIVE on Aurora
`academy_production`, applied as one transaction, with the strongest apply-evidence class we
carry: **per-row `md5(learner_content)` on the live DB equals the vault emission register 36/36**,
plus 72 in-transaction asserts (frontmatter jsonb-equality + learner_content md5) that had to
hold for COMMIT to print.

## §1 Artefacts in the chain

| Artefact | Path | Purpose |
|---|---|---|
| Migration | `03_Verticals/09_FDE-Programme/04_Learner-Pack/migration/20261113160000_fde_learner_content_pack.sql` (1,078,470 B) | the one-transaction apply (also copied into `academy-platform/supabase/migrations/` — platform commit pending) |
| Verification | `…/migration/BUILD-B1-D4-verify.sql` | post-apply readback |
| Register | `…/migration/_checksum-register-20261113160000.md` | pinned uuid5 ids + md5 table (rollback basis) |
| Local cleanup | `…/migration/BUILD-B1-D3b-local-cleanup.sql` | first guarded cleanup — FK-guard fired on 372 stale assessment_items (evidence; kept) |
| `…/migration/BUILD-B1-D3b2-local-cleanup.sql` | second guarded cleanup — item-holder guard fired on 372 `assessment_item_keys` (evidence; kept) |
| `…/migration/BUILD-B1-D3p-local-debris-map.sql` | self-fired on id-less `assessment_item_keys` (evidence; kept) |
| `…/migration/BUILD-B1-D3p2-local-debris-map.sql` | ran: map complete (evidence; kept) |
| `…/migration/BUILD-B1-D3b4-local-cleanup.sql` | **run this one:** map-derived exact cleanup (drift-guard; counted deletes 372/372/37/13; runtime-untouched assert) |
| `…/migration/BUILD-B1-D3b3-local-cleanup.sql` | superseded before completing (layer-4 `progress` broke the id-model; held for evidence) | generic FK-closure walk + allow-list `{lessons 37, items 372, keys 372}`, deepest-first deletes, anchor insert |
| Probes | `…/tools/BUILD-B1-P0-probes.sql`, `…-P1p5a/b/c/d/e…sql` | read-only recon that shaped the migration |
| Tooling | `…/tools/build_pack_records.py`, `verify_pack.py`, `emit_migration.py` | deterministic emit + gates |
| Production record | `04_Learner-Pack/_Learner-Pack-Manifest-v1.2.md` | 36-row hash table, T-rules, G-gates |

## §2 Apply evidence (RDS, 13-Nov)

- **Apply:** `psql -v ON_ERROR_STOP=1 -f …` → `BEGIN` → `INSERT 0 1` … `DO` … `INSERT 0 1` → `COMMIT`, rc=0. Single transaction; assert chain passed or COMMIT could not print.
- **D4.1:** `fde_modules = 12` ✅
- **D4.2:** 12-row rollup — every unit exactly 3 lessons × 600 min; units 1–12 in catalogue order (Integration Programming Foundations → Validation, Demonstration and Handover) ✅
- **D4.3:** `seg7=36, act1=36, total=36` (every lesson: 7 segments + exactly 1 activity) ✅
- **D4.4:** 36-row md5 readback — **cross-checked against `_checksum-register-20261113160000.md` vault-side: 36/36 identical** ✅ (chain custody proven: canon → pack records → migration → live DB bytes)
- **D4.5:** ledger top row `20261113160000 | fde_learner_content_pack`, above `20261106120000` ✅

## §3 What the probes settled (recon record)

P0: empty FDE surface + anchor + ledger/chain head (`20261106120000`; date-prefixed naming; N-365 class historically resolved).
P0.5b incident absorbed: chat paste strips quotes → **SQL-by-file doctrine** (all probes/SQL ship as committed files).
P1.5a: lessons NOT NULL sans default = `module_id, title, sequence` only.
P1.5b: living AG exemplars are not uniform on `hook/activity/session_closer` columns (Tier-2 leaves them empty) → **column-basis: frontmatter + learner_content only**; modules real col `title` (script fixed, transcript = evidence).
P1.5c: modules must-supply `tenant_id, title, sequence`; `programme` defaults `'ai_governance'` → FDE rows set `'fde'` explicitly; sequence is within-module 1..N; `skill_tags` is a controlled single-value vocabulary → omitted (`'{}'` default).
P1.5d: tenants = `id/name/created_at`, no slug, **3 tenants** → dynamic resolution **by name** (environment-proof: same file on local + RDS).
P1.5e: names unique 3/3; AG carrier = `MindFleet Academy` exactly one → `--tenant-mode name` with cardinality zero-division guard.

## §4 Events

1. **D3 gate-fire 1 (local):** rehearsal DB stopped at `pre: fde modules not empty` — carrying a stale syllabus-era surface: 13 modules / 37 lessons / no anchor. Stop rule held; migration file hash parity (platform copy == KB copy) verified by runner. Decision: **RDS-first**; local cleanup as the D3b lane (shipped alongside).
2. **D3 gate-fire 2 (local):** D3b's FK guard stopped on **372 stale syllabus-era `assessment_items` rows** referencing the stale lessons (rc=3, no writes committed; migration's own gate then refused B2 — double-guard behaved). Successor `BUILD-B1-D3b2-local-cleanup.sql` removes the items layer first (exact-state assert 372; generic FK guards on assessment_items AND lessons holders; then 13/37/anchor). Platform-repo commit of the migration landed: `9312658` in `academy-platform` (per founder step A).
2c. **D3 gate-fire 3 (local):** D3b2's item-holder guard found layer 3: `assessment_item_keys.item_id → assessment_items` (372 rows). Zero writes committed (rollback). Successor **D3b3** generalizes: walks the FK graph above `lessons`, enumerates the full dependent closure with exact counts, allow-list asserts exactly `{lessons:37, assessment_items:372, assessment_item_keys:372}` (anything else = named stop), deletes deepest-first with per-table rowcount notices.
2a. **D3 gate-fire 4 (local):** D3b3's closure walker found layer 4 = `progress(lesson_id)` — a RUNTIME table with no `id` PK (not seed content). Crash-rolled-back before any delete (allow-list never evaluated). Deleting runtime rows is a scope decision, not mechanics → **D3p read-only debris-map probe** ships first (every FK holder of lessons/items/keys: counts, ondelete action, has-id). D3b4's allow-list is then decided ON DATA — including whether founder consents to clearing local runtime debris (progress/activity_submissions rows tied to stale lessons).
2ab. **D3p probe self-fire:** first debris-map probe assumed `id` on `assessment_item_keys` too (keyed by item_id) — transaction aborted before payload; psql rc=0 masking noted by runner. **D3p2** removes all id-assumptions (referenced-column value sets; per-holder EXCEPTION isolation), adds shapes for both id-less tables, and runs with ON_ERROR_STOP=1 for fail-fast signalling.
2abc. **Debris map COMPLETE (D3p2, fail-fast):** all 5 FK edges onto the stale sets enumerated — everything is `ON DELETE CASCADE` (silent-by-design schema: hence explicit counted deletes, doctrine vindicated); live debris = keys 372 → items 372 → lessons 37 → modules 13 ONLY; **`progress`/`activity_submissions`/`assessment_attempts` carry 0 stale refs** (the runtime-consent question dissolved — no runtime rows to delete; the layer-4 crash had been the walker's id-assumption, not entanglement). **D3b4** = final cleanup: exact-state pre-asserts (13/37/372/372/anchor-absent), dynamic drift-guard re-verifying every holder's refs against the map (unknown holder/edge/count → named stop), counted deletes deepest-first with rowcount asserts, anchor insert, post-asserts incl. `progress` still = 70 (runtime-untouched proof).
2d. **Local lane GREEN (13-Nov, night):** D3b4 executed map-exact — 5 guard NOTICEs matched; deletes keys 372 / items 372 / lessons 37 / modules 13; anchor; migration COMMIT rc 0; D4 parity with RDS; `progress` untouched at 70 rows. Both environments now carry the identical FDE surface.
2b. **Emission determinism:** two consecutive emits byte-identical; manifest hash table cross-verified at emit (abort-on-drift).
3. F4.1.2 canon one-key completion (`sandbox_required: pyodide`) applied earlier per packet D7b — in the applied fm bytes.

## §5 Residuals

| ID | What | Gate |
|---|---|---|
| D3b→D3b4 | Local rehearsal cleanup + anchor + local apply + local D4 — D3b guard-fired on stale assessment_items; **D3b2 shipped** (deletes items layer under exact-state + FK guards) | founder; file shipped |
| D6 | `fde-syllabus.ts` retirement (frontend stage) | frontend lane |
| — | Platform-repo commit of the migration file in `academy-platform` | standard flow |
| — | RDS anchor presentation-field mirror-check into local payload (non-blocking) | records lane |

## §6 Note on the learner-facing meaning

FDE content now exists in the production content pipeline: 12 modules (weeks 1–12), 36 lessons,
each with its authored lab activity resolving via `self_paced_activities[0].match_title` (N-342
shape) and 200 minutes of learner_content. Catalogue visibility stays under the programme status
(the RDS anchor carries its own flip-live switch); D6 retires the static syllabus JSON when the
frontend reads the DB surface.

| Version | Date | Note |
|---|---|---|
| v1.1 | 2026-11-13 | Local lane green (D3b4 map-exact; runtime untouched; D4 parity). |
| v1.0 | 2026-11-13 | RDS apply + D4 green; md5 register cross-check 36/36; D3b shipped; residuals tabled |
