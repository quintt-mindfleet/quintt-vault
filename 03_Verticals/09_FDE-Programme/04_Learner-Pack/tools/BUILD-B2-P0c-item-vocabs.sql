-- BUILD-B2 P0c — RDS vocabularies + options shape. READ-ONLY. AG-scoped, measurement-only.
-- Closes the emission contract's last unknowns: options element shape inside answer_schema,
-- difficulty/status vocabularies, batch_id pattern. Structural types and counts only —
-- NEVER option text or item text.
-- Run: psql "$RDS_URL" -v ON_ERROR_STOP=1 -f BUILD-B2-P0c-item-vocabs.sql 2>&1
\pset pager off
\set QUIET on

\echo '=== B2-P0c.1 status + difficulty vocabularies (AG) ==='
SELECT status, count(*) FROM assessment_items ai
JOIN lessons l ON l.id=ai.lesson_id JOIN modules m ON m.id=l.module_id
WHERE m.programme='ai_governance' GROUP BY status;
SELECT difficulty, count(*) FROM assessment_items ai
JOIN lessons l ON l.id=ai.lesson_id JOIN modules m ON m.id=l.module_id
WHERE m.programme='ai_governance' GROUP BY difficulty;

\echo '=== B2-P0c.2 answer_schema.options element shape (AG sample of 50) ==='
WITH s AS (
  SELECT ai.answer_schema->'options' AS opts FROM assessment_items ai
  JOIN lessons l ON l.id=ai.lesson_id JOIN modules m ON m.id=l.module_id
  WHERE m.programme='ai_governance' LIMIT 50
)
SELECT jsonb_typeof((SELECT opts FROM s LIMIT 1)) AS options_container_type;

\echo '=== B2-P0c.3 options array-length distribution (type only) ==='
SELECT jsonb_array_length(answer_schema->'options') AS n_opts, count(*)
FROM assessment_items ai JOIN lessons l ON l.id=ai.lesson_id JOIN modules m ON m.id=l.module_id
WHERE m.programme='ai_governance' AND jsonb_typeof(answer_schema->'options')='array'
GROUP BY 1 ORDER BY 1;

\echo '=== B2-P0c.4 option element type (first element, type only) ==='
SELECT jsonb_typeof(answer_schema->'options'->0) AS elem_type, count(*)
FROM assessment_items ai JOIN lessons l ON l.id=ai.lesson_id JOIN modules m ON m.id=l.module_id
WHERE m.programme='ai_governance' AND jsonb_typeof(answer_schema->'options')='array'
GROUP BY 1;

\echo '=== B2-P0c.5 batch_id pattern (AG, distinct) ==='
SELECT DISTINCT ai.batch_id FROM assessment_items ai
JOIN lessons l ON l.id=ai.lesson_id JOIN modules m ON m.id=l.module_id
WHERE m.programme='ai_governance' ORDER BY ai.batch_id LIMIT 10;

\echo '=== B2-P0c.6 options object keys IF elements are objects (else nothing) ==='
SELECT string_agg(k, ',' ORDER BY k) AS option_obj_keys FROM (
  SELECT DISTINCT jsonb_object_keys((ai.answer_schema->'options'->0)) AS k
  FROM assessment_items ai JOIN lessons l ON l.id=ai.lesson_id JOIN modules m ON m.id=l.module_id
  WHERE m.programme='ai_governance'
    AND jsonb_typeof((ai.answer_schema->'options'->0))='object' LIMIT 5) x;
