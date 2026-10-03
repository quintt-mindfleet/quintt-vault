---
title: C73 service-role runtime posture (permanent service-role session in application runtime)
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
  - "[[ADR-ENG-001-Service-Role-Runtime-Posture-v0.1]]"
vault_path: Quintuple-KB/07_Operations/Decision-Log/2026/Q4/D-2026-10-03-C73-service-role-runtime-posture.md
tags: [decision-log, tech-debt, tier-1, security, service-role, runtime-posture]
---

# D-2026-10-03 — C73: service-role runtime posture

## Status

**logged, scheduled**

## Debt entry

- **ID:** C73
- **Tier:** Tier 1 (Architectural — deviation from §3.3 access control; Build-Discipline §3.4)
- **Owner:** AG (Founder — ratification authority; Mano review vacant, Founder-only project)

## Deviation

The application runs on a permanent **service-role session**. Technical-Standards §3.3
states *no service-role key in application runtime* — a direct architectural deviation.

## Reason

See [[ADR-ENG-001-Service-Role-Runtime-Posture-v0.1]] (Context): D135 closed anonymous
impersonation by moving every actor-parameter RPC to a service_role-only
explicit-actor pattern, because the app holds a permanent service_role session and
`auth.uid()` is therefore NULL. An assessed, deliberate consequence — but still a §3.3
deviation that must be ratified or remediated.

## Remediation plan

1. **Decision track open** — ADR-ENG-001 proposes Option C (user-JWT client + RLS for
   reads and ordinary writes; service_role confined to a small server-side module that
   only calls governed explicit-actor RPCs, actor always derived from the verified token).
2. **Sequenced after W0-C** (identity on Supabase Auth).
3. **Ratification gate:** AG (Founder) — Mano review vacant.
4. **Target date:** PROPOSED **2026-12-15**. Reason: remediation depends on W0-C (identity
   on Supabase Auth) and then the Option C refactor; honest estimate 3–4 weeks for the
   sequence to land.

## Related

- [[ADR-ENG-001-Service-Role-Runtime-Posture-v0.1]]

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.1.1 | 2026-10-03 | Tier-3 fix: correct changelog table separator (5-centre to 4-centre). No substance change. | Anand Ganesan (Founder & MD) |
| v1.1 | 2026-10-03 | Ownership/ratification moved AG + Mano → AG alone (Mano review vacant); target date 2026-11-15 → 2026-12-15 with reason (depends on W0-C then Option C refactor; 3–4 week estimate); reflects ADR-ENG-001 Option C working-decision acceptance. | Anand Ganesan (Founder & MD) |
| v1.0 | 2026-10-03 | Birth. Logs C73 Tier-1 architectural debt; remediation decision track via ADR-ENG-001; ratification gate AG+Mano. | Anand Ganesan (Founder & MD) |