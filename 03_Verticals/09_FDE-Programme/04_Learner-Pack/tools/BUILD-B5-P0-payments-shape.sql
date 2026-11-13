-- BUILD-B5 P0 — RDS current-state probe for the money path. READ-ONLY. Measurement-only.
-- Run: psql "$RDS_URL" -v ON_ERROR_STOP=1 -f BUILD-B5-P0-payments-shape.sql 2>&1
\pset pager off
\set QUIET on

\echo '=== B5-P0.1 programmes rows (is fde present? what does SKU surface see?) ==='
SELECT slug, title, price_paise, is_published FROM programmes ORDER BY slug;

\echo '=== B5-P0.2 check-constraint vocabularies AS DEPLOYED (entitlements, payments, enrollments) ==='
SELECT conrelid::regclass AS tbl, conname, pg_get_constraintdef(oid) AS def
FROM pg_constraint
WHERE connamespace='public'::regnamespace
  AND conrelid::regclass::text IN ('entitlements','payments','enrollments')
  AND contype='c' ORDER BY tbl, conname;

\echo '=== B5-P0.3 payments columns + row census ==='
SELECT column_name, data_type, is_nullable, column_default
FROM information_schema.columns WHERE table_schema='public' AND table_name='payments' ORDER BY ordinal_position;
SELECT count(*) AS payments_total, count(DISTINCT provider_reference) AS distinct_refs FROM payments;

\echo '=== B5-P0.4 enrollments columns + per-programme counts ==='
SELECT column_name, data_type, is_nullable FROM information_schema.columns
WHERE table_schema='public' AND table_name='enrollments' ORDER BY ordinal_position;
SELECT program, status, count(*) FROM enrollments GROUP BY program, status ORDER BY program, status;

\echo '=== B5-P0.5 entitlements census by (source, status) ==='
SELECT source, status, count(*) FROM entitlements GROUP BY source, status ORDER BY source, status;

\echo '=== B5-P0.6 coupons: does the table exist and what enforces the 50% cap? ==='
SELECT table_name FROM information_schema.tables WHERE table_schema='public' AND table_name ILIKE '%coupon%';
SELECT column_name, data_type, is_nullable, column_default FROM information_schema.columns
WHERE table_schema='public' AND table_name ILIKE '%coupon%' ORDER BY ordinal_position;

\echo '=== B5-P0.7 uniqueness already present on payments (idempotency surface) ==='
SELECT indexname, indexdef FROM pg_indexes WHERE schemaname='public' AND tablename='payments';
