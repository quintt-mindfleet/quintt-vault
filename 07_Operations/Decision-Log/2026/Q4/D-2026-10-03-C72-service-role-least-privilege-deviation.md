---
title: C72 service_role least-privilege deviation (service role grants on all public tables)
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
  - "[[ADR-ENG-001-Service-Role-Runtime-Posture-v0.1]]"
vault_path: Quintuple-KB/07_Operations/Decision-Log/2026/Q4/D-2026-10-03-C72-service-role-least-privilege-deviation.md
tags: [decision-log, tech-debt, tier-2, security, least-privilege, service-role, distributor-os]
---

# D-2026-10-03 — C72: service_role least-privilege deviation

## Status

**logged, scheduled**

## Debt entry

- **ID:** C72
- **Tier:** Tier 2 (Build — implementation shortcut creating rework/security risk; Build-Discipline §3.4)
- **Owner:** Engineering (AG / ctopod), remediation within W0-B5/W0-C

## Deviation

`service_role` holds `arwdDxtm` (ALL) grants on **all 25 public tables** and on the
`invoices_with_balance` view. Deviates from Technical-Standards-and-Practices §3.3
least-privilege access control.

## Reason

The application's only database client is `service_role`, and money writes are routed
through governed RPCs. The grants were written explicitly in migration
`20261003011000`, so they are reproducible and inspectable — an honest, documented
over-grant rather than an accidental one.

## Remediation plan

1. Per-table tightening of `service_role` grants:      finance and audit tables
   (`payments`, `invoices`, `event_journal`, …) to **SELECT-only** — writes via
   governed RPCs only.
2. Re-verify write paths against the migrated schema.
3. Verified by the live suite (live:w0a / W0-batch suites).
4. **Target:** within W0-B5 / W0-C.

## Related

- C75 — `REVOKE EXECUTE` on six session helpers (migration `20261003012000`,
  pending push).
- [[ADR-ENG-001-Service-Role-Runtime-Posture-v0.1]] — decision track for the
  broader service-role runtime posture.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.1.1 | 2026-10-03 | Tier-3 fix: correct changelog table separator (5-centre to 4-centre). No substance change. | Anand Ganesan (Founder & MD) |
| v1.1 | 2026-10-03 | Owner Mano → AG (Mano review vacant; AG ratifies alone as Founder-only project). | Anand Ganesan (Founder & MD) |
| v1.0 | 2026-10-03 | Birth. Logs C72 Tier-2 least-privilege debt; remediation target W0-B5/W0-C. | Anand Ganesan (Founder & MD) |