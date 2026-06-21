---
title: "Edu OS — P2 Faculty Operations Intelligence (SPEC-P006)"
type: vertical-kb
status: locked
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
  - "[[Edu-OS-SPEC-P005-Parent-Teacher-Alerts-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/02_Specs/Edu-OS-SPEC-P006-Faculty-Operations-Intelligence-v0.1.md
tags: [edu-os, spec, p2, faculty-operations, persona, comprehension-only]
---

# Edu OS — P2 Faculty Operations Intelligence (SPEC-P006)

> The first tier-7 persona, and the **reference instantiation** of the ADR-P003 D-4
> per-persona spec-contract template. R17–R19 inherit this shape. Persona is FRESH
> (B2C Academy had no faculty-operations persona). Where this spec instantiates more than
> D-4's five fields, those additions (§3.6–§3.8) are flagged as proposed D-4 extensions
> that must be reconciled into ADR-P003 before that ADR is locked.

## §1 — Scope & Placement
P2 is the operational-intelligence persona serving faculty **as operators** of the
institution's teaching: curriculum/content operations, assessment authoring, workload, and
aggregate operational analytics over their own sections. Lives as a domain module across the
five inherited layer-repos (R05 D1), MVP-co-located in `tutor` (ADR-P003 D-6). It inherits
comprehension-only (ADR-P001), role/scope (ADR-P002), the C11 envelope (R24), and the R21/R22
data foundation. It does **not** own student learning intelligence (P1), the student→teacher
alert surface (R15), compliance (P3), or management decisioning (P4).

## §2 — Persona Definition & Boundary
P2's subject is the **faculty member's own operational work**, not the evaluation of that
faculty member and not individual student surveillance.
- **Boundary vs R15 (P1):** R15 is a P1 *output* — student→teacher learning alerts + the
  concept-escalation queue. P2 *consumes* that queue as an operational input but owns the
  faculty-operations domain (content, assessment, workload). No ownership overlap.
- **Faculty-effectiveness ruling (adopted: A):** P2 produces operational facts + aggregate
  comprehension only. It does **not** compute an individual faculty-performance score or any
  behavioural evaluation of faculty. Rationale: faculty are users, not subjects; behavioural
  scoring is an adoption and trust liability at the buyer-influencer layer, and is the
  consistent extension of the comprehension-only ethos to adults.
  > *If ruling B is adopted, §3.5 and §3.8 admit a consent-gated, management-routed,
  > outcome-aggregated faculty-effectiveness view; individual behavioural inference stays
  > prohibited under either ruling.*

## §3 — Per-Persona Spec-Contract (ADR-P003 D-4 instantiation)
*Fields 3.1–3.5 are D-4 as defined; 3.6–3.8 are proposed D-4 extensions (see §9).*

**3.1 Inputs** — faculty identity + role/scope (ADR-P002); the curriculum/content corpus
(authored + published); the assessment/rubric substrate (R11/R14); the R15 concept-escalation
queue (read); aggregate, de-identified student-outcome data for the faculty's own sections.

**3.2 Allowed Actions** — author/curate curriculum & content (draft→review→publish workflow);
author assessment items & rubrics (feeding R11/R14); manage own workload artifacts; read
aggregate operational analytics for own sections. All write actions scoped to authorship +
`org_unit`; all append an audit record.

**3.3 SBAC Scope** — `teaching_assignments → org_unit` (and subject-domain where bound);
deny-by-default; no cross-tenant; no reach into another faculty's authoring scope except
published/shared curriculum (tenant-read).

**3.4 Escalation Path** — content-publish beyond authority → org-unit lead; capacity/resource
constraint → P4 (Management) via Orchestrator; compliance flag on content → P3 (Compliance).
Human-in-the-loop preserved (ADR-P003 D-9); the persona proposes, a human authorises.

**3.5 Comprehension-Only Assertion** — P2 emits operational facts and aggregate comprehension
signals only. No behavioural or predictive inference about **students** (Locked #2) **or
faculty** (ruling A). No `signals`/time-on-task exposure; no inference column exists to surface.

**3.6 Capability-Token Binding (CapBAC) — [proposed D-4 extension]** — the P2 reasoner carries
a `faculty-ops` capability token (C14), capabilities = {read faculty-scoped operational data,
write content/assessment drafts in author scope, read aggregate analytics}; explicitly NOT
{individual student behavioural data, cross-tenant read, faculty-performance evaluation}.
TTL-bound, fail-closed.

**3.7 Governed-Data & Consent Surface (ADR-P001) — [proposed D-4 extension]** — governed
records touched: faculty operational PII (basis: institutional-employment); student-outcome
data **as de-identified within-tenant aggregate only** (no individual-student consent surface,
because no individual student record is exposed to P2). No record leaves the tenant; the
cross-institutional aggregate channel (ADR-P001) is separate and untouched here.

**3.8 Output Grain — [proposed D-4 extension]** — **MIXED:** individual at the faculty's own
operational artifacts (their content, assessments, workload); **aggregate-only** for any
student-outcome analytics — never individual student behavioural data. *(Ruling B would add a
consent-gated, aggregate, management-routed faculty-effectiveness output; still no individual
behavioural inference.)*

## §4 — Persona Invocation Contract (C11 instantiation)
P2's reasoner is invoked through the C11 envelope (persona reasoner → api/Orchestrator):
scoped-JWT (faculty role) + the §3.6 capability token; deterministic routing from the
Orchestrator (ADR-P003 D-2); audit-before-respond (R24 G2). P2 is **not** in any per-student
turn path (D-8 applies to the tutor; P2 is faculty-facing). Co-located in `tutor` for MVP (D-6).

## §5 — Domain Data Model (FRESH; R21 §8 extension pattern)
Defined at spec grain (entities + RLS shape); DDL deferred to R29.
- `curriculum_maps` — concept/section → curriculum-standard/outcome mapping; scoped org_unit/
  subject-domain; tenant-read for published, S2 for drafts.
- `content_authoring` + `content_revisions` — faculty-authored content with draft→peer-review→
  published states; published rows feed the P1 content corpus; S2 (author + elevated).
- `assessment_authoring` — faculty-authored items/rubrics + review workflow; feeds R11/R14; S2.
- `faculty_workload` — materialised operational view over `teaching_assignments` + authoring
  tables (sections/content/assessment load); aggregate/operational; no performance score.
- `faculty_ops_analytics_mv` — materialised **aggregate** comprehension analytics for the
  faculty's own sections (concept-mastery distribution, content coverage, assessment-outcome
  aggregates); aggregate-only; comprehension-only; refreshed on a defined cadence.
RLS overlays reuse R22 shapes: S1 (tenant-read published curriculum), S2 (self-or-elevated
authoring), S3 (append-only authoring/audit ledger). Every RLS-predicate column indexed.

## §6 — Comprehension-Only & Governance Alignment
No behavioural/predictive inference on students (Locked #2) or faculty (ruling A); HITL on all
consequential actions (D-9); scope-isolation invariant (D-7) enforced via RLS + capability
token. The evaluator seam (D-5) is **N/A** to P2 (it applies to P3/P4); noted for template
completeness.

## §7 — Routing & Orchestration
The Master Orchestrator (R20 / C12) routes faculty-ops invocations deterministically; the
Orchestrator carries its own CapBAC token (D-3) distinct from P2's. C12 body is authored in R20.

## §8 — BUILT vs FRESH
FRESH persona end-to-end. Touchpoints (read/consume, not own): R15 escalation queue, R14
assessor coordination, the P1 content/assessment substrate. No Academy `BUILT` inventory.

## §9 — Open Flags
- **D-4 template extension (load-bearing):** §3.6–§3.8 (capability-token binding, governed-data
  surface, output grain) are proposed additions to ADR-P003 D-4. Reconcile into ADR-P003
  (D-4: 5→8 fields) **before** locking that ADR; R17–R19 then inherit the 8-field template.
- Faculty-effectiveness ruling: **A** adopted; B-delta localised to §2/§3.5/§3.8.
- Exact DDL for §5 entities → R29; analytics-MV refresh cadence → R23/R30.

## §10 — Template Note
This spec is the reference instantiation of ADR-P003 D-4 (as extended in §9). R17 (P3), R18
(P4), R19 (P5) follow this section structure; R20 (Orchestrator) is the coordinating variant.

## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-06-20 | Initial P2 Faculty Operations Intelligence spec; first tier-7 persona and reference instantiation of ADR-P003 D-4. Adopts faculty-effectiveness ruling A (operational + aggregate, no individual faculty performance scoring). Surfaces three proposed D-4 extensions (capability-token binding, governed-data surface, output grain) for reconciliation before ADR-P003 lock. FRESH domain model via R21 §8 extension pattern. | Founder (AG) — drafted with Chief Product Architect |
