-- BUILD-B1 D3b — LOCAL REHEARSAL DB cleanup + anchor (one-shot). LOCAL ONLY.
-- Purpose: remove the stale syllabus-era FDE surface (13 modules / 37 lessons) found by the
-- D3 precondition gate on the local rehearsal DB (127.0.0.1:54422), then insert the missing
-- programmes.fde anchor, so the same migration file can apply locally for frontend dev.
-- Safety: exact-state pre-asserts make this a provable NO-OP on RDS (12/36/anchor-present)
-- and on any already-clean DB. FK guard: no referencing rows may exist for the stale lessons
-- (covers activity_submissions / demo_callouts / any future FK holder) — else STOP.
-- Run: psql "<local-url>" -v ON_ERROR_STOP=1 -f BUILD-B1-D3b-local-cleanup.sql
BEGIN;

DO $$
BEGIN
  ASSERT (SELECT count(*) FROM modules WHERE programme='fde') = 13,
         'D3b stop: fde modules != 13 (not the stale rehearsal surface — refusing)';
  ASSERT (SELECT count(*) FROM lessons l JOIN modules m ON m.id=l.module_id
           WHERE m.programme='fde') = 37,
         'D3b stop: fde lessons != 37 (not the stale rehearsal surface — refusing)';
  ASSERT (SELECT count(*) FROM programmes WHERE slug='fde') = 0,
         'D3b stop: fde anchor already present — refusing';
  ASSERT (SELECT count(*) FROM tenants WHERE name='MindFleet Academy') = 1,
         'D3b stop: tenant MindFleet Academy not found exactly once on this DB';
END $$;

-- FK-reference guard: the stale lesson ids must be unreferenced anywhere (generic over all FK holders).
DO $$
DECLARE r record; n int;
BEGIN
  FOR r IN
    SELECT conrelid::regclass::text AS tbl
    FROM pg_constraint WHERE confrelid='lessons'::regclass AND contype='f'
  LOOP
    EXECUTE format(
      'SELECT count(*) FROM %s WHERE lesson_id IN
         (SELECT l.id FROM lessons l JOIN modules m ON m.id=l.module_id WHERE m.programme=''fde'')',
      r.tbl) INTO n;
    IF n > 0 THEN
      RAISE EXCEPTION 'D3b stop: % rows in % still reference stale fde lessons — refusing blind cascade', n, r.tbl;
    END IF;
  END LOOP;
END $$;

DELETE FROM lessons WHERE module_id IN (SELECT id FROM modules WHERE programme='fde');
DELETE FROM modules WHERE programme='fde';

-- Anchor row (local convenience lane). status='draft' keeps it out of the read-all RLS policy
-- until the flip-live decision (frontend stage, D6). level='applied' (FDE follows the AG foundation).
-- list_price_minor = 1,500,000 paise = ₹15,000 GST-inclusive (D27). Mirror-check vs the RDS anchor
-- row's presentation fields is deferred to the RESULTS doc addendum (non-blocking on a rehearsal DB).
WITH t AS (SELECT id FROM tenants WHERE name='MindFleet Academy')
INSERT INTO programmes (tenant_id, slug, label, status, level, list_price_minor, sort_order)
SELECT t.id, 'fde', 'Forward-Deployed Engineer', 'draft', 'applied', 1500000, 2 FROM t;

DO $$
BEGIN
  ASSERT (SELECT count(*) FROM modules WHERE programme='fde') = 0, 'D3b post: modules not zero';
  ASSERT (SELECT count(*) FROM lessons l JOIN modules m ON m.id=l.module_id
           WHERE m.programme='fde') = 0, 'D3b post: lessons not zero';
  ASSERT (SELECT count(*) FROM programmes WHERE slug='fde') = 1, 'D3b post: anchor missing';
END $$;

COMMIT;
