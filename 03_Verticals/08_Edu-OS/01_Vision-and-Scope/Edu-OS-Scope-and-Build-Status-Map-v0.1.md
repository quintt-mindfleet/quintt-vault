---
title: "Edu OS — MVP Scope & Build-Status Map"
type: vertical-kb
status: locked
version: v0.1.1
last_updated: 2026-06-24
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod]
related:
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]"
  - "[[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]]"
  - "[[Edu-OS-SPEC-P001-Assessment-and-Remediation-v0.1]]"
  - "[[edu-os-vertical-intelligence-brief-v1.0]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/01_Vision-and-Scope/Edu-OS-Scope-and-Build-Status-Map-v0.1.md
tags: [edu-os, scope, build-status, mvp, personas, dpdp]
---

# Edu OS — MVP Scope & Build-Status Map

> The bounded 5+1 MVP scope. Every capability is tagged Build-Status (BUILT / FRESH) and
> DPDP-status, and marked in/out of the MVP. This map is the spine every downstream spec
> hangs off (PMO register R03). Authoritative BUILT-detail (file-level refactor inventory)
> is deferred to the Refactor Plan (R28); this map gives capability-level status only.

## 1. Purpose & Placement

This is the scope contract for the Edu OS MVP: five personas plus the Master Orchestrator.
It inherits A1 (DPDP / comprehension-only), A2 (roles, the four-layer authorization), and
A3 (concept-level assessment). It bounds *what the MVP is*; it does not author architecture,
data model, or contracts (those are downstream tracks).

## 2. The Intelligence Line (moat-defining — Drift D1 closed)

Edu OS MVP intelligence operates on three signal classes **only**:
- **Comprehension** — concept mastery, academic performance (A1-permitted).
- **Operational** — attendance, workload, lifecycle records, document generation.
- **Compliance** — CO-PO / OBE attainment, AQAR / SSR / UGC outputs.

Government Layer-1 receives **aggregate-only** outcome statistics (A1, k-anonymity).

The MVP performs **no individual behavioural or predictive inference**: no engagement or
motivation scoring, no individual at-risk prediction, no "students who typically fail"
pattern-matching, no anomaly / risk engines, no faculty teaching-quality scoring. These are
excluded by A1 (comprehension-only) and A2 (behavioural analytics rejected outright). They
are **not reframed into the MVP** — prohibited permanently for minors, out of MVP scope for
adults. The vision brief's behavioural-intelligence language is **superseded by this line**.
This is the DPDP moat made concrete: a due-diligence reviewer can read exactly what the
system deliberately does not do.

## 3. Scope Principle

Completeness governs: all 5+1 personas are fully specified to development-ready. The MVP is
the bounded capability set in §4. Items marked Phase-2 are named, not silently dropped.

## 4. The Map

DPDP-status ∈ `comprehension | operational | compliance | aggregate-only | excluded`.
Build-status ∈ `BUILT | FRESH | BUILT+FRESH`.

### P1 — Student Learning Intelligence

| Capability | Build | DPDP | MVP |
|---|---|---|---|
| Curriculum corpus & ingest | BUILT | operational | in |
| Governed AI tutor (RAG, 5-stage governance) | BUILT (refactor → R12/A4) | comprehension | in |
| Concept-level assessment & remediation | BUILT+FRESH (R11/A3) | comprehension | in |
| Modules / learning experience / progression | BUILT | operational | in |
| Gamification / viva / capstone (work-submission) / certificate (institution-issued) | BUILT | operational | in |
| Anti-piracy / apparatus protection | BUILT | operational | in |
| Concept-struggle visibility to faculty | FRESH (A3 teacher view) | comprehension | in |
| Parent–teacher comprehension alerts | FRESH | comprehension | in |
| Student engagement / motivation scoring | — | excluded | out (never) |

*P1 reframe (ADR-P004): `capstone` is the student **work-submission** lane (project/assignment/artifact) + teacher verification, `ai_use_disclosure` retained; the `certificate` is an **institution-issued completion record** (operational/factual, institution-as-issuer) — the B2C product (paid, self-service, Quintuple-issued) is void. No B2C enrolment/payment capability exists in P1.*

### P2 — Faculty Operations Intelligence

| Capability | Build | DPDP | MVP |
|---|---|---|---|
| Attendance capture & registers | FRESH | operational | in |
| Administrative automation (report / register generation) | FRESH | operational | in |
| Faculty workload / activity tracking | FRESH | operational | in |
| Concept-struggle surfacing (from P1) | FRESH | comprehension | in |
| Faculty teaching-quality scoring | — | excluded | out (Phase-2; aggregate-only if ever) |

### P3 — Institutional Compliance Intelligence

| Capability | Build | DPDP | MVP |
|---|---|---|---|
| NEP CO-PO / OBE attainment computation | FRESH | compliance | in |
| NAAC AQAR / SSR input generation | FRESH | compliance | in |
| UGC / regulatory data submissions | FRESH | compliance | in |
| Audit-ready traceability | FRESH (A1 audit substrate) | compliance | in |

### P4 — Management Decision Intelligence

| Capability | Build | DPDP | MVP |
|---|---|---|---|
| Institutional dashboards (operational queries) | FRESH | operational | in |
| Aggregate outcome analytics (pass / placement, cohort-level) | FRESH | aggregate-only | in |
| Individual at-risk prediction / engagement clustering | — | excluded | out (never; Layer-1 is aggregate-only) |

### P5 — Admissions & Student Lifecycle

| Capability | Build | DPDP | MVP |
|---|---|---|---|
| Admissions workflow (application → enrolment) | FRESH | operational | in |
| Lifecycle records (enrol → progress → exit) | FRESH | operational | in |
| Cohort / onboarding | FRESH | operational | in |

### Master Orchestrator

| Capability | Build | DPDP | MVP |
|---|---|---|---|
| Persona registry / cross-persona coordination | FRESH | operational | in |
| Multi-mode reasoning (comprehension / aggregate-institutional / compliance) | FRESH | comprehension + aggregate + compliance | in |
| Unified institutional query layer | FRESH | operational | in |
| Cross-mode behavioural inference | — | excluded | out |

## 5. Build-Status Summary

- **P1** is substantially **BUILT** (academy-* substrate) — Edu OS work is refactor + the
  A3/A4 FRESH deltas.
- **P2, P3, P4, P5, Orchestrator** are **FRESH** — built from zero.
- Design effort therefore concentrates on the four institutional personas + Orchestrator.
  The file-level BUILT inventory and refactor scope live in R28 (Refactor Plan).

## 6. Downstream Spec Map (PMO register)

- P1 → R11 (assessment), R12 (tutor), R13 (learning/progression), R14 (gamification/viva/
  capstone), R15 (alerts).
- P2 → R16 · P3 → R17 · P4 → R18 · P5 → R19 · Orchestrator → R20.
- Cross-cutting: R07 (authz, living), R25 (data governance, locked), R21–R23 (data model),
  R24 (contracts), R26–R27 (DPDP/audit).

## 7. Open Items / Forward Refs

- **Segment:** the comprehension-only line holds for both HEI (18+) and school (minor)
  segments — no segment-differentiated behavioural tier in the MVP.

- **Phase-2 (named, deferred):** faculty teaching-quality intelligence (aggregate-only if
  ever), finer learning-objective granularity (A3 AR-Q4), ABAC context, CapBAC crypto.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1.1 | 2026-06-24 | ADR-P004 B2C-excision conformance (P1 §4): `capstone` re-grained to the student work-submission lane (D7); `certificate` reframed institution-issued completion record, B2C coupling void (D4 fork-B). P5 admissions/enrolment confirmed institutional (D8, no change). Patch-bump (Authoring-Protocol §8). | Founder (AG) — with Chief Product Architect |
| v0.1 | 2026-06-20 | Initial MVP Scope & Build-Status Map. Intelligence Line ruled comprehension/operational/compliance only — behavioural/predictive inference excluded (Drift D1 closed, brief superseded). Full 5+1 capability map tagged BUILT/FRESH + DPDP-status. P1 mostly BUILT; P2–P5 + Orchestrator FRESH. | Founder (AG) — drafted with Chief Product Architect |
