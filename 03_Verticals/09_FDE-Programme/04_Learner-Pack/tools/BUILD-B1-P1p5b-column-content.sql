-- BUILD-B1 P1.5b — living exemplar: what each surface column actually carries. READ-ONLY.
-- Reports ONLY lengths/prefixes (no content pasted back).
\pset pager off
\set QUIET on
\echo '=== AG exemplar per-column population ==='
SELECT l.id, l.title,
       l.frontmatter->>'tier'          AS tier,
       l.frontmatter->>'total_minutes' AS total_minutes,
       (l.content                IS NOT NULL)                AS content_present,
       length(coalesce(l.content,''))                        AS content_len,
       left(coalesce(l.content,''), 80)                      AS content_prefix,
       length(coalesce(l.hook_content,''))                   AS hook_len,
       length(coalesce(l.activity_content,''))               AS act_len,
       length(coalesce(l.session_closer_content,''))         AS closer_len,
       length(coalesce(l.skill_tags::text,''))               AS tags_len,
       length(l.frontmatter::text)                           AS fm_len
FROM lessons l JOIN modules m ON m.id=l.module_id
WHERE m.programme='ai_governance'
ORDER BY l.id;
\echo '=== modules exemplar ==='
SELECT id, title, programme, length(coalesce(description,'')) AS desc_len
FROM modules WHERE programme='ai_governance' ORDER BY id LIMIT 1;
