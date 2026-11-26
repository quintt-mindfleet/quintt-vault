-- BUILD-B1 D3p — LOCAL debris-map probe. READ-ONLY (SELECT/NOTICE only; ROLLBACK at end).
-- D3b3's closure walker hit layer 4: progress(lesson_id) → lessons, a runtime table with no id PK
-- (not syllabus-era seed content). Before any deletion is redesigned, map the ENTIRE debris surface:
-- every FK holder of the stale lessons/items/keys sets, with exact referencing counts, the FK
-- delete action (CASCADE/RESTRICT/NO ACTION), and whether the holder has an `id` uuid PK.
-- Run: psql "<local-url>" -v ON_ERROR_STOP=0 -f BUILD-B1-D3p-local-debris-map.sql   (NOTICE lines ARE the output)
BEGIN;

CREATE TEMP TABLE _sl ON COMMIT DROP AS
  SELECT l.id FROM lessons l JOIN modules m ON m.id=l.module_id WHERE m.programme='fde';
CREATE TEMP TABLE _si ON COMMIT DROP AS
  SELECT id FROM assessment_items WHERE lesson_id IN (SELECT id FROM _sl);
CREATE TEMP TABLE _sk ON COMMIT DROP AS
  SELECT id FROM assessment_item_keys WHERE item_id IN (SELECT id FROM _si);

\echo '=== D3p.1 stale set sizes (expect 37 / 372 / 372) ==='
SELECT (SELECT count(*) FROM _sl) AS stale_lessons,
       (SELECT count(*) FROM _si) AS stale_items,
       (SELECT count(*) FROM _sk) AS stale_keys;

-- D3p.2: FK holders of each stale table: name, fk column, delete action, stale-ref count, has id PK.
DO $$
DECLARE r record; col text; n int; hasid boolean;
BEGIN
  RAISE NOTICE '--- holders of lessons ---';
  FOR r IN SELECT conrelid::regclass::text AS tbl, conkey[1] AS anum, confdeltype AS del
           FROM pg_constraint WHERE contype='f' AND confrelid='lessons'::regclass LOOP
    SELECT attname INTO col FROM pg_attribute WHERE attrelid=r.tbl::regclass AND attnum=r.anum;
    EXECUTE format('SELECT count(*) FROM %s WHERE %I IN (SELECT id FROM _sl)', r.tbl, col) INTO n;
    SELECT EXISTS(SELECT 1 FROM pg_attribute WHERE attrelid=r.tbl::regclass AND attname='id' AND NOT attisdropped)
           INTO hasid;
    RAISE NOTICE 'holder lessons <- % . % | ondelete=% | stale_refs=% | has_id=%', r.tbl, col, r.del, n, hasid;
  END LOOP;

  RAISE NOTICE '--- holders of assessment_items (stale set) ---';
  FOR r IN SELECT conrelid::regclass::text AS tbl, conkey[1] AS anum, confdeltype AS del
           FROM pg_constraint WHERE contype='f' AND confrelid='assessment_items'::regclass LOOP
    SELECT attname INTO col FROM pg_attribute WHERE attrelid=r.tbl::regclass AND attnum=r.anum;
    EXECUTE format('SELECT count(*) FROM %s WHERE %I IN (SELECT id FROM _si)', r.tbl, col) INTO n;
    SELECT EXISTS(SELECT 1 FROM pg_attribute WHERE attrelid=r.tbl::regclass AND attname='id' AND NOT attisdropped)
           INTO hasid;
    RAISE NOTICE 'holder items <- % . % | ondelete=% | stale_refs=% | has_id=%', r.tbl, col, r.del, n, hasid;
  END LOOP;

  RAISE NOTICE '--- holders of assessment_item_keys (stale set) ---';
  FOR r IN SELECT conrelid::regclass::text AS tbl, conkey[1] AS anum, confdeltype AS del
           FROM pg_constraint WHERE contype='f' AND confrelid='assessment_item_keys'::regclass LOOP
    SELECT attname INTO col FROM pg_attribute WHERE attrelid=r.tbl::regclass AND attnum=r.anum;
    EXECUTE format('SELECT count(*) FROM %s WHERE %I IN (SELECT id FROM _sk)', r.tbl, col) INTO n;
    SELECT EXISTS(SELECT 1 FROM pg_attribute WHERE attrelid=r.tbl::regclass AND attname='id' AND NOT attisdropped)
           INTO hasid;
    RAISE NOTICE 'holder keys <- % . % | ondelete=% | stale_refs=% | has_id=%', r.tbl, col, r.del, n, hasid;
  END LOOP;
END $$;

\echo '=== D3p.3 progress shape (the id-less runtime table) ==='
SELECT ordinal_position, column_name, data_type, is_nullable
FROM information_schema.columns WHERE table_name='progress' ORDER BY ordinal_position;

\echo '=== D3p.4 progress totals ==='
SELECT count(*) AS progress_total FROM progress;

ROLLBACK;
