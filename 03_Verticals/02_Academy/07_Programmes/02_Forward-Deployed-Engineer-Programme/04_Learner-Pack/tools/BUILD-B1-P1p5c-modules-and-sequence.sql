-- BUILD-B1 P1.5c — modules column detail + lesson sequence convention. READ-ONLY.
-- Closes the last two P1.5 gaps: modules shape (title/sequence confirmed, slug/order_index unknown)
-- and how lessons.sequence is numbered in the living AG rows (within-module vs global).
\pset pager off
\set QUIET on
\echo '=== P1.5c-1 modules full column detail ==='
SELECT ordinal_position, column_name, data_type, is_nullable, column_default
FROM information_schema.columns WHERE table_name='modules' ORDER BY ordinal_position;
\echo '=== P1.5c-2 AG lesson sequence convention ==='
SELECT m.title AS module, l.title AS lesson, l.sequence, l.skill_tags
FROM lessons l JOIN modules m ON m.id = l.module_id
WHERE m.programme='ai_governance'
ORDER BY m.sequence, l.sequence;
