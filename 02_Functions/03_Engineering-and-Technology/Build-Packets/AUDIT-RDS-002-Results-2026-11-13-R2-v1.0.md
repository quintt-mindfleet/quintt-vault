---
title: "AUDIT-RDS-002 Results — 2026-11-13 run 2 (full estate measured; N-576 reopened)"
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
  - "[[AUDIT-RDS-002-Results-2026-11-13-v1.0]]"
  - "[[OPS-ACCESS-001-mac-access-prep-v1.0]]"
  - "[[AUDIT-RDS-003-aurora-content-verification-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[Academy-Phase2-Execution-Plan-v1.0]]"
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/AUDIT-RDS-002-Results-2026-11-13-R2-v1.0.md"
tags: [build-packet, audit-results, rds, aurora, phase-2]
---

# AUDIT-RDS-002 Results — 2026-11-13, run 2

> **Headline verdict: the flip never happened. N-576 is REOPENED.** The estate was fully
> measured this time (credentials restored, SSH restored). Aurora is provisioned and healthy —
> **but both production containers still resolve their database as CLASS=SUPABASE**, and every
> database number in run 2 was therefore measured on the *Supabase* connection, not on RDS.
> Whether Aurora contains the migrated production data is **still unmeasured** — that is the
> single question [[AUDIT-RDS-003-aurora-content-verification-v1.0]] (N-618) answers, and it
> is the gate in front of every Phase 2 BUILD packet.

## OPS-ACCESS-001 (preceded the audit, same window, 09:59 UTC)

Executed cleanly under its halt rules: SSO refreshed (account `486208158119` verified);
`223.236.152.110/32` was **already present** on tcp/22 (added out-of-band earlier), so the
authorize call was correctly skipped and the one write performed was revoking the stale
`106.192.168.45/32`. BEFORE→AFTER diff: exactly that. `SSH_OK`, hostname `ip-172-31-20-115`.

## Measured facts (all from the relayed bundle, verbatim-checked for internal consistency)

**R2B-F1 — Aurora, not vanilla RDS.** Cluster `academy-prod`: `aurora-postgresql` **17.9**,
writer `academy-prod.cluster-cv0uuouw4aqm.ap-south-1.rds.amazonaws.com`, reader `…cluster-ro-…`,
encrypted, 7-day backup, status `available`. Instance `academy-prod-instance-1` **db.t4g.medium**,
port 5432, MultiAZ false. → **Contradicts the ADR §8.3 vanilla-RDS ~$14–20/mo basis** (plan
ruling 3's open question, now answered); the ADR pricing line itself is flagged for a revision
decision — this recording does not edit the ADR.

**R2B-F2 — Both service containers report `CLASS=SUPABASE`.** `docker-api-1` and
`docker-tutor-1` class probes both resolved to a Supabase-class URL. Container set on the box:
`caddy`, `docker-frontend-1` (`local/academy-frontend:r26`, :3000), `docker-api-1`
(`local/academy-api:m6-backend`, healthy, :8000), `docker-tutor-1` (`local/academy-tutor:mantle-2`,
healthy, :8001), `docker-embeddings-1` (`ollama/ollama:0.5.7`, :11434 — the tutor request-path
dependency the vault recorded). **The cutover is provisioned, not flipped.**

**R2B-F3 — Live-database counts (therefore: Supabase).** Ledger **66 rows, head
`20261106120000`** — equals the disk head. progress 70 · certificates 1 · **enrollments 17** ·
**assessment_attempts 370** · lessons 25 · modules 2 (**both `ai_governance`**) · programmes 2 ·
activity_submissions 16 · assessment_items 375 · `active_without_grant` 0 · chunks 1153 · **dims 768
(N-575 holds)** · auth_users 46. Drift vs the 3-Nov §8.2 baseline: +1 enrollment, +90 attempts, +1
user — ordinary pilot growth, no integrity signal. `modules` carrying only `ai_governance` confirms
in data form that FDE ships as the static syllabus (I-04) and B1/N-593 is genuinely unstarted.

**R2B-F4 — Security finding: port 5432 open to the world.** The **`default` SG
(`sg-0226d0313ce945f4c`) has inbound tcp/5432 from `0.0.0.0/0`** (plus a protocol `-1` rule).
Severity is undecided until attachment is measured — the Aurora instance's `PubliclyAccessible`
flag and security-group attachments were **not** in the packet's field list (a packet gap, now
owned by AUDIT-RDS-003 Step 1). If Aurora sits in that SG and is publicly accessible, the
production database is internet-reachable. Reported, not fixed (read-only packet).

**R2B-F5 — Estate drift: two boxes, two EIPs.** `website-prod` (`i-0314d4a233bfe89d7`, t4g.small,
running) exists alongside `academy-prod` — consistent with the `quintt-website-transfer-10nov2026`
S3 bucket (created 10 Nov, the account's **only** bucket → the voiceover-bucket absence, run 1's
expected negative, confirmed). EIP `13.232.130.144` is **unassociated** — an hourly-cost leak.
N-140's "single EIP" record is superseded by the estate; E3/N-614's scope grows accordingly.

**R2B-F6 — Deploy parity holds; base-branch parity does not.** Public `/health` sha `4ad482c…` =
local academy-api HEAD — but `API_HEAD_NOT_ON_ORIGIN_MAIN`: the commit production runs is **not
an ancestor of `origin/main`** (contradicts AUDIT-BR-001's "main is the newest true state").
Repo hygiene detail: academy-platform has modified-in-tree **migration files `0058` and `0100`**
(applied per the ledger → the B-22/B-23 out-of-band class, live in the working tree) plus modified
`seed.sql` and two untracked audit docs; academy-api and academy-tutor each carry untracked
`pnpm-lock.yaml` / `pnpm-workspace.yaml`. Every future BUILD base inherits this until disposed.

**R2B-F7 — The rest of the estate, measured.** SES: 50,000/24h, 14/s, 1 sent (N-587 quota
evidence now measured). Cognito `ap-south-1_EnA8V10rK`: MFA OFF, **estimated_users 0** — workstream
D starts from zero against 46 Supabase `auth.users`. ECR: **no repositories** (images are
`local/…`, built in place — the deploy/rollback story named in BUILD-AWS-013 no longer matches
the estate; deviation carried to workstream E). Cost Explorer 1–14 Nov: net **≈ $0**
(−0.0000007 USD) — Activate credits exceed usage, so the Aurora-vs-ADR cost question **cannot be
answered from a credits-zeroed window**; recorded as measured-but-uninformative.

## Disposition

| Claim | After run 2 |
|---|---|
| **N-576 (RDS cutover)** | **REOPENED** — Aurora provisioned ✓; services flipped ✗ (SUPABASE); Aurora content ? (never queried). Closure now = N-618 parity verified + N-590–N-592 flip landed and smoke-passed. |
| N-575 (768 dims) | Holds — on the *live* (Supabase) corpus; must re-verify on Aurora after the flip. |
| N-587 (SES) | Quota measured ✓ (production sign-up test remains N-609). |
| N-574 edge | Tutor UP at `/tutor/v1/health` only; prefix question sits with N-612. |
| N-140/N-141 "one box, one EIP" | Contradicted — see R2B-F5; estate-drift note carried on N-614. |
| ADR §8.3 cost basis | Contradicted by Aurora-class provisioning; flagged for revision decision. |
| A1/A3 precondition | **Known, and it is the worst case the packet offered:** both containers SUPABASE. Workstream A is real work, starting with the N-618 gate. |

## What remains unmeasured (carried to N-618 / AUDIT-RDS-003)

Everything on the Aurora database itself: ledger head, content counts, `active_without_grant`,
modules-by-programme, chunks/dims, `auth.users` presence. Plus the exposure facts:
`PubliclyAccessible`, RDS SG attachments, and who else holds `sg-0226d0313ce945f4c`.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-13 | Run 2 recorded (bundle relayed as PDF). OP-ACCESS-001 executed cleanly (one SG write, halt rules held). The phase's central fact changed: **provisioned ≠ flipped** — both containers CLASS=SUPABASE; aurora-postgresql 17.9 db.t4g.medium measured; Aurora content still unmeasured; default-SG tcp/5432 world-open finding raised; estate drift (two boxes + unassociated EIP); API head not on origin/main; ECR empty; CE net ≈$0 under credits. N-576 reopened per plan §4 ruling 2. Follow-on: AUDIT-RDS-003 (N-618) gates all Phase 2 builds. | AG via session |
