---
title: C74 forward-only migrations (reversibility deviation)
type: decision-log
status: living
version: v1.1.1
last_updated: 2026-10-03
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, masterpod, engineer]
related:
  - "[[Technical-Standards-and-Practices-v1.0.1]]"
  - "[[Build-Discipline-Framework-v1.0]]"
vault_path: Quintuple-KB/07_Operations/Decision-Log/2026/Q4/D-2026-10-03-C74-forward-only-migrations.md
tags: [decision-log, tech-debt, tier-2, migrations, reversibility]
---

# D-2026-10-03 — C74: forward-only migrations

## Status

**logged, scheduled**

## Debt entry

- **ID:** C74
- **Tier:** Tier 2 (Build — rework risk; Build-Discipline §3.4)
- **Owner:** Engineering (AG / ctopod)

## Deviation

Migrations are **forward-only**: 63 of 65 pre-existing migrations, plus the new ones,
have no down-path. Deviates from Technical-Standards §3.5 — all schema changes via
committed, **reversible** migrations (migration tool with up+down).

## Reason

The chain pre-dates the reversible-migration standard; adding down-paths retroactively
is high-risk and low-value for an already-applied schema. Deviation is accepted as an
acknowledged historical condition rather than an ongoing practice.

## Remediation plan

1. **Going forward:** every schema change from the next migration onward carries up + down
   (or an explicit documented rollback note).
2. **Money chain:** add rollback notes for the money-chain migrations specifically
   (without rewriting applied history).
3. **No retroactive rewrite** of already-applied migrations.

## Related

- [[Technical-Standards-and-Practices-v1.0.1]] §3.5
- [[Build-Discipline-Framework-v1.0]] §3.4

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.1.1 | 2026-10-03 | Tier-3 fix: correct changelog table separator (5-centre to 4-centre). No substance change. | Anand Ganesan (Founder & MD) |
| v1.1 | 2026-10-03 | Owner Mano → AG (Mano review vacant; AG ratifies alone as Founder-only project). | Anand Ganesan (Founder & MD) |
| v1.0 | 2026-10-03 | Birth. Logs C74 Tier-2 reversibility debt; forward-only standing convention remains, rollback discipline adopted from next migration. | Anand Ganesan (Founder & MD) |