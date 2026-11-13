-- BUILD-B1 D3p2 — LOCAL debris-map probe v2. READ-ONLY (SELECT/NOTICE only; ROLLBACK at end).
-- D3p failed on a second id-less table: assessment_item_keys is keyed by item_id (no surrogate id),
-- which aborted the transaction before any output. Redesigned so NOTHING assumes an `id` column:
-- per-target stale-value sets are built on each target's REFERENCED column (discovered from the FKs),
-- and every dynamic count is EXCEPTION-isolated so one bad edge reports instead of sinking the map.
-- Run: psql "<local-url>" -v ON_ERROR_STOP=1 -f BUILD-B1-D3p2-local-debris-map.sql 2>&1   (NOTICEs are the payload)
BEGIN;

CREATE TEMP TABLE _sl ON COMMIT DROP AS  -- stale lesson ids
  SELECT l.id FROM lessons l JOIN modules m ON m.id=l.module_id WHERE m.programme='fde';
CREATE TEMP TABLE _si ON COMMIT DROP AS  -- stale item ids
  SELECT id FROM assessment_items WHERE lesson_id IN (SELECT id FROM _sl);
CREATE TEMP TABLE _kv (tbl text, val uuid, PRIMARY KEY (tbl, val)) ON COMMIT DROP;  -- per-target referenced-column values

\echo '=== D3p.1 stale set sizes (expect 37 lessons / 372 items) ==='
SELECT (SELECT count(*) FROM _sl) AS stale_lessons,
       (SELECT count(*) FROM _si) AS stale_items;

-- build the referenced-value sets for each target we care about (chain-filtered, column-agnostic)
DO $$
BEGIN
  INSERT INTO _kv (tbl, val)
    SELECT DISTINCT 'lessons', id FROM lessons WHERE id IN (SELECT id FROM _sl);
  INSERT INTO _kv (tbl, val)
    SELECT DISTINCT 'assessment_items', id FROM assessment_items WHERE lesson_id IN (SELECT id FROM _sl);
  INSERT INTO _kv (tbl, val)
    SELECT DISTINCT 'assessment_item_keys', item_id FROM assessment_item_keys
     WHERE item_id IN (SELECT id FROM _si);
END $$;

\echo '=== D3p.2 referenced-value set sizes (expect 37 / 372 / 372) ==='
SELECT tbl, count(*) FROM _kv GROUP BY tbl ORDER BY tbl;

-- enumerate every FK holder of those targets; count rows referencing the stale VALUE sets
DO $$
DECLARE h record; hcol text; tcol text; n int; hasid boolean;
BEGIN
  FOR h IN
    SELECT DISTINCT c.conrelid::regclass::text  AS tbl,
           c.confrelid::regclass::text          AS tgt,
           c.conkey[1]  AS h_attnum,
           c.confkey[1] AS t_attnum,
           c.confdeltype AS del
    FROM pg_constraint c
    WHERE c.contype='f'
      AND c.confrelid::regclass::text IN ('lessons','assessment_items','assessment_item_keys')
  LOOP
    BEGIN
      SELECT attname INTO hcol FROM pg_attribute WHERE attrelid=h.tbl::regclass AND attnum=h.h_attnum;
      SELECT attname INTO tcol FROM pg_attribute WHERE attrelid=h.tgt::regclass AND attnum=h.t_attnum;
      IF tcol <> (CASE h.tgt WHEN 'lessons' THEN 'id'
                             WHEN 'assessment_items' THEN 'id'
                             ELSE 'item_id' END) THEN
        RAISE NOTICE 'holder % . % -> % . % | ondelete=% | NOTE: unexpected referenced column for % (probe set built on %)',
                     h.tbl, hcol, h.tgt, tcol, h.del, h.tgt, tcol;
      END IF;
      EXECUTE format('SELECT count(*) FROM %s WHERE %I IN (SELECT val FROM _kv WHERE tbl=%L)',
                     h.tbl, hcol, h.tgt) INTO n;
      SELECT EXISTS(SELECT 1 FROM pg_attribute WHERE attrelid=h.tbl::regclass AND attname='id' AND NOT attisdropped)
             INTO hasid;
      RAISE NOTICE 'holder % . % -> % | ondelete=% | stale_refs=% | holder_has_id=%',
                   h.tbl, hcol, h.tgt, h.del, n, hasid;
    EXCEPTION WHEN OTHERS THEN
      RAISE NOTICE 'holder-probe failed on % -> % : %', h.tbl, h.tgt, SQLERRM;
    END;
  END LOOP;
END $$;

\echo '=== D3p.3 progress shape (id-less runtime table) ==='
SELECT ordinal_position, column_name, data_type, is_nullable
FROM information_schema.columns WHERE table_name='progress' ORDER BY ordinal_position;

\echo '=== D3p.3b assessment_item_keys shape (id-less item-component table) ==='
SELECT ordinal_position, column_name, data_type, is_nullable
FROM information_schema.columns WHERE table_name='assessment_item_keys' ORDER BY ordinal_position;

\echo '=== D3p.4 runtime totals ==='
SELECT count(*) AS progress_total FROM progress;

ROLLBACK;
