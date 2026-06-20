---
title: "Edu OS — Governance Architecture"
type: vertical-kb
status: living
version: v0.1
last_updated: 2026-06-21
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [ctopod, ethicspod, masterpod]
related:
  - "[[8-Layer-Architecture]]"
  - "[[Edu-OS-System-Architecture-v0.1]]"
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]"
  - "[[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]]"
  - "[[Edu-OS-ADR-P003-Coordination-and-Master-Orchestrator-v0.1]]"
  - "[[Edu-OS-Data-Architecture-v0.1]]"
  - "[[Edu-OS-AI-RAG-Tutor-Architecture-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/04_Architecture/Edu-OS-Governance-Architecture-v0.1.md
tags: [edu-os, architecture, governance, layer-8, audit, hitl, compliance, governance-first]
---

# Edu OS — Governance Architecture

> The Layer-8 governance plane for Edu OS: the 5-stage cycle every action runs, the rule-set
> that binds every persona, how authorization, audit, and human oversight are enforced, and how
> the system maps to external frameworks. Expands R05 §6. Architecture-level only — consent/DPDP
> detail is R26, audit/observability implementation R27, authorization mechanics ADR-P002,
> data-governance/fiduciary ADR-P001.

## §1 — Purpose & Scope
R10 fixes the governance plane: the governance cycle, the rule-set, the authorization-enforcement
posture, the audit architecture, human-in-the-loop, and framework alignment — the cross-cutting
Layer-8 envelope that binds Layers 1–7. It **defers**: consent/guardian/DPDP detail → R26;
audit/observability implementation and the framework-crosswalk evidence artifact → R27;
authorization mechanics → ADR-P002; data-governance/fiduciary → ADR-P001; the governed-inference
runtime → R08.

## §2 — The Governance-First Claim
Governance is **verifiable, not self-reported**. The audit log is the technical foundation that
makes every other control enforceable: a system that acts without logging is an autonomous system
with a governance UI, not a governed system. The governing intelligence line is
**comprehension/operational/compliance only** — no behavioural or predictive inference (Locked #2).
This is simultaneously the moat and the compliance shield (ADR-P001).

## §3 — The Five-Stage Governance Cycle (`BUILT`)
Every action runs the cycle — **Draft → Approve → Execute & Monitor → Audit → Learn** — closing
onto itself (Learn feeds the next Draft; Möbius). It is **fractal**: a single action flows through
all five stages, at every layer. The Stage-3 invariant: the system cannot act without watching
itself act.

**Rollback (`FRESH` activation).** Rollback is a contingent operation *within* Audit — the reversal
of an executed, reversible action. In the read-only P1 Tutor it is **dormant** (a surfaced response
cannot be un-surfaced). Once persona reasoners P2–P5 carry bounded execution (R08 §7), Rollback
becomes **live**: every state-modifying persona action must be reversible, and the Audit stage
holds the reversal path. Tool/execution invocations are wrapped by the Tool-Abstraction governance
wrapper (runtime safety bounds).

## §4 — The Governance Rule-Set (`BUILT` rules · `FRESH` enforcement)
The seven architectural rules bind every Edu OS persona; none may be overridden by persona
configuration, orchestration directive, or commercial pressure:

| # | Rule | Edu OS enforcement point |
|---|---|---|
| 1 | Immutable audit log **before** every state-modifying action | governance module + audit substrate (R09/R27); write-failure = hard stop |
| 2 | HITL for Tier-2/3 actions; tier is **chartered**, not self-assessed | persona spec-contract (R16–R20) + Orchestrator governance gate |
| 3 | Operate within chartered scope; no autonomous scope expansion | CapBAC token scope (ADR-P002); Orchestrator deterministic routing (ADR-P003) |
| 4 | Documented consent basis before personal-data processing | consent ledger (R09/R26); RLS consent-gate |
| 5 | Source citation for every non-trivial claim | reasoning layer (R08 §6); RAGAS faithfulness gate |
| 6 | Confidence declaration on non-trivial claims | reasoning layer; abstention-before-guess |
| 7 | Closed/non-teachable content not indexed | corpus boundary dual-gate (R08 §9) |

**`FRESH`:** enforcement is **product-side** — the governance module, the Orchestrator governance
gate, CI gates (RAGAS/SafeRAG), RLS/CapBAC, and the audit substrate. Edu OS does not delegate
runtime governance to any company-internal persona.

## §5 — Authorization as Governance (→ ADR-P002)
Access control is the gating limb of governance: the four-layer model — **RBAC · SKBAC · CapBAC ·
SBAC** — plus relationship-RLS (guardian–child, teacher–student). Comprehension-only is enforced
**by construction**: no CapBAC capability token grants behavioural or predictive inference, so the
capability is unreachable — not merely prohibited. Mechanics → ADR-P002.

## §6 — Audit Architecture (`BUILT` + `FRESH`)
Append-only, write-before-act, immutable per-action log (Rule 1; R09 ledgers). **`FRESH`:** entries
are **hash-chained** and **periodically anchored** so the trail is independently verifiable and
tamper-evident — the proof-surface behind the fiduciary claim (ADR-P001). Traces key to the audit
record for cross-persona debuggability (R08 §8). Implementation/schema → R27.

## §7 — Human-in-the-Loop (`BUILT` + `FRESH`)
HITL for Tier-2/3 actions is chartered and cannot be self-relaxed (Rule 2); the teacher/human
remains in the loop for consequential decisions (Locked #3); per-persona execution envelopes are
set in R08 §7 and instantiated in R16–R20. **`FRESH`:** explicit **HITL SLAs** — bounded
response/escalation times for approve / abstain / human-review — as the legal "human oversight"
evidence, plus the escalation-queue discipline (a student is never left without a path to an
answer). SLA values → R26/R27.

## §8 — Framework Alignment (`FRESH` — governance artifact)
Documented mapping, **not certification** (certification is commercial/out-of-scope):
- **Binding / primary:** DPDP Act (institution-as-Data-Fiduciary; operative; children's-data duties; deadline 13 May 2027) + India AI governance (MEITY advisory today; India AI Act designed-to-accommodate on enactment).
- **Voluntary alignment / DD-grade / export-readiness:** NIST AI RMF (Govern/Map/Measure/Manage), ISO/IEC 42001, EU AI Act Annex III (education = high-risk). EU AI Act binds only where outputs are used in the EU — for Indian institutions it is best-practice and future-proofing, not an obligation.
- **Per-persona risk classification:** each of P1–P5 + Orchestrator is mapped to a risk tier, with comprehension-only + HITL + audit as the documented de-risking controls.

The detailed crosswalk + classification table is an evidence artifact → R27 (with R26 for the DPDP limb).

## §9 — The Comprehension-Only Invariant (`BUILT` / locked)
Comprehension / operational / compliance inference only; **no behavioural or predictive inference
on minors** — penalty exposure (children's-data) and the EU AI Act / DPDP child-profiling
prohibitions. Enforced architecturally: no behavioural-analytics pipeline exists, and no capability
token can invoke one (§5). Moat and compliance shield in one constraint (Locked #2).

## §10 — BUILT vs FRESH map
| Element | BUILT | FRESH |
|---|---|---|
| 5-stage cycle, Möbius, fractal | Yes | Rollback activated for persona execution |
| 7 governance rules | Yes (canon) | product-side enforcement (no company personas) |
| Audit log, write-before-act | Yes | hash-chained + anchored (verifiable) |
| HITL Tier-2/3 chartered | Yes | explicit HITL SLAs |
| 4-layer authz + RLS | Yes (ADR-P002) | comprehension-only unreachable-by-construction |
| Framework posture | DPDP (BUILT) | NIST/ISO/EU crosswalk + per-persona risk classification |

## §11 — Cross-References
Depends on: R05, R08, R09, ADR-P001, ADR-P002, ADR-P003. Feeds: R26 (consent/DPDP, HITL SLA values),
R27 (audit implementation, framework-crosswalk evidence), R16–R20 (persona HITL tiers + execution envelopes).

## §12 — Open Flags
- HITL SLA values and the per-persona risk-classification table are placeholders here; authored in R26/R27.
- Hash-chain anchoring mechanism (internal periodic vs external anchor) is an implementation choice → R27.
- Rollback reversal paths are persona-specific; defined in R16–R19 against the §3 constraint.

## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-06-20 | Initial Edu OS Governance Architecture. 5-stage cycle + Möbius/fractal (BUILT) with Rollback activated for persona bounded-execution; 7 governance rules (BUILT) restated with product-side enforcement; authorization-as-governance (→ ADR-P002) with comprehension-only unreachable-by-construction; audit architecture (BUILT) + FRESH hash-chain/anchoring; HITL (BUILT) + FRESH explicit SLAs; framework-alignment crosswalk (DPDP binding; NIST/ISO/EU voluntary) + per-persona risk classification as documented artifact, not certification; comprehension-only invariant restated. | Founder (AG) — drafted with Chief Product Architect |
