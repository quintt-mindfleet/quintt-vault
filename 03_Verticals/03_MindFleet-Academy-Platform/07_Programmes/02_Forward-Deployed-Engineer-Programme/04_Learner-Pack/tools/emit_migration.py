#!/usr/bin/env python3
"""emit_migration.py — BUILD-B1 D2: emit the FDE learner-content migration from the
hash-locked pack records. Deterministic: same pack bytes + same --tenant-* args => same file.

Emits three artefacts into 04_Learner-Pack/migration/:
  <version>_fde_learner_content_pack.sql   — the one-transaction migration (BEGIN..COMMIT)
  BUILD-B1-D4-verify.sql                   — post-apply verification block (packet §D4)
  _checksum-register-<version>.md          — uuid map + md5 table + manifest cross-check

Payload basis (packet §2c column-basis note):
  lessons:  module_id, title, sequence, frontmatter (jsonb, YAML->JSON at emission),
            learner_content (verbatim bytes). id pinned deterministically (uuid5).
  modules:  tenant_id (resolved at apply), title, sequence(=week), description, programme='fde',
            id pinned deterministically (uuid5). No slug column exists (P1.5c).
Asserts (N-51 chain doctrine): in-transaction per-row md5 on learner_content;
jsonb semantic equality on frontmatter (jsonb normalises key order, so an md5 of the em text
is not reproducible offline; '=' on jsonb is the stronger check anyway). Plus count/sum gates.

Run from repo root. Dry-run first:  python3 emit_migration.py --dry-run --tenant-mode slug --tenant-ref x
Final (after P1.5d): python3 emit_migration.py --tenant-mode slug --tenant-ref '<slug>' --version YYYYMMDDhhmmss
"""
import sys, os, re, json, hashlib, uuid, argparse, datetime

PACK = "03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/04_Learner-Pack"
MAN  = PACK + "/_Learner-Pack-Manifest-v1.0.md"
OUT  = PACK + "/migration"
NS   = uuid.NAMESPACE_URL

DQ_MOD, DQ_FM, DQ_LC = "$FDEM$", "$FDEF$", "$FDEL$"

def die(msg): print("EMIT-ABORT:", msg); sys.exit(2)

def parse_manifest():
    t = open(MAN, encoding="utf-8").read()
    mods, hashes = [], {}
    for line in t.splitlines():
        if not line.startswith("|"): continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cells and re.fullmatch(r"U\d+", cells[0]) and len(cells) == 6 and cells[1].isdigit():
            uid, week, strand, title, covers, lessons = cells
            title = title.strip("*").strip()
            mods.append(dict(unit=uid, week=int(week), strand=strand, title=title,
                             desc=covers, lessons=[s.strip() for s in lessons.split(",")]))
        if cells and re.fullmatch(r"F\d\.\d\.\d", cells[0]):
            m = re.search(r"`([0-9a-f]{16})` / `([0-9a-f]{16})`", cells[-1])
            if m: hashes[cells[0]] = (m.group(1), m.group(2))
    if len(mods) != 12: die(f"manifest module rows parsed: {len(mods)} != 12")
    if len(hashes) != 36: die(f"manifest hash rows parsed: {len(hashes)} != 36")
    return mods, hashes

def load_records():
    recs = {}
    for p in sorted(__import__("glob").glob(PACK + "/*/*.pack.md")):
        cid = os.path.basename(p)[:6]
        if not re.fullmatch(r'F\d\.\d\.\d', cid): continue
        raw = open(p, encoding="utf-8").read()
        fm = raw.split("---", 2)[1]            # "\n<fields>\n"
        lc = raw.split("---", 2)[2].lstrip("\n")
        lc_sha = hashlib.sha256(lc.encode()).hexdigest()[:16]
        fm_sha = hashlib.sha256(("---" + fm + "---\n").encode()).hexdigest()[:16]
        recs[cid] = dict(fm_text=fm.strip("\n"), lc=lc, lc_sha=lc_sha, fm_sha=fm_sha,
                         md5_lc=hashlib.md5(lc.encode()).hexdigest())
    if len(recs) != 36: die(f"pack records found: {len(recs)} != 36")
    return recs

def fm_to_json(cid, fm_text):
    try:
        import yaml
    except ImportError:
        die("PyYAML not installed in this environment (pip install pyyaml)")
    doc = yaml.safe_load(fm_text)
    if not isinstance(doc, dict): die(f"{cid}: fm not a mapping")
    for k in ("chapter_id", "title", "unit_id", "week", "total_minutes", "segments", "self_paced_activities"):
        if k not in doc: die(f"{cid}: fm missing key {k}")
    if doc["chapter_id"] != cid: die(f"{cid}: fm chapter_id mismatch {doc['chapter_id']}")
    j = json.dumps(doc, ensure_ascii=False, sort_keys=True, separators=(", ", ": "))
    for tag in (DQ_FM, DQ_LC, DQ_MOD):
        if tag in j: die(f"{cid}: dollar-tag collision in fm")
    if DQ_LC in raw_of(cid, "lc"): die(f"{cid}: dollar-tag collision in lc")
    return j

_REC_CACHE = {}
def raw_of(cid, part): return _REC_CACHE[cid][part]

def esc(s):  # minimal SQL single-quote escape (data strings only)
    return s.replace("'", "''")

def emit(version, tmode, tref):
    mods, man_hashes = parse_manifest()
    global _REC_CACHE; _REC_CACHE = load_records()
    # cross-check manifest hash table vs records on disk
    bad = [c for c, (lc, fm) in man_hashes.items()
           if (lc, fm) != (_REC_CACHE[c]["lc_sha"], _REC_CACHE[c]["fm_sha"])]
    if bad: die(f"manifest hash table mismatch on {len(bad)}: {bad[:4]}")
    lessons_meta = {}   # cid -> dict(uuid, title, seq, fm_json, ...)
    for m in mods:
        m["uuid"] = str(uuid.uuid5(NS, f"https://quintt.co.in/fde/module/{m['unit']}"))
        for i, cid in enumerate(m["lessons"], start=1):
            if cid not in _REC_CACHE: die(f"{cid}: listed in manifest but no pack record")
            d = _REC_CACHE[cid]
            lessons_meta[cid] = dict(uuid=str(uuid.uuid5(NS, f"https://quintt.co.in/fde/lesson/{cid}")),
                                     module=m["uuid"], seq=i,
                                     fm_json=fm_to_json(cid, d["fm_text"]))
    # tenant clause (P1.5d: tenants keyed by name — no slug column; 3 tenants on the box)
    if tmode in ("slug", "name"):
        tcte = (f"t AS (SELECT id FROM tenants WHERE {tmode} = '{esc(tref)}'), "
                f"chk AS MATERIALIZED (SELECT 1/(SELECT count(*) FROM t) AS one)")
        assert tcte.count("(") == tcte.count(")"), "tenant CTE paren balance"
        tselect = "t, chk"
        tcol    = "t.id"
    else:
        tcte = "t AS (SELECT '{0}'::uuid AS id), chk AS MATERIALIZED (SELECT 1 AS one)".format(tref)
        tselect = "t, chk"
        tcol    = "t.id"
    H = []
    H.append(f"-- BUILD-B1 — FDE learner-content pack (36 lessons / 12 modules / 7,200 min)")
    H.append(f"-- Packet: BUILD-B1-fde-learner-content-pack v1.4+ (§2c column basis, §2d tenant resolution)")
    H.append(f"-- Emitted deterministically by 04_Learner-Pack/tools/emit_migration.py")
    H.append(f"-- from the hash-locked records in 04_Learner-Pack/ (manifest v1.1 hash table verified at emit).")
    H.append(f"-- Apply:  psql \"$RDS_URL\" -v ON_ERROR_STOP=1 -f {version}_fde_learner_content_pack.sql")
    H.append(f"-- Rollback: packet §5 (DELETE by pinned ids; ids recorded in _checksum-register-{version}.md)")
    H.append("")
    H.append("BEGIN;")
    H.append("")
    H.append("-- Precondition gates (P0/P1.5 evidence, re-asserted at apply time) ---------------------")
    H.append("DO $$ BEGIN")
    H.append("  ASSERT (SELECT count(*) FROM modules WHERE programme='fde') = 0, 'pre: fde modules not empty';")
    H.append(f"  ASSERT (SELECT count(*) FROM lessons l JOIN modules m ON m.id=l.module_id WHERE m.programme='fde') = 0, 'pre: fde lessons not empty';")
    H.append(f"  ASSERT (SELECT count(*) FROM programmes WHERE slug='fde') = 1, 'pre: fde anchor missing';")
    H.append("END $$;")
    H.append("")
    H.append("-- Modules (12) -----------------------------------------------------------------")
    H.append(f"WITH {tcte}")
    H.append("INSERT INTO modules (id, tenant_id, title, sequence, description, programme)")
    H.append(f"SELECT v.id, {tcol}, v.title, v.sequence, v.description, 'fde' FROM {tselect},")
    H.append("     (VALUES")
    vals = []
    for m in mods:
        vals.append(f"  ('{m['uuid']}'::uuid, '{esc(m['title'])}', {m['week']}, {DQ_MOD}{m['desc']}{DQ_MOD})")
    H.append(",\n".join(vals))
    H.append(f"     ) AS v(id, title, sequence, description);")
    H.append("DO $$ BEGIN")
    H.append("  ASSERT (SELECT count(*) FROM modules WHERE programme='fde') = 12, 'post: modules != 12';")
    H.append("END $$;")
    H.append("")
    H.append("-- Lessons (36) ------------------------------------------------------------------")
    total_min = 0
    for m in mods:
        for cid in m["lessons"]:
            d = _REC_CACHE[cid]; meta = lessons_meta[cid]
            total_min += int(re.search(r'total_minutes:\s*(\d+)', d["fm_text"]).group(1))
            title = re.search(r'^title:\s*"(.*?)"\s*$', d["fm_text"], re.M).group(1)
            H.append(f"-- {cid}  (module {m['unit']}, seq {meta['seq']})  md5(lc)={d['md5_lc']}")
            H.append("INSERT INTO lessons (id, module_id, title, sequence, frontmatter, learner_content)")
            H.append(f"VALUES ('{meta['uuid']}'::uuid, '{meta['module']}'::uuid, '{esc(title)}', {meta['seq']},")
            H.append(f"        {DQ_FM}{meta['fm_json']}{DQ_FM}::jsonb,")
            H.append(f"        {DQ_LC}{d['lc']}{DQ_LC});")
    H.append("")
    H.append("-- Post-asserts (N-51 chain: counts, minutes, per-row hashes) -------------------------")
    H.append("DO $$ BEGIN")
    H.append(f"  ASSERT (SELECT count(*) FROM lessons l JOIN modules m ON m.id=l.module_id WHERE m.programme='fde') = 36, 'post: lessons != 36';")
    H.append(f"  ASSERT (SELECT coalesce(sum((l.frontmatter->>'total_minutes')::int),0) FROM lessons l JOIN modules m ON m.id=l.module_id WHERE m.programme='fde') = 7200, 'post: minutes != 7200';")
    for cid in sorted(lessons_meta):
        meta = lessons_meta[cid]; d = _REC_CACHE[cid]
        H.append(f"  ASSERT (SELECT md5(learner_content) FROM lessons WHERE id='{meta['uuid']}') = '{d['md5_lc']}', 'post: lc md5 {cid}';")
        H.append(f"  ASSERT (SELECT frontmatter = {DQ_FM}{meta['fm_json']}{DQ_FM}::jsonb FROM lessons WHERE id='{meta['uuid']}'), 'post: fm jsonb {cid}';")
    H.append("END $$;")
    H.append("")
    H.append("-- Migration ledger row ------------------------------------------------------------")
    H.append("INSERT INTO supabase_migrations.schema_migrations (version, name)")
    H.append(f"VALUES ('{version}', 'fde_learner_content_pack') ON CONFLICT DO NOTHING;")
    H.append("")
    H.append("COMMIT;")
    H.append("")
    sql = "\n".join(H)
    if total_min != 7200: die(f"total_minutes recount {total_min} != 7200")
    return sql, mods, lessons_meta

def emit_d4(version, mods, lessons_meta):
    L = []
    L.append("-- BUILD-B1 D4 — post-apply verification. Run AFTER the apply; paste full output back.")
    L.append("\\pset pager off\n\\set QUIET on")
    L.append("\\echo '=== D4.1 module counts ==='")
    L.append("SELECT count(*) AS fde_modules FROM modules WHERE programme='fde';")
    L.append("\\echo '=== D4.2 per-unit lesson rollup ==='")
    L.append("SELECT m.sequence AS unit_seq, m.title, count(l.id) AS lessons,")
    L.append("       sum((l.frontmatter->>'total_minutes')::int) AS minutes")
    L.append("FROM modules m LEFT JOIN lessons l ON l.module_id = m.id")
    L.append("WHERE m.programme='fde' GROUP BY m.sequence, m.title ORDER BY m.sequence;")
    L.append("\\echo '=== D4.3 shape: every lesson 7 segments + 1 activity ==='")
    L.append("SELECT count(*) FILTER (WHERE jsonb_array_length(l.frontmatter->'segments') = 7) AS seg7,")
    L.append("       count(*) FILTER (WHERE jsonb_array_length(l.frontmatter->'self_paced_activities') = 1) AS act1,")
    L.append("       count(*) AS total")
    L.append("FROM lessons l JOIN modules m ON m.id=l.module_id WHERE m.programme='fde';")
    L.append("\\echo '=== D4.4 per-row md5(learner_content) vs emission register ==='")
    rows = []
    for m in mods:
        for cid in m["lessons"]:
            meta = lessons_meta[cid]; rows.append(
                f"  SELECT '{cid}' AS cid, md5(learner_content) AS md5 FROM lessons WHERE id='{meta['uuid']}'")
    L.append("\nUNION ALL\n".join(rows) + "\nORDER BY cid;")
    L.append("\\echo '=== D4.5 ledger rows around this version ==='")
    L.append("SELECT version, name FROM supabase_migrations.schema_migrations ORDER BY version DESC LIMIT 4;")
    return "\n".join(L) + "\n"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tenant-mode", choices=["slug", "name", "uuid"], required=not "--dry-run" in sys.argv)
    ap.add_argument("--tenant-ref", default=None)
    ap.add_argument("--version", default=None, help="YYYYMMDDhhmmss; must sort after ledger head")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    if a.dry_run:
        mods, man = parse_manifest(); recs = load_records()
        if len(man) != 36 or len(recs) != 36: die("dry-run count mismatch")
        bad = [c for c, (lc, fm) in man.items() if (lc, fm) != (recs[c]["lc_sha"], recs[c]["fm_sha"])]
        if bad: die(f"dry-run hash mismatch {bad[:4]}")
        print(f"dry-run OK: 12 modules, 36 records, manifest hashes verified; "
              f"total lc bytes = {sum(len(r['lc']) for r in recs.values()):,}")
        return
    if not a.version or not re.fullmatch(r"\d{14}", a.version): die("--version required as YYYYMMDDhhmmss")
    if not a.tenant_ref: die("--tenant-ref required")
    sql, mods, lessons_meta = emit(a.version, a.tenant_mode, a.tenant_ref)
    os.makedirs(OUT, exist_ok=True)
    sqlp = f"{OUT}/{a.version}_fde_learner_content_pack.sql"
    open(sqlp, "w", encoding="utf-8").write(sql)
    d4 = emit_d4(a.version, mods, lessons_meta)
    open(f"{OUT}/BUILD-B1-D4-verify.sql", "w", encoding="utf-8").write(d4)
    reg = [f"# BUILD-B1 checksum register — {a.version}\n",
           f"tenant: mode={a.tenant_mode} ref={a.tenant_ref if a.tenant_mode=='uuid' else '(slug: ' + a.tenant_ref + ')'}\n",
           "## Modules (pinned uuids)\n",
           *[f"- {m['unit']}  w{m['week']:02d}  `{m['uuid']}`  {m['title']}" for m in mods],
           "\n## Lessons (pinned uuid, md5(learner_content))\n"]
    for cid in sorted(lessons_meta):
        meta = lessons_meta[cid]
        reg.append(f"- {cid}  `{meta['uuid']}`  md5 `{_REC_CACHE[cid]['md5_lc']}`")
    open(f"{OUT}/_checksum-register-{a.version}.md", "w", encoding="utf-8").write("\n".join(reg) + "\n")
    print(f"emitted: {sqlp}")
    print(f"         {OUT}/BUILD-B1-D4-verify.sql")
    print(f"         {OUT}/_checksum-register-{a.version}.md")
    print(f"sql bytes: {len(sql.encode()):,}")

if __name__ == "__main__":
    main()
