---
title: "AUDIT-RDS-004 Results — 2026-11-13 (gap enumerated; N-621 answered)"
type: audit-results
status: living
version: v1.0
last_updated: 2026-11-13
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - ctopod
  - masterpod
related:
  - "[[AUDIT-RDS-004-aurora-gap-enumeration-v1.0]]"
  - "[[AUDIT-RDS-003-Results-2026-11-13-R2-v1.0]]"
  - "[[BUILD-RDS-APPLY-aurora-topup-and-ledger-repair-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[Academy-Phase2-Execution-Plan-v1.0]]"
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/AUDIT-RDS-004-Results-2026-11-13-v1.0.md"
tags: [build-packet, audit-results, aurora, phase-2]
---

# AUDIT-RDS-004 Results — 2026-11-13

> **N-621 answered.** The gap is no longer "four missing loads" — it is an exact, evidence-backed
> repair list. Structural parity is **better than feared**: all 41 chain-created tables exist on
> Aurora (42 incl. one extra), extensions complete (**pgvector `0.8.1`**), 327 public functions,
> RLS on 41/42 tables. The executor additionally caught a defect in *my* packet (Step 3's greedy
> `sed`) — ran it verbatim first, preserved the broken output, then corrected locally without
> extra DB access. Rule-4/5 handling exactly as the standard intends.

## Banked facts

| # | Fact | Consequence |
|---|---|---|
| R4-F1 | **41/41 chain tables present; one extra: `bookmark_ordering`** (not from any literal `CREATE TABLE` in the chain — provenance to grep; methodology limit declared). | N-622 scopes to data, not schema. |
| R4-F2 | 45-vs-42: three **views** exist; `auth`, `storage`, `supabase_migrations` schemas present; **`realtime` schema absent**. | The ledger's *schema* exists — only its table is missing → repair is a clean copy, not a bootstrap. |
| R4-F3 | **RLS enabled on 41/42 — the single `false` is `bookmark_ordering`** (the same table with no chain provenance). | N-622 enables RLS there (safe: the app connects as the owner-class role, which bypasses RLS; the flag aligns posture for any future direct role). |
| R4-F4 | **Identity riddle solved:** `enrollments.student_id → public.users(id) ON DELETE CASCADE`; `tenant_id → public.tenants(id)`; **zero FKs anywhere reference `auth.users`**. The app's identity model is `public.users`/`public.tenants` — `auth.users` is Supabase-Auth's private table. | **Decision: N-622 does NOT copy `auth.users`.** No consumer exists on RDS; D's Cognito migration reads Supabase *Auth* (the service), not this table. Recorded in plan. The flip-critical identity parity is `public.users`/`profiles`/`tenants` — added to the verify set. |
| R4-F5 | `programmes` has its full 17-column shape (slug, label, …, `list_price_minor`, status…), 0 rows; `modules` carries 2 `ai_governance` rows referencing a programme registry that isn't there. | N-622 seeds `programmes` from source (COPY, exact rows) so the catalogue/SKU layer is whole. |
| R4-F6 | **Supabase `chunks` total size: 18 MB.** | Seeding method settled by evidence: **pg_dump/COPY transfer** (IDs preserved → the N-574 citation gate stays meaningful across the flip; re-embedding would have risked ID drift). Model untouched (N-575). |
| R4-F7 | Session gaps remaining after this run: row-level content sampling, view definitions, `bookmark_ordering` provenance, storage-object census, realtime requirement. | Storage/realtime questions carry to N-590's smoke design (certificate download path) — not to the apply. |

## Executor conduct (recorded)

Step 3's chain-grep emitted five junk single-character tokens (greedy `.*` capture bug — my
sed). The executor ran it verbatim, preserved the invalid output on record, then produced the
corrected census against the same captured DB list — zero additional database access, both runs
in evidence. This is the third consecutive relay with exemplary rule discipline (packet v1.1's
bugs are being absorbed properly; a `sed` fix lands in the packet's own changelog at v1.1 when
next revised — the corrected extractor is preserved in the run transcript).

## N-622's evidence-derived scope (carried to the packet verbatim)

1. Create-and-seed `supabase_migrations.schema_migrations` by **copying the source ledger
   wholesale** from Supabase (66 rows, head `20261106120000`) — the ledger reflects the source of
   truth (Supabase) whose application state Aurora demonstrably mirrors.
2. `programmes` 0 → 2 rows (COPY from Supabase).
3. `chunks` 0 → 1,153 (COPY-transfer from Supabase, 18 MB; embeddings + IDs preserved).
4. `auth.users`: **skipped by decision** (R4-F4).
5. `bookmark_ordering`: provenance grep + `ENABLE ROW LEVEL SECURITY`.
6. **Drift rule** (pilot is live on Supabase): re-count the nine baseline tables on *both* sides
   inside the apply window; any of the nine that drifted is re-COPY-authorized **within the apply
   packet only**; drift anywhere else (identity plane) → HALT and report.
7. Parity re-run closes the packet: R2's set + `users`/`profiles`/`tenants`/`payments` +
   ledger head + dims + RLS flag — all PASS before N-590 starts.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-13 | Run recorded (bundle pasted as PDF). Gap fully enumerated; identity riddle solved (`public.users` is the identity plane; `auth.users` has zero referents — copy skipped by decision); chunks at 18 MB ⇒ COPY-transfer seeding; RLS posture measured (one flag missing, on the one unprovenanced table); executor caught and worked around a packet sed defect with both outputs preserved. N-622 authored from this scope. | AG via session |
