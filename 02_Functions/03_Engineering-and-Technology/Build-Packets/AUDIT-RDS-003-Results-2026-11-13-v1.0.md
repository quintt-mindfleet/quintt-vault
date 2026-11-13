---
title: "AUDIT-RDS-003 Results — 2026-11-13 (Q1 route via one human paste; Q2 = SEVERITY HIGH)"
type: audit-results
status: living
version: v1.0
last_updated: 2026-11-13
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - ctopod
  - masterpod
related:
  - "[[AUDIT-RDS-003-aurora-content-verification-v1.0]]"
  - "[[AUDIT-RDS-002-Results-2026-11-13-R2-v1.0]]"
  - "[[SEC-EXPOSE-001-db-public-access-closure-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[Academy-Phase2-Execution-Plan-v1.0]]"
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/AUDIT-RDS-003-Results-2026-11-13-v1.0.md"
tags: [build-packet, audit-results, aurora, security, phase-2]
---

# AUDIT-RDS-003 Results — 2026-11-13 (run 1)

> **Q1 — Aurora content: NOT MEASURED (Path 3), and the reason is itself the finding: no RDS
> credential exists in any surveyed location.** The three packet paths failed because there was
> nothing to find — see R3-F3. Q1 closes with one human act: the person who created the cluster
> on 12 Nov pastes the writer credential into opencode's shell (transiently); the rerun then
> executes mechanically (packet v1.1, N-618 stays OPEN).
>
> **Q2 — internet-reachable: YES — SEVERITY HIGH.** Verified at four independent layers
> (R3-F1). The expedited fix is [[SEC-EXPOSE-001-db-public-access-closure-v1.0]] (N-619),
> three narrow authorized writes (v1.1: the box-to-DB private path is opened *before* the world
> rule is revoked), ahead of E3 under the carve-out already recorded on N-614.

## Banked facts (strictly from the relayed bundle)

| # | Fact (evidence in bundle) | Consequence |
|---|---|---|
| R3-F1 | **Q2 = YES at four layers:** instance `academy-prod-instance-1` has `PubliclyAccessible=True`; it is attached to the **default** SG `sg-0226d0313ce945f4c` whose rules are `tcp/5432 → 0.0.0.0/0` (+ self-referencing `-1`, egress all); the writer DNS name resolved publicly to `13.232.130.144`; **and a live `nc` TCP/5432 handshake from the Founder's Mac succeeded.** | SEVERITY HIGH. SEC-EXPOSE-001 expedited. |
| R3-F2 | **`13.232.130.144` is not an orphan EIP**: `describe-addresses` shows it associated (`eipassoc-0960f70f3a7fe6de7`) to the RDS ENI `eni-0d3f661920a1a872c` (InstanceId `None` because the association is to an ENI, not an EC2 instance). Run 2's "instance None ⇒ leak" reading is retracted — the state was consistent; the interpretation was wrong. | Tracker/plan statements calling it an hourly leak are corrected (tracker v1.193). The EIP is *the database's public address* — its disassociation is a B1-side choice, not a leak fix. |
| R3-F3 | **Credential inventory — all negative:** container env names (Supabase-anchored set: `DATABASE_URL`, `SUPABASE_URL/ANON_KEY/JWT_SECRET/SERVICE_ROLE_KEY`, plus `JWT_RS256_PRIVATE_KEY`/`JWT_RS256_PUBLIC_KEY` and the **Razorpay key pair**; names only, values never read); `/home/ec2-user/docker` listing empty; `/opt/academy/env` holds `api.env frontend.env litellm.env tutor.env` — **no `rds.env`**; SSM `/academy` recursive **empty**; Secrets Manager `[]`; academy-platform/scripts grep returned only incidental substrings. | The 12-Nov runbook work did not persist any RDS credential anywhere the inventory can see. **Payment and JWT secrets ride in container/plain env files — Phase-2 hygiene debt** (values never touched; recorded, not actioned). |
| R3-F4 | Posture details for the eventual build: Aurora sits in subnet group **`default`**; the **cluster has no cluster-level SG** (`VpcSecurityGroupIds` null) — the instance carries the SG. | E3/N-614 scope: dedicated DB subnet group + dedicated DB SG belong to the N-614 rebuild rather than being patched twice. |
| R3-F5 | Executor ran accepted read-only extras (all folded in): DNS resolution, the public `nc` probe, EIP association lookup, RDS ENI detail, Secrets Manager census, `/opt/academy/env` *filenames* only, a case-insensitive rerun of the scripts grep. Its bundle also correctly states what it did **not** do: no tunnel opened, no fix attempted, no value read. | Packet v1.1 absorbs the probes as asked steps; negative evidence part quoted verbatim. |

## Verdict table (as returned, verified internally consistent)

| Question | Answer |
|---|---|
| Path used | 3 (no credential source) |
| Q1 content parity | **NOT MEASURED** |
| `PubliclyAccessible` | **True** |
| Aurora SG attachments | instance: `sg-0226d0313ce945f4c`; cluster: null |
| Holders of that SG | one ENI: `eni-0d3f661920a1a872c` (RDSNetworkInterface) |
| **Q2 internet-reachable** | **YES — SEVERITY HIGH** (public EIP + world-5432 + public flag + live handshake) |

## Open question for the Founder (not a packet item)

`PubliclyAccessible` was measured **True** at 10:19 UTC on 13 Nov. If the 12-Nov cutover work
intended it off, something re-enabled it between. The vault records state, not intent — a
one-line recollection ("I toggled it for the manual psql on the 12th and left it" or otherwise)
belongs in N-619's evidence when SEC-EXPOSE-001 closes it. Either way, the closure does not
depend on the answer.

## Next actions (this session)

1. **SEC-EXPOSE-001 (N-619, v1.1)** — three ordered writes: authorize box-SG→5432 on
   `sg-0226d0313ce945f4c` (the private path the flip needs — without it the closure locks the
   box itself out), revoke `0.0.0.0/0` tcp/5432, `--no-publicly-accessible --apply-immediately`
   on `academy-prod-instance-1`. Zero production impact by construction: run 2 proved no
   service consumes Aurora.
2. **AUDIT-RDS-003 R2 (v1.1, still N-618)** — Founder pastes the writer credential into
   opencode's shell; PATH S runs the parity query set and the verdict table answers Q1.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-13 | Run 1 recorded (bundle relayed as PDF). Q1 route: no RDS credential exists in any inventoried location → rerun gated on one human paste (packet v1.1 PATH S). Q2 = YES/SEVERITY HIGH at four layers; SEC-EXPOSE-001 authored and expedited (N-619). Correction recorded: run 2's "unassociated EIP (leak)" reading retracted — `13.232.130.144` is associated to the RDS ENI (R2B-F5 superseded here and in tracker v1.193). Hygiene debt noted: Razorpay + JWT key material present as container env (names only); no secrets manager in use anywhere. | AG via session |
