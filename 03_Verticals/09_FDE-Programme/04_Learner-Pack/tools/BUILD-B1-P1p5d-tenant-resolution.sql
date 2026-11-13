-- BUILD-B1 P1.5d — tenant resolution for the modules INSERT. READ-ONLY.
-- Decides tenant_id strategy for the FDE migration: dynamic (SELECT by slug — environment-proof,
-- same file runs on local postgres and Aurora) vs hardcoded UUID (fallback).
-- Returns shapes/slugs/counts only. A tenant slug/name is a row identifier, not a credential.
\pset pager off
\set QUIET on
\echo '=== P1.5d-1 tenants columns ==='
SELECT ordinal_position, column_name, data_type, is_nullable
FROM information_schema.columns WHERE table_name='tenants' ORDER BY ordinal_position;
\echo '=== P1.5d-2 tenant cardinality ==='
SELECT count(*) AS tenant_count FROM tenants;
\echo '=== P1.5d-3 tenant slugs ==='
SELECT slug FROM tenants ORDER BY created_at;
\echo '=== P1.5d-4 do all AG modules share one tenant? ==='
SELECT count(DISTINCT tenant_id) AS distinct_ag_tenants FROM modules WHERE programme='ai_governance';
