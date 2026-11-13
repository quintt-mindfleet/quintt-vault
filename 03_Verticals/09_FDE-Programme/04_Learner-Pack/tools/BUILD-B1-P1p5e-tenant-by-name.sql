-- BUILD-B1 P1.5e — tenant resolution by NAME (P1.5d found: tenants = id/name/created_at, no slug;
-- 3 tenants on the box; P1.5d-4 never ran). READ-ONLY, minimal exposure:
-- returns only the name(s) that already carry the AG programme rows — exactly what the migration targets.
-- Dynamic-by-name is safe iff q1 shows names unique AND q2 returns exactly one row.
\pset pager off
\set QUIET on
\echo '=== P1.5e-1 name uniqueness across tenants ==='
SELECT count(*) AS tenants, count(DISTINCT name) AS distinct_names FROM tenants;
\echo '=== P1.5e-2 the tenant(s) carrying the AG modules ==='
SELECT t.name, count(m.id) AS ag_modules
FROM modules m JOIN tenants t ON t.id = m.tenant_id
WHERE m.programme = 'ai_governance'
GROUP BY t.name
ORDER BY t.name;
