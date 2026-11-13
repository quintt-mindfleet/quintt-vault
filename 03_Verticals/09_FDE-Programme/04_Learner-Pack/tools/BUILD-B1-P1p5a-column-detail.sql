-- BUILD-B1 P1.5a — column nullability/defaults + NOT NULL detail. READ-ONLY.
\pset pager off
\set QUIET on
\echo '=== lessons full column detail ==='
SELECT ordinal_position, column_name, data_type, is_nullable, column_default
FROM information_schema.columns WHERE table_name='lessons' ORDER BY ordinal_position;
\echo '=== lessons NOT NULL columns with/without defaults ==='
SELECT column_name, (column_default IS NOT NULL) AS has_default
FROM information_schema.columns WHERE table_name='lessons' AND is_nullable='NO'
ORDER BY ordinal_position;
