---
name: BUILD-B5 — FDE Enrollment & Payments (fast-track)
type: build-packet
status: open
version: v1.5
created: 2026-11-13
owner: masterpod
target_row: N-597
---

# BUILD-B5 — FDE enrollment & payments, two-SKU model

**Founder rulings (2026-11-13):** fast-track B5 (B2–B4 deferred post-demo, progress preserved) · exactly two purchasable SKUs `AG-10000` / `BUNDLE-17500` · FDE ₹15,000 + ₹25,000-struck displayed as published · 2 FDE preview lessons (**F1.1.1 + F1.1.2 — agreed**) = the demo/sales surface · bundle accepts live payment like AG · bundle = **30% off the whole ₹25,000**, FDE≥AG invariant (never quote FDE below AG) · **30% limited to the first 500 bundle settlements — "Limited seats" copy, never the number — list ₹25,000 resumes after** (seat counter, transaction-locked; refunds don't return seats) · flip FDE to active on AG completion (agreed).

## §1 Recon (vault + P0 rev2 measured 13-Nov, rc=0, all 7 blocks)

| Datum | Value (deployed) | Consequence |
|---|---|---|
| `programmes` rows | `ai_governance` (1,000,000 minor, INR, **live**), `fde` (1,500,000, INR, **locked**) | Rollout flips fde → 'live'; display copy is frontend-side |
| `payments` | cols incl. `amount_cents`, `sku` (vocab {ai_governance,fde,bundle}), `coupon_id`, `discount_cents`, tax/invoice columns; **NO metadata jsonb**; `coupon_pair_check` = discount requires coupon | Seat pricing must NOT use discount_cents (pair check); seat evidence → allocations table |
| payments uniqueness | **`payments_provider_reference_unique` on (provider_reference) alone** | N-359's two-rows-one-reference **violates this index** → m00 recreates it composite `UNIQUE(provider_reference, sku)` (sku always non-null in settlement) |
| `enrollments` | status vocab {enrolled, pending_payment, active, suspended, completed}; granted_by {payment, admin, complimentary, grandfathered, org_sponsor} (+active requires granted_by); `granted_note` exists; current rows: 15 active + 2 pending_payment AG | Gating rides enrollment status; FDE bundle row = `enrolled` + granted_by payment + granted_note "Stage 2 starts after Stage 1"; flip → 'active' on AG `completed` |
| `entitlements` | **0 rows despite 17 enrollments** (source/status vacuums) | Access control is enrollment-status-driven; **entitlements stay unused by B5** |
| `coupons` | full table (code, discount_type/value, max_discount_cents, min_amount, program, max_redemptions, redemption_count); **50% cap has no CHECK** | Cap = app-side ⟦P1: locate enforcement in academy-api⟧; seat-cap is NOT a coupon |
| access gate / preview | no DB gate function; `lessons` has no preview column (N-363) | preview + AG-gate = academy-api rules ⟦P1: read the existing AG 2-free-lesson rule⟧ |

## §2 Design contract

### SKUs & display
`AG-10000` (₹10,000) · `BUNDLE-17500` (₹17,500, ₹25,000 struck, "Limited seats" badge while counter open) · FDE block shows ₹15,000 + "Stage 2 requires Stage 1" — display copy everywhere; strike/badge flip atomically to plain ₹25,000 at cap.

### Bundle settlement (measured shape)
1. Checkout txn: `UPDATE bundle_discount_seats SET consumed=consumed+1 WHERE consumed<capacity RETURNING consumed` → row = seat priced ₹17,500; none = ₹25,000. Server-decided amount; client only displays.
2. Razorpay order for that amount.
3. Webhook captured → ONE txn: two `payments` rows, same `provider_reference`, distinct `sku` ('ai_governance'|'fde'), `amount_cents` per leg — under cap 700,000/1,050,000; past cap 1,000,000/1,500,000 (`discount_cents`/`coupon_id` untouched); plus two `enrollments`: AG (`status='active'`, granted_by `payment`); FDE (`status='enrolled'`, granted_by `payment`, `granted_note='Stage 2 starts after Stage 1'`).
4. `bundle_seat_allocations` row (seat_no, provider_reference, created_at) when under cap — payments self-describe via this table (no metadata column exists).
5. Replay-safe by composite unique (m00).

### Gating & preview (academy-api — P1 reads the AG rule first)
- Standalone-FDE checkout/enrollment call → 409 "Stage 2 requires Stage 1".
- FDE F1.1.1/F1.1.2 readable with no enrollment (preview ≠ enrollment; intentionally bypasses AG-gate — the demo surface); FDE lesson 3+ → paywall/AG-gate.
- Non-preview FDE access requires: fde enrollment `active` — which exists only via bundle + AG completion (or admin paths).

### Flip (G3)
AG enrollment → `status='completed'` ⟦P1: measure who writes 'completed' + any trigger⟧: update that student's FDE `enrolled` rows (granted_by='payment') → `status='active'`, audit row written (granted_note preserved by append).

## §3 Gates
G1 one-txn settlement, replay-safe (composite unique) · G2 no standalone-FDE purchasable path (sku 'fde' only ever written by a bundle settlement) · G3 FDE starts `enrolled`; flips only on AG `completed`; auditable · G4 preview positive (F1.1.1/2) + negative (F1.1.3) read tests · G5 50% coupon cap + no GST wording · G6 read-back of a test bundle: 2 payments / 2 enrollments / 1 allocation / counter incremented; rollback-equivalence.

## §4 Sequence
1. P0 ✅ (v1.4 results above). 2. **P1** (below): completed-enrollment signal + trigger census (RDS) + academy-api reads (AG preview rule, coupon-cap enforcement, webhook handler, who sets 'completed'). 3. Migrations: m00 composite uniqueness; m01 counter + allocations tables; m02 programmes fde → live (rollout step, content already on RDS). 4. API + frontend implementation. 5. Prod apply + G1–G6 evidence → N-597 CLOSED.

## §5 Migrations DDL (engine-facing)

```sql
-- m00: composite idempotency (N-359 settlement was impossible under the single-column index)
DROP INDEX payments_provider_reference_unique;
CREATE UNIQUE INDEX payments_ref_sku_unique ON payments (provider_reference, sku);

-- m01: seat counter (single-row) + allocation evidence
CREATE TABLE bundle_discount_seats (
  id boolean PRIMARY KEY DEFAULT true CHECK (id),
  capacity int NOT NULL DEFAULT 500,
  consumed int NOT NULL DEFAULT 0 CHECK (consumed <= capacity));
INSERT INTO bundle_discount_seats DEFAULT VALUES;
CREATE TABLE bundle_seat_allocations (
  seat_no int PRIMARY KEY,
  provider_reference text NOT NULL UNIQUE,
  created_at timestamptz NOT NULL DEFAULT now());
```

## CHANGELOG
| Version | Date | Change |
|---|---|---|
| v1.5 | 2026-11-13 | P0 rev2 absorbed: settlement redesigned onto measured schema — composite (provider_reference, sku) uniqueness (single-column index made N-359 impossible); enrollments-status gating (entitlements empty/unused); seat evidence via allocations table (no payments.metadata); discount_cents off-limits (coupon pair check); programmes.fde='locked'→'live' rollout step; coupons app-side cap ⟦P1⟧. |
| v1.4 | 2026-11-13 | P0.1 column-name miss corrected (rev2 probe). |
| v1.3 | 2026-11-13 | §5 implementation spec drafted; P0-confirm markers. |
| v1.2 | 2026-11-13 | Seat-cap ruling: first 500 at ₹17,500; "Limited seats" never the number; refunds don't return seats. |
| v1.1 | 2026-11-13 | Pricing: 30% off whole ₹25,000; internal split 7,000/10,500; FDE≥AG invariant. |
| v1.0 | 2026-11-13 | Authored: two-SKU settlement, gating from B6, preview demo surface, P0 probe. |
