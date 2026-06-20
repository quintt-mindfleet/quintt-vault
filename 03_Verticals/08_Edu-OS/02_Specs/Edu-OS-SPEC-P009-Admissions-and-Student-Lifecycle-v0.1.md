---
title: "Edu OS — P5 Admissions & Student Lifecycle (SPEC-P009)"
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
  - "[[Edu-OS-SPEC-P003-Learning-Experience-and-Progression-v0.1]]"
  - "[[Edu-OS-SPEC-P006-Faculty-Operations-Intelligence-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/02_Specs/Edu-OS-SPEC-P009-Admissions-and-Student-Lifecycle-v0.1.md
tags: [edu-os, spec, p5, admissions, lifecycle, consent, hitl, high-risk-ai]
---

# Edu OS — P5 Admissions & Student Lifecycle (SPEC-P009)

> The admissions and student-lifecycle persona — the individual-grain counterpart to P4. Instantiates
> the locked ADR-P003 eight-field template but **deliberately omits the D-5 evaluator seam** (§5).
> FRESH. PII-heavy, consent-gated; supports admissions, never automates them; lifecycle status is
> operational fact, never behavioural prediction.

## §1 — Scope & Placement
P5 owns institutional admissions and the student lifecycle state machine (prospect → applicant →
admitted → enrolled → active → completed / withdrawn / alumni). Domain module across the five
layer-repos (R05 D1), MVP-co-located in `tutor` (D-6). Inherits comprehension-only (ADR-P001),
role/scope (ADR-P002), the C11 envelope, the guardian-consent pipeline (R26, planned), and the
eight-field template (ADR-P003 D-4). It does **not** own learning experience (P1; P5 connects to but
does not own the learning-enrollment phase), management decisioning (P4), or compliance (P3).

## §2 — Persona Definition & Boundary
P5's subject is the **individual applicant/student through their institutional lifecycle**.
- **Individual grain is legitimate here** (unlike P4), but tightly role-restricted, consent-gated,
  and audited. This is the persona where the fiduciary controls do the work that aggregation does
  for P4.
- **Supports, never automates (hard).** P5 makes no autonomous admit/reject decision and computes no
  predictive applicant score. A human admissions officer decides (Locked #3 extended to admissions).
- **vs P4:** funnel/yield metrics for management are aggregate and k-floored (routed as P4-style
  aggregate views), never individual applicant exposure to management.

## §3 — Per-Persona Spec-Contract (ADR-P003 D-4, eight fields)
**3.1 Inputs** — applications, **stated** eligibility criteria, documents, lifecycle state, and
guardian-consent records (R26) for minor applicants.

**3.2 Allowed Actions** — manage applications and lifecycle state transitions; deterministic
eligibility/completeness checks against stated criteria; workflow routing; surface facts to
admissions/lifecycle officers. Writes are audited application/lifecycle records. **No autonomous
admit/reject; no applicant scoring or ranking.**

**3.3 SBAC Scope** — admissions/lifecycle roles, tenant-scoped; individual-grain but role-restricted
and consent-gated. Not reachable by teacher/student/guardian outside their own records.

**3.4 Escalation Path** — admissions decision → human admissions officer (HITL, hard invariant);
ineligible/incomplete → officer/applicant workflow. P5 proposes facts; a human decides.

**3.5 Comprehension-Only Assertion** — operational/comprehension **facts** only. Lifecycle status is
fact (enrolled / fees pending / application under review / concept-X incomplete) and **never** a
behavioural prediction — no dropout/attrition modelling, no admissions "fit" inference (Locked #2).
Admissions evaluation is human, on stated criteria; no predictive applicant profiling exists.

**3.6 Capability-Token Binding (CapBAC)** — `lifecycle-intel` token (C14): capabilities = {read/write
application & lifecycle records within admissions scope, deterministic eligibility checks against
stated criteria}; exclusions = {predictive applicant scoring, behavioural inference, autonomous
admit/reject, cross-tenant}; consent-gated for minor-applicant data; TTL-bound, fail-closed.

**3.7 Governed-Data & Consent Surface (ADR-P001) — the heaviest in the persona set.** Admissions PII
and minor data. Guardian consent (R26) gates all processing of minor-applicant data; DPDP
data-minimisation applies (collect only what stated criteria require). Because individual grain is
the persona's nature, consent + RLS + audit are the controls, not aggregation. No record leaves the
tenant except via the separate aggregate channel.

**3.8 Output Grain** — **individual** for the admissions/lifecycle officer's operational work
(role-restricted, consent-gated); **aggregate and k-floored** for any management-facing funnel/yield
metrics (same floor discipline as P4, parameter governed by ADR-P001). Individual applicant data is
never surfaced to management.

## §4 — Persona Invocation Contract (C11 instantiation)
The `lifecycle-intel` reasoner is invoked via C11: scoped-JWT (admissions/lifecycle role) + the §3.6
token; audit-before-respond (R24 G2); deterministic routing from the Orchestrator (D-2); minor-data
paths additionally gated by guardian-consent verification (R26). Not in any per-student tutor turn
path (D-8).

## §5 — Evaluator Seam: Deliberately Not Instantiated (D-5 is P3/P4-only)
P5 does **not** instantiate the D-5 evaluator seam. An applicant evaluator/scorer is exactly the
automated decisioning that EU AI Act Annex III classifies **high-risk** (access to education /
admissions), compounded by DPDP child-profiling exposure where applicants are minors. P5 instead
performs **deterministic** eligibility/completeness checks against stated criteria and routes to a
human decision. This omission is a design assertion, not an oversight, and it confirms the evaluator
seam is P3/P4-class content rather than a universal persona feature.

## §6 — Domain Data Model (FRESH; R21 §8 extension pattern)
Spec-grain entities (DDL deferred to R29):
- `applications` — application records + workflow state.
- `applicant_profiles` — applicant PII; **consent-gated**, minimised; minor data behind guardian
  consent (R26).
- `lifecycle_states` — the student lifecycle state machine; operational status only.
- `admission_decisions` — **human-authored**, audited; no autonomous/AI-authored decision.
- `eligibility_checks` — deterministic results against stated criteria (boolean/criteria-met), not
  scores.
RLS (R22 shapes): S2 self-or-elevated + admissions-role scope; a consent-gating overlay on
minor-applicant data; S3 append-only audit; aggregate funnel views k-floored. Every RLS-predicate
column indexed.

## §7 — Comprehension-Only & Governance Alignment
HITL hard invariant (no autonomous admit/reject); no predictive applicant profiling; consent-gated
minor data; EU-AI-Act-high-risk automated decisioning avoided **by design** (no scoring seam); scope-
isolation (D-7) via RLS + token + consent. Per-persona risk classification recorded in R27 (planned).

## §8 — Routing & Orchestration
The Master Orchestrator (R20, planned) routes `lifecycle-intel` invocations deterministically and
carries its own token (D-3); coordination contract C12 authored in R20. MVP co-located in `tutor`
(D-6).

## §9 — BUILT vs FRESH
FRESH persona end-to-end. Touchpoint: the learning-onboarding enrollment state machine specified in
R13 (P1) is one *phase* of P5's broader institutional lifecycle; P5 connects to it without owning it.
No Academy `BUILT` (B2C Academy had no institutional admissions persona).

## §10 — Open Flags / Template Note
- Guardian-consent pipeline for minor applicants is MVP-required → R26 (planned).
- Admissions stated-criteria configuration (per-program eligibility rules) → R26/R29.
- EU-AI-Act-high-risk classification + per-persona risk register → R27 (planned); DDL → R29.
- **Template note:** P5 fills the eight-field template and **omits** the evaluator seam (§5),
  confirming the seam is P3/P4-class. P5 also completes the grain spectrum (individual-grain
  counterpart to P4's aggregate-only). Tier 7 personas (P2–P5) complete; only the Orchestrator (R20)
  remains.

## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-06-20 | Initial P5 Admissions & Student Lifecycle spec. Individual-grain, PII-heavy, consent-gated (guardian consent for minors, R26). Supports admissions, never automates: deliberately omits the D-5 evaluator seam to avoid EU-AI-Act Annex III high-risk automated decisioning; deterministic eligibility checks + HITL decision (Locked #3 extended to admissions). Lifecycle status is operational fact, never behavioural prediction (no dropout/attrition/fit inference). FRESH domain model via R21 §8 pattern; connects to R13 enrollment phase without owning it. | Founder (AG) — drafted with Chief Product Architect |
