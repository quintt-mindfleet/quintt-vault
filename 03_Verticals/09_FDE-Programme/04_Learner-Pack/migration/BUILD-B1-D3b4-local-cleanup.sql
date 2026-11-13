-- BUILD-B1 D3b4 — LOCAL REHEARSAL DB cleanup + anchor (one-shot). LOCAL ONLY. Supersedes D3b3.
-- Basis: D3p2 debris map (complete, no holder-probe failures):
--   live edges: assessment_items.lesson_id→lessons (372), assessment_item_keys.item_id→items (372);
--   progress / activity_submissions / assessment_attempts carry ZERO stale references;
--   ALL edges are ON DELETE CASCADE (silent — hence explicit counted deletes here, never blind);
--   tiers: keys 372 → items 372 → lessons 37 → modules 13; nothing else in the closure has rows.
-- The drift-guard below re-verifies every FK holder's stale-ref count against that map BEFORE any
-- delete: unknown holder, unexpected referenced column, or count mismatch → named stop, rollback.
-- Run: psql "<local-url>" -v ON_ERROR_STOP=1 -f BUILD-B1-D3b4-local-cleanup.sql
BEGIN;

CREATE TEMP TABLE _sl ON COMMIT DROP AS
  SELECT l.id FROM lessons l JOIN modules m ON m.id=l.module_id WHERE m.programme='fde';
CREATE TEMP TABLE _si ON COMMIT DROP AS
  SELECT id FROM assessment_items WHERE lesson_id IN (SELECT id FROM _sl);
CREATE TEMP TABLE _sk ON COMMIT DROP AS
  SELECT item_id FROM assessment_item_keys WHERE item_id IN (SELECT id FROM _si);

DO $$
BEGIN
  ASSERT (SELECT count(*) FROM modules WHERE programme='fde') = 13, 'D3b4 stop: fde modules != 13 — refusing';
  ASSERT (SELECT count(*) FROM _sl) = 37,  'D3b4 stop: stale lessons != 37 — refusing';
  ASSERT (SELECT count(*) FROM _si) = 372, 'D3b4 stop: stale items != 372 — refusing';
  ASSERT (SELECT count(*) FROM _sk) = 372, 'D3b4 stop: stale keys != 372 — refusing';
  ASSERT (SELECT count(*) FROM programmes WHERE slug='fde') = 0, 'D3b4 stop: anchor already present — refusing';
  ASSERT (SELECT count(*) FROM tenants WHERE name='MindFleet Academy') = 1, 'D3b4 stop: tenant not unique/found';
END $$;

-- Drift-guard: enumerate every FK holder of the three target tables and assert each one's
-- stale-ref count equals the measured map (and that no unexpected holder/edge exists).
DO $$
DECLARE h record; hcol text; tcol text; n int; expected int;
BEGIN
  FOR h IN
    SELECT conrelid::regclass::text AS tbl, confrelid::regclass::text AS tgt,
           conkey[1] AS ha, confkey[1] AS ta
    FROM pg_constraint
    WHERE contype='f' AND confrelid::regclass::text IN ('lessons','assessment_items','assessment_item_keys')
  LOOP
    SELECT attname INTO hcol FROM pg_attribute WHERE attrelid=h.tbl::regclass AND attnum=h.ha;
    SELECT attname INTO tcol FROM pg_attribute WHERE attrelid=h.tgt::regclass AND attnum=h.ta;
    IF h.tgt='lessons' AND tcol='id' THEN
      EXECUTE format('SELECT count(*) FROM %s WHERE %I IN (SELECT id FROM _sl)', h.tbl, hcol) INTO n;
      expected := CASE h.tbl WHEN 'assessment_items' THEN 372 WHEN 'progress' THEN 0
                             WHEN 'activity_submissions' THEN 0 ELSE -1 END;
    ELSIF h.tgt='assessment_items' AND tcol='id' THEN
      EXECUTE format('SELECT count(*) FROM %s WHERE %I IN (SELECT id FROM _si)', h.tbl, hcol) INTO n;
      expected := CASE h.tbl WHEN 'assessment_item_keys' THEN 372 WHEN 'assessment_attempts' THEN 0 ELSE -1 END;
    ELSIF h.tgt='assessment_item_keys' AND tcol='item_id' THEN
      EXECUTE format('SELECT count(*) FROM %s WHERE %I IN (SELECT item_id FROM _sk)', h.tbl, hcol) INTO n;
      expected := -1;  -- nothing may hold onto keys
    ELSE
      RAISE EXCEPTION 'D3b4 stop: unexpected FK edge %.% → %.% (schema drift — refusing)', h.tbl, hcol, h.tgt, tcol;
    END IF;
    IF expected = -1 THEN
      RAISE EXCEPTION 'D3b4 stop: unexpected holder % of % (schema drift — refusing)', h.tbl, h.tgt;
    END IF;
    IF n IS NULL OR n <> expected THEN
      RAISE EXCEPTION 'D3b4 stop: %.% stale refs = %, expected % (state drifted since debris map) — refusing', h.tbl, hcol, n, expected;
    END IF;
    RAISE NOTICE 'D3b4 guard ok: %.% → % | stale_refs=% (as mapped)', h.tbl, hcol, h.tgt, n;
  END LOOP;
END $$;

-- Counted deletes, deepest-first (asserts on exact rowcounts so nothing silent passes).
DO $$ DECLARE n int; BEGIN
  DELETE FROM assessment_item_keys WHERE item_id IN (SELECT item_id FROM _sk);
  GET DIAGNOSTICS n = ROW_COUNT;
  RAISE NOTICE 'D3b4 deleted keys: %', n;
  ASSERT n = 372, 'D3b4 stop: keys delete count drifted';
END $$;

DO $$ DECLARE n int; BEGIN
  DELETE FROM assessment_items WHERE id IN (SELECT id FROM _si);
  GET DIAGNOSTICS n = ROW_COUNT;
  RAISE NOTICE 'D3b4 deleted items: %', n;
  ASSERT n = 372, 'D3b4 stop: items delete count drifted';
END $$;

DO $$ DECLARE n int; BEGIN
  DELETE FROM lessons WHERE id IN (SELECT id FROM _sl);
  GET DIAGNOSTICS n = ROW_COUNT;
  RAISE NOTICE 'D3b4 deleted lessons: %', n;
  ASSERT n = 37, 'D3b4 stop: lessons delete count drifted';
END $$;

DO $$ DECLARE n int; BEGIN
  DELETE FROM modules WHERE programme='fde';
  GET DIAGNOSTICS n = ROW_COUNT;
  RAISE NOTICE 'D3b4 deleted modules: %', n;
  ASSERT n = 13, 'D3b4 stop: modules delete count drifted';
END $$;

-- Anchor (same payload family as D3b/D3b2/D3b3: draft until flip-live; ₹15,000 incl. GST per D27).
WITH t AS (SELECT id FROM tenants WHERE name='MindFleet Academy')
INSERT INTO programmes (tenant_id, slug, label, status, level, list_price_minor, sort_order)
SELECT t.id, 'fde', 'Forward-Deployed Engineer', 'draft', 'applied', 1500000, 2 FROM t;

DO $$
BEGIN
  ASSERT (SELECT count(*) FROM assessment_item_keys k JOIN assessment_items ai ON ai.id=k.item_id
           JOIN lessons l ON l.id=ai.lesson_id JOIN modules m ON m.id=l.module_id
           WHERE m.programme='fde') = 0, 'D3b4 post: keys not zero';
  ASSERT (SELECT count(*) FROM assessment_items ai JOIN lessons l ON l.id=ai.lesson_id
           JOIN modules m ON m.id=l.module_id WHERE m.programme='fde') = 0, 'D3b4 post: items not zero';
  ASSERT (SELECT count(*) FROM modules WHERE programme='fde') = 0, 'D3b4 post: modules not zero';
  ASSERT (SELECT count(*) FROM lessons l JOIN modules m ON m.id=l.module_id
           WHERE m.programme='fde') = 0, 'D3b4 post: lessons not zero';
  ASSERT (SELECT count(*) FROM programmes WHERE slug='fde') = 1, 'D3b4 post: anchor missing';
  ASSERT (SELECT count(*) FROM progress) = 70, 'D3b4 post: runtime progress rows must be untouched (still 70)';
END $$;

COMMIT;
