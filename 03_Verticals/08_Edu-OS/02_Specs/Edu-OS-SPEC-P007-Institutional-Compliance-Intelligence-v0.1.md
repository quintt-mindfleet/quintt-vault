---
title: "Edu OS — P3 Institutional Compliance Intelligence (SPEC-P007)"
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
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/02_Specs/Edu-OS-SPEC-P007-Institutional-Compliance-Intelligence-v0.1.md
tags: [edu-os, spec, p3, compliance, governance, evaluator-seam, dpdp]
---

# Edu OS — P3 Institutional Compliance Intelligence (SPEC-P007)

> The institution's compliance-intelligence persona. Instantiates the locked ADR-P003 eight-field
> D-4 template (R16 §10) and is the first persona to exercise the D-5 evaluator seam (MVP-stub).
> FRESH (B2C Academy had no institutional compliance persona). Operates on the **compliance axis**
> of the locked intelligence line; the regulatory framework crosswalk is owned by R27 (planned),
> consumed here, not defined.

## §1 — Scope & Placement
P3 serves the institution's discharge of its compliance and fiduciary obligations: DPDP
compliance posture, accreditation/regulatory evidence (NAAC/UGC/AICTE/state-board), audit
readiness, and policy-governance status. Domain module across the five layer-repos (R05 D1),
MVP-co-located in `tutor` (ADR-P003 D-6). Inherits comprehension/compliance-only (ADR-P001), the
role/scope model (ADR-P002), the C11 envelope and the hash-chained audit substrate (R10/R21 §7),
and the eight-field template (ADR-P003 D-4). It does **not** own the audit/observability machinery
or the framework crosswalk (R27, planned), management decisioning (P4), or the cross-institutional
aggregate channel (ADR-P001 Layer 1).

## §2 — Persona Definition & Boundary
P3's subject is the **institution's compliance state**, not individuals.
- **vs the government aggregate channel (ADR-P001 Layer 1):** that channel is cross-institutional,
  de-identified, aggregate-only learning outcomes. P3 is the institution's *own* within-tenant
  compliance posture. P3 may prepare the institution's compliance submissions, but the aggregate
  channel's k-anon/DP machinery is separate (R27).
- **vs P4 (Management):** P3 assesses *compliance* (are we meeting obligations?); P4 assesses
  *decisions* (how should we allocate/act?). Both use the D-5 evaluator seam; their rulesets differ.
- **vs R27 (Audit, planned):** R27 owns the audit/observability substrate and the framework
  crosswalk; P3 consumes them.

## §3 — Per-Persona Spec-Contract (ADR-P003 D-4, eight fields)
**3.1 Inputs** — consent records/status (R21 `consents`), the hash-chained audit trail
(R10/R21 §7), institutional policies, accreditation evidence, and the regulatory framework
rulesets (owned by R27).

**3.2 Allowed Actions** — assess compliance posture; generate compliance reports/dashboards; flag
compliance exceptions; prepare regulatory-reporting *drafts* for human filing. Writes are
append-only compliance assessments/flags; no autonomous filing or remediation.

**3.3 SBAC Scope** — tenant-wide, restricted to authorized compliance roles (compliance
officer / DPO / admin). Not reachable by teacher/student/guardian roles.

**3.4 Escalation Path** — compliance exception → DPO/compliance officer; regulatory submission →
human filing (HITL); breach indication → human incident response. P3 proposes; a human acts.

**3.5 Comprehension-Only Assertion** — operates strictly on the **compliance axis** of the locked
intelligence line (comprehension/operational/compliance-only). Reads compliance *metadata* only —
consent status, audit completeness, policy/accreditation evidence — never substantive personal
content and never behavioural or predictive inference about minors or faculty.

**3.6 Capability-Token Binding (CapBAC)** — `compliance-intel` token (C14): capabilities = {read
compliance metadata tenant-wide, read audit chain, write compliance assessments/flags}; exclusions
= {substantive personal content, behavioural data, cross-tenant, autonomous regulatory filing};
TTL-bound, fail-closed. Distinct from the Orchestrator token (D-3).

**3.7 Governed-Data & Consent Surface (ADR-P001)** — reads consent-*status* and audit-*completeness*
at individual grain for verification, under the institution's **legal-compliance processing basis**
(DPDP permits processing necessary to meet a legal obligation). It does **not** read the substantive
personal data behind those records. Nothing leaves the tenant except via the separate aggregate
channel.

**3.8 Output Grain** — aggregate for compliance reports/dashboards; individual **only** for
compliance-exception flags surfaced to authorized compliance officers (e.g., "minor X: guardian
consent missing") — the minimal individual disclosure necessary for the institution to discharge
its fiduciary duty, and never including behavioural content.

## §4 — Persona Invocation Contract (C11 instantiation)
The `compliance-intel` reasoner is invoked via C11 (reasoner → api/Orchestrator): scoped-JWT
(compliance role) + the §3.6 token; audit-before-respond (R24 G2); deterministic routing from the
Orchestrator (D-2). Not in any per-student turn path (D-8).

## §5 — Evaluator Seam (ADR-P003 D-5, MVP-stub)
P3 is the first persona to instantiate the evaluator seam. **Seam (stable across phases):**
`evaluate(artifacts, framework_ruleset) → { verdict, evidence[], gaps[] }` — deterministic,
auditable, advisory only. **MVP-stub implementation:** rule-based presence/completeness checks —
consent-on-file for every minor, audit chain intact, required policies published, minor-data
protections present. **Phase-2 (behind the same seam):** fuller framework-conformance scoring
against NAAC/DPDP/UGC rubrics. The ruleset and its mapping to regulatory clauses (the crosswalk) are
owned by R27 (planned); P3 consumes them. HITL on every verdict (D-9).

## §6 — Domain Data Model (FRESH; R21 §8 extension pattern)
Spec-grain entities (DDL deferred to R29):
- `compliance_obligations` — the institution's obligations per framework (sourced from R27 ruleset refs).
- `compliance_assessments` — evaluator outputs; **append-only**.
- `compliance_exceptions` — flagged gaps; append-only; individual-grain flags compliance-role-only.
- `regulatory_reports` — human-filing drafts.
RLS (R22 shapes): S4 service/role-restricted (compliance roles only), tenant-wide; S3 append-only
ledger for assessments/exceptions; reads of `consents`/audit via compliance-scoped views. Every
RLS-predicate column indexed.

## §7 — Comprehension-Only & Governance Alignment
Compliance axis of the locked line; HITL on all verdicts and filings (D-9); evaluator outputs are
advisory (humans act); scope-isolation (D-7) via RLS + capability token; no behavioural inference.

## §8 — Routing & Orchestration
The Master Orchestrator (R20, planned) routes `compliance-intel` invocations deterministically and
carries its own token (D-3) distinct from P3's; coordination contract C12 authored in R20.
MVP co-located in `tutor` (D-6).

## §9 — BUILT vs FRESH
FRESH persona end-to-end. Substrate touchpoints (consume, not own): the hash-chained audit
(R10/R21 §7), `consents` (R21), and the ADR-P001 aggregate-channel boundary. No Academy `BUILT`.

## §10 — Open Flags / Template Note
- Governed-data instantiation (§3.7/§3.8): individual-grain compliance-metadata read on the
  legal-compliance basis — **adopted default; vetoable.**
- Evaluator full-conformance scoring is Phase-2; framework crosswalk + per-persona risk
  classification owned by R27 (planned); DDL → R29.
- **Template note:** P3 fills the locked eight-field template with no ninth field required —
  confirming the post-R16 lock granularity. The evaluator seam (§5) is P3/P4-class content (D-5),
  reused by P4 (R18), not a template extension.

## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-06-20 | Initial P3 Institutional Compliance Intelligence spec. Instantiates locked ADR-P003 eight-field template; first instantiation of the D-5 evaluator seam (MVP-stub: rule-based presence/completeness; Phase-2 conformance scoring behind the same seam). Compliance axis of the locked intelligence line; individual-grain compliance-metadata read on DPDP legal-compliance basis (metadata only, never substantive content). Framework crosswalk consumed from R27 (planned), not defined here. FRESH domain model via R21 §8 pattern. | Founder (AG) — drafted with Chief Product Architect |
