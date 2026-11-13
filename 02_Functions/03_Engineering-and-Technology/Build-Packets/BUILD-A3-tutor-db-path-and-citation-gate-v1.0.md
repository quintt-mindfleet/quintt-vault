---
title: "BUILD-A3 — tutor DB path probe + conditional swap + the N-574 identical-citation gate"
type: build
status: living
version: v1.2
last_updated: 2026-11-13
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, masterpod, engineer]
related:
  - "[[BUILD-A1-Results-2026-11-13-v1.0]]"
  - "[[BUILD-DNS-001-Results-2026-11-13-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[Academy-Phase2-Execution-Plan-v1.0]]"
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-A3-tutor-db-path-and-citation-gate-v1.0.md"
tags: [build-packet, tutor, aurora, citation-gate, phase-2]
---

# BUILD-A3 — Tutor DB Path: Probe, Conditional Swap, and the N-574 Gate (N-592)

> **Purpose.** Close Workstream A definitionally. The tutor serves `learn.quintt.co.in/tutor/v1`;
> the chunk corpus now lives on Aurora (1,153 @ 768, IDs byte-exact from N-622 W3). One question
> decides the whole row: **does the tutor read the DB directly, or through the API?**
> - **Via API** → A1 already flipped it; N-592 closes as a no-op *on the gate's evidence*.
> - **Direct DB** → if still pointing at Supabase it must swap (writes stopped going there
>   today; the tutor would silently serve a frozen corpus) — one masked env swap on the drilled
>   BUILD-A1 pattern; if already on Aurora, verify and gate.
>
> **The close in either path is the N-574 identical-citation gate**: the same real queries must
> cite the same chunk IDs before and after any change — proving the pgvector index moved with
> the data, not just the rows.

## Halt rules

1. Account ≠ 486208158119 → stop. 2. More than one tutor-like container with conflicting env
   → paste both env summaries, stop. 3. Env swap needed: any compose/env ambiguity → stop; probe
   after recreate ≠ `172.31.19.77` (or fails) → revert from backup, recreate, stop (the drilled
   path). 4. Gate: any query returns zero citations, or a cited `chunk_id` absent from Aurora
   `chunks` → stop, report (that is a corpus-integrity finding, not a config issue). 5. The
   tutor endpoint requires auth and no operator-run UI session is available → run the read-only
   probes, defer the gate to the operator's UI run (chore-class), do not mint or request tokens.

## Phase 0 — probe (read-only; decides the path)

```bash
ssh -i ~/.ssh/academy-aws.pem -o BatchMode=yes -o ConnectTimeout=10 ec2-user@15.252.127.16 '
  docker ps --format "{{.Names}}\t{{.Image}}\t{{.Ports}}"
  echo "--- tutor env summary (hosts only, values masked) ---"
  for C in $(docker ps --format "{{.Names}}" | grep -iE "tutor|rag|ai"); do
    echo "== $C =="
    docker exec "$C" printenv 2>/dev/null | grep -iE "^(DATABASE_URL|SUPABASE_DB_URL|SUPABASE_URL|PGHOST|DB_|POSTGRES)" | sed -E "s|://[^@]*@|://***@|" | sed -E "s|(password\|PASSWORD\|pwd)=[^ ]*|\1=***|I" | head -20
  done
  echo "--- nginx tutor routing ---"
  sudo grep -rn "tutor" /etc/nginx/ 2>/dev/null | head -10
  echo "--- tutor health via public host ---"
  curl -sS -o /dev/null -w "learn.quintt.co.in/tutor/v1/health -> %{http_code}\n" https://learn.quintt.co.in/tutor/v1/health
'
```

**Decision matrix:**
- Tutor env shows **no DB connection vars** (or only an API base URL) → **Path A (no-op)**:
  tutor reads through the API, which N-590 already flipped. Skip to the gate.
- Tutor env shows a DB var pointing at **`db.internal.quintt.co.in` or the cluster endpoint or
  172.31.x** → **Path B-verify**: already on Aurora; skip to the gate.
- Tutor env shows a DB var pointing at **Supabase** (pooler/supabase.co) → **Path B-swap**:
  Phase 1 below.

## Phase 1 — W1 (S1, on Path C/Supabase-direct): the masked env swap

**URL-shape note (measured on Phase 0):** the tutor's current value is
`postgresql://…@aws-0-ap-south-1.pooler.supabase.com:6543/postgres` — **user, host:port, AND
dbname all change** (Aurora is `academy_admin` / `db.internal.quintt.co.in:5432` /
`academy_production`; shape must equal the proven api.env line). **A host-only sed is NOT
sufficient.** Use the full-value masked replacement from the operator credential file (same
pattern as BUILD-A1 Step 1):

1. Backup: `cp /opt/academy/env/tutor.env /opt/academy/env/tutor.env.bak.$(date +%Y%m%d%H%M%S)`
2. Guard: exactly one `^DATABASE_URL=` line present (`grep -c` = 1) — else halt (rule 3).
3. Replace the line wholesale with the assembled value (operator pastes once; masked on disk;
   never echoed): `grep -v '^DATABASE_URL=' tutor.env > tutor.env.new && printf '%s\n' "$(cat)" >> tutor.env.new && mv tutor.env.new tutor.env && chmod 600 tutor.env` — piped via ssh heredoc from the Mac's in-memory assembly.
   **Value shape (v1.2, authorized on the executor's read-only SSL pre-flight):**
   `postgresql://academy_admin:PW@db.internal.quintt.co.in:5432/academy_production?sslmode=no-verify`
   — probe results that forced this: plain-connect rejected by pg_hba (**Aurora requires TLS
   from the VPC** — good); `sslmode=require` fails with *unable to get local issuer certificate*
   (**the box lacks the RDS CA bundle**); `no-verify` connects. This matches the API's existing
   production posture (`ssl: { rejectUnauthorized: false }`): **transport is TLS-encrypted;
   CA-chain verification is off** — a known, recorded gap, carried by the H-lane row that now
   covers both services (pin the RDS CA on the box → move both to `verify-full`). The tutor's
   Pool takes no ssl option of its own, so the URL param is the only in-packet lever; changing
   tutor code/image for ssl config is explicitly out of scope.
4. Recreate: `docker compose -f /opt/academy/docker/compose.aws.yml up -d --force-recreate tutor`
   (confirm service name via `grep -n "tutor" compose.aws.yml` first).
5. **S1 absolute verification (in the tutor container, node+pg, URL never printed):**
   - `inet_server_addr()::text` = `172.31.19.77`-class private, `current_database()` =
     `academy_production`
   - `SELECT count(*) FROM chunks` = **1153**, `vector_dims` = **768**
   - **pgvector index liveness smoke:**
     `WITH probe AS (SELECT embedding FROM chunks ORDER BY id LIMIT 1) SELECT count(*) FROM (SELECT c.id FROM chunks c ORDER BY c.embedding <=> (SELECT embedding FROM probe) LIMIT 5) s;`
     → **5** (index answers a nearest-neighbour query end-to-end)
   - health: `learn.quintt.co.in/tutor/v1/health` → 200.
   Any failure → revert from backup, recreate, stop (drilled path).

## Phase 2 — the N-574 citation gate: **carried to the E1/N-583 tutor-frontend wiring (S2)**

**Status per v1.1:** NOT executed in this run — the tutor is not wired into any frontend
(Founder evidence, 13-Nov) and the route needs an API-minted RS256 token (kept out of relays by
doctrine). The **relative** pre/post comparison also retired on evidence: N-622's W3 copy is
byte-identical with IDs preserved (platform-measured, all 1,153 rows @768) — there is nothing a
Supabase-vs-Aurora citation diff could reveal that the parity close did not already guarantee.

The absolute gate is carried, verbatim, as the **acceptance criterion of the tutor-frontend
wiring row (E1/N-583)**: when the tutor is reachable from the UI, run the three queries below
through it (testlearner/smoke login — zero token handling), and PASS requires: every query
returns ≥1 citation; every cited `chunk_id` exists in Aurora `chunks` (box-side
`SELECT count(*) FROM chunks WHERE id = ANY (ARRAY[<cited ids>]);` equals the cited count).

Queries (fixed text):
1. `What is the EU AI Act?`
2. `What is retrieval-augmented generation and why does the AI Governance course teach it?`
3. `State the learner code of conduct rule on assessment integrity.`

This run's own close is S1's absolute infra verification (Phase 1, step 5): connectivity to
`172.31.19.77`/`academy_production`, chunks 1153, dims 768, pgvector index answering a kNN
query, health 200.

## Evidence bundle (BEGIN/END BUILD-A3)

Ten parts + Phase-0 env summaries (masked) + the path decision + (if swapped) backup filename,
probe JSON, elapsed seconds + the three gate answers with cited chunk ids and the SQL existence
checks + verdict.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.1 | 2026-11-13 | Founder evidence (tutor not frontend-wired) retired the relative pre/post gate — impossible to run today and superseded by N-622's byte-parity proof. Gate re-scoped: **(S1) swap now with absolute infra verification (counts/dims/pgvector index liveness) — (S2) the interactive N-574 citation gate carries to the E1/N-583 tutor-frontend wiring as its acceptance criterion.** Corrected the swap instruction set on Phase-0 evidence: URL is full-shape change (user/host/dbname — a host-only sed would not work); tutor.service discovery step added; proxy is Caddy not nginx. | AG via session |
| v1.0 | 2026-11-13 | Initial packet. Probe-first design (the route diagnostic's architecture settle made the direct-vs-via-API question the whole row); conditional single-write swap on the drilled BUILD-A1 pattern; N-574 gate as the mandatory close in both paths; UI-execution preferred for the gate (zero token handling); halt rule covers corpus-integrity divergence as a finding class. | AG via session |
