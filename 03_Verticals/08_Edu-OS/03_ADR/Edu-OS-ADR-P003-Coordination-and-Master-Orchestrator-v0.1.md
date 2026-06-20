---
title: "Edu OS — ADR-P003 — Coordination & Master Orchestrator (Layer 7)"
type: vertical-adr
id: ADR-P003
status: locked
version: v1.0
last_updated: 2026-06-20
locked_date: 2026-06-20
owner: Anand Ganesan (Founder & MD)
decision_maker: "Founder (AG)"
classification: Internal — Authoritative
agent_scope: internal-exclude
related:
  - "[[Edu-OS-8-Layer-Mapping-v0.1]]"
  - "[[Edu-OS-System-Architecture-v0.1]]"
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]"
  - "[[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/03_ADR/Edu-OS-ADR-P003-Coordination-and-Master-Orchestrator-v0.1.md
tags: [edu-os, adr, coordination, orchestrator, layer-7, multi-agent, governance]
---

# Edu OS — ADR-P003 — Coordination & Master Orchestrator (Layer 7)

## Status
Locked (v1.0), 2026-06-20. This ADR is the Layer-7 coordination decision record (PMO **R32**). D-4 reconciled to 8 fields (R16 §9 flags adopted). On lock it **unblocks R16–R20**.

## Context
Edu OS introduces five personas (P1–P5) plus a Master Orchestrator operating simultaneously. The Persona-1 substrate is single-agent (the Tutor only); **Layer 7 (Coordination) is net-new** — it was never built. A standing architectural rule applies and is re-affirmed here: **multi-agent coordination must be decided in an ADR before any multi-agent build.** R05 placed the Orchestrator at Layer 7 and recorded the decision at architecture level; this ADR is that record.

Coordination is the risk surface. *Supporting evidence (2025–26, corroborating only — sourced from the external Edu OS deep-research vault, not yet absorbed):* multi-agent systems fail at 41–86.7% (MAST/NeurIPS 2025), ~44% from specification ambiguity and ~37% from coordination; multi-agent runs ~15× the tokens of single-turn chat. These findings inform — but do not establish — the decision; the decision stands on the locked frame below.

**Binding constraints (locked):** comprehension/operational/compliance signals only — no behavioural or predictive inference on minors (Locked #2); teacher / human-in-the-loop is invariant (Locked #3); four-layer authz incl. CapBAC (ADR-P002); institution-as-Fiduciary + aggregate-only channel (ADR-P001).

## Decision

- **D-1 Pattern — orchestrator-worker.** The Master Orchestrator is the Edu OS Layer-7 instantiation: persona registry, inter-persona protocol, conflict resolution, and cross-domain reasoning over the unified store. P1–P5 are workers.
- **D-2 Deterministic-routing invariant (hard).** Coordination is deterministic business-logic routing, **not** free-form agent-to-agent conversation. Every inter-persona handoff is **explicit, bounded, and logged to the append-only audit before the result is surfaced.** Open-ended agent-to-agent loops are prohibited. *(Primary reliability lever.)*
- **D-3 Authorization.** The Orchestrator carries its **own CapBAC capability token**, distinct from and broader than the Tutor's `retrieval-read-only` scope (ADR-P002). Each worker executes under its own capability/skill/scope envelope. Least-privilege per principal.
- **D-4 Per-persona specification contract (template defined here).** Every persona is governed by a contract: `{inputs · allowed actions · scope (SBAC) · escalation path · comprehension-only assertion · capability-token binding (CapBAC) · governed-data & consent surface · output grain}`. The 5-field draft template (inputs·actions·scope·escalation·comprehension-only) is extended here to 8 fields per R16 §9 reconciliation; R17–R19 inherit the 8-field template. This ADR defines the template and invariants; **R16–R20 instantiate it** per persona. Closes the specification-ambiguity failure class.
- **D-5 Verification seam for compliance-critical output.** An evaluator (evaluator-optimizer) step is a **mandatory seam** for P3 (Compliance) and P4 (Management) outputs. MVP may **stub** it (pass-through with logging); the seam is required so verification is additive, never a retrofit.
- **D-6 Deployment (MVP).** Co-located in the `tutor` layer-repo, reusing the existing 5-stage governed-inference runtime, behind a **hard internal module boundary** and its own capability scope; **splits to a dedicated Layer-7 repo in Phase 2** (non-breaking).
- **D-7 Scope-isolation invariant.** Co-location must neither widen the Tutor's scope nor narrow the Orchestrator's. **If in-process isolation cannot be guaranteed, the Orchestrator is a separate service from day one.**
- **D-8 Cost & invocation discipline.** Each orchestration carries an explicit token budget. The Orchestrator is reserved for cross-domain, parallelizable institutional reasoning (e.g. P3 aggregation, P4 synthesis) and is **never in the per-student tutor turn path.**
- **D-9 Governance & HITL.** Every orchestration runs the 5-stage governed cycle; abstention/approval and escalation are human-in-the-loop checkpoints (Locked #3). No behavioural/predictive inference enters any coordination output (Locked #2).

## Alternatives considered
- **Free-form agent-to-agent swarm** — REJECTED. Highest failure class (coordination, infinite-loop "expensive arguments"); incompatible with audit-before-respond and minors/compliance determinism.
- **Service-per-persona from day one** — REJECTED (per R05/D1): contract-surface explosion for a small team; unjustified pre-scale.
- **Orchestrator merged into the Tutor** (no separate module/scope) — REJECTED: straddles L3–L6 and L7, widens the Tutor's deliberately narrow scope, breaks least-privilege.
- **Separate Orchestrator service from day one** — NOT chosen for MVP; retained as the **fallback** if D-7 isolation can't be held. Avoids a second governed-inference path before first revenue.
- **No evaluator step** — REJECTED for compliance-critical paths; verification is the residual failure class once routing is deterministic.

## Consequences
**Positive:** dominant multi-agent failure clusters avoided by construction; least-privilege; deterministic and auditable; reversible deployment; spec-contracts pre-empt ambiguity; verification seam ready.
**At-risk:** the Orchestrator is a coordination bottleneck and single point of specification discipline → mitigated by D-4; co-location isolation must be *proven* (D-7) or the fallback triggers; cross-domain fan-out token cost → bounded by D-8.

## Scope boundary
This ADR decides the **coordination architecture, invariants, and templates.** The Orchestrator's behavioural spec (registry contents, conflict-resolution logic, endpoints) is **R20**; per-persona instantiations are **R16–R19** (P1: R11–R15); 8-layer placement is **R05**; authz mechanics are **ADR-P002**; governance-cycle mechanics are **R10**.

## Open questions
- Conflict-resolution priority when P3 (Compliance) and P4 (Management) disagree → specified in R20, constrained here to "deterministic, logged, human-escalable."
- Evaluator implementation (rules vs model-based) → R20 / Phase-2.
- Corroborating citations firmed when the deep-research vault is absorbed into `06_Research`.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-06-20 | Locked from draft. D-4 reconciled: 5-field template extended to 8 fields (added CapBAC binding, governed-data & consent surface, output grain per R16 §9). Fixed dangling wikilink `[[8-Layer-Architecture]]` → `[[Edu-OS-8-Layer-Mapping-v0.1]]`. Lock unblocks R16–R20. | Founder (AG) — with Chief Product Architect |
| v0.1 | 2026-06-20 | Initial draft — D-1 orchestrator-worker; D-2 deterministic-routing invariant; D-3 own CapBAC; D-4 per-persona spec-contract template; D-5 evaluator seam (MVP-stub) for P3/P4; D-6 MVP co-located + Phase-2 split; D-7 scope-isolation invariant; D-8 token/invocation discipline; D-9 governance + HITL + comprehension-only. Satisfies R32; gates R16–R20. | Founder (AG) — drafted with Chief Product Architect |
