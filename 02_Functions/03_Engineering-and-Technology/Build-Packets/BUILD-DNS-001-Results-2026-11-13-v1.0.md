---
title: "BUILD-DNS-001 Results — the standard private DB link (db.internal.quintt.co.in), 2026-11-13"
type: build-results
status: final
version: v1.0
last_updated: 2026-11-13
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, masterpod, engineer]
related:
  - "[[BUILD-DNS-001-private-db-link-v1.0]]"
  - "[[BUILD-A1-Results-2026-11-13-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-DNS-001-Results-2026-11-13-v1.0.md"
tags: [build-packet, results, dns, route53, aurora, phase-2]
---

# BUILD-DNS-001 — Results (2026-11-13). **Verdict: PASS.**

The standard private DB link exists and the production API already uses it. Every future caller
answers "what's the database?" with one name we own: **`db.internal.quintt.co.in`**.

## Writes landed (all PASS)

| Write | Evidence |
|---|---|
| W1 private hosted zone `internal.quintt.co.in` | `/hostedzone/Z003226327PKB4Y2ULX3U` (change `C04741162JOTMAIYOTTOT`), Private=True, associated to **exactly** `vpc-0253b48cf072eeb6a` |
| W2 CNAME `db.internal.quintt.co.in` → writer endpoint | change `C08494093TD1AMHLDDBCY`, **INSYNC**, TTL 60 → `academy-prod.cluster-cv0uuouw4aqm.ap-south-1.rds.amazonaws.com` |
| W3 API env adoption (exercised NOW, not deferred) | backup `/opt/academy/env/api.env.bak.20261113130927`; recreate→verified in **23 s**; probe identical (`db=172.31.19.77/32`, `academy_production`, users 45, chunks 1153) |

## Acceptance gate (the two traps, both checked, both clean)

```
db link:  172.31.19.77  academy-prod-instance-1…  db.internal.quintt.co.in  academy-prod.cluster-…
learn ok? 15.252.127.16  learn.quintt.co.in
api ok?   15.252.127.16  api.quintt.co.in
```

The alias resolves privately (box **and** inside the API container) and **Wix's public names
were not shadowed** — the design's explicit trap worked as drawn. Box resolver `172.31.0.2`,
VPC `enableDnsSupport=True`, `enableDnsHostnames=True`.

## New estate facts banked (from the bundle)

- VPC: **`vpc-0253b48cf072eeb6a`**; box instance **`i-0579175ec2a89dfcf`** (both now on record).
- Zone contents: NS + SOA + the one CNAME. No public DNS touched; no other records created.
- Executor-conduct note: a `get-hosted-zone --query 'HostedZone.VPCs'` projection read `None`
  (field lives at response top-level); corrected with a direct VPCs query — the false reading was
  caught and ignored, not acted on. Absorbed per the standard.

## Not examined / hygiene carried forward

- Resolution tested only from the serving VPC (peerings/other VPCs untested — none exist today).
- TTL 60; no query logging; DNSSEC out of scope for a PHZ.
- **H-lane hygiene note (new):** the API's pg client runs `rejectUnauthorized: false` (TLS cert
  not validated against the RDS CA). Acceptable on a private VPC path today; a hardening row
  should pin the CA bundle before any cross-network DB path ever exists. Vaulted here so it is
  not lost.
- `~/.academy-rds-url` was still on the Mac at bundle time — **tie-off instruction issued with
  this results doc: remove it now; say "removed".**

## State

- Production path, final form: **clients → api.quintt.co.in → `db.internal.quintt.co.in` →
  Aurora writer (172.31.19.77)** — name-owned, failover-following, VPC-private.
- N-623 → **DONE**. BUILD-A1's rollback drill remains a 24-h post-soak chore in the U lane.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-13 | Initial results doc. Verdict PASS: W1/W2/W3 all landed; acceptance gate verbatim (public names unshadowed); VPS/instance ids banked; executor query-projection deviation absorbed; H-lane hygiene note opened (`rejectUnauthorized:false`); credential-file tie-off re-issued. N-623 DONE. | AG via session |
