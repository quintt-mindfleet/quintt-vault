-- BUILD-B6 P0 — onboarding/profile/tenant discovery. READ-ONLY. Zero assumed names.
-- Run: psql "$RDS_URL" -v ON_ERROR_STOP=1 -f BUILD-B6-P0-onboarding-shape.sql 2>&1
\pset pager off
\set QUIET on

\echo '=== B6-P0.1 candidate tables (profile/onboard/student/learner/user/tenant) ==='
SELECT table_name FROM information_schema.tables
WHERE table_schema='public'
  AND (table_name ILIKE '%profile%' OR table_name ILIKE '%onboard%'
       OR table_name ILIKE '%student%' OR table_name ILIKE '%learner%'
       OR table_name ILIKE '%user%' OR table_name ILIKE '%tenant%')
ORDER BY 1;

\echo '=== B6-P0.2 columns of every candidate (discovery via information_schema) ==='
SELECT table_name, column_name, data_type, is_nullable, column_default
FROM information_schema.columns
WHERE table_schema='public'
  AND (table_name ILIKE '%profile%' OR table_name ILIKE '%onboard%'
       OR table_name ILIKE '%student%' OR table_name ILIKE '%learner%'
       OR table_name ILIKE '%user%' OR table_name ILIKE '%tenant%')
ORDER BY table_name, ordinal_position;

\echo '=== B6-P0.3 row census per candidate (counts only) ==='
DO $$
DECLARE r record; n bigint;
BEGIN
  FOR r IN SELECT table_name FROM information_schema.tables
           WHERE table_schema='public'
             AND (table_name ILIKE '%profile%' OR table_name ILIKE '%onboard%'
                  OR table_name ILIKE '%student%' OR table_name ILIKE '%learner%'
                  OR table_name ILIKE '%user%' OR table_name ILIKE '%tenant%')
  LOOP
    EXECUTE format('SELECT count(*) FROM %I', r.table_name) INTO n;
    RAISE NOTICE 'table % : % rows', r.table_name, n;
  END LOOP;
END $$;

\echo '=== B6-P0.4 distinct tenants in play ==='
SELECT tenant_id, count(*) FROM enrollments GROUP BY tenant_id;
