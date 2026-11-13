---
name: BUILD-B5 — FDE Enrollment & Payments (fast-track)
type: build-packet
status: open
version: v1.3
created: 2026-11-13
owner: masterpod
target_row: N-597
---

# BUILD-B5 — FDE enrollment & payments, two-SKU model

**Founder rulings (2026-11-13, this session):**
1. Fast-track: B2/B3/B4 (N-594/595/596) deferred post-demo; go directly to B5 so payment can be enabled.
2. **Exactly two purchasable SKUs: `AG-10000` and `BUNDLE-17500`.** FDE is never purchasable standalone.
3. FDE price must still be *displayed*: ₹15,000 shown for Stage 2, ₹25,000 struck for the bundle — exactly as published on quintt.co.in.
4. **Two FDE preview lessons**, mirroring AG's two free preview lessons — this *is* the demo surface; no demo-account bypass mechanism.
5. Bundle accepts payment the same way AG does today (live Razorpay on prod; demo builds keep Razorpay absent per N-107).

## §1 Recon (vault-evidenced; no new DB probe needed for the money path)

| Fact | Source |
|---|---|
| `payments` has **no `program` column** (inferred via `enrollment_id`); `enrollment_id` nullable; `provider_reference` NOT NULL | N-359 measured |
| Bundle = **two payment rows sharing `provider_reference`** + two enrollments; zero schema change; idempotency key = `provider_reference` + programme | N-359 ruling |
| `entitlements_status_check ∈ {active, revoked, suspended, expired}` — no `pending`; `entitlements_source_check ∈ {preview, razorpay, manual_paid, complimentary, admin_override, sponsored}`; `manual_paid`/`complimentary`/`admin_override` require `reason` | N-363 measured |
| Honest not-yet-accessible shape = `status='suspended'` + `suspension_reason` (operator-visible, unmistakable for live access) | N-363 ruling |
| **No access-gate function in the DB;** `lessons` has no `is_free`/`is_preview` column → the 2-free-lesson rule is an **`academy-api` rule**; FDE preview + gating = API change, not data change | N-363 measured |
| FDE programme catalogue row + syllabus built (code `2c2f9c6` pushed); B1 landed all 36 FDE lessons on RDS with md5 register | N-393, B1 close |
| Razorpay absent from demo builds by design (payment gateway on a demo tenant = a way to charge a college by accident); prod payments live for AG | N-107, N-393 |
| Prices stored in paise (₹10,000 = 1,000,000) | N-481 |

**P0 probe still ships** (below) because three things are unverified in the current RDS state: exact check-constraint vocabularies as deployed, `coupons` table shape (B-02 cap enforcement point), and the `fde` row in `programmes`.

## §2 Design contract

### Two SKUs, three displays

| SKU | Price (paise) | Display |
|---|---|---|
| `AG-10000` | 1,000,000 | ₹10,000 — Stage 1 |
| `BUNDLE-17500` | 1,750,000 | ₹17,500, **₹25,000 struck**; ALSO shows FDE ₹15,000 in the stage-2 block (display copy, never a purchasable SKU) |

### Bundle settlement (extends N-359 to the new price)

One Razorpay order `BUNDLE-17500` → **two payment rows sharing `provider_reference` → two enrollments**:
- **₹7,000** → `ai_governance` enrollment + `entitlements(status='active', source='razorpay')`
- **₹10,500** → `fde` enrollment + `entitlements(status='suspended', suspension_reason='Stage 1 incomplete', source='razorpay')`

**FOUNDER CORRECTION 13-Nov (supersedes the discarded 10k/7.5k draft):** the bundle is read as **30% off the whole ₹25,000** — each leg discounted 30% (10,000→7,000; 15,000→10,500). **FDE must never carry a lower figure than AG anywhere** — FDE is the flagship. The 7,000/10,500 split is **internal settlement accounting only** (payments rows, N-359 per-programme revenue correctness); the customer-facing surfaces show only ₹17,500 / ₹25,000-struck / "30% off both stages". Ratios: FDE = 1.5× AG inside every bundle, forever.

**Idempotency:** unique key `(provider_reference, programme)` on insert; webhook replay → no second enrollment. Entire settlement in ONE transaction (rollback-equivalence G-gate).

### Seat-cap pricing (FOUNDER RULING 13-Nov, second message)

- The 30% bundle price is **capacity-limited: first 500 bundle settlements** at ₹17,500; settlement #501 onward is the list **₹25,000** ("the original price resumes").
- **Copy doctrine: never say the number aloud.** Customer-facing surfaces say "Limited seats" (badge/slot-copy only) — the 500 cap is internal. Public pages must not state the 500 (they may not state any count; scarcity without arithmetic).
- **Mechanism (server-side, race-honest):** a single-row promotion counter table (`bundle_discount_seats`: capacity, consumed) — checkout transaction `UPDATE … SET consumed = consumed + 1 WHERE consumed < capacity RETURNING consumed`; a returned row ⇒ price 1,750,000 paise; no row ⇒ 2,500,000. Price decided **server-side in the same transaction** that creates the Razorpay order, so the client can never submit its own amount (the client merely displays).
- **Count semantics:** consumed increments at settlement; refunded/cancelled bundles do NOT return a seat (a seat is a sold seat; and a buy-refund-rebuy loop must not arbitrage the cap). Recorded as consumption-rule doctrine.
- **Settlement under cap:** ₹7,000 AG + ₹10,500 FDE (30% off each leg, FDE≥AG invariant). **Settlement past cap:** ₹10,000 AG + ₹15,000 FDE (list). Same two-rows-one-reference shape either way; the split is always ratio-honest — never a number the customer saw minus arithmetic.
- Payment rows record the applied price in metadata (`applied_bundle_price_paise`, `seat_no` when under cap) so the ledger explains any checkout forever without consulting the counter.
- The struck display flips with the state: under cap → ₹25,000 struck / ₹17,500; at cap → ₹25,000 plain, no strike, badge off.

### Gating (B6 pulled forward)

- Direct FDE enrollment API calls → refused (`programme fde not purchasable standalone`).
- Bundle FDE entitlement flips `suspended → active` when AG programme completion is recorded (certificate-issued event or completion flag — resolution in P1 probe).
- Demo/complimentary/admin paths keep working unchanged (source vocabulary untouched).

### Preview lessons (the demo + sales hook)

- API rule — mirror AG's existing 2-free-lesson implementation — for `fde`: first two published lessons (F1.1.1, F1.1.2; B1 content already on RDS) readable without entitlement, all else paywalled.
- Display copy: "Stage 2 requires Stage 1" per website.

### Compliance

- No GST wording anywhere (D27); coupon cap 50% (B-02); Razorpay absent from demo builds (N-107) — bundle purchase demonstrable on prod only.

## §3 Gates

- **G1** Bundle settlement is one transaction; replay-safe (`provider_reference`+programme unique).
- **G2** No standalone-FDE SKU exists anywhere in DB or API surface.
- **G3** FDE entitlement born `suspended` + reason; flips only on AG completion event; audit row written.
- **G4** First-2-FDE-lessons preview readable w/o entitlement; lesson 3+ paywalled (positive + negative test).
- **G5** ← applies to both SKUs: 50% coupon cap enforced; no GST string in checkout/invoice copy.
- **G6** Read-back: for a test bundle order, DB shows 2 payments (10k+7.5k, same provider_reference) + 2 enrollments + entitlement states as designed; rollback-equivalence re-verified.

## §5 Implementation spec (engine-facing; DDL/table names marked ⟦P0-confirm⟧ where the probe must verify)

### 5.1 Seat counter migration (`BUILD-B5-m01-seat-counter.sql`)

```sql
CREATE TABLE IF NOT EXISTS bundle_discount_seats (
  id boolean PRIMARY KEY DEFAULT true CHECK (id),        -- single-row table
  capacity int NOT NULL DEFAULT 500,
  consumed int NOT NULL DEFAULT 0 CHECK (consumed <= capacity)
);
INSERT INTO bundle_discount_seats DEFAULT VALUES ON CONFLICT DO NOTHING;
```
One row, enforced by the boolean PK. Concurrent checkouts serialise on row lock — the 500th-seat boundary cannot double-sell.

### 5.2 Checkout settlement (Razorpay order creation for `BUNDLE`)

Server-side, ONE transaction:
1. `UPDATE bundle_discount_seats SET consumed = consumed + 1 WHERE consumed < capacity RETURNING consumed` → row ⇒ price 1,750,000 paise, seat_no = returned value; no row ⇒ 2,500,000, seat_no NULL.
2. Create Razorpay order for that amount (client displays, never submits, the amount).
3. On payment-captured webhook: two `payments` rows sharing `provider_reference` —
   - under cap: 700,000 paise → `ai_governance` / 1,050,000 → `fde`;
   - past cap: 1,000,000 → `ai_governance` / 1,500,000 → `fde`;
   each row metadata `{applied_bundle_price_paise, seat_no?}` ⟦P0-confirm: payments has/acquires a jsonb metadata column⟧.
4. Two enrollments ⟦P0-confirm: enrollments.program check vocab includes 'fde'⟧: AG → `entitlements(status='active', source='razorpay')`; FDE → `entitlements(status='suspended', suspension_reason='Stage 1 incomplete', source='razorpay')`.
5. Idempotency: unique `(provider_reference, programme)` ⟦P0-confirm: no conflicting unique index⟧; webhook replay → zero duplicates.

### 5.3 API rules (academy-api — where the AG paywall already lives, N-363)

- **Standalone-FDE refusal:** any enrollment/checkout call with programme `fde` and SKU ∉ {BUNDLE} → 409 + "Stage 2 requires Stage 1".
- **FDE preview:** first two published fde lessons (F1.1.1, F1.1.2 — agreed) readable with no entitlement, mirroring the AG 2-free-lesson rule; lesson 3+ paywalled. Preview ≠ enrollment and bypasses the AG-gate by design (it's the sales surface).
- **Catalogue display:** AG ₹10,000; FDE block ₹15,000 with "Stage 2 requires Stage 1"; bundle ₹17,500/₹25,000-struck + "Limited seats" while `consumed < capacity`, else ₹25,000 plain. ⟦API must expose seat state as boolean `offer_active`, never the count.⟧

### 5.4 Flip listener (G3)

On AG-completion event ⟦P1-probe: exact completion signal — expected: certificate row for programme ai_governance, or a completion flag⟧: for every `entitlements` row of that user with programme fde + status 'suspended' + reason 'Stage 1 incomplete' → `status='active'`, reason cleared, audit row written. One user may hold several (e.g., complimentary) — flip only the razorpay-sourced bundle rows.

### 5.5 Failure & rollback

Every step above is one transaction per order; mid-settlement failure rolls back counter+payments+enrollments together (no partial money state). Rollback of the whole feature = reverse migrations; the counter table is additive, entitlements/payments rows are deletable by `provider_reference` prefix audit.

## §4 Sequence

1. **P0 probe** (this packet): constraint vocab as-deployed, coupons table, `programmes.fde` row, payments/enrollments current counts. Founder runs; paste back.
2. P1 probe: AG-completion definition measured (table/flag that decides "Stage 1 complete") — needed for the G3 flip trigger.
3. Platform change (academy-api + academy-frontend): SKU display, bundle settlement in webhook handler, standalone-FDE refusal, preview rule extension, flip listener. Engine-authored; vault ledgered.
4. Prod apply + G1–G6 evidence → N-597 CLOSED.
