-- BUILD-B2 P0b — RDS item-shape recon (part 2). READ-ONLY. Fixes P0.6's coalesce defect
-- (coalesce(ks,-) — bare operator, DO block never compiled; one-character bug, evidence kept).
-- Adds: binding-object resolution (P0.3 returned 0 rows: 'global_item_binding' isn't a public table),
-- type distribution (type is NOT NULL per P0.1), and source_quote/lesson_content_md5 fill rates.
-- AG-scoped throughout; types/lengths/key-names ONLY — no item text crosses the wire.
-- Run: psql "$RDS_URL" -v ON_ERROR_STOP=1 -f BUILD-B2-P0b-item-columns.sql 2>&1  (NOTICEs are payload)
\pset pager off
\set QUIET on

\echo '=== B2-P0b.1 AG per-column population (assessment_items) — fixed walk ==='
DO $$
DECLARE c record; n int; l numeric; ks text;
BEGIN
  FOR c IN SELECT column_name, data_type FROM information_schema.columns
            WHERE table_name='assessment_items' ORDER BY ordinal_position LOOP
    BEGIN
      IF c.data_type = 'jsonb' THEN
        EXECUTE format('SELECT count(ai.%I) FROM assessment_items ai JOIN lessons l2 ON l2.id=ai.lesson_id
                          JOIN modules m ON m.id=l2.module_id WHERE m.programme=%L',
                       c.column_name, 'ai_governance') INTO n;
        EXECUTE format('SELECT string_agg(k, %L ORDER BY k) FROM
                          (SELECT DISTINCT jsonb_object_keys(ai.%I) AS k FROM assessment_items ai
                            JOIN lessons l2 ON l2.id=ai.lesson_id JOIN modules m2 ON m2.id=l2.module_id
                           WHERE m2.programme=%L AND ai.%I IS NOT NULL LIMIT 5) x',
                       ',', c.column_name, 'ai_governance', c.column_name) INTO ks;
        RAISE NOTICE 'col % | jsonb | populated=% | keys_seen=%', c.column_name, n, coalesce(ks,'-');
      ELSE
        EXECUTE format('SELECT count(ai.%I), coalesce(avg(length(ai.%I::text)),0)
                          FROM assessment_items ai JOIN lessons l2 ON l2.id=ai.lesson_id
                          JOIN modules m ON m.id=l2.module_id WHERE m.programme=%L',
                       c.column_name, c.column_name, 'ai_governance') INTO n, l;
        RAISE NOTICE 'col % | % | populated=% | avg_len=%', c.column_name, c.data_type, n, round(l,1);
      END IF;
    EXCEPTION WHEN OTHERS THEN
      RAISE NOTICE 'col % measure failed: %', c.column_name, SQLERRM;
    END;
  END LOOP;
END $$;

\echo '=== B2-P0b.2 binding objects by name (what did 0099_global_item_binding.sql create?) ==='
SELECT n.nspname AS schema, c.relname, c.relkind
FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
WHERE n.nspname='public' AND (c.relname ILIKE '%binding%' OR c.relname ILIKE '%item%')
ORDER BY c.relname;

\echo '=== B2-P0b.3 AG item type distribution (type is NOT NULL) ==='
SELECT ai.type, count(*) FROM assessment_items ai
JOIN lessons l ON l.id=ai.lesson_id JOIN modules m ON m.id=l.module_id
WHERE m.programme='ai_governance' GROUP BY ai.type ORDER BY ai.type;

\echo '=== B2-P0b.4 N-60 fill rates on AG items (source_quote / lesson_content_md5) ==='
SELECT count(*) FILTER (WHERE source_quote IS NOT NULL) AS with_quote,
       count(*) FILTER (WHERE lesson_content_md5 IS NOT NULL) AS with_md5,
       count(*) FILTER (WHERE status='reviewed' OR reviewed_at IS NOT NULL) AS reviewed,
       count(*) AS total
FROM assessment_items ai JOIN lessons l ON l.id=ai.lesson_id JOIN modules m ON m.id=l.module_id
WHERE m.programme='ai_governance';
