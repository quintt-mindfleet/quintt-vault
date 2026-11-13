---
name: BUILD-B5 engine handoff — academy-platform work order
type: handoff
status: ready
version: v1.1
created: 2026-11-13
owner: masterpod
spec: BUILD-B5-fde-assessment... see BUILD-B5-fde-enrollment-payments-v1.0.md v1.6
---

# B5 handoff work order (academy-api + academy-frontend)

Everything here is measured (P0 rc0 / P1 rc0). No discovery remains. Implement in order.

## 1. Migrations (chain, N-51 order)

**m00 — composite idempotency** (`DROP INDEX payments_provider_reference_unique; CREATE UNIQUE INDEX payments_ref_sku_unique ON payments (provider_reference, sku);`). Existing 7 rows have distinct refs; safe.

**m01 — seat counter + allocations** (exact DDL in packet §5 **v1.7**: `bundle_discount_seats` single-row, capacity 500; `bundle_seat_allocations(seat_no PK, provider_reference UNIQUE, captured bool, created_at, released_at)`).

**Seat reservation semantics (v1.7 ruling — answers the checkout/capture race):** reserve at checkout (atomic UPDATE…RETURNING + `captured=false` allocation row); `captured=true` at payment capture; **release** (released_at=now(), counter −1) on payment-failed webhook OR lazy sweep inside each new bundle checkout (captured=false & older than 48h); refund of a captured bundle **never** returns a seat. Abandoned carts self-heal; the boundary race closes on the reservation, not the capture.

**m02 — rollout** (final step, after code ships): assert columns exist then
`UPDATE programmes SET status='live', preview_lesson_count=2, requires_active_enrollment_after_preview=true WHERE slug='fde';`

## 2. academy-api changes

| File anchor | Change |
|---|---|
| `routes/payments.ts` (order creation) | SKU `BUNDLE`: inside one txn do `UPDATE bundle_discount_seats … WHERE consumed < capacity RETURNING consumed`; price = 1,750,000 (row returned, seat_no=value) else 2,500,000. Amount is server-decided; reject client-supplied amounts. SKU `fde` (standalone) → **409 `STAGE1_REQUIRED`** ("Stage 2 requires Stage 1"). |
| `routes/webhooks.ts` (:124–125 existing provider_reference idempotency) | On captured BUNDLE payment: two rows `payments` (same `provider_reference`, sku `ai_governance`/`fde`; amounts 700,000/1,050,000 under cap else 1,000,000/1,500,000; never touch `coupon_id`/`discount_cents` — pair check) + `bundle_seat_allocations` row when under cap + two `enrollments`: AG `status='active', granted_by='payment'`; FDE `status='enrolled', granted_by='payment', granted_note='Stage 2 starts after Stage 1'`. Replay-safe via composite unique. |
| AG preview rule (`ModuleRepository.ts:30-31`, `routes/lessons.ts:175-176`) | **No change** — preview is column-driven; m02 sets fde `preview_lesson_count=2`. Verify fde appears correctly. |
| `services/CertificateService.ts` (:161) + `routes/certificates.ts` (:113) | At each `enrollments.status='completed'` write for program `ai_governance`: same txn, `UPDATE enrollments SET status='active', granted_note = granted_note || ' — unlocked on AG completion' WHERE student_id=$1 AND program='fde' AND status='enrolled' AND granted_by='payment'`; audit-log the flip (existing auditRepository pattern). |
| Catalogue/pricing endpoint | Expose `offer_active = (SELECT consumed < capacity FROM bundle_discount_seats)` for the bundle card. **Never expose the count.** |

## 3. academy-frontend

- Programme page: AG ₹10,000; FDE block ₹15,000 + "Stage 2 requires Stage 1" (not a buy button); bundle ₹17,500 + struck ₹25,000 + "SAVE ₹7,500" + "Limited seats" badge **iff `offer_active`**, else ₹25,000 flat. No GST wording anywhere (D27).
- FDE preview lessons F1.1.1/F1.1.2 render like AG previews (existing is_preview plumbing; verify).

## 4. Verification

`BUILD-B5-G6-readback.sql` (vault tools/) — run after a **real test bundle order** on prod (founder-made, refundable later): asserts 2 payments / 2 enrollments / 1 allocation / counter moved; prints G1–G6 evidence table. Rollback plan: reverse migrations + delete rows by provider_reference (packet §5.5).

## 5. Non-goals (deferred lanes)

B2 item bank (PAUSED, 8 records ingested), B3 capstone, B4 certificates-artifacts, B6 onboarding residue. Refund flows unchanged; refunds do not return seats (ruling).
