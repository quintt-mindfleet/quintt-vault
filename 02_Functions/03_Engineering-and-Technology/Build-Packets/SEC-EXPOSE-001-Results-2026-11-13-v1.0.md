---
title: "SEC-EXPOSE-001 Results — 2026-11-13 (public 5432 closed; DONE)"
type: ops-results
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
  - "[[SEC-EXPOSE-001-db-public-access-closure-v1.0]]"
  - "[[AUDIT-RDS-003-Results-2026-11-13-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/SEC-EXPOSE-001-Results-2026-11-13-v1.0.md"
tags: [build-packet, ops-results, security, rds]
---

# SEC-EXPOSE-001 Results — 2026-11-13

> **DONE.** All three authorized writes landed in order, every halt rule checked, every
> pass-criterion probe green, zero production impact observed. The production database is no
> longer internet-reachable, and the box→DB private path the flip needs exists and is proven.

## The three writes (verbatim evidence on file)

| Write | Evidence |
|---|---|
| W1 authorize box-SG→5432 | Rule created `sgr-05a746a7b4510227d` (`academy-web` → `sg-0226d0313ce945f4c` tcp/5432, description `academy box to db (sec-expose-001)`); mid-change describe shows world rule + box rule coexisting — correct order |
| W2 revoke world rule | `sgr-08b1d99e1f47fd27c` (`tcp/5432 0.0.0.0/0`) revoked, `Return: true` |
| W3 `--no-publicly-accessible --apply-immediately` | Response payload full-instance JSON; `PendingModiﬁedValues {}` (halt rule 5 checked); status `modifying` → `wait` → `MODIFICATION_APPLIED` → `available`, `PubliclyAccessible: False` |

## Truth table (Step 6, all pass)

- Internet `nc` to `…:5432`: **fails**, `Operation timed out` — the failure is the evidence. ✓
- Box→DB: box has no `nc`; executor substituted a bash `/dev/tcp` probe → `BOX_TCP_OK`. ✓
  (W1's private path proven live.)
- `learn.quintt.co.in/auth` 200 · `api.quintt.co.in/health` ok @ `4ad482c` · tutor
  `/tutor/v1/health` UP · SSH `SSH_OK`. **Unchanged.** ✓

## Facts banked on the way through

- **EIP `13.232.130.144` is gone — RDS released it** when `PubliclyAccessible` flipped
  (`InvalidAddress.NotFound`; endpoint now resolves to private `172.31.19.77`). N-620's
  EIP-fate item is resolved by platform behaviour; nothing to disassociate.
- **`MasterUsername: academy_admin`** (a name, not a secret) — usable for AUDIT-RDS-003 R2's
  URL assembly.
- Instance create time `2026-11-12T23:47:41Z`; tags `Project=Quintuple Academy`,
  `Environment=Production`; KMS `sse-kms` (key `fe544e13…`); parameter/option groups
  `default.aurora-postgresql17`, in-sync; **`DeletionProtection: false`** — hygiene note for
  the E/H lane; IAM DB auth disabled.
- Executor self-sufficiency noted: the missing-`nc` substitution and the correct halt at the
  R2 credential gate (`CREDENTIAL_ABSENT` → stopped, asked for a terminal-export or
  600-permission file path, explicitly refused chat-relayed passwords). R2 staged and waiting.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-13 | Executed 13 Nov ~10:35 UTC. Three writes landed, halt rules held, truth table all-pass. EIP auto-released by RDS (N-620 item closed by platform behaviour). MasterUsername and instance hygiene facts banked. The Founder's one-liner on why PubliclyAccessible was True remains invited (recorded on N-619), not blocking. | AG via session |
