-- BUILD-B2 P0 — RDS item-shape recon. READ-ONLY (SELECT / DO-NOTICE only; -v ON_ERROR_STOP=1).
-- Packet: Build-Packets/BUILD-B2-fde-assessment-item-bank-v1.0 §P0.
-- Purpose: spec the B2 INSERTs against the LIVING AG item surface (D24: AG is the SME).
-- Column-agnostic by design: P0.6 measures whatever columns P0.1 reports (no assumed names,
-- per-column EXCEPTION isolation — one odd column can never sink the probe).
-- Returns shapes/keys/counts ONLY — no item text content crosses the wire. FDE rows excluded
-- (FDE carries zero items pre-B2); everything is AG-programme-scoped.
-- Run: psql "$RDS_URL" -v ON_ERROR_STOP=1 -f BUILD-B2-P0-item-shape.sql 2>&1   (NOTICEs are payload)
\pset pager off
\set QUIET on

\echo '=== B2-P0.1 assessment_items columns ==='
SELECT ordinal_position, column_name, data_type, is_nullable, column_default
FROM information_schema.columns WHERE table_name='assessment_items' ORDER BY ordinal_position;

\echo '=== B2-P0.2 assessment_item_keys columns (closure check vs debris map) ==='
SELECT ordinal_position, column_name, data_type, is_nullable, column_default
FROM information_schema.columns WHERE table_name='assessment_item_keys' ORDER BY ordinal_position;

\echo '=== B2-P0.3 global_item_binding columns (N-53 assertion table) ==='
SELECT ordinal_position, column_name, data_type, is_nullable, column_default
FROM information_schema.columns WHERE table_name='global_item_binding' ORDER BY ordinal_position;

\echo '=== B2-P0.4 AG items per lesson (the ≥15/lesson convention, measured) ==='
SELECT m.sequence, l.sequence, l.title, count(ai.id) AS items
FROM lessons l JOIN modules m ON m.id=l.module_id
LEFT JOIN assessment_items ai ON ai.lesson_id=l.id
WHERE m.programme='ai_governance'
GROUP BY m.sequence, l.sequence, l.title
ORDER BY m.sequence, l.sequence;

\echo '=== B2-P0.5 AG keys-table population vs items ==='
SELECT (SELECT count(*) FROM assessment_items ai JOIN lessons l ON l.id=ai.lesson_id
          JOIN modules m ON m.id=l.module_id WHERE m.programme='ai_governance') AS ag_items,
       (SELECT count(*) FROM assessment_item_keys k JOIN assessment_items ai ON ai.id=k.item_id
          JOIN lessons l ON l.id=ai.lesson_id JOIN modules m ON m.id=l.module_id
         WHERE m.programme='ai_governance') AS ag_keys;

\echo '=== B2-P0.6 per-column population on AG rows (types/lengths/key-names only) ==='
DO $$
DECLARE c record; n int; l numeric; ks text;
BEGIN
  FOR c IN SELECT column_name, data_type FROM information_schema.columns
            WHERE table_name='assessment_items' ORDER BY ordinal_position LOOP
    BEGIN
      IF c.data_type IN ('text','character varying','uuid','integer','numeric','boolean',
                         'timestamp with time zone','timestamp without time zone','date') THEN
        EXECUTE format('SELECT count(ai.%I), coalesce(avg(length(ai.%I::text)),0)
                          FROM assessment_items ai JOIN lessons l2 ON l2.id=ai.lesson_id
                          JOIN modules m ON m.id=l2.module_id WHERE m.programme=%L',
                       c.column_name, c.column_name, 'ai_governance') INTO n, l;
        RAISE NOTICE 'col % | % | populated=% | avg_len=%', c.column_name, c.data_type, n, round(l,1);
      ELSIF c.data_type = 'jsonb' THEN
        EXECUTE format('SELECT count(ai.%I) FROM assessment_items ai JOIN lessons l2 ON l2.id=ai.lesson_id
                          JOIN modules m ON m.id=l2.module_id WHERE m.programme=%L',
                       c.column_name, 'ai_governance') INTO n;
        EXECUTE format('SELECT string_agg(k, %L ORDER BY k) FROM
                          (SELECT DISTINCT jsonb_object_keys(ai.%I) AS k FROM assessment_items ai
                            JOIN lessons l2 ON l2.id=ai.lesson_id JOIN modules m ON m.id=l2.module_id
                           WHERE m.programme=%L AND ai.%I IS NOT NULL LIMIT 5) x',
                       ',', c.column_name, 'ai_governance', c.column_name) INTO ks;
        RAISE NOTICE 'col % | jsonb | populated=% | keys_seen=%', c.column_name, n, coalesce(ks,-);
      ELSE
        EXECUTE format('SELECT count(ai.%I) FROM assessment_items ai JOIN lessons l2 ON l2.id=ai.lesson_id
                          JOIN modules m ON m.id=l2.module_id WHERE m.programme=%L',
                       c.column_name, 'ai_governance') INTO n;
        RAISE NOTICE 'col % | % | populated=%', c.column_name, c.data_type, n;
      END IF;
    EXCEPTION WHEN OTHERS THEN
      RAISE NOTICE 'col % measure failed: %', c.column_name, SQLERRM;
    END;
  END LOOP;
END $$;
