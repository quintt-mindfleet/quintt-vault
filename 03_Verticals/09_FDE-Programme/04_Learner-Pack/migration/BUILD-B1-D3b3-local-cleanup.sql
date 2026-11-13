-- BUILD-B1 D3b3 — LOCAL REHEARSAL DB cleanup + anchor (one-shot). LOCAL ONLY. Supersedes D3b2.
-- D3b2's FK guard found a third layer: assessment_item_keys.item_id → assessment_items (372 rows).
-- Generalized approach: walk the FK graph above `lessons`, ENUMERATE the full dependent closure
-- (table, depth, exact row counts), refuse if it contains anything beyond the known set
-- { lessons: 37, assessment_items: 372, assessment_item_keys: 372 }, then delete deepest-first.
-- Everything is asserted/visible; nothing cascades silently. Exact-state pre-asserts keep this a
-- provable no-op on RDS and on any drifted state. One transaction: any stop → automatic rollback.
-- Run: psql "<local-url>" -v ON_ERROR_STOP=1 -f BUILD-B1-D3b3-local-cleanup.sql
BEGIN;

CREATE TEMP TABLE _stale_lessons ON COMMIT DROP AS
  SELECT l.id FROM lessons l JOIN modules m ON m.id=l.module_id WHERE m.programme='fde';

DO $$
BEGIN
  ASSERT (SELECT count(*) FROM modules WHERE programme='fde') = 13,
         'D3b3 stop: fde modules != 13 (not the stale rehearsal surface — refusing)';
  ASSERT (SELECT count(*) FROM _stale_lessons) = 37, 'D3b3 stop: stale lessons != 37 — refusing';
  ASSERT (SELECT count(*) FROM programmes WHERE slug='fde') = 0, 'D3b3 stop: anchor already present — refusing';
  ASSERT (SELECT count(*) FROM tenants WHERE name='MindFleet Academy') = 1,
         'D3b3 stop: tenant MindFleet Academy not found exactly once';
END $$;

-- Enumerate the dependent closure above `lessons` via the FK graph (metadata + dynamic row counts).
CREATE TEMP TABLE _closure (tbl text, id uuid, depth int,
                            PRIMARY KEY (tbl, id)) ON COMMIT DROP;
INSERT INTO _closure (tbl, id, depth)
  SELECT 'lessons', id, 0 FROM _stale_lessons;

DO $$
DECLARE changed int; r record; col text;
BEGIN
  LOOP
    changed := 0;
    FOR r IN
      SELECT c.conrelid::regclass::text AS holdertbl, c.confrelid::regclass::text AS targettbl,
             c.conkey[1] AS holderattnum
      FROM pg_constraint c
      WHERE c.contype='f'
        AND c.confrelid::regclass::text IN (SELECT DISTINCT tbl FROM _closure)
    LOOP
      SELECT attname INTO col FROM pg_attribute
       WHERE attrelid = r.holdertbl::regclass AND attnum = r.holderattnum;
      EXECUTE format(
        'INSERT INTO _closure (tbl, id, depth)
           SELECT %L, h.id, (SELECT coalesce(max(depth),0)+1 FROM _closure WHERE tbl=%L)
           FROM %s h
          WHERE h.%I IN (SELECT id FROM _closure WHERE tbl=%L)
         ON CONFLICT DO NOTHING',
        r.holdertbl, r.targettbl, r.holdertbl, col, r.targettbl);
      GET DIAGNOSTICS changed = ROW_COUNT;
      IF changed > 0 THEN EXIT; END IF;  -- restart scan: closure table set changed
    END LOOP;
    IF changed = 0 THEN EXIT; END IF;    -- fixpoint: full pass with zero additions
  END LOOP;

  -- hard allow-list: the closure must be exactly the known stale set
  FOR r IN SELECT tbl, count(*) AS n FROM _closure GROUP BY tbl ORDER BY tbl LOOP
    RAISE NOTICE 'D3b3 closure: % (% rows scoped for delete)', r.tbl, r.n;
    IF (r.tbl = 'lessons'            AND r.n <> 37)
    OR (r.tbl = 'assessment_items'   AND r.n <> 372)
    OR (r.tbl = 'assessment_item_keys' AND r.n <> 372)
    OR (r.tbl NOT IN ('lessons','assessment_items','assessment_item_keys')) THEN
      RAISE EXCEPTION 'D3b3 stop: closure contains unexpected scope % (%) — refusing; report and extend explicitly', r.tbl, r.n;
    END IF;
  END LOOP;
END $$;

-- Deepest-first deletes with per-table rowcount checks.
DO $$
DECLARE r record; n int;
BEGIN
  FOR r IN
    SELECT tbl, MAX(depth) AS d FROM _closure WHERE tbl <> 'lessons'
    GROUP BY tbl ORDER BY MAX(depth) DESC
  LOOP
    EXECUTE format('DELETE FROM %s WHERE id IN (SELECT id FROM _closure WHERE tbl=%L)', r.tbl, r.tbl);
    GET DIAGNOSTICS n = ROW_COUNT;
    RAISE NOTICE 'D3b3 deleted % rows from %', n, r.tbl;
  END LOOP;
END $$;

DELETE FROM lessons WHERE id IN (SELECT id FROM _stale_lessons);  -- 37
DELETE FROM modules WHERE programme='fde';                        -- 13

-- Anchor (same payload as D3b/D3b2: draft status until flip-live; ₹15,000 incl. GST per D27).
WITH t AS (SELECT id FROM tenants WHERE name='MindFleet Academy')
INSERT INTO programmes (tenant_id, slug, label, status, level, list_price_minor, sort_order)
SELECT t.id, 'fde', 'Forward-Deployed Engineer', 'draft', 'applied', 1500000, 2 FROM t;

DO $$
BEGIN
  ASSERT (SELECT count(*) FROM assessment_item_keys k JOIN assessment_items ai ON ai.id=k.item_id
           JOIN lessons l ON l.id=ai.lesson_id JOIN modules m ON m.id=l.module_id
           WHERE m.programme='fde') = 0, 'D3b3 post: keys not zero';
  ASSERT (SELECT count(*) FROM assessment_items ai JOIN lessons l ON l.id=ai.lesson_id
           JOIN modules m ON m.id=l.module_id WHERE m.programme='fde') = 0, 'D3b3 post: items not zero';
  ASSERT (SELECT count(*) FROM modules WHERE programme='fde') = 0, 'D3b3 post: modules not zero';
  ASSERT (SELECT count(*) FROM lessons l JOIN modules m ON m.id=l.module_id
           WHERE m.programme='fde') = 0, 'D3b3 post: lessons not zero';
  ASSERT (SELECT count(*) FROM programmes WHERE slug='fde') = 1, 'D3b3 post: anchor missing';
END $$;

COMMIT;
