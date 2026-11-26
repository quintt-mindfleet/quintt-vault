-- BUILD-B1 D4 — post-apply verification. Run AFTER the apply; paste full output back.
\pset pager off
\set QUIET on
\echo '=== D4.1 module counts ==='
SELECT count(*) AS fde_modules FROM modules WHERE programme='fde';
\echo '=== D4.2 per-unit lesson rollup ==='
SELECT m.sequence AS unit_seq, m.title, count(l.id) AS lessons,
       sum((l.frontmatter->>'total_minutes')::int) AS minutes
FROM modules m LEFT JOIN lessons l ON l.module_id = m.id
WHERE m.programme='fde' GROUP BY m.sequence, m.title ORDER BY m.sequence;
\echo '=== D4.3 shape: every lesson 7 segments + 1 activity ==='
SELECT count(*) FILTER (WHERE jsonb_array_length(l.frontmatter->'segments') = 7) AS seg7,
       count(*) FILTER (WHERE jsonb_array_length(l.frontmatter->'self_paced_activities') = 1) AS act1,
       count(*) AS total
FROM lessons l JOIN modules m ON m.id=l.module_id WHERE m.programme='fde';
\echo '=== D4.4 per-row md5(learner_content) vs emission register ==='
  SELECT 'F1.1.1' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='221fb932-e6db-57fc-8513-779214c517e9'
UNION ALL
  SELECT 'F1.1.2' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='5d72a8f7-3fd8-5918-82fa-99ae6649a852'
UNION ALL
  SELECT 'F1.1.3' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='35dc2976-7600-5aa7-88a8-e634a4011dff'
UNION ALL
  SELECT 'F1.2.1' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='5f08cfda-0ec0-57c8-8e6c-cccb6b706fb2'
UNION ALL
  SELECT 'F1.2.2' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='968d3299-4c7d-599c-9c6d-557542fe67bf'
UNION ALL
  SELECT 'F1.2.3' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='896181b5-d080-54f3-a361-90e503572d1c'
UNION ALL
  SELECT 'F2.1.1' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='aef9383a-f04f-5978-ba47-fc0a5b50698e'
UNION ALL
  SELECT 'F2.1.2' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='b522f537-7d93-5787-9c70-192b5daa92cf'
UNION ALL
  SELECT 'F2.1.3' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='3680eadd-11b6-5c3a-8152-2b7cc94fc795'
UNION ALL
  SELECT 'F2.2.1' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='293401fe-9fcd-5bba-be3b-7588b17163de'
UNION ALL
  SELECT 'F2.2.2' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='9cd32a0b-d2b7-5677-b0fa-04effd068330'
UNION ALL
  SELECT 'F2.2.3' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='e6d92e4a-a26b-5d3b-9f8e-7860e2a4a418'
UNION ALL
  SELECT 'F2.3.1' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='01f6775f-8704-5d26-9565-3976118ed718'
UNION ALL
  SELECT 'F2.3.2' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='b9eeda54-d0af-5e9c-9959-68cd53f8e2d0'
UNION ALL
  SELECT 'F2.3.3' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='76cb66ec-0726-5564-881d-575ad56aba1e'
UNION ALL
  SELECT 'F3.1.1' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='c9872e56-ff53-563a-8fc7-c10cfd60d5fe'
UNION ALL
  SELECT 'F3.1.2' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='38192489-4940-5afc-987b-c11d759fe95c'
UNION ALL
  SELECT 'F3.1.3' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='edd99085-9211-580c-8876-5aebc489fbce'
UNION ALL
  SELECT 'F3.2.1' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='3fdfa1d9-9e6f-54e3-8f88-36abb5e60dca'
UNION ALL
  SELECT 'F3.2.2' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='74aa5bcd-f200-505c-aeb5-4eb1f6403fe9'
UNION ALL
  SELECT 'F3.2.3' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='71e31c9a-442f-5f08-a6d1-aa4b41fcb2a5'
UNION ALL
  SELECT 'F4.1.1' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='3ae714ed-b7f9-5ec4-8526-6533dfcafc49'
UNION ALL
  SELECT 'F4.1.2' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='05295b6a-dfa3-546b-bda2-306aabd7e177'
UNION ALL
  SELECT 'F4.1.3' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='ab00cda5-6dca-5087-9646-55b78020a8d0'
UNION ALL
  SELECT 'F4.2.1' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='acdafbbb-bdbc-518d-9b9f-752fb98bd475'
UNION ALL
  SELECT 'F4.2.2' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='674cfc5a-4d8a-5e58-9035-311fa6346689'
UNION ALL
  SELECT 'F4.2.3' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='038c9c5b-1d63-5e31-a8d2-e56eb69ad34d'
UNION ALL
  SELECT 'F5.1.1' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='096cfaf2-d741-5518-ae3d-a352f36e4709'
UNION ALL
  SELECT 'F5.1.2' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='58e22b52-b74d-520d-948d-75cad9f96bd5'
UNION ALL
  SELECT 'F5.1.3' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='d0340818-8b8f-5cba-9c14-0cd0fd04f328'
UNION ALL
  SELECT 'F5.2.1' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='f20d9c99-5108-5dea-a69f-0c1442cab02a'
UNION ALL
  SELECT 'F5.2.2' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='7ec65239-b340-52bd-9117-fa0b7931ac03'
UNION ALL
  SELECT 'F5.2.3' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='d674dcdf-6485-514c-9498-fc746385e107'
UNION ALL
  SELECT 'F5.3.1' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='a612cbdc-4ae4-5e70-bc30-a3617c33feda'
UNION ALL
  SELECT 'F5.3.2' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='48a37191-5b11-5b41-a130-a19459c2b105'
UNION ALL
  SELECT 'F5.3.3' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='61d00562-4a57-5824-9574-47ee5bab951c'
ORDER BY cid;
\echo '=== D4.5 ledger rows around this version ==='
SELECT version, name FROM supabase_migrations.schema_migrations ORDER BY version DESC LIMIT 4;
