-- BUILD-B5 G6 — post-apply read-back for a real test bundle order. READ-ONLY.
-- Usage: psql "$RDS_URL" -v ON_ERROR_STOP=1 -v ref='<razorpay provider_reference of the test order>' -f BUILD-B5-G6-readback.sql 2>&1
-- Prints evidence for gates G1–G3 + G6. G4 (preview reads) and G5 (coupon cap / no-GST) are API/UI checks.
\pset pager off
\set QUIET on

\echo '=== G6.1 payments rows for the order (expect 2: sku ai_governance + fde; amounts sum to charged total) ==='
SELECT sku, amount_cents, currency, status, coupon_id, discount_cents
FROM payments WHERE provider_reference = :'ref' ORDER BY sku;

\echo '=== G6.2 expected amounts by seat state ==='
SELECT CASE WHEN EXISTS (SELECT 1 FROM bundle_seat_allocations WHERE provider_reference = :'ref')
            THEN 'under-cap: expect 700000 + 1050000 = 1750000'
            ELSE 'past-cap: expect 1000000 + 1500000 = 2500000' END AS expectation;

\echo '=== G6.3 seat allocation row (no row → past-cap order) ==='
SELECT * FROM bundle_seat_allocations WHERE provider_reference = :'ref';

\echo '=== G6.4 enrollments created (expect AG active / FDE enrolled, granted_by payment) ==='
SELECT e.program, e.status, e.granted_by, e.granted_note
FROM enrollments e JOIN payments p ON p.enrollment_id = e.id
WHERE p.provider_reference = :'ref' ORDER BY e.program;

\echo '=== G6.5 counter state ==='
SELECT consumed, capacity, (consumed < capacity) AS offer_active FROM bundle_discount_seats;

\echo '=== G1 replay check (re-run this file — counts must be identical) ==='
SELECT count(*) AS payment_rows FROM payments WHERE provider_reference = :'ref';

\echo '=== G6.6 surface (v1.8: fde live; preview via module_access_policies — expect module-seq-1 = 2, rest 0) ==='
SELECT slug, status FROM programmes ORDER BY slug;
SELECT m.sequence AS module_seq, map.preview_lesson_count
FROM modules m JOIN programmes pr ON pr.id=m.programme_id
LEFT JOIN module_access_policies map ON map.module_id=m.id
WHERE pr.slug='fde' ORDER BY m.sequence;
\echo '=== G6.7 seat reservation shape (v1.8/m03: captured flag present after capture) ==='
SELECT seat_no, captured, released_at FROM bundle_seat_allocations WHERE provider_reference = :'ref';
