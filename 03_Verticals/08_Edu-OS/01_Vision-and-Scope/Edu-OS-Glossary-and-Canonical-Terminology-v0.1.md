---
title: "Edu OS — Glossary & Canonical Terminology"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-06-21
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [masterpod]
related:
  - "[[Edu-OS-Product-Definition-and-Vision-v0.1]]"
  - "[[Edu-OS-Scope-and-Build-Status-Map-v0.1]]"
  - "[[Edu-OS-System-Architecture-v0.1]]"
  - "[[Edu-OS-8-Layer-Mapping-v0.1]]"
  - "[[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]]"
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]"
  - "[[Edu-OS-SPEC-P001-Assessment-and-Remediation-v0.1]]"
  - "[[Edu-OS-Contract-Registry-v0.1]]"
  - "[[Edu-OS-Vault-Authoring-Protocol-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/01_Vision-and-Scope/Edu-OS-Glossary-and-Canonical-Terminology-v0.1.md
tags: [edu-os, glossary, terminology, canonical, reference]
---

# Edu OS — Glossary & Canonical Terminology

> The canonical term index for the Edu OS vault — one definition per term, each pointing to its
> owning document. A navigation and consistency aid, **not an authority**: where a definition here
> and the owning document differ, the owning document governs. Pure vault-authoring vocabularies
> (frontmatter `status`/`type` enums, the PMO `Stage` pipeline) are owned by the Authoring-Protocol
> and referenced here, not redefined.

## §1 — Purpose, Scope & Supremacy
R04 indexes the controlled domain vocabulary of Edu OS so every author, engineer, auditor, and
due-diligence reviewer reads the same terms the same way. **Scope:** product/domain terms and the
domain-facing classification tags used across the vault (`BUILT`/`FRESH`, `Coverage`, `DPDP-status`,
the intelligence-line classes). **Out of scope** (owned by [[Edu-OS-Vault-Authoring-Protocol-v0.1]],
referenced not redefined): the frontmatter `status` enum, the `type` enum, the PMO `Stage` pipeline.
**Supremacy:** each entry names its owning document; that document is authoritative — R04 is the
index, and coins nothing. Coverage `BOTH`.

## §2 — Product & Personas
- **5+1** — shorthand for the MVP's five personas plus the Master Orchestrator. → R03
- **Domain Intelligence Council** — the teacher's role in Edu OS: validating what the AI teaches and
  acting on the comprehension signals it surfaces; the human authority in teacher-in-the-loop. → R02
- **Edu OS** — a governance-first AI Operating System for Indian educational institutions: the
  institutional-intelligence layer above all operational domains, from one unified data and reasoning
  architecture. Not an LMS, ERP, or content platform. → R02
- **Governance-first** — the principle that the governance layer (L8) is the envelope every action
  passes through, not a bolt-on. → R02 / R10
- **Master Orchestrator** — the cross-persona coordination component (L7): persona registry,
  inter-persona protocol, conflict resolution, the unified institutional query layer; carries its own
  CapBAC token. → R20 / ADR-P003
- **Persona (P1–P5)** — the five institutional intelligence domains: P1 Student Learning, P2 Faculty
  Operations, P3 Institutional Compliance, P4 Management Decision, P5 Admissions & Student Lifecycle.
  A product framing, not the vault's organising axis. → R03 / R16–R20

## §3 — Architecture
- **8-Layer Architecture (MindFleet)** — the locked canonical taxonomy Edu OS instantiates: L1
  Infrastructure, L2 Data, L3 Intelligence, L4 Perception (Eyes), L5 Reasoning (Brain), L6 Execution
  (Hands), L7 Coordination, L8 Governance. Edu OS is governance-first (L8 envelope) with its centre of
  gravity at L7. → R06 (Edu OS instantiation) / canonical 8-Layer-Architecture
- **Evaluator seam** — the stable persona interface `evaluate(artifacts, ruleset) → {verdict,
  evidence[], gaps[]}`: deterministic, auditable, advisory-only; MVP-stub now, fuller scoring behind
  the same seam in Phase-2. First instantiated by P3. → ADR-P003 / R16–R19
- **Layer 7 — Coordination** — multi-agent orchestration; the Edu OS centre of gravity. FRESH
  (net-new). → R05 / ADR-P003
- **Layer 8 — Governance** — oversight, compliance, audit, access control; the always-on envelope. →
  R10 / R05
- **Persona reasoner** — a per-domain reasoning module instantiating the ADR-P003 spec-contract,
  invoked via contract C11. → R16–R20 / R24

## §4 — Authorization & Tenancy
- **CapBAC (Capability-Based Access Control)** — the agent/service token layer: scoped, verifiable
  authority for non-human actors (tutor, persona reasoners, government aggregator, Orchestrator).
  Crypto deferred Phase-2; the mint/verify seam exists now. Net-new vs the BUILT substrate. → ADR-P002
- **Capability token** — the CapBAC artifact: a TTL-bound, fail-closed token carrying explicit
  capability and exclusion claims for a service/agent. Contract C14. → ADR-P002 / R24
- **RBAC (Role-Based Access Control)** — the tenant-scoped role layer (teacher, student, guardian,
  compliance officer, management, admin). → ADR-P002
- **RLS (Row-Level Security)** — Postgres row-level security; in Edu OS the whole tenant/fiduciary/
  audit enforcement model. Guardian↔child and teacher↔student relationships fold into RLS (the scope
  layer), not a separate axis. → R22 / ADR-P002
- **SBAC (Scope-Based Access Control)** — the scope layer: tenant/department/cohort/subject-domain
  boundaries; the home of relationship-based access. → ADR-P002
- **SKBAC (Skill-Based Access Control)** — the triggerable-feature layer (what the BUILT Academy code
  mislabels "capability"). → ADR-P002
- **Tenant** — the institution; the Data-Fiduciary boundary. Teacher/student/parent are roles within
  a tenant, not separate tenants. → ADR-P002 / ADR-P001

## §5 — Data Governance & DPDP
- **Aggregate-only** — the rule that the government channel exposes only aggregate, de-identified,
  k-floored statistics — never individual records. The moat property; de-identification-gated, not
  consent-gated. → ADR-P001 / R27
- **Comprehension / Operational / Compliance** — the three permitted intelligence signal classes;
  all behavioural and predictive inference is excluded. → R03 §2
- **Consent ledger** — the append-only event store of DPDP consent grants/withdrawals, including
  guardian consent for minors. → R26 / R21
- **Data Fiduciary** — under DPDP, the entity that determines the purpose and means of processing
  personal data; in Edu OS, the institution. → ADR-P001
- **Data Processor** — under DPDP, the entity that processes on the Fiduciary's behalf; Quintuple.
  Consent flows through the institution, not Quintuple. → ADR-P001
- **DPDP-status** — the per-capability governance tag ∈ `comprehension | operational | compliance |
  aggregate-only | excluded`. → R03
- **Guardian consent** — verifiable consent by a guardian for a minor's data processing; an age-gated
  requirement absent from the BUILT substrate (FRESH). → R26
- **Intelligence line** — the locked boundary: comprehension/operational/compliance permitted;
  behavioural and predictive inference excluded (permanent for minors). → R03 §2 / R02 §4
- **k-anonymity (k-floor)** — the suppression floor that coarsens or suppresses any aggregate cell
  whose cohort falls below k, so aggregate-only resists small-n re-identification. Floor parameter
  governed single-source by ADR-P001. → ADR-P001

## §6 — Pedagogy & Learning
- **Chapter → Lesson → Module** — the learning structure; modules are short (~20-minute) units on a
  hook/concept-block/activity rhythm. → R02 / R11
- **Concept gate** — progression gates on concept mastery; a student advances on passing the assessed
  concept. → R11
- **Concept-grain remediation** — the locked remediation model: a failed assessment re-teaches and
  re-tests only the failed concept, never the whole chapter. The 95%-gate/full-chapter-restart model
  is retired. → R11 / R02 §3
- **Mastery** — concept-level demonstration of comprehension; the unit that assessment and
  remediation operate on. → R11
- **Teacher-in-the-loop** — the hard invariant that the system proposes and a human decides; no
  autonomous action on recommendations. → R02 §3 / R10

## §7 — Build & Delivery
- **BUILT / FRESH** — the build-status tags: `BUILT` = absorbed from the MindFleet Academy substrate
  and refactored; `FRESH` = net-new for Edu OS. Every requirement carries one. → R03 / R28 / R29
- **Coverage** — the per-document register tag ∈ `BUILT | FRESH | BOTH`, recording which build-status
  a document addresses. → R01 (PMO)
- **Drift** — divergence between two sources of truth (code vs spec, register vs disk, code vs
  contract). Contract drift = build fail. → R23 / R24
- **M-series (M1–M10)** — the ordered migration/reconciliation steps from the BUILT schema to the Edu
  OS target (helpers → authz → tenant-harden → consent → progress → audit → child-data →
  govt-aggregate → RLS-regen → cleanup). → R23
- **Phase 0–6** — the build roadmap stages (baseline/freeze → security spine → core domain → personas
  → RLS regen → govt surfacing → frontend). → R31
- **Refactor dispositions (KEEP / WIRE / EXTEND / REBUILD)** — the four per-element treatments of
  BUILT code in the refactor plan. → R28

## §8 — Contracts & Interfaces
- **C-series (C1–C17)** — the catalogued inter-module/inter-service contracts; C1–C10 BUILT
  (absorbed), C11–C17 FRESH (Edu OS expansion). → R24
- **Contract registry** — the authoritative index of every contract and its provider/consumer/shape/
  status; OpenAPI-first, with `openapi.yaml` as the SSOT. → R24
- **Contract-test** — the CI gate asserting code matches contract; drift = build fail. → R24
- **G-rules (G1–G3)** — the locked governance rules on the contract surface: G1 scoped-JWT per turn,
  G2 audit-before-respond (hard-stop on write failure), G3 escalation state machine. → R24
- **OpenAPI-first** — the discipline that types are generated from `openapi.yaml`, not hand-kept;
  inherited BUILT. → R24

## §9 — Cross-References
Indexes the documents it defines from (R02, R03, R05/R06, ADR-P001/P002/P003, R10, R11, R20, R21–R24,
R26–R29, R31) and defers to [[Edu-OS-Vault-Authoring-Protocol-v0.1]] for the authoring-mechanics
vocabularies. As an index it feeds navigation only — it coins no terms and holds no authority, and is
updated whenever an owning document changes a canonical term.

## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-06-21 | Initial Glossary & Canonical Terminology. Indexes the Edu OS domain vocabulary in seven groups (Product & Personas; Architecture; Authorization & Tenancy; Data Governance & DPDP; Pedagogy & Learning; Build & Delivery; Contracts & Interfaces), each term with a one-line canonical definition and owning document. Scope per Decision A: domain + domain-facing classification tags; pure authoring-mechanics vocab (status/type/Stage) deferred to the Authoring-Protocol. Reference-down with supremacy clause (owning doc governs). 8-layer entry uses canonical neutral roles (not the superseded brief framing). Closes the authoring set. Atomic register transition R04 planned→draft (Coverage BOTH, Ref set). | Founder (AG) — with Chief Product Architect |
