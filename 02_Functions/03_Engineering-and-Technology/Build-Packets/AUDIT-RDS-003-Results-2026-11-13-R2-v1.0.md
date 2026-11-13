---
title: "AUDIT-RDS-003 Results — run 2, 2026-11-13 (Q1 = PARTIAL: four missing loads enumerated)"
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
  - "[[AUDIT-RDS-003-aurora-content-verification-v1.0]]"
  - "[[AUDIT-RDS-003-Results-2026-11-13-v1.0]]"
  - "[[AUDIT-RDS-004-aurora-gap-enumeration-v1.0]]"
  - "[[SEC-EXPOSE-001-Results-2026-11-13-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[Academy-Phase2-Execution-Plan-v1.0]]"
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/AUDIT-RDS-003-Results-2026-11-13-R2-v1.0.md"
tags: [build-packet, audit-results, aurora, phase-2]
---

# AUDIT-RDS-003 Results — run 2 (R2), 2026-11-13

> **Q1 = PARTIAL.** The credential hand-off worked (operator file → memory only → removed after;
> tunnel only; nothing printed; executor cleanup confirmed — macOS has no `shred`, `rm` used and
> declared). Aurora answered every query. **Verdict: the 12-Nov event carried the schema and the
> curriculum/transaction data, and missed four loads.** Phase 2's flip is gated until the gap is
> enumerated by [[AUDIT-RDS-004-aurora-gap-enumeration-v1.0]] (N-621) and closed by the apply
> packet (N-622).

## The parity table (Aurora, measured 13 Nov ~11:0x UTC, via SSH tunnel)

| Row | Baseline (Supabase live, 13 Nov) | Aurora | Verdict |
|---|---|---|---|
| Engine | — | PostgreSQL 17.9 aarch64 (Aurora) | — (matches run-2 estate) |
| Ledger (`supabase_migrations.schema_migrations`) | 66 rows, head 20261106120000 | **relation does not exist** | ✗ — no migration tracking on RDS |
| progress | 70 | 70 | ✓ |
| certificates | 1 | 1 | ✓ |
| enrollments | 17 | 17 | ✓ |
| assessment_attempts | 370 | 370 | ✓ |
| lessons | 25 | 25 | ✓ |
| modules | 2 | 2 | ✓ |
| **programmes** | 2 | **0** | ✗ |
| assessment_items | 375 | 375 | ✓ |
| activity_submissions | 16 | 16 | ✓ |
| active_without_grant | 0 | 0 | ✓ |
| **chunks** | 1153 | **0** | ✗ — corpus never migrated; a flipped tutor retrieves nothing |
| dims (`vector_dims`) | 768 | no row | ✗ (unmeasurable — no rows) |
| **auth.users** | 46 | **0** (schema present, table exists, empty) | ✗ — identities never migrated |
| public_tables | (new) | **45** | schema largely applied |

## Interpretation (bounded by the evidence)

1. The curriculum + learner-transaction plane matches the Supabase live baseline **exactly** (nine
   of nine counts) — so the dump/apply was taken late 12 Nov against a state equal to this
   morning's Supabase state; no write divergence detected in that window.
2. The four gaps are specific, not diffuse: **ledger**, **programme registry rows**, **tutor
   corpus**, **identities**. Notably `20261104141849_two_programmes_and_payments_sku` created the
   `programmes` table (present, count 0) — DDL landed, its seed rows did not.
3. Consequence already fixed in the tracker: **A3 (N-592) cannot run before chunks exist on
   Aurora** — the tutor's retrieval substrate is the corpus. A1/A2 (API plane) do not read chunks
   but do read `programmes` (offers/catalogue paths) — so **both flips wait for the apply**.
4. Open structural question for N-621: how do 17 `enrollments` coexist with 0 `auth.users` —
   either no FK to `auth.users`, or a violated/unenforced one. The answer decides whether the
   auth.users top-up is a `COPY` or a remap exercise, and whether D's Cognito migration reads
   from Supabase (46) rather than Aurora (0) — **plan: D reads identities from Supabase until its
   own move; the Aurora auth.users copy is for FK/ops parity only.**

## Session-hygiene record

Credential supplied via operator file, consumed in place, never echoed; tunnel `pid 15945`
opened for the query window and killed; the credential file was removed post-run and the removal
was declared. This hand-off pattern is now the standing pattern for Phase 2 DB reads (codified in
the v1.1+ packets).

## Disposition

| Row | State |
|---|---|
| N-618 | **DONE — answered (PARTIAL)**. The gate did its job: no BUILD packet touched the flip while the database was unmeasured. |
| N-621 | NEW — enumerate the exact gap (object census vs the 104-migration chain, FK probe, RLS/extension posture) before any write |
| N-622 | NEW — the apply/top-up write packet (ledger reconstruction to TRUE state; programmes rows; chunks seeding; auth.users copy) — blocked on N-621's evidence |
| N-590–N-592 | Remain gated — flip after parity re-run passes |

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-13 | Run 2 recorded (bundle pasted in chat). Q1 = PARTIAL with the four missing loads enumerated; nine-of-nine transaction/curriculum counts at exact parity; credential hygiene verified (present→consumed→removed, URL never printed). N-618 closes as answered; N-621 (gap enumeration, read-only) and N-622 (apply) created; both flips stay gated. | AG via session |
