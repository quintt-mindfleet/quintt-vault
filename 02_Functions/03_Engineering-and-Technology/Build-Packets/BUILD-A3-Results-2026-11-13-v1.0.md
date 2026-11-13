---
title: "BUILD-A3 Results — tutor DB path swap (S1), 2026-11-13 — Workstream A closes"
type: build-results
status: final
version: v1.0
last_updated: 2026-11-13
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, masterpod, engineer]
related:
  - "[[BUILD-A3-tutor-db-path-and-citation-gate-v1.0]]"
  - "[[BUILD-A1-Results-2026-11-13-v1.0]]"
  - "[[BUILD-DNS-001-Results-2026-11-13-v1.0]]"
  - "[[BUILD-RDS-APPLY-Results-2026-11-13-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-A3-Results-2026-11-13-v1.0.md"
tags: [build-packet, results, tutor, aurora, phase-2]
---

# BUILD-A3 (S1) — Results. **Verdict: PASS. Workstream A closes.**

The tutor now reads the **live** Aurora corpus (`academy_production`) via the standard private
name `db.internal.quintt.co.in`. The frozen-Supabase-corpus window opened by the A1 flip is
closed. **A1 (API flip) + A2 (smoke) + A3 (tutor path) = Workstream A complete.**

## Evidence (verbatim facts of the run)

- Backup: `/opt/academy/env/tutor.env.bak.20261113133906` (pre-swap, Supabase URL) — rollback
  drill-ready.
- New line (masked): `DATABASE_URL=postgresql://***@db.internal.quintt.co.in:5432/academy_production?sslmode=no-verify`,
  line-count 1.
- Recreate: service `tutor` (ECR=local, TAG=mantle-2), container healthy; elapsed **24 s**.
- Probe: `{"db":"172.31.19.77/32","name":"academy_production","chunks":1153,"dims":768,"knn":5}`
  — private IP discriminator ✓; corpus parity with N-622's byte-exact load ✓; pgvector index
  answering nearest-neighbour queries ✓ (the S1 absolute gate).
- Health: `8001/v1/health` 200, public `/tutor/v1/health` 200 (container healthcheck: healthy).

## Executor-conduct notes (all absorbed per the standard)

1. **v1.2 paste-shape defect:** my Step-1 line assembled the bare URL without the
   `DATABASE_URL=` key prefix; the guard (`grep -c` = 1) correctly refused to clobber, the
   executor restored the `…133846` pre-write state and re-ran with the key prefix. The guard
   designed into the packet did its job; the defect is recorded. **Discipline balance this
   phase: executor/founder packet-defect catches 4, protocol halts 7, rule breaches 0.**
2. Compose parameterized `${ECR}/academy-tutor:${TAG}` — supplied `ECR=local TAG=mantle-2` as
   the packet's own inventory already showed. Recorded so the next tutor-touching packet pins
   both from the top.
3. Direct `127.0.0.1:8001/health` 404s — routes mount at `/v1`; `/v1/health` and the public
   health are 200. Not an error: path-prefix reality, recorded for future packet authors.

## What this closes and what rides on

- **N-592 → DONE (S1 complete).** Tutor + API both read Aurora at `172.31.19.77` via
  `db.internal.quintt.co.in`; 1,153 chunks @ 768-dim serving; TLS encrypted (CA-verification
  off, matching the API — H-lane pins the RDS CA bundle and moves both to `verify-full`).
- **The N-574 interactive citation gate** rides on **N-583** (frontend `VITE_TUTOR_URL` wiring):
  when the tutor gets a UI, three fixed curriculum queries must return citations whose
  chunk_ids all exist in Aurora `chunks`. Query text frozen in the A3 packet v1.2.
- Supabase's remaining role: **auth issuance only** (until Lane D).

## Final estate summary (13-Nov end of day)

| Layer | State |
|---|---|
| Data plane | Aurora `academy_production`, VPC-private, SG-scoped, `PubliclyAccessible=false` |
| Addressing | `db.internal.quintt.co.in` (Route 53 PHZ, failover-following) — never the raw IP |
| Readers | API (flipped 12:29 UTC) + tutor (swapped 14:00 UTC), both verified |
| Corpus | 1,153 chunks @ 768-dim, IDs byte-exact from Supabase (N-622 W3) |
| Ledger | 66 rows, head `20261106120000` — Aurora knows its own history |
| Snapshot | `academy-prod-pre-apply-2026-11-13` retained; env backups on box retained |
| Auth | Supabase Auth (unchanged; Cognito = Lane D) |
| Write surface | `learn.quintt.co.in` posts land in Aurora; Supabase DB is the frozen archive |

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-13 | Initial results doc. S1 PASS; three executor-conduct deviations absorbed (paste-shape guard catch → corrected; compose ECR/TAG pinning; /v1 path prefix). N-592 DONE; **Workstream A closed**; N-574 gate formally resident on N-583. | AG via session |
