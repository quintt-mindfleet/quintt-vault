---
title: "AUDIT-RDS-002 Results — 2026-11-13 (run 1: access-blocked, partial)"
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
  - "[[AUDIT-RDS-002-post-cutover-verification-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[Academy-Phase2-Execution-Plan-v1.0]]"
  - "[[BUILD-OPS-024-ssh-is-down-site-is-up-v1.0]]"
  - "[[Audit-Packet-Standard-v1.0]]"
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/AUDIT-RDS-002-Results-2026-11-13-v1.0.md"
tags: [build-packet, audit-results, rds, phase-2, cutover]
---

# AUDIT-RDS-002 Results — 2026-11-13 (run 1)

> **Verdict: PARTIAL.** The packet ran verbatim on the Founder's Mac (opencode relay,
> 13 Nov 09:27 UTC). The entire AWS estate measurement and every database read were blocked
> by two simultaneously failed access preconditions (R2-F6). What the run did measure is
> durable and recorded below. **N-576 remains DONE on Founder-stated evidence; it is NOT yet
> verified by measurement.** The rerun (packet v1.1) is gated on
> [[OPS-ACCESS-001-mac-access-prep-v1.0]]. Per the phase plan, the PILOT-GATE count does not
> move until the post-check lands.

## Execution discipline (verified against the relayed bundle)

- Six rules held. No secret value appeared in any output; `PGURL` was honoured as unset
  rather than invented; every failure was pasted verbatim with exit codes.
- One rule-interpretation call, documented in-line: Step 0 says stop if the account
  *differs*; the runner continued when the account was instead *unverifiable* (SSO expired),
  marking estate-dependent parts as not measured. Accepted — the partial run banked real
  facts, and PARTIAL-with-gaps is a valid audit outcome.
- Two self-declared extras, both read-only, both accepted: a credential-shape probe
  (Step 0B) and `/tutor/v1/health` (Step 4-EXTRA). The latter is folded into packet v1.1 so
  it stops being an extra.

## Banked findings

| # | Finding | Vault consequence |
|---|---|---|
| R2-F1 | **Deploy parity, proven publicly.** `api.quintt.co.in/health` reports sha `4ad482cf20b1…` — byte-identical to local academy-api HEAD (branch `build-027-offers`). | Production *is* running that commit. Open sub-question: is that commit on `main`? (Packet v1.1 measures it read-only; AUDIT-BR-001's rule is that `main` holds the newest true state.) |
| R2-F2 | **Tutor is live, but only under the `/v1` prefix.** `learn.quintt.co.in/tutor/v1/health` → 200 `{"status":"UP","service":"MindFleet Academy Tutor"}`; `/tutor/health` and `/tutor/` → 404. | Feeds N-612: the final public tutor URL must settle the prefix deliberately. N-574's edge answer is alive, prefix-dependent. |
| R2-F3 | **Repository bases.** platform `main` `853a708` "Head-restore variant: for prod already at head" (6 dirty); api `build-027-offers` `4ad482c` (2 dirty); frontend `main` `4d77459` clean; tutor `main` `fb3c224` (2 dirty; PR #7 citation guard + PR #6 drop-llamaindex merged); infra `main` `c0a98f9` clean. Migration chain: **104 files, head `20261106120000_me_analytics_foundations.sql`, zero duplicate versions** (N-365 absence check passes). | Disk head is known: `20261106120000`. The RDS-side comparison that decides N-576-by-measurement is exactly what's gated. Dirty trees must be disposed of before any BUILD packet base. |
| R2-F4 | **Negative evidence PASS.** `cv0uuouw4aqm` absent from all five working trees. | The RDS endpoint is configuration, not code — the B-11 class of incident is not present here. |
| R2-F5 | `BEDROCK_MANTLE_API_KEY`: 7 hits, **names only**, all inside `academy-infra/deploy/` (ssm-parameters.txt; provenance.md marked source=UNKNOWN, BLOCKED; two `os.environ/` references in litellm/config.yaml). No values anywhere. | Consistent with the R-14 environment-matrix ledger (BUILD-AWS-010 v1.5), not a leak. Step 5's expectation over-reached; v1.1 relaxes it to values-or-outside-infra. Open runtime question — does litellm still consume a static Mantle key despite the IAM-role posture — measurable only on the box, carried to the rerun. |
| R2-F6 | **Both access channels down at once.** Mac AWS SSO: token expired, refresh failed, `AWS_ACCESS_KEY_ID=unset`, default profile NoCredentials. SSH to `15.252.127.16:22`: timeout — with Mac egress now `223.236.152.110`. Site up throughout (auth 200, api/health 200): the exact signature in [[BUILD-OPS-024-ssh-is-down-site-is-up-v1.0]] ("security group's port-22 rule — *your IP changed*"). | The N-394/N-396 `/32` trap recurring. The console runbook pattern applies; [[OPS-ACCESS-001-mac-access-prep-v1.0]] operationalises it via CLI. |
| R2-F7 | Mac toolchain fine: aws-cli 2.40.1, psql 18.4, Docker 29.8.2; egress probe (`checkip`) worked. | Once SSH returns, Step 3-FB via the box is the realistic DB path (the RDS SG admits only the app box). |
| R2-F8 | academy-platform HEAD advanced since AUDIT-RDS-001 era; HEAD subject asserts "prod already at head". | An assertion, not a measurement — the rerun tests it. |

## Not measured (bundle Part 9, absorbed)

RDS instances/clusters (engine, class, storage, cost — the `cluster-` vs ADR §8.3 question
stays open); EC2/EIP/SG/S3/ECR inventories; SES quota (N-587 unmeasured); Cognito pool state;
November spend; **every RDS content read** (ledger head vs disk head; ADR §8.2 baseline
counts; `active_without_grant`; modules by programme; chunks count; 768-dim check — N-575;
`auth.users` presence on RDS); the container table and both container DB-class probes (the
A1/A3 precondition).

## Disposition of claims

| Claim | State after run 1 |
|---|---|
| N-576 (RDS cutover) | DONE Founder-stated stands; measurement **not landed** — rerun required |
| N-574 (tutor edge) | Alive via `/tutor/v1/health` 200; bare-path 404s are routing shape, not tutor health |
| N-587 / N-141 / N-140 | Not measured |
| A1/A3 precondition | Not measured — N-590/N-592 BUILD packets stay gated on the rerun |
| N-365 class (migration dupes) | Passes on disk |

## Next action

1. **OPS-ACCESS-001** (operator prep + exactly one authorized write: SG port-22 → current Mac
   egress `/32`; SSO refresh via interactive login).
2. **Re-run AUDIT-RDS-002 v1.1 verbatim.** It is idempotent — read-only, nothing consumed —
   so rerun results are directly comparable with this run's banked facts.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-13 | Run 1 recorded. PARTIAL verdict: estate and database unmeasured (SSO expired + port-22 IP-drift trap), eight facts banked (deploy parity sha `4ad482c`; tutor live at `/tutor/v1/*` only; disk head `20261106120000` with 104 clean migrations; endpoint absent from code; Mantle-key names-only finding re-rated against R-14). N-576 unverified by measurement; rerun gated on OPS-ACCESS-001. | AG via session |
