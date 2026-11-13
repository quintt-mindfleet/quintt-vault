---
name: BUILD-B5 — FDE Enrollment & Payments (fast-track)
type: build-packet
status: open
version: v1.9
created: 2026-11-13
owner: masterpod
target_row: N-597
---

# BUILD-B5 — FDE enrollment & payments, two-SKU model

**Founder rulings (2026-11-13):** fast-track B5 (B2–B4 deferred post-demo, progress preserved) · exactly two purchasable SKUs `AG-10000` / `BUNDLE-17500` · FDE ₹15,000 + ₹25,000-struck displayed as published · 2 FDE preview lessons (F1.1.1 + F1.1.2 — agreed) = the demo/sales surface · bundle accepts live payment like AG · bundle = 30% off the whole ₹25,000; **FDE≥AG invariant** (FDE never quoted below AG; internal settlement split under cap ₹7,000 AG / ₹10,500 FDE; past cap ₹10,000 / ₹15,000 — never customer-quoted) · **30% limited to the first 500 bundle settlements — "Limited seats" copy, never the number aloud — list ₹25,000 resumes at cap** · flip FDE to active on AG completion (agreed).

## §1 Recon (P0 rev2 rc0, 7 blocks; P1 rc0; 13-Nov)

- `programmes`: `ai_governance` (1,000,000 minor, INR, **live**), `fde` (1,500,000, INR, **locked**). Price columns = `list_price_minor`/`currency`; struck-price/bundle display = frontend copy.
- `payments`: `amount_cents` int; `sku` vocab {ai_governance,fde,bundle}; `coupon_id`/`discount_cents` **paired** (pair check — seat pricing must never touch them); tax/invoice cols exist, unused; **no metadata jsonb**; `payments_provider_reference_unique` is **single-column** → N-359 two-rows-one-reference impossible as deployed → m00 composite `UNIQUE(provider_reference, sku)`. Census: 7 rows / 7 refs (test noise).
- `enrollments`: status {enrolled, pending_payment, active, suspended, completed}; `granted_by` {payment, admin, complimentary, grandfathered, org_sponsor} (+active requires granted_by); `granted_note` exists; 15 active + 2 pending_payment AG rows; 0 ever completed.
- `entitlements`: **0 rows / unused** — access is enrollment-status-driven; B5 does not use entitlements.
- `coupons`: full table (50% cap = **API-side**, `COUPON_MAX_PERCENT` env default 50 — create `admin/coupons.ts:82`, patch `:112`); seat-cap is NOT a coupon.
- Preview is **DB-driven but MODULE-scoped** (v1.8 correction — engine live read): table `module_access_policies(module_id, preview_lesson_count, …)` LEFT-JOINed as alias `p` in `ModuleRepository.ts:30-31` / `LessonRepository.ts:9`; live table currently **0 rows**. `programmes` has NO preview columns (my P1 grep misread the alias — recorded).
- Completion: no DB triggers; `enrollments.status='completed'` written by exactly two sites — `routes/certificates.ts:113`, `services/CertificateService.ts:161` (certificate issuance; lesson completion engine-only, `ProgressRepository` monotonic). **Flip hook lands in CertificateService.**
- Webhook: `routes/webhooks.ts`; existing idempotency on provider_reference at `:124–125` → extended to composite settlement.

## §2 Design contract

**SKUs & display.** `AG-10000` (₹10,000); `BUNDLE-17500` (₹17,500 with struck ₹25,000 + "SAVE ₹7,500" + "Limited seats" badge while offer open; plain ₹25,000, no strike/badge at cap). FDE block shows ₹15,000 + "Stage 2 requires Stage 1" (never a buy button). No GST wording (D27). API exposes only `offer_active` boolean — never the seat count.

**Settlement (measured shape).** One transaction per order:
1. Checkout txn: atomic seat reservation `UPDATE bundle_discount_seats SET consumed=consumed+1 WHERE consumed<capacity RETURNING consumed` → row = seat ₹17,500 total (seat_no = value); no row = ₹25,000. Amount decided server-side; client displays only. Insert `bundle_seat_allocations(seat_no, provider_reference, captured=false)` for reserved seats. **First: lazy sweep** releases expired reservations (captured=false, created_at > 48h old → released_at=now(), counter −1).
2. Razorpay order for the locked amount.
3. Capture webhook (`webhooks.ts`, composite idempotency): two `payments` rows sharing `provider_reference`, sku ai_governance/fde, legs 700,000/1,050,000 (cap) or 1,000,000/1,500,000; `bundle_seat_allocations.captured=true`; two `enrollments` — AG `status='active', granted_by='payment'`; FDE `status='enrolled', granted_by='payment', granted_note='Stage 2 starts after Stage 1'`.
4. `payment_failed`/expiry → release (counter −1, released_at). **Refund of a captured bundle NEVER returns a seat** (buy→refund→rebuy arbitrage stays shut).

**Seat doctrine, restated (v1.7 — spec-author ruling on the engine's race question):** a seat = a *paid* bundle, so abandoned checkouts must not burn seats. Reserve at checkout (atomic; race-honest at the 500 boundary — reservation is the guard, capture finalises); release on fail-webhook or 48h sweep; never on refund.

**Gating (B6 pulled forward).** Standalone-FDE purchase attempt → 409 `STAGE1_REQUIRED`. Non-preview FDE content requires fde enrollment `active`, reachable only via bundle+AG completion (or admin paths).

## §3 Gates
G1 one-txn settlement, replay-safe (composite unique; re-run of G6.1 returns identical rows) · G2 no standalone-FDE purchasable path · G3 FDE born `enrolled`, flips to `active` only on AG `completed` via CertificateService, audit-logged · G4 preview positive (F1.1.1/2 readable unenrolled) + negative (F1.1.3 paywalled) · G5 50% coupon cap intact + no GST strings · G6 readback script returns 2 payments / 2 enrollments / 1 captured allocation / counter moved; rollback-equivalence.

## §4 Sequence
1. P0 ✅ P1 ✅. 2. m00 index swap (hardened by engine: drops whether standalone index or constraint-owned). 3. m01 counter+allocations (v1.7 DDL below). 4. API + frontend per [[BUILD-B5-engine-handoff-v1.0]]. 5. Deploy → m02 rollout (`fde → live, preview_lesson_count=2` — columns asserted). 6. Real test bundle order → `BUILD-B5-G6-readback.sql -v ref=…` → G1–G6 evidence → N-597 CLOSED.

## §5 Migrations DDL

```sql
-- m00: composite idempotency (engine-hardened: index-or-constraint drop)
DROP INDEX IF EXISTS payments_provider_reference_unique;
-- (constraint-owned variant handled by engine's hardened script)
CREATE UNIQUE INDEX payments_ref_sku_unique ON payments (provider_reference, sku);

-- m01 (v1.7): seat counter + reservation/evidence table
CREATE TABLE bundle_discount_seats (
  id boolean PRIMARY KEY DEFAULT true CHECK (id),
  capacity int NOT NULL DEFAULT 500,
  consumed int NOT NULL DEFAULT 0 CHECK (consumed <= capacity));
INSERT INTO bundle_discount_seats DEFAULT VALUES;
CREATE TABLE bundle_seat_allocations (
  seat_no int PRIMARY KEY,
  provider_reference text NOT NULL UNIQUE,
  captured boolean NOT NULL DEFAULT false,
  created_at timestamptz NOT NULL DEFAULT now(),
  released_at timestamptz);   -- fail-webhook or 48h sweep; never on refund

-- m02 (v1.8 — real mechanism; programmes has NO preview columns):
UPDATE programmes SET status='live' WHERE slug='fde';
INSERT INTO module_access_policies (module_id, preview_lesson_count)
  SELECT m.id, CASE WHEN m.sequence = 1 THEN 2 ELSE 0 END
  FROM modules m JOIN programmes pr ON pr.id = m.programme_id
  WHERE pr.slug='fde'
ON CONFLICT (module_id) DO UPDATE SET preview_lesson_count = EXCLUDED.preview_lesson_count;
-- (assert exact module_access_policies columns/PK against live information_schema before write;
--  F1.1.1+F1.1.2 are sequences 1-2 of FDE module 1 → previews; all other modules 0.)
-- m03 (v1.7 seat semantics, engine-approved): ALTER bundle_seat_allocations ADD captured/released_at
--  + API release paths (fail webhook / 48h lazy sweep) — see handoff v1.2.
```

## CHANGELOG
| Version | Date | Change |
|---|---|---|
| v1.9 | 2026-11-13 | **m02+m03 applied; FDE LIVE on prod** (programmes.fde=live; module-1 preview=2 → F1.1.1+F1.1.2 unauthenticated-readable, lesson 3 paywalled — verified live). Deploy green (api 065554b). Approved engine deviation: seat_no = MAX(seat_no)+1 monotonic (releases make `consumed` reuse numbers — would violate PK); counter still gates capacity; released seats re-takeable by late capture within cap. Pushes: platform bb9559f+6d95f27, api 8403e4e+065554b@build-027-offers, fe 9d51513@main. G6.6 readback join fixed (modules.programme text key). Remaining: real test order → G6 readback → CLOSE. |
| v1.8 | 2026-11-13 | **m02 corrected to live schema:** preview is module-scoped (`module_access_policies`, 0 rows live) — no dead programmes columns; rollout = fde status='live' + module-1 preview=2. **m03 approved** (v1.7 seat columns + API release paths; m01 landed without them). m00/m01 applied green on RDS; deploy green (api 8403e4e / fe 9d51513); commits bb9559f/8403e4e/9d51513 (push on approval). `/v1/offers` 500 = pre-existing missing offers table, NOT B5-caused — recorded. |
| v1.7 | 2026-11-13 | Seat semantics ruled on engine's race question: reserve-at-checkout / captured-at-payment / release on fail-or-48h-sweep / refunds never return. m01 gains `captured`+`released_at`. m00 hardened (index-or-constraint). Engine dry-run green (rolled-back txn: all checks pass; typecheck+prod build clean). Blocker: SSH path (founder action). **Repair: seat-cap doctrine section accidentally dropped by the v1.5 full-file rewrite — restored here with refined semantics; doctrine restated, nothing governing was lost beyond this section.** |
| v1.6 | 2026-11-13 | P1 absorbed (preview=column flip; flip hook=CertificateService writers; cap=env; zero completed enrollments). |
| v1.5 | 2026-11-13 | Settlement redesigned onto P0 rev2 measurements. |
| v1.2–v1.4 | 2026-11-13 | Seat-cap pricing (500); 30%-off-whole-₹25,000 + FDE≥AG invariant; probe rev2 fixes. |
| v1.0–v1.1 | 2026-11-13 | Authored; preview pair + flip trigger agreed. |
