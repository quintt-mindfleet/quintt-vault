---
title: "Edu OS — System Architecture"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-06-20
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [ctopod, masterpod]
related:
  - "[[8-Layer-Architecture]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
  - "[[Edu-OS-Scope-and-Build-Status-Map-v0.1]]"
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]"
  - "[[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/04_Architecture/Edu-OS-System-Architecture-v0.1.md
tags: [edu-os, architecture, system-architecture, 8-layer, topology, governance-first]
---

# Edu OS — System Architecture

> Top-level system architecture for the Edu OS MVP — five institutional personas
> (P1–P5) plus the Master Orchestrator — on the locked MindFleet [[8-Layer-Architecture]].
> It fixes how the layers, persona modules, repositories, and the governance envelope
> fit together. Per the single-source-of-truth rule, the Persona-1 substrate already
> built in the `academy-*` repos is **restated here, tagged `BUILT`**, and never
> cross-referenced; everything a developer, auditor, or DD reviewer needs is in this vault.

## §1 — Purpose & Scope

R05 establishes the system-level structure: the 8-layer spine, the component topology,
how the four FRESH institutional personas and the Orchestrator extend the BUILT
Persona-1 substrate, the repository/deployment topology, and the placement of the two
cross-cutting layers — Coordination (L7) and Governance (L8).

R05 fixes structure, not internals. It **defers**:

- Per-layer canonical mapping detail → **R06** (8-Layer Mapping).
- Tutor / RAG / retrieval internals → **R08**.
- Consolidated schema, ERD, RLS policy → **R09 / R21–R23**.
- Governance-cycle mechanics → **R10**.
- Authorization decision record → **ADR-P002** (R07, living).
- Data-governance / fiduciary decision record → **ADR-P001** (R25, locked).
- Coordination / Master-Orchestrator decision record → **Edu-OS-ADR-P003** (R32, planned).
  R05 records that decision at architecture level and forward-refs ADR-P003.
- Master-Orchestrator behavioural spec → **R20**.
- Inter-repo contracts → **R24**.

## §2 — Architectural Frame: the 8-Layer Spine

Edu OS instantiates the locked [[8-Layer-Architecture]]. It is **governance-first**:
Layer 8 is the envelope every action passes through, not a bolt-on. Because Edu OS is
the institutional-intelligence layer above all operational domains, its centre of gravity
is **Layer 7 (cross-persona coordination)** — not the per-student tutor that anchors
Persona 1.

| Layer | Canonical role (verbatim, abbreviated) | Edu OS instantiation | Status |
|---|---|---|---|
| **L1 — Infrastructure** | "physical and cloud foundation — compute, storage, networking, security" | Supabase Postgres (managed, India region); Cloudflare Workers (edge/SSR); AWS Bedrock (Mumbai, ap-south-1); self-hosted embedding inference | `BUILT` |
| **L2 — Data** | "ingests, structures, stores… the memory layer" | Co-resident Postgres: pgvector (curriculum) + per-domain application tables + append-only audit; `tenant_id` RLS throughout; one unified store across all personas | `BUILT` (P1) · `FRESH` (P2–P5 domain tables) |
| **L3 — Intelligence** | "LLM selection, orchestration, routing" | LiteLLM gateway; model routing (complex vs fast turns); model-swap seam | `BUILT` |
| **L4 — Perception (Eyes)** | "monitors the environment… structured intelligence inputs" | Hybrid retrieval (pgvector dense + BM25 sparse, RRF fusion); progress/operational signals; per-domain signal extractors | `BUILT` (P1) · `FRESH` (P2–P5) |
| **L5 — Reasoning (Brain)** | "the cognitive core… decisions and plans" | Grounded reasoning over retrieved context; Tutor reasoner (P1) + four persona reasoners (P2–P5) | `BUILT` (P1) · `FRESH` |
| **L6 — Execution (Hands)** | "actions… reversible, auditable, and bounded" | Audit-write + bounded per-domain actions; comprehension-only constraint (no behavioural action on minors) | `BUILT` (P1) · `FRESH` |
| **L7 — Coordination** | "multi-agent orchestration… coordinated, not conflicting" | Master Orchestrator: persona registry, inter-persona protocol, conflict resolution, cross-domain reasoning over the unified store | `FRESH` (net-new) |
| **L8 — Governance** | "oversight, compliance, audit trail, access control… explainability" | 5-stage governance cycle per turn; four-layer authz (ADR-P002); institution-as-Fiduciary + aggregate-only moat (ADR-P001); comprehension-only invariant; append-only audit (hard-stop on write failure) | `BUILT` pattern · `FRESH` (cross-domain) |

Verbatim canonical roles and the full per-layer mapping are R06's deliverable.

## §3 — System Topology

Three planes operate under one governance envelope over one data layer:

```
L8 GOVERNANCE  ── 5-stage cycle · 4-layer authz · append-only audit ·
institution-as-Fiduciary + aggregate-only · comprehension-only
(cross-cutting envelope — every action passes through it)

L7 COORDINATION ·· Master Orchestrator [FRESH]
persona registry · conflict resolution · cross-domain reasoning

│ coordinates ▼

┌──────────── AI INFERENCE PLANE (one reasoner per persona) ─────────────┐
│ L3 Intelligence(LiteLLM) → L4 Perception(Eyes) → L5 Reasoning(Brain) → L6 Execution(Hands)
│   Tutor [BUILT · P1]   ·   Faculty / Compliance / Management / Admissions reasoners [FRESH]
└────────────────────────────────────────────────────────────────────────┘

▲ invokes (scoped, per-turn JWT)

DETERMINISTIC APPLICATION PLANE  (model-free)
Frontend [BUILT+FRESH] → API/Auth Gateway (tenant-bind on every request) [BUILT+FRESH]
→ Backend domain modules (one per persona)
│ reads/writes under RLS ▼

L2 DATA  unified Postgres: pgvector + per-domain tables + append-only audit  [BUILT+FRESH]
L1 INFRA Supabase(India) · Cloudflare · Bedrock(Mumbai) · self-hosted embeddings  [BUILT]

┊ cross-tenant aggregate-only channel [FRESH · isolated module · govt-aggregator CapBAC]
```

The application plane is deterministic and carries no model — it binds tenant/identity on
every request and routes reasoning to the inference plane. The inference plane is the only
model surface. The Orchestrator (L7) sits above the per-persona reasoners and produces a
single coherent institutional output rather than conflicting per-persona ones. The data
plane is one co-resident store, tenant-scoped by RLS; the only path that reads across
tenants is the aggregate-only channel (§4), which never returns individual records.

## §4 — Persona-Extension Model (Decision D1)

**Ruling:** the four FRESH institutional personas (P2 Faculty Operations, P3 Compliance,
P4 Management Decision, P5 Admissions & Lifecycle) are **domain modules inside the existing
layer-per-repo topology**, not a service per persona.

The established build is five layer-repos — `frontend · api · tutor · platform · infra`
(`BUILT`). Each persona contributes a domain module to the relevant layers (a UI surface
in `frontend`, a route/logic module in `api`, a reasoner in `tutor`, domain tables in
`platform`), behind **enforced internal module boundaries**. Rationale: a service-per-persona
topology multiplies inter-repo contract surfaces and operational overhead for a small team
with no offsetting benefit; folding now and splitting later is cheap and reversible, the
reverse is not. This is an architecture invariant for Edu OS; no separate ADR is required
because it adopts the BUILT topology without a new decision.

**Aggregate-channel sub-decision.** The Layer-1 government **aggregate-only** channel (the
compounding moat) is a *cross-tenant* read path — structurally unlike per-tenant persona
logic. It is placed as an **isolated module within the `platform` repo** under hard
cross-tenant isolation discipline, carrying its **own `govt-aggregator` CapBAC capability
token** (ADR-P002), and is **aggregate-only with k-anonymity enforced** (ADR-P001). It never
exposes individual records. Reversible to a thin standalone read-service in Phase 2 if
cross-tenant volume warrants.

## §5 — Layer 7: Coordination / Master Orchestrator (Decision D2)

Layer 7 is **net-new**. The Persona-1 substrate is single-agent and never architected
coordination; Edu OS activates L7 because P1–P5 operate simultaneously and may hold
competing views (e.g. Compliance vs Management on the same decision) that must resolve to
one coherent institutional output.

**Architecture-level decision (record → Edu-OS-ADR-P003, R32, planned):**

- The **Master Orchestrator is the Edu OS Layer-7 instantiation** — persona registry,
  inter-persona protocol, conflict resolution, and cross-domain reasoning over the unified
  store.
- It carries its **own CapBAC capability token**, distinct from and broader than the Tutor's
  deliberately narrow `retrieval-read-only` scope (ADR-P002). This separation is
  **non-negotiable regardless of deployment**.
- **MVP deployment:** co-located in the `tutor` repo to reuse the existing 5-stage
  governed-inference runtime, behind a **hard internal module boundary** and its own
  capability scope; **splits to a dedicated Layer-7 repo in Phase 2** (non-breaking,
  fold-then-split).
- **Scope-isolation invariant:** co-location must neither widen the Tutor's scope nor narrow
  the Orchestrator's. If in-process isolation cannot be guaranteed, the Orchestrator is a
  **separate service from day one**.

This decision **gates R16–R20**: the multi-agent persona specs and the Orchestrator spec
(R20) may not be authored until ADR-P003 is decided. The Orchestrator's behavioural spec is
R20; its coordination architecture (registry, protocol, conflict resolution) is ADR-P003.

## §6 — Layer 8: Governance Envelope

Governance is the top layer and Edu OS's defining surface. Cross-cutting; mechanics deferred
to R10/R27, recorded here at architecture level:

- **Governance cycle.** The 5-stage Quintuple Governance Cycle (Draft / Approve / Execute &
  Monitor / Audit / Learn) runs per reasoning turn (`BUILT` pattern). Detail → R10.
- **Authorization.** Four layers — RBAC (tenant-scoped role), SKBAC (skill/triggerable
  feature), CapBAC (agent/service token: Tutor, govt-aggregator, Orchestrator), SBAC
  (tenant/dept/cohort/subject scope) — plus guardian↔child and teacher↔student folded into
  RLS (ADR-P002, living). Enforcement seams sit at the API/Auth gateway (tenant bind), the
  database (RLS), and the agent layer (CapBAC tokens).
- **Data governance / moat.** Institution = tenant = Data-Fiduciary boundary; Quintuple is
  Data-Processor; consent flows through the institution. The government channel is
  aggregate-only with k-anonymity (ADR-P001, locked).
- **Intelligence-line invariant.** Comprehension / operational / compliance signals only;
  behavioural and predictive inference about minors is prohibited and enforced as an
  architecture invariant at L6/L8.
- **Audit.** Append-only audit log; an action that cannot be logged does not execute.
  Detail → R27.

## §7 — Deployment & Repository Topology

Five layer-repos (`BUILT`); Edu OS adds domain modules, not repos.

| Repo | Layers hosted | Edu OS additions | Status |
|---|---|---|---|
| `frontend` | Frontend | Per-persona UI surfaces (P2–P5) | `BUILT` + `FRESH` |
| `api` | Auth gateway + deterministic backend (model-free) | Per-persona route/logic modules; C9 tenant-bind; CapBAC mint seam | `BUILT` + `FRESH` |
| `tutor` | L3–L6 inference | Tutor (P1) `BUILT`; persona reasoners `FRESH`; **Orchestrator (L7) co-located module, hard boundary** `FRESH` | `BUILT` + `FRESH` |
| `platform` | L1–L2 foundation/data + cross-tenant | Unified data model; RLS; **aggregate-channel isolated module** | `BUILT` + `FRESH` |
| `infra` | L1 + observability + CI | Deployment, audit substrate, evaluation gate | `BUILT` |

A `qa`-split remains a deferred, non-breaking engineering-cadence option (inherited DSD).
The topology's governing principle is reversibility: logical layer/module boundaries are
hard-enforced; physical consolidation is a team-size optimisation that splits cleanly later.

## §8 — BUILT vs FRESH Map

| Subsystem | BUILT (P1 substrate) | FRESH (net-new) |
|---|---|---|
| L1–L4 platform/data/inference plumbing | Yes | P2–P5 domain tables & signals |
| Tutor reasoner (P1) | Yes | Persona reasoners P2–P5 |
| Authorization | RBAC/SKBAC/SBAC partial | CapBAC layer; relationship-RLS completion |
| L7 Coordination / Orchestrator | — | Entire layer |
| Aggregate-only government channel | — | Entire module |
| Governance cycle / audit | Pattern exists (per-turn) | Cross-domain extension |

File-level refactor inventory → **R28**; fresh-build guides → **R29**.

## §9 — Cross-References & Downstream Dependencies

**Depends on:** [[8-Layer-Architecture]] (locked frame); the BUILT 5-repo layer topology;
[[Edu-OS-Scope-and-Build-Status-Map-v0.1]] (R03, BUILT/FRESH + intelligence line).
**Feeds:** R06 (layer mapping), R08 (tutor/RAG), R09 + R21–R23 (data/RLS), R10 (governance
cycle), R20 (Orchestrator spec), R24 (contracts), R26 (DPDP/consent), R27 (audit).
**Decision records:** [[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]] (moat),
[[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]] (authz), Edu-OS-ADR-P003 (R32, planned —
Coordination/Orchestrator).

## §10 — Open Flags

- **Gating:** Edu-OS-ADR-P003 (R32) must be decided before R16–R20.
- **Orchestrator co-location** scope-isolation to be proven in ADR-P003 / R20; fallback is a
  separate service from day one.
- **Aggregate channel:** module-in-`platform` vs thin read-service to be revisited at Phase 2.
- **Frontmatter `type`:** the canonical enum lacks an `architecture` token (Drift D4); this
  doc uses `vertical-kb` pending Authoring-Protocol v0.2.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-06-20 | Initial Edu OS System Architecture. 8-layer spine; three-plane topology; persona-extension model (D1 — modules-in-layer-repos; aggregate channel isolated in `platform` + govt-aggregator CapBAC); Layer-7 Coordination/Orchestrator recorded at architecture level (D2 — own-CapBAC L7 module, MVP co-located in `tutor`, Phase-2 split; decision record → ADR-P003, gates R16–R20); Layer-8 governance envelope; deployment/repo topology (5 repos, restated `BUILT`); BUILT/FRESH map. | Founder (AG) — drafted with Chief Product Architect |
