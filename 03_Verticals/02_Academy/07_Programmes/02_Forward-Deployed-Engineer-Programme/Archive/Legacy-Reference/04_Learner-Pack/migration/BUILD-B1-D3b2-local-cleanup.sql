-- BUILD-B1 D3b2 — LOCAL REHEARSAL DB cleanup + anchor (one-shot). LOCAL ONLY. Supersedes D3b.
-- Difference vs D3b: the stale syllabus-era surface includes 372 assessment_items FK-referencing
-- the stale lessons (found by D3b's FK guard, rc=3, no writes). D3b2 removes that layer FIRST,
-- with guards stacked both ways: exact-state asserts before any DELETE, and zero-reference asserts
-- on every FK holder of assessment_items / lessons, so nothing cascades blind.
-- Safety: exact-state pre-asserts make this a provable NO-OP on RDS (12/36/0 items context differs)
-- and on any drifted state. All inside one transaction: any stop → automatic rollback.
-- Run: psql "<local-url>" -v ON_ERROR_STOP=1 -f BUILD-B1-D3b2-local-cleanup.sql
BEGIN;

DO $$
BEGIN
  ASSERT (SELECT count(*) FROM modules WHERE programme='fde') = 13,
         'D3b2 stop: fde modules != 13 (not the stale rehearsal surface — refusing)';
  ASSERT (SELECT count(*) FROM lessons l JOIN modules m ON m.id=l.module_id
           WHERE m.programme='fde') = 37,
         'D3b2 stop: fde lessons != 37 (not the stale rehearsal surface — refusing)';
  ASSERT (SELECT count(*) FROM programmes WHERE slug='fde') = 0,
         'D3b2 stop: fde anchor already present — refusing';
  ASSERT (SELECT count(*) FROM tenants WHERE name='MindFleet Academy') = 1,
         'D3b2 stop: tenant MindFleet Academy not found exactly once on this DB';
END $$;

CREATE TEMP TABLE _d3b2_stale_lessons ON COMMIT DROP AS
  SELECT l.id FROM lessons l JOIN modules m ON m.id=l.module_id WHERE m.programme='fde';
CREATE TEMP TABLE _d3b2_stale_items ON COMMIT DROP AS
  SELECT id FROM assessment_items WHERE lesson_id IN (SELECT id FROM _d3b2_stale_lessons);

DO $$
BEGIN
  ASSERT (SELECT count(*) FROM _d3b2_stale_items) = 372,
         'D3b2 stop: stale assessment_items != 372 (state drifted since the D3b guard report — refusing)';
END $$;

-- Guard 1: every FK holder of assessment_items must have zero rows referencing the stale items
-- (column discovered from the FK definition; single-column FKs).
DO $$
DECLARE r record; col text; n int;
BEGIN
  FOR r IN
    SELECT conrelid::regclass::text AS tbl, conkey[1] AS attnum
    FROM pg_constraint WHERE confrelid='assessment_items'::regclass AND contype='f'
  LOOP
    SELECT attname INTO col FROM pg_attribute WHERE attrelid=r.tbl::regclass AND attnum=r.attnum;
    EXECUTE format('SELECT count(*) FROM %s WHERE %I IN (SELECT id FROM _d3b2_stale_items)', r.tbl, col) INTO n;
    IF n > 0 THEN
      RAISE EXCEPTION 'D3b2 stop: % rows in % still reference stale assessment_items via % — refusing blind cascade', n, r.tbl, col;
    END IF;
  END LOOP;
END $$;

DELETE FROM assessment_items WHERE id IN (SELECT id FROM _d3b2_stale_items);  -- expect 372

-- Guard 2: every FK holder of lessons (incl. assessment_items, now empty of stale rows)
-- must have zero rows referencing the stale lessons.
DO $$
DECLARE r record; col text; n int;
BEGIN
  FOR r IN
    SELECT conrelid::regclass::text AS tbl, conkey[1] AS attnum
    FROM pg_constraint WHERE confrelid='lessons'::regclass AND contype='f'
  LOOP
    SELECT attname INTO col FROM pg_attribute WHERE attrelid=r.tbl::regclass AND attnum=r.attnum;
    EXECUTE format('SELECT count(*) FROM %s WHERE %I IN (SELECT id FROM _d3b2_stale_lessons)', r.tbl, col) INTO n;
    IF n > 0 THEN
      RAISE EXCEPTION 'D3b2 stop: % rows in % still reference stale fde lessons via % — refusing blind cascade', n, r.tbl, col;
    END IF;
  END LOOP;
END $$;

DELETE FROM lessons WHERE id IN (SELECT id FROM _d3b2_stale_lessons);          -- expect 37
DELETE FROM modules WHERE programme='fde';                                     -- expect 13

-- Anchor row (same payload as D3b: draft status keeps it out of the read-all RLS policy until
-- the flip-live decision at frontend stage; ₹15,000 GST-inclusive per D27 = 1,500,000 paise).
WITH t AS (SELECT id FROM tenants WHERE name='MindFleet Academy')
INSERT INTO programmes (tenant_id, slug, label, status, level, list_price_minor, sort_order)
SELECT t.id, 'fde', 'Forward-Deployed Engineer', 'draft', 'applied', 1500000, 2 FROM t;

DO $$
BEGIN
  ASSERT (SELECT count(*) FROM assessment_items ai JOIN lessons l ON l.id=ai.lesson_id
           JOIN modules m ON m.id=l.module_id WHERE m.programme='fde') = 0, 'D3b2 post: items not zero';
  ASSERT (SELECT count(*) FROM modules WHERE programme='fde') = 0, 'D3b2 post: modules not zero';
  ASSERT (SELECT count(*) FROM lessons l JOIN modules m ON m.id=l.module_id
           WHERE m.programme='fde') = 0, 'D3b2 post: lessons not zero';
  ASSERT (SELECT count(*) FROM programmes WHERE slug='fde') = 1, 'D3b2 post: anchor missing';
END $$;

COMMIT;
