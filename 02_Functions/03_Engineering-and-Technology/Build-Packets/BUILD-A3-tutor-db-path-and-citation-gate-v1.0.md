---
title: "BUILD-A3 — tutor DB path probe + conditional swap + the N-574 identical-citation gate"
type: build
status: living
version: v1.0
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

## Phase 1 — W1 (only on Path B-swap): the masked env swap

Same drilled pattern: locate the tutor's env file/compose (`/opt/academy/env/tutor.env` or a
compose service env), backup → `sed` only the DB URL's host segment to
`db.internal.quintt.co.in:5432` (user/password/dbname carried through unmoved) →
`docker compose -f compose.aws.yml up -d --force-recreate <tutor-service>` → health 200 →
box-side probe from the tutor container: `inet_server_addr()` must be `172.31.19.77`-class
private. Pre-swap, capture the three gate answers (Phase 2, Supabase-sourced) FIRST — the gate
needs a before picture.

## Phase 2 — the N-574 identical-citation gate

Three curriculum-grounded queries (fixed text, recorded in the bundle). Preferred execution:
**run in the product UI as the testlearner/smoke login** (zero token handling in any relay — the
Founder or operator pastes the rendered citations). Programmatic fallback: only if the tutor
route is anonymous-verifiable by config inspection.

Queries:
1. `What is the EU AI Act?`
2. `What is retrieval-augmented generation and why does the AI Governance course teach it?`
3. `State the learner code of conduct rule on assessment integrity.`

**PASS criteria:** every query returns **≥1 citation**; every cited `chunk_id` **exists in
Aurora's `chunks`** (verified box-side:
`SELECT count(*) FROM chunks WHERE id = ANY (ARRAY[<cited ids>]);` equals the cited count);
and on Path B-swap specifically, **the cited chunk-id sets pre-swap (Supabase) and post-swap
(Aurora) are identical** — the original N-574 promise, measurable because N-622 preserved IDs.

## Evidence bundle (BEGIN/END BUILD-A3)

Ten parts + Phase-0 env summaries (masked) + the path decision + (if swapped) backup filename,
probe JSON, elapsed seconds + the three gate answers with cited chunk ids and the SQL existence
checks + verdict.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-13 | Initial packet. Probe-first design (the route diagnostic's architecture settle made the direct-vs-via-API question the whole row); conditional single-write swap on the drilled BUILD-A1 pattern; N-574 gate as the mandatory close in both paths; UI-execution preferred for the gate (zero token handling); halt rule covers corpus-integrity divergence as a finding class. | AG via session |
