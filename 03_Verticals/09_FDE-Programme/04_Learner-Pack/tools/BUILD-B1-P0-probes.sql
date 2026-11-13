-- BUILD-B1 P0 probes — READ-ONLY (SELECT/\echo only; no writes).
-- Packet: BUILD-B1-fde-learner-content-pack-v1.0 §P0. Run with the masked URL:
--   psql "$RDS_URL" -v ON_ERROR_STOP=1 -f BUILD-B1-P0-probes.sql
-- Paste the entire output back — it returns shapes, keys and counts only.

\pset pager off
\set QUIET on

\echo '=== P0.1a lessons columns ==='
SELECT ordinal_position, column_name, data_type, is_nullable
FROM information_schema.columns WHERE table_name='lessons' ORDER BY ordinal_position;

\echo '=== P0.1b modules columns ==='
SELECT ordinal_position, column_name, data_type, is_nullable
FROM information_schema.columns WHERE table_name='modules' ORDER BY ordinal_position;

\echo '=== P0.2 living AG exemplar (shape only) ==='
SELECT l.id, l.title, m.programme,
       length(l.learner_content) AS lc_len,
       (SELECT string_agg(k, ',' ORDER BY k) FROM jsonb_object_keys(l.frontmatter) k) AS fm_keys,
       jsonb_array_length(COALESCE(l.frontmatter->'segments','[]'::jsonb)) AS seg_n,
       jsonb_array_length(COALESCE(l.frontmatter->'self_paced_activities','[]'::jsonb)) AS act_n
FROM lessons l JOIN modules m ON m.id = l.module_id
WHERE m.programme='ai_governance' ORDER BY l.id LIMIT 1;

\echo '=== P0.4 empty-surface check ==='
SELECT count(*) AS fde_modules FROM modules WHERE programme='fde';
SELECT count(*) AS fde_lessons FROM lessons l JOIN modules m ON m.id=l.module_id WHERE m.programme='fde';

\echo '=== P0.5 programmes anchor ==='
SELECT slug FROM programmes WHERE slug='fde';

\echo '=== P0.6 Aurora ledger head ==='
SELECT version, name FROM supabase_migrations.schema_migrations ORDER BY version DESC LIMIT 3;
