---
title: ADR-ENG-001 Service-Role Runtime Posture
type: architectural-decision-record
status: draft
version: v0.2.1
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
> v0.2 PROPOSED · 2026-10-03
>
> **Status: Proposed — working decision accepted, not ratified.** Ratification authority:
> **AG (Founder) alone** — Mano review is vacant (Founder-only project). This ADR records
> options, rationale and consequences, and records the accepted working decision,
> then states the decision's ratification path and its amendment gate.

---

## Status

**Working decision accepted — not ratified.** Founder-accepted working decision:
**Option C (hybrid)**, 2026-10-03, pending implementation. Ratified by **AG alone**
(Mano review vacant — Founder-only project); not yet promoted to locked.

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

**Founder-accepted working decision: Option C (hybrid).** Accepted 2026-10-03 by AG
(Founder), for implementation, not yet ratified/promoted to locked. Ratification
authority is **AG alone** (Mano review vacant).

**Interim exposure bound.** Until Option C lands, the residual service-role exposure is
bounded by: (1) the **default-deny route policy table** (per-route role/status gates),
(2) **typed repositories** (write paths constrained to defined repository types), and
(3) **explicit-actor RPC checks** (state changes require a governed RPC carrying an
explicit actor). No tenant data is deployed anywhere — **local stack only, no hosted
Supabase** (fact). That the three controls collectively bound the exposure to a
no-tenant-data, local-only surface is **fact**; that they remain sufficient in the face
of a future hosted migration is **hypothesis** to be re-tested at deployment.

**Implementation sequence**

1. **W0-C** — identity on Supabase Auth, atomic provisioning.
2. **Option C refactor** — user-JWT client with RLS for tenant reads and ordinary writes;
   `service_role` confined to one server-side module that calls governed explicit-actor
   RPCs, actor derived only from the verified token.
3. **Per-table privilege tightening (C72)** — finance and audit tables to SELECT-only,
   writes via governed RPCs, verified by the live suite.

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
  (**ctopod authors, Founder approves** — Mano review vacant).
- RLS must be tested on every tenant table ([[Build-Discipline-Framework-v1.0]] §3.2).
- Live suite gains per-role checks.

**Fact vs hypothesis labelling:** that a permanent service-role session exists and that
D135 moved RPCs to explicit-actor `service_role`-only is **fact** (observed in code and
D135 record). That Option C narrows blast radius while preserving the tested RPC set is
**reasoned hypothesis**, to be validated by RLS testing per-tenant-table before
ratification.

## Amendment Protocol

This ADR is `draft` (working decision accepted, not yet ratified). Promotion to `locked`
is by **AG alone** (Mano review vacant — Founder-only project), via supersession or
amendment. Any materially different posture becomes a new ADR section, not an inline
edit, per ADR discipline.

**Note (not part of this packet):** if Option C is promoted to locked, a **minor
amendment note to Technical-Standards §3.3 is required**, authored by **ctopod** and
approved by the **Founder**. That amendment is NOT part of this packet; it is a separate
follow-up, gated on ratification.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v0.2.1 | 2026-10-03 | Tier-3 fix: correct changelog table separator (5-centre to 4-centre) and complete the header sentence that ended mid-clause. No substance change. | Anand Ganesan (Founder & MD) |
| v0.2 | 2026-10-03 | Founder-accepted working decision: **Option C (hybrid)**; ratification authority AG alone (Mano review vacant); interim exposure bound (local-stack-only, no hosted Supabase, bounded by default-deny routes + typed repos + explicit-actor RPCs); implementation sequence W0-C → Option C refactor → C72 tightening; promotion note (requires ctopod-authored §3.3 amendment, Founder-approved, out of scope here). Filename unchanged (v0.1 → v0.2 frontmatter-only; wikilinks depend on it). | Anand Ganesan (Founder & MD) |
| v0.1 | 2026-10-03 | Birth. Frames service-role runtime posture options A/B/C; logs §3.3 conflict link to C72/C73; recommendation Option C (confidence: medium), ratification gate AG+Mano. | Anand Ganesan (Founder & MD) |