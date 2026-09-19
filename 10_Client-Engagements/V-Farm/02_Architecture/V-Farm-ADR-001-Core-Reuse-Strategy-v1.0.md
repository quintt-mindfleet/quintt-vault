---
title: "V-Farm ADR-001 — Core Reuse Strategy"
type: architectural-decision-record
status: living
version: v1.0
last_updated: 2026-09-18
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, masterpod]
related:
  - "[[Platform-Architecture-ADR-v1.0]]"
  - "[[V-Farm-PMO-and-Master-Index-v1.0]]"
  - "[[V-Farm-Engagement-Terms-v1.0]]"
  - "[[Distributor-OS-Technical-Status-v1.0]]"
vault_path: "Quintuple-KB/10_Client-Engagements/V-Farm/02_Architecture/V-Farm-ADR-001-Core-Reuse-Strategy-v1.0.md"
tags: [v-farm, adr, architecture, iaags-core, reuse-strategy]
---

# V-Farm ADR-001 — Core Reuse Strategy

> Scope note: this ADR is **function-local to the V-Farm engagement**. It is not an
> amendment to `Platform-Architecture-ADR-v1.0` (locked canon), which remains sole
> authority on the platform's actual configuration-layer mechanism. See §5 for the
> explicit relationship between the two.

---

## §1 — Context

V-Farm's SRS (`V-Farm-SRS-Ingest-Record-v1.0`) specifies Wallet, Orders, and Database
modules whose requirements substantially overlap with Distributor-OS's existing,
built, currently-idle Order-Management, Wallet-Ledger, and multi-tenant Postgres+RLS
engine (`Distributor-OS-Technical-Status-v1.0`). The signed MSA (Clause 7.2) already
names these as licensable Quintuple IP — "entitlement/membership engine, wallet-ledger
engine, order-management engine, and traceability data-model components" — independent
of how the code is technically organized.

`Platform-Architecture-ADR-v1.0` (locked, §3.2–3.3) mandates a single shared platform
core, differentiated by verticals via a formal **configuration layer** — not by forking
application code on shared infrastructure (§5.3, explicitly rejected as an anti-pattern).
That configuration layer does not yet exist; §6.2 of the same ADR places its first build
at MFQ, unscheduled as of this writing.

V-Farm's signed timeline (Effective Date 2026-09-16, M1/M2 within 45–60 days) has no
runway to wait for that formal layer.

## §2 — Decision

**Extract and generalize the reusable portions of Distributor-OS's Order-Management,
Wallet-Ledger, and Database/RLS engine into a standalone package, `iaags-core`,**
consumed by `vfarm-app` via package interface (not inline copy). `iaags-core` carries
zero V-FARM-specific domain logic — entitlement/membership, wallet-ledger, order-
management, traceability, and governance/audit-log modules only.

This extraction is **declared architecture debt** against the not-yet-built formal
Platform Configuration Layer — logged here explicitly, not discovered later. When a
second real consumer of `iaags-core` exists (a second client, or MFQ), this ADR is
superseded by a PROPOSAL packet to Strategy & Capital reconciling `iaags-core` against
`Platform-Architecture-ADR-v1.0`'s formal mechanism.

## §3 — Alternatives Considered

**3.1 Fork Distributor-OS code directly into the `vfarm-app` repo, no shared package.**
Rejected. This is precisely the §5.3 anti-pattern the locked Platform ADR rejects —
share infrastructure, fork application code. Produces zero future reuse value and
contradicts the MSA's own Clause 7.2 framing of these as licensable "engine" components
rather than one-off code.

**3.2 Wait for the formal Platform Configuration Layer before starting V-Farm's build.**
Rejected. Not scheduled; would breach the signed 45–60 day M1/M2 commitment with no
contractual basis for the delay.

**3.3 Shared-library extraction with declared debt (chosen).** Accepted — see §2.

## §4 — Consequences

**Easier:** `iaags-core` is reusable without archaeology on the next engagement.
Governance-first positioning (audit log, RLS) ships regardless of whether Schedule A's
112 items asked for it, because the module exists structurally, not as a client favor.

**Harder:** `iaags-core` carries no formal contract-freeze discipline the way a true
platform configuration layer would — schema drift between `iaags-core` and Distributor-OS's
original engine is a risk if both are touched independently. Mitigation: `iaags-core`
is versioned as its own package from day one; Distributor-OS is not required to consume
it now, only to inform its design.

**What this does NOT do:** does not amend `Platform-Architecture-ADR-v1.0`. Does not
commit Distributor-OS to adopting `iaags-core`. Does not constitute Vertical-2 validation
of `Vertical-Build-Methodology-v1.0` (V-Farm is not a vertical — see PMO Index §1).

## §5 — Relationship to Platform-Architecture-ADR-v1.0

This ADR is a **downstream, function-local application** of the locked ADR's shared-core
*principle*, using a *different mechanism* (package extraction) than its specified
*mechanism* (formal configuration layer), because the formal mechanism doesn't exist yet
and V-Farm's contract doesn't have runway to wait. This is treated as an acknowledged,
temporary substitution — not a challenge to the locked ADR's authority. `iaags-core`'s
existence and design are a legitimate input to the eventual configuration layer's build,
per the same ADR's own §6.2 acknowledgment that "Vertical 1... carries the build cost of
the configuration layer itself."

## §6 — Approval

Founder-approved 2026-09-18, in-session, per Strategic Advisory Mode. No Decision-Log
entry required (function-local architecture decision, not a strategic/capital decision
per `Strategy-Blueprint-v1.0` §5.1's trigger list) — tracked here and in the PMO Index instead.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-09-18 | Initial ADR. Decision: shared-library extraction (`iaags-core`) with declared debt. Alternatives 3.1–3.2 rejected with rationale. | masterpod, Founder-approved |