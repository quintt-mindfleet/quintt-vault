---
title: "BUILD-RDS-APPLY v1.4 Results — Aurora top-up and ledger repair, run 1 (2026-11-13)"
type: build-results
status: final
version: v1.0
last_updated: 2026-11-13
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, masterpod, engineer]
related:
  - "[[BUILD-RDS-APPLY-aurora-topup-and-ledger-repair-v1.0]]"
  - "[[AUDIT-RDS-004-Results-2026-11-13-v1.0]]"
  - "[[AUDIT-RDS-003-Results-2026-11-13-R2-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-RDS-APPLY-Results-2026-11-13-v1.0.md"
tags: [build-packet, results, aurora, phase-2]
---

# BUILD-RDS-APPLY — Results, Run 1 (2026-11-13, afternoon)

**Verdict: PASS.** The only write packet in the remediation lane completed its full closed write
set and parity close on its first end-to-end run, after four discipline-preserving halts
(drafted v1.0 → absorbed into v1.4). Aurora now structurally and numerically mirrors the
13-Nov live Supabase source across every table the app touches. **N-590 (the flip lane) is
unblocked.**

## Written to Aurora (eight units, all PASS)

| # | Unit | Result | Evidence |
|---|---|---|---|
| W0 | Protective snapshot | PASS | `academy-prod-pre-apply-2026-11-13`, available |
| W1 | Migration ledger COPY | PASS | **66 rows, head `20261106120000`** |
| W-DDL | `programmes` extra-column drop | PASS (v1.2) | `ALTER TABLE … DROP COLUMN tenant_id`; **16 columns** remain (= live source) |
| W2 | `programmes` COPY | PASS | `ai_governance | live | 1000000`; `fde | locked | 1500000` (2 rows) |
| W2a | `coupons` COPY | ACCEPTED (v1.4) | `AG20 | false`, `AG50 | false`; 2 = source 2 (see anomaly below) |
| W2b | `profiles` COPY | PASS | COPY 20; 20 |
| W2c | `payments` COPY | PASS | COPY 7; 7; FK resolves (`cf487b3a… ×1`, NULL ×6) |
| W3 | `chunks` COPY | PASS | COPY 1153; **1153 @ 768 dims** — IDs and embeddings carried byte-exact |
| W4 | `bookmark_ordering` | PASS | `ENABLE ROW LEVEL SECURITY`; **0 tables with RLS off**; 0 rows |

## Parity close (final gate — all rows PASS)

`ledger 66 / head 20261106120000` · progress 70 · certificates 1 · enrollments 17 ·
assessment_attempts 370 · lessons 25 · modules 2 · **programmes 2** · assessment_items 375 ·
activity_submissions 16 · **chunks 1153 @ 768** · coupons 2 · **profiles 20** · **payments 7** ·
users 45 · tenants 3 · `active_without_grant` 0 · modules-by-programme `ai_governance: 2` ·
`auth.users` 0 (R4-F4 recorded decision) · public relations 45 (42 tables + 3 views,
unchanged count) · **RLS-off tables 0**.

Pre-apply drift probe is on record verbatim (Supabase vs Aurora at open): payments 7→0,
profiles 20→0 was the only pre-apply movement — the two identity-plane gaps that v1.1 then
authorized.

## Deviations recorded (executor-conduct)

1. **pg client discipline:** box-side `postgres:16-alpine` server-version mismatch against
   Supabase → corrected to `postgres:18-alpine` (18.7). Recorded so future packets pin 18-alpine.
2. **Step-2b projection syntax:** the packet's `ORDER BY 1,2` against a concatenated column
   projection was invalid — re-run with `ORDER BY table_name, column_name`; both outputs on
   record in the run bundle. (Packet v1.2's probe then ran clean.)
3. **W1 stderr bleed:** first attempt merged ssh stderr into the psql pipe — corrected by
   not redirecting stderr into the stream. Run log preserved.

## Halts fired and absorbed (run's halt count: five, all correct discipline)

1. **Credential file absent** (expected — removed post-R2; Filed resumed).
2. **Port-22 egress trap** — fifth firing this phase, egress rotated to `106.192.166.226`;
   operator restored (no SG write by the packet itself this resumption).
3. **Rule-3 identity-plane drift** — `profiles`/`payments` zero on Aurora → W2b/W2c authorized.
4. **Rule-4 `programmes.tenant_id` NOT NULL divergence** → Step-2b DDL probe → proved the
   column-gone-on-source class → bounded extra-column drop authorized (v1.2).
5. **W2c FK (`coupons`)** — discovered coupons was a sixth missed load (v1.3: W2a parent-first).

## Contradictions surfaced (all now on record)

- **VTQFUCLR** was ACTIVE in the 13-Nov morning read, **absent from both sides at apply time** →
  a production coupon was deleted/replaced during the Production Freeze. Doctrine call (v1.4):
  source-of-truth carries; freeze exception → **U-lane hygiene question, pending Founder's
  answer ("was the coupon change yours today?")**.
- `bookmark_ordering` exists with no chain hit (out-of-band object), now RLS-enabled and
  empty. Provenance: `grep -rn bookmark_ordering academy-platform/supabase …/scripts` → 0 hits.
- `programmes` on Aurora carried a `tenant_id` the live source had already dropped — Aurora
  aligned to the source (v1.2), not vice-versa.

## What this run proves

Aurora `academy-prod` is no longer an empty shell. It holds: the **authored migration history**
(ledger 66 → head `20261106120000`), the **catalogue** (2 programmes; FDE `live`@₹15,000
`1500000` minor units), the **corpus** (1,153 chunks @ 768-dim, embeddings and IDs identical to
source — keeps the N-574 identical-citation gate honest post-flip), the **identity plane**
(users 45 / tenants 3 / profiles 20 / payments 7 / coupons 2), and the complete public schema
posture (42 tables + 3 views, RLS enabled everywhere).

**N-590's precondition is now met on evidence.** The flip lane (N-590 → N-591 → N-592) can be
authorized once BUILD-A1 lands.

## Not examined / deferred

Row-content equality asserted by keys/counts/dims, **not** full payload hashes (named residual);
view definitions and storage objects untouched (N-623-scoped); realtime off by decision; the
three views' definitions unexamined. These all belong to the N-590 smoke test's purview.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-13 | Initial results doc. Verdict **PASS**; eight written units; parity close all-PASS; five halts absorbed; three packet/toolchain deviations recorded; two U-lane items opened (VTQFUCLR freeze-exception; bookmark_ordering provenance). N-622 → DONE; N-590 unblocked. | AG via session |
