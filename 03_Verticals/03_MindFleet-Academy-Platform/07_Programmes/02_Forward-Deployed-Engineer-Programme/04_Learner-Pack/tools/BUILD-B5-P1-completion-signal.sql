-- BUILD-B5 P1 — AG-completion signal. READ-ONLY.
-- Where does "Stage 1 complete" live? Needed for the G3 flip listener (FDE enrolled → active).
-- Run: psql "$RDS_URL" -v ON_ERROR_STOP=1 -f BUILD-B5-P1-completion-signal.sql 2>&1
\pset pager off

\echo '=== B5-P1.1 has any enrollment ever reached completed? ==='
SELECT program, status, count(*) FROM enrollments GROUP BY program, status ORDER BY 1, 2;

\echo '=== B5-P1.2 triggers on enrollments (does anything auto-write status?) ==='
SELECT tgname, tgrelid::regclass AS tbl, pg_get_triggerdef(oid) AS def
FROM pg_trigger WHERE tgrelid IN ('enrollments'::regclass,'payments'::regclass) AND NOT tgisinternal;

\echo '=== B5-P1.3 certificates table presence (alt completion signal) ==='
SELECT table_name FROM information_schema.tables
WHERE table_schema='public' AND table_name ILIKE '%certificate%';
SELECT column_name, data_type, is_nullable FROM information_schema.columns
WHERE table_schema='public' AND table_name ILIKE '%certificate%' ORDER BY ordinal_position;

\echo '=== B5-P1.4 progress-shape hint: tables named like progress/attempt (does completion derive?) ==='
SELECT table_name FROM information_schema.tables
WHERE table_schema='public' AND (table_name ILIKE '%progress%' OR table_name ILIKE '%attempt%' OR table_name ILIKE '%completion%') ORDER BY 1;
