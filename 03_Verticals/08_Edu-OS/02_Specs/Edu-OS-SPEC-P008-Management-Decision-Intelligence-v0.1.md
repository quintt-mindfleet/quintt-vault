---
title: "Edu OS — P4 Management Decision Intelligence (SPEC-P008)"
type: vertical-kb
status: living
version: v0.1
last_updated: 2026-06-21
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [masterpod]
related:
  - "[[Edu-OS-ADR-P003-Coordination-and-Master-Orchestrator-v0.1]]"
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]"
  - "[[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]]"
  - "[[Edu-OS-Contract-Registry-v0.1]]"
  - "[[Edu-OS-Consolidated-Schema-and-ERD-v0.1]]"
  - "[[Edu-OS-RLS-Policy-Design-v0.1]]"
  - "[[Edu-OS-SPEC-P006-Faculty-Operations-Intelligence-v0.1]]"
  - "[[Edu-OS-SPEC-P007-Institutional-Compliance-Intelligence-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/02_Specs/Edu-OS-SPEC-P008-Management-Decision-Intelligence-v0.1.md
tags: [edu-os, spec, p4, management, decision-intelligence, aggregate-only, k-anonymity, evaluator-seam]
---

# Edu OS — P4 Management Decision Intelligence (SPEC-P008)

> The institution's management-decision persona. Instantiates the locked ADR-P003 eight-field
> template and the D-5 evaluator seam (MVP-stub). FRESH. Its defining control is **output grain**:
> aggregate-only, floored by k-anonymity — the structural enforcement of ruling A (R16) and the
> comprehension-only line at the management layer. Individual grain is not in P4's lane.

## §1 — Scope & Placement
P4 serves institutional leadership (principal/dean/management/trustees) with decision intelligence:
resource allocation, capacity/utilisation, program and cohort outcomes, operational KPIs. Domain
module across the five layer-repos (R05 D1), MVP-co-located in `tutor` (D-6). Inherits
comprehension-only (ADR-P001), role/scope (ADR-P002), the C11 envelope, and the eight-field
template (ADR-P003 D-4). It does **not** own compliance (P3), faculty operations (P2), the
cross-institutional aggregate channel (ADR-P001 Layer 1), or any individual-grain surface.

## §2 — Persona Definition & Boundary
P4's subject is the **institution's decisions**, computed over aggregate intelligence.
- **No individual lane (hard).** P4 cannot surface an individual student record or an individual
  faculty evaluation — not by policy but by construction: no capability token grants it, the grain
  field forbids it (§3.8), and the data surface (§3.7) is aggregate-only.
- **Where individual drill-down correctly routes:** named, fact-based individual flows (e.g.,
  support eligibility on low concept-mastery) live in P5 (lifecycle) or surface as P3 role-restricted
  compliance exceptions — never as a P4 management view. This is what keeps management from becoming
  surveillance.
- **vs P3 (Compliance):** P3 evaluates *obligations met?*; P4 evaluates *what should we do?* Both use
  the D-5 evaluator seam with different rulesets.

## §3 — Per-Persona Spec-Contract (ADR-P003 D-4, eight fields)
**3.1 Inputs** — aggregate comprehension/operational data (cohort/program mastery & completion
distributions, capacity/utilisation, throughput), and management-configured decision criteria. All
inputs are aggregate and k-floored at source.

**3.2 Allowed Actions** — compute aggregate KPI views; run the decision evaluator over options;
produce decision briefings. Writes are append-only decision evaluations; no autonomous action — HITL.

**3.3 SBAC Scope** — tenant-wide, restricted to authorised management roles. Not reachable by
teacher/student/guardian, and not by faculty in any individual-evaluative capacity.

**3.4 Escalation Path** — decisions are presented to human management who decide and act (D-9);
P4 never executes a resource/personnel action.

**3.5 Comprehension-Only Assertion** — operates on the comprehension/operational axis at **aggregate
grain only**. No behavioural or predictive inference about minors (Locked #2) or individual faculty
performance (ruling A, R16). P4 reasons about cohorts and programs, never persons.

**3.6 Capability-Token Binding (CapBAC)** — `management-intel` token (C14): capabilities = {read
aggregate comprehension/operational data above the k-floor, run the decision evaluator, write
decision evaluations}; exclusions = {individual student records, individual faculty evaluation,
sub-k-floor aggregates, cross-tenant}; TTL-bound, fail-closed.

**3.7 Governed-Data & Consent Surface (ADR-P001)** — reads **aggregate** comprehension/operational
data only; no individual governed record is ever exposed to P4. Aggregation is the processing
boundary; the k-floor (§3.8) is the re-identification control. Nothing leaves the tenant except via
the separate aggregate channel.

**3.8 Output Grain — the load-bearing control.** **Aggregate-only.** A **k-anonymity suppression
floor** suppresses or coarsens any cell whose cohort falls below the floor, so aggregate-only is
resistant to small-n re-identification (an n=2 "average" is an individual record and is suppressed).
The floor *parameter* is governed by ADR-P001's aggregation-privacy policy (single-source); P4 does
not coin its own k. Whether the internal management floor equals the government-channel k or is a
distinct internal value is an ADR-P001/R26 privacy-parameter decision.

## §4 — Persona Invocation Contract (C11 instantiation)
The `management-intel` reasoner is invoked via C11: scoped-JWT (management role) + the §3.6 token;
audit-before-respond (R24 G2); deterministic routing from the Orchestrator (D-2). Not in any
per-student turn path (D-8).

## §5 — Evaluator Seam (ADR-P003 D-5, MVP-stub)
P4's instantiation of the seam: `evaluate(decision_options, criteria) → { ranking, evidence[],
tradeoffs[] }` — deterministic, auditable, advisory. **MVP-stub:** rule/threshold checks against
institutional constraints (capacity limits, outcome targets, utilisation thresholds). **Phase-2
(same seam):** fuller decision modelling. Decision criteria are institutional parameters configured
by management (no external regulatory crosswalk, unlike P3). HITL on every output (D-9).

## §6 — Domain Data Model (FRESH; R21 §8 extension pattern)
Spec-grain entities (DDL deferred to R29):
- `kpi_aggregates` — materialised aggregate KPI cells (cohort/program outcomes, capacity,
  completion), **k-floored at the materialisation layer**; sub-k cells suppressed/coarsened.
- `decision_criteria` — institutional decision parameters (management-configured).
- `decision_evaluations` — evaluator outputs; **append-only**.
- `management_views` — configured aggregate dashboard definitions; management-role-restricted.
RLS (R22 shapes): S4 service/role-restricted (management roles), tenant-wide; S3 append-only ledger
for evaluations. No RLS path to individual student/faculty rows exists for the management role. Every
RLS-predicate column indexed.

## §7 — Comprehension-Only & Governance Alignment
Aggregate comprehension/operational only; k-floored; HITL on all outputs (D-9); scope-isolation
(D-7) enforced by RLS + token + the absence of any individual-grain capability; no behavioural
inference; ruling A (no individual faculty scoring) enforced structurally here.

## §8 — Routing & Orchestration
The Master Orchestrator (R20, planned) routes `management-intel` invocations deterministically and
carries its own token (D-3); coordination contract C12 authored in R20. MVP co-located in `tutor`
(D-6).

## §9 — BUILT vs FRESH
FRESH persona end-to-end. Substrate touchpoints (consume, not own): aggregate comprehension data
derived from P1/P2 outputs, and the ADR-P001 k-anon/aggregation-privacy policy. No Academy `BUILT`.

## §10 — Open Flags / Template Note
- **k-floor parameter:** internal management floor governed by ADR-P001/R26 — confirm it applies
  internally (default yes) and whether it equals or differs from the government-channel k. *Floor
  existence is adopted; the value is delegated, not coined here.*
- Evaluator full decision-modelling is Phase-2; DDL → R29; per-persona risk classification → R27.
- **Template note:** P4 fills the eight-field template with no ninth field; reuses the D-5 evaluator
  seam (P3/P4-class content). Two evaluator-seam personas now confirm the template and seam shapes.

## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-06-20 | Initial P4 Management Decision Intelligence spec. Aggregate-only by construction with a k-anonymity suppression floor (parameter governed by ADR-P001, not coined here) as the load-bearing re-identification control — structurally enforcing ruling A (R16) and the comprehension-only line at the management layer. No individual lane: individual drill-down routes to P5/P3, never P4. Second D-5 evaluator-seam instantiation; eight-field template holds. FRESH domain model via R21 §8 pattern. | Founder (AG) — drafted with Chief Product Architect |
