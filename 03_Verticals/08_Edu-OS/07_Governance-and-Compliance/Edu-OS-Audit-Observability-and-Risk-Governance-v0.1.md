---
title: "Edu OS — Audit, Observability & Risk Governance"
type: vertical-kb
status: living
version: v0.1
last_updated: 2026-06-21
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [masterpod]
related:
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]"
  - "[[Edu-OS-Governance-Architecture-v0.1]]"
  - "[[Edu-OS-Consolidated-Schema-and-ERD-v0.1]]"
  - "[[Edu-OS-Contract-Registry-v0.1]]"
  - "[[Edu-OS-SPEC-P001-Assessment-and-Remediation-v0.1]]"
  - "[[Edu-OS-SPEC-P007-Institutional-Compliance-Intelligence-v0.1]]"
  - "[[Edu-OS-SPEC-P009-Admissions-and-Student-Lifecycle-v0.1]]"
  - "[[Edu-OS-Consent-and-Guardian-Authorization-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/07_Governance-and-Compliance/Edu-OS-Audit-Observability-and-Risk-Governance-v0.1.md
tags: [edu-os, governance, audit, observability, hash-chain, framework-crosswalk, ai-risk, eu-ai-act, dpdp]
---

# Edu OS — Audit, Observability & Risk Governance

> The governance substrate: the hash-chained audit trail, the observability plane (kept distinct
> from audit), the regulatory framework crosswalk that P3 consumes, and the per-persona AI-risk
> register. Closes tier 8. The crosswalk (§4) and risk classification (§5) require compliance-expert
> sign-off (§9).

## §1 — Scope & Placement
R27 owns audit, observability, the framework crosswalk, and the AI-risk register. It inherits the
hash-chained/anchored audit invariant (R10, R21 §7), the audit/trace contracts (C4, C17) and the
audit-before-respond rule (G2) from R24, the consent event-ledger (R26), and the fiduciary model
(ADR-P001). It is consumed by P3 (R17, crosswalk + audit) and by every persona (audit-before-respond).
It does **not** own the personas or the consent mechanism (R26).

## §2 — Audit Architecture
**Tamper-evident hash chain:** each audit record includes the hash of the prior record (append-only;
any alteration breaks the chain). **Anchoring (default):** the chain head is periodically anchored to
a tamper-evident external store via RFC-3161-style trusted timestamping + WORM/immutable storage for
non-repudiation — **not** a blockchain (flagged §9). **What is audited:** access events, persona
invocations (C12 `trace_id`/`audit_ref`), human decisions and overrides (teacher override R11,
admission decisions R19), consent events (R26), and cross-tenant aggregate reads (C6).
**Audit-before-respond (G2):** the audit write precedes the response as a hard-stop (R12). The audit
trail is **itself governed** — role-restricted to compliance/DPO, and it records **action metadata,
not substantive content or behavioural inference** (minimisation).

## §3 — Observability (distinct from audit)
Operational observability — structured logs, distributed tracing (the C12 `trace_id`), metrics and
monitoring — is **mutable and retention-bounded**, for system health, and is architecturally
separate from the compliance audit (immutable, hash-chained, non-repudiable). Conflating the two is a
governance failure mode; they are kept apart by design. Observability data is minimised: no PII and
no behavioural content in logs.

## §4 — Framework Crosswalk (compliance-expert sign-off — §9)

> **BUILD-HOLD** — counsel sign-off pending (§9). This section is living for design completeness, but the crosswalk below is an architectural mapping, not legal advice. Do not build framework-conformance logic — including P3's evaluator ruleset (R17 §5) — against this section until compliance-counsel sign-off is recorded. Lock is gated on that sign-off.

Maps regulatory/accreditation framework clauses → required control → Edu OS control/evidence →
status. **MVP scope:** DPDP (binding) + NAAC (accreditation). **Extensible:** UGC, AICTE, NEP 2020,
RTE, state boards. This crosswalk is the ruleset P3's evaluator consumes (R17 §5); it is a living
artifact that compliance counsel must ratify and maintain.

## §5 — Per-Persona AI-Risk Register (EU AI Act Annex III §3 + DPDP)

> **BUILD-HOLD** — counsel sign-off pending (§9). This section is living for design completeness, but the per-persona risk classification below is an architectural mapping, not legal advice. Do not build risk-tier-dependent controls or compliance attestations against this section until compliance-counsel sign-off is recorded. Lock is gated on that sign-off.

| Persona | Annex III §3 category | Risk tier | Edu OS controls (= our locked invariants) |
|---|---|---|---|
| P1 Student Learning | 3(b) evaluating outcomes; 3(c) level placement | **High** | HITL teacher override (R11); comprehension-only, no behavioural inference; concept-level transparency/citations; audit record-keeping |
| P5 Admissions | 3(a) access/admission | **High** | No automated decisioning; deterministic eligibility + HITL (R19); no predictive scoring; audit |
| P2 Faculty Ops | — | Limited/Minimal | Operational + aggregate; no individual evaluation (ruling A) |
| P3 Compliance | — | Limited | Advisory, HITL, role-restricted |
| P4 Management | — | Minimal | Aggregate-only + k-floor; no individual decisions |
| Master Orchestrator | — | Minimal | Deterministic routing; no decisioning; never in turn path (D-8) |
**Deliberately avoided:** Annex III 3(d) proctoring/behavioural exam-monitoring — prohibited by
Locked #2, so Edu OS does not implement it. **Strategic note:** the high-risk obligations (human
oversight, record-keeping, transparency, data governance) are satisfied by invariants already locked
across the vault — compliance is designed in, not retrofitted. This is the governance-first moat's
regulatory defensibility.

## §6 — Integration
The audit hash-chains consent events (R26 §5/§8), persona invocations (C12 `audit_ref`), and human
decisions. The crosswalk (§4) feeds P3 (R17). The risk register (§5) governs per-persona controls
already specified in R11–R20. Observability (§3) carries the C12 `trace_id` for operational tracing.

## §7 — Domain Data Model (FRESH; R21 §8 extension pattern)
Spec-grain (DDL → R29):
- `audit_events` — hash-chained, append-only, periodically anchored; action metadata only.
- `framework_crosswalk` — framework → clause → control → evidence → status.
- `ai_risk_register` — persona → Annex III category → risk tier → controls.
Observability is **external infrastructure** (logs/traces/metrics, R30), not vault tables. RLS:
audit + crosswalk + risk register role-restricted to compliance/DPO (S4); audit append-only (S3);
audit rows referencing minor-data access are consent-and-role gated. Every RLS-predicate column
indexed.

## §8 — Comprehension-Only & Governance Alignment
Audit records action metadata, never behavioural inference; observability is minimised; the risk
register confirms comprehension-only + HITL as the operative compliance controls. Aggregate channel
(ADR-P001) is audited at the aggregate-read boundary, not at individual grain.

## §9 — Open Flags
- **Counsel sign-off (load-bearing):** the §4 crosswalk and §5 risk classification are my mappings,
  not legal advice; compliance counsel must ratify before authoritative — the penalty surface.
- Anchoring mechanism: RFC-3161 timestamp + WORM (default) vs blockchain.
- Audit retention period: DPDP/legal-obligation-driven (per data class, ties to R26 §6).
- DDL → R29; observability infrastructure → R30.

## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-06-20 | Initial Audit, Observability & Risk Governance spec. Hash-chained tamper-evident audit with RFC-3161/WORM anchoring (default; blockchain rejected); compliance-audit kept distinct from operational-observability; DPDP+NAAC framework crosswalk (counsel sign-off flagged) consumed by P3; per-persona EU-AI-Act Annex III + DPDP risk register showing locked invariants satisfy high-risk obligations (P1/P5 high-risk; 3d proctoring deliberately avoided). Closes tier 8. FRESH domain model via R21 §8 pattern. | Founder (AG) — drafted with Chief Product Architect |
