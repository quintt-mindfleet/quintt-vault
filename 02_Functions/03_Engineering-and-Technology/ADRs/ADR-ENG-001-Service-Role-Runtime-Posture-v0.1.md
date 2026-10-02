---
title: ADR-ENG-001 Service-Role Runtime Posture
type: architectural-decision-record
status: draft
version: v0.1
last_updated: 2026-10-03
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, masterpod, engineer]
related:
  - "[[Technical-Standards-and-Practices-v1.0.1]]"
  - "[[Build-Discipline-Framework-v1.0]]"
  - "[[D-2026-10-03-C72-service-role-least-privilege-deviation]]"
  - "[[D-2026-10-03-C73-service-role-runtime-posture]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/ADRs/ADR-ENG-001-Service-Role-Runtime-Posture-v0.1.md
tags: [adr, architectural-decision-record, service-role, rls, security, distributor-os]
---

# ADR-ENG-001 — Service-Role Runtime Posture

> **Architectural Decision Record** — how the application authenticates to the database
> and how its service-role blast radius is bounded.
>
> v0.1 PROPOSED · 2026-10-03
>
> **Status: Proposed — not ratified.** Ratification authority: **AG (Founder) + Mano
> (Engineering Architect)**. This ADR records options, rationale and consequences; it
> does **not** adopt an option.

---

## Status

**Proposed** (not ratified). Ratified only by AG + Mano.

## Context

**D135 closed anonymous impersonation** by moving every actor-parameter RPC to an
`service_role`-only pattern with an **explicit actor argument** — because the application
holds a **permanent `service_role` session** and `auth.uid()` is therefore NULL. The RPC
set is now tested on the migrated schema.

This **conflicts with [[Technical-Standards-and-Practices-v1.0.1]] §3.3** — *no
service-role key in application runtime* (fact). The conflict is logged as debt entry
[[D-2026-10-03-C73-service-role-runtime-posture]] (Tier 1). Grant surface context:
[[D-2026-10-03-C72-service-role-least-privilege-deviation]].

## Decision

**Undecided — this ADR frames the options.** Brain recommendation: **Option C**,
supporting rationale and consequences below.

## Rationale

- **Option A (keep)** preserves the verified, tested RPC set and the D135 outcome —
  but keeps a permanent service-role session and a wide grant surface (§3.3 deviation
  widened into standing practice).
- **Option B (cleanest RLS story)** re-opens money-chain code that is now verified,
  replacing D135's mechanism wholesale.
- **Option C (hybrid)** narrows the service-role blast radius **without throwing away
  the tested RPC set**: the service-role client is confined to a small server-side module
  that only calls governed explicit-actor RPCs, actor always derived from the verified
  token. Recommended because it is a strict reduction of risk with no re-verification of
  the money chain.

## Alternatives Considered

- **Option A — keep service_role with explicit-actor governed RPCs** as a documented,
  bounded exception.
- **Option B — per-request user-JWT client** with RLS and `auth.uid()`-based RPCs
  (reverses D135's mechanism).
- **Option C — hybrid** (recommended; see Rationale).

## Consequences

- If A or C is ratified: needs a **Tier-1 amendment note** to Technical-Standards §3.3
  (**Mano authors, Founder approves**).
- RLS must be tested on every tenant table ([[Build-Discipline-Framework-v1.0]] §3.2).
- Live suite gains per-role checks.

**Fact vs hypothesis labelling:** that a permanent service-role session exists and that
D135 moved RPCs to explicit-actor `service_role`-only is **fact** (observed in code and
D135 record). That Option C narrows blast radius while preserving the tested RPC set is
**reasoned hypothesis**, to be validated by RLS testing per-tenant-table before
ratification.

## Amendment Protocol

This ADR is `draft`. Ratification (AG + Mano) promotes it to `locked` via supersession
or amendment. Any materially different posture becomes a new ADR section, not an inline
edit, per ADR discipline.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-10-03 | Birth. Frames service-role runtime posture options A/B/C; logs §3.3 conflict link to C72/C73; recommendation Option C (confidence: medium), ratification gate AG+Mano. | Anand Ganesan (Founder & MD) |