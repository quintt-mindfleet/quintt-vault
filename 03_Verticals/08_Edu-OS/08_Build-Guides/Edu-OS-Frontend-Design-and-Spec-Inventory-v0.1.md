---
title: "Edu OS — Frontend Design & Spec Inventory"
type: vertical-kb
status: living
version: v0.3
last_updated: 2026-08-25
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [ctopod, masterpod]
related:
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0.1]]"
  - "[[Edu-OS-Frontend-Rebuild-Decision-and-Implementation-Plan-v0.1]]"
  - "[[Edu-OS-Curriculum-Rebuild-Decision-and-Implementation-Plan-v0.1]]"
  - "[[Edu-OS-Frontend-Experiential-Design-Invariants-v0.1]]"
  - "[[Edu-OS-SPEC-P001-Assessment-and-Remediation-v0.1]]"
  - "[[Edu-OS-SPEC-P002-Tutor-Retrieval-Corpus-v0.1]]"
  - "[[Edu-OS-SPEC-P003-Learning-Experience-and-Progression-v0.1]]"
  - "[[Edu-OS-SPEC-P005-Parent-Teacher-Alerts-v0.1]]"
  - "[[Edu-OS-SPEC-P006-Faculty-Operations-Intelligence-v0.1]]"
  - "[[Edu-OS-SPEC-P007-Institutional-Compliance-Intelligence-v0.1]]"
  - "[[Edu-OS-SPEC-P008-Management-Decision-Intelligence-v0.1]]"
  - "[[Edu-OS-SPEC-P009-Admissions-and-Student-Lifecycle-v0.1]]"
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]"
  - "[[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]]"
  - "[[Edu-OS-ADR-P004-B2C-Surface-Excision-v0.1]]"
  - "[[Edu-OS-ADR-P005-Institution-Provisioning-and-Student-Identity-v0.1]]"
  - "[[Edu-OS-R34-Curriculum-Structured-Format-and-Ingestion-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/08_Build-Guides/Edu-OS-Frontend-Design-and-Spec-Inventory-v0.1.md
tags: [edu-os, frontend, inventory, surface-map, build-status, demo-filter, stage-3, phase-6]
---

# Edu OS — Frontend Design & Spec Inventory

> THE LEDGER. The living per-surface inventory of everything the full-6-product frontend must
> render, each entry grounded in a locked vault doc, tracked against the R39 Frontend
> Experiential Design Invariants and the R33 Phase-6 plan. Build-status cells are LIVING (they
> advance as surfaces are wired/built/polished). The demo live-vs-stubbed filter (Part C) is
> applied over the complete set. Assembled from the S-46 seven-axis vault sweep (learning
> methods · persona surfaces · government channel · governance-rendered + guardian ·
> provisioning/auth · design-system/brand/B2C).

## §0 — Placement, Authority, Cadence
- **R39 is the constitution** (locked invariants); **R33 is the plan** (Phase-6 rows/sequencing,
  living, advances at phase gates); **R40 (this) is the ledger** (per-surface build-state).
- R40 does NOT re-decide R33's UI-led-tiered fork (v1.20) and does NOT weaken any R39 invariant.
- **Build-status cadence:** R40 build-status cells are updated as execution progresses (living,
  finer-grained than R33's phase-gate cadence). R33 row status still flips only at the Phase-6
  gate. Where they refer to the same surface, R40 carries the live micro-status; R33 carries the
  gate status.
- **Grain legend:** build-status ∈ `absent | shell | partial | wired | built`. `BUILT/FRESH`
  per disposition model. `demo` filled in Part C.
- **Current execution directive (2026-08-25):** the surface ledger is now executed through [[Edu-OS-Frontend-Rebuild-Decision-and-Implementation-Plan-v0.1]] and [[Edu-OS-Curriculum-Rebuild-Decision-and-Implementation-Plan-v0.1]]. The direction is a controlled presentation and route-composition rebuild inside the single `edu-os-frontend` repository, using Academy as an experience reference only, while curriculum content is rebuilt in a separate governed workstream. Existing surface rows remain the capability inventory; their statuses are not re-flipped by these pointers. Packet-0 frontend baseline and CR-0/C0 curriculum source baseline are required before their respective surfaces are reinterpreted.

## PART A — EXPERIENTIAL DESIGN INVARIANTS (reference)
The seven invariants (A1 cinematic-for-comprehension-never-engagement · A2 self-narrating ·
A3 motion-as-meaning · A4 invisible-pacing/no-timer · A5 component-contract firewall ·
A6 Emergent 400-credit discipline · A7 governance-rendered) are authored and LOCKED in R39
([[Edu-OS-Frontend-Experiential-Design-Invariants-v0.1]]). Every surface below obeys them;
Emergent is briefed against them. They are not restated here — R39 is authoritative.

## PART B — PER-SURFACE INVENTORY

### B1 — Learning Methods (the pedagogical spine of P1)
| Surface | Vault doc | Renders | Build-status | BUILT/FRESH | Hard constraint |
|---|---|---|---|---|---|
| Lesson renderer (template) | SPEC-P003 §3 | Hook×1 / [Content+Activity]×N / Closer×1 / Assessment×1; N human-authored; preset-aware, pedagogy-agnostic | shell (LessonRenderer dormant in-tree; fixed-4→variable-N rework owed) | BUILT | A3 storyboard maps to scenes |
| Soft-gate progression | SPEC-P003 §4 | reading-pace stream; action-to-advance; continue appears on min-time | partial | BUILT | A4 NO visible timer |
| Mastery-gated unlocking | SPEC-P003 §5, SPEC-P001 | module unlocks = every concept mastered; concept=section | wired (backend proven S-46) | FRESH | — |
| Binary per-concept mastery loop | SPEC-P001 AR-D1..D5 | per-concept binary; fail→re-teach→retake; cap 2; escalate | backend proven (S-46); frontend absent | FRESH | append-only ledger; re-demo via fresh student, never reset |
| Section-scoped re-teach turn | SPEC-P002 §6 | tutor re-teaches only failed concept's section; grounded+cited | backend proven live (S-46); frontend absent | FRESH | curriculum-wall (T-6.9); abstain if un-allocated |
| Style modes | SPEC-P002 §9 | standard/simple/exam-prep/eli5/conversational/quiz-me | shell (StyleModeSelector broken) | BUILT | no style on abstain |
| Abstention + citation | SPEC-P002 §3/§7 | claims cited {chapter, section_heading, source_path}; abstain=refusal | components exist, rendered nowhere | FRESH | citation serializer defect open (score=0.000) |
| Pedagogical stance (Socratic) | SPEC-P002 §7, Deep-Research | probe, withhold, diagnose, resist sycophancy (MRBench) | prompt-level (tutor) | FRESH | efficacy=mastery never engagement (A1) |
| Teacher-in-the-loop visibility | Deep-Research rec#3, SPEC-P001 AR-D5 | escalation-after-bounded-remediation VISIBLE | absent | FRESH | A7 |
| Curriculum navigation | R34 | source→unit→chapter→section→concept; provenance+cert stamped | shell (CurriculumSidebar useQuery) | BUILT+FRESH | — |

### B2 — P1 Student Learning Intelligence
| Surface | Vault doc | Renders | Build-status | BUILT/FRESH | Constraint |
|---|---|---|---|---|---|
| Dashboard | SPEC-P003 | curriculum, progress, mastery | partial (real /v1/profile, thin-null-safe S-41) | BUILT | — |
| Lesson reading | SPEC-P003 §3-4 | the templated cinematic experience (variable-N) | shell, R34-gated | BUILT | A1-A4 |
| Tutor chat | SPEC-P002 | grounded governed turn; abstain; cite; style | inline MOCK (4 msgs) — live turn (S-46) NOT wired | BUILT→rewire | LLM_ALLOW_MOCK=false |
| Mastery loop UI | SPEC-P001 | concept pills, remediation state, re-teach trigger, mastered-fraction | absent (backend proven) | FRESH | — |
| Viva / Capstone | R14, ADR-P004 D7 | capstone=work-submission + teacher verify; ai_use_disclosure retained | apiStub shells | BUILT (re-grained) | B2C cert coupling VOID |

### B3 — P2 Faculty Operations Intelligence (Teacher view)
| Surface | Vault doc | Renders | Build-status | BUILT/FRESH | Constraint |
|---|---|---|---|---|---|
| Faculty dashboard | SPEC-P006 | workload, activity, section roster | absent (no teacher route) | FRESH | no faculty performance score (ruling A) |
| Attendance & registers | SPEC-P006 §5 | attendance capture, register generation | absent | FRESH | operational-only |
| Concept-struggle view | SPEC-P006, SPEC-P005 §3 | concept-mastery roster + escalation queue | absent | FRESH | comprehension-only; teaching_assignments-scoped |
| Concept-mastery override | SPEC-P005 §3, SPEC-P001 AR-D5 | teacher marks mastered post-manual-help; audit-logged | absent | FRESH | audit-logged (Locked #3) |
| Faculty ops analytics | SPEC-P006 §5 | aggregate comprehension analytics, own sections | absent | FRESH | aggregate-only; no individual behavioural data |

### B4 — School-side institutional personas (P3 + P4 + P5)
| Surface | Vault doc | Renders | Build-status | BUILT/FRESH | Constraint |
|---|---|---|---|---|---|
| P4 Management Decision | SPEC-P008, R18 | institutional dashboards; aggregate outcome analytics; k-floored KPI cells | absent | FRESH | AGGREGATE-ONLY — an individual row on screen is a breach |
| P5 Admissions & Lifecycle | SPEC-P009, R19 | application→enrolment→progression→exit; lifecycle; cohort | absent | FRESH | individual-grain legit but consent-gated, role-restricted, audited; supports-never-automates (no predictive score) |
| P3 Compliance Intelligence | SPEC-P007, R17 | NEP CO-PO/OBE; NAAC AQAR/SSR; UGC submissions; audit-traceability | absent | FRESH | compliance-role-only; individual exposure only for exception-flags (minimal fiduciary disclosure) |
| Rostering / provisioning | ADR-P005, R33 T-6.6 | admin rosters students+faculty; roll-number identity; role assign | partial (/admin/roster real-wired S-41; useMe() role-guard live) | FRESH | provision_membership() DEFINER; cross-tenant refused BY DB; 403 first-class |

### B5 — Minister / Government view (demo headline; the aggregate channel, not a persona)
| Surface | Vault doc | Renders | Build-status | BUILT/FRESH | Constraint |
|---|---|---|---|---|---|
| Adversarial-proof presentation | ADR-P001, ADR-P002 | "database makes it impossible" — cross-tenant/cross-subject refusal, live | backend proven; frontend absent | FRESH | reads proof apparatus |
| Aggregate analytics dashboard | ADR-P001 §4.3, T-5.2 | k-floored(≥10), de-identified, DP-budgeted cross-institutional stats | backend built (2 DEFINER release fns); frontend absent | FRESH | AGGREGATE-ONLY; reads only govt_release_kpi + govt_release_faculty_ops; NO individual rows; log-on-read |

### B6 — Parent / Guardian view (governance-fenced; vault defaults OFF demo path)
| Surface | Vault doc | Renders | Build-status | BUILT/FRESH | Constraint |
|---|---|---|---|---|---|
| Guardian read-only view | SPEC-P005 §4, ADR-P002 §8 | own child's progress, mastery, certificates — nothing else | absent | FRESH | comprehension-only BY CONSTRUCTION; never signals/inference; guardianships.verified + active consent; is_guardian_of() RLS |
| Comprehension-only alerts | SPEC-P005 §5 | facts not judgments ("Concept X not mastered after N attempts") | absent | FRESH | no behavioural/predictive alert; audit-logged; separate notification consent |

Demo disposition (B6): the vault DEFAULTS the guardian-consent pipeline OFF the demo critical
path (ADR-P002 §8; synthetic data, build with first real institution) → Parent = post-demo-subset.

### B7 — Quintuple-internal view (internal ops — NOT a product-DD surface, per R39 V3)
| Surface | Vault doc | Renders | Build-status | BUILT/FRESH | Constraint |
|---|---|---|---|---|---|
| Internal ops / observability | R39 V3 | Grafana, platform health, monitoring, internal analytics | absent | FRESH | NOT in governed product DD envelope; lowest rigor; likely separate observability surface, not edu-os-frontend |

### B8 — Cross-cutting: auth, brand, design-system, B2C
| Item | Vault doc | State | Note |
|---|---|---|---|
| Auth (institution-provisioned login-only) | ADR-P004, ADR-P005, S-41 | DONE | signup/OAuth/tier-cards stripped; unknown→"contact administrator"; roll-number-as-email {rollnumber}@{school-namespace} pre-confirmed; staff real email |
| useMe() role-guard | ADR-P005 C4, S-41 | DONE | GET /v1/me → roles[] → per-role branching primitive |
| Brand hierarchy | S-38 (memory #30) | DONE | vertical→"Edu OS"; flagship/legal→"MindFleet"; emails→@quintt.co.in |
| B2C excision | ADR-P004, S-38 T-6.1 | DONE | payment/pricing/launch/onboarding/cert voided; Razorpay removed; academy/→shell/ |
| DS-001 realignment | R33 T-6.5, S-38 | DEFERRED to T-6.5 | teal→gold+purple+green; 32 academy-CSS-token files; 37 TS errors |
| Contract-freeze + typed client | R33 T-6.2, S-37 | DONE | OpenAPI frozen; contracts.ts generated (923L); incl /v1/admin/roster + /v1/me |

## PART C — DEMO LIVE-VS-STUBBED FILTER (applied over the complete set)

**Demo-critical subset (vault-ratified, ADR-P002 §6 Minister Slice):** student + faculty roles,
single-tenant, single-subject.

| Surface cluster | Demo disposition | Rationale |
|---|---|---|
| Student (P1 learning loop) | LIVE — real | the pedagogical spine; the visible teaching↔learning close (SPEC-P001 §7 demo centrepiece) |
| Moat loop made visible | LIVE — real | binary-per-concept + re-teach turn (backend proven S-46) surfaced |
| Minister — adversarial proof | LIVE — real | "database makes it impossible" demonstration |
| Minister — aggregate dashboard | LIVE — real | k-floored/de-identified reading the 2 release fns |
| School — rostering | LIVE — real | institutional tenancy proof (partial-built, S-41) |
| Teacher (P2) | TBD (AG) — Tier-1-live OR represented | founder call: full live vs honest-seam representative |
| P3 Compliance / P5 Admissions | STUBBED / post-subset | built in full-6, not demo-critical |
| Parent (guardian) | POST-DEMO | vault default (ADR-P002 §8) — off demo critical path |
| Quintuple-internal | POST-SUBSET | R39 V3 — not a product-DD surface |

**Gating dependency (recorded):** the Student lesson-content surface (R33 T-6.3) is R34-gated —
R34 corpus lock (3 defects: zero-embeds, COSINE_FLOOR calibration, OCR titles) → api
lesson-surface (FRESH) → T-6.3 wire. This dependency sits before the Student view goes fully live.

## §9 — Open Items
- **DEMO-Q1 (AG):** Teacher (P2) demo disposition — Tier-1-live or honest-seam represented.
- **R40-maintenance:** build-status cells advance as Phase-6 executes; the demo filter (Part C)
  is re-confirmed at the pre-demo checkpoint.
- **Cross-ref debt (not this doc's to fix):** R34 and R36 exist on disk but are absent from the
  PMO §4 register table — flagged for the vault-wide VMA sweep, not resolved here.

## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v0.3 | 2026-08-25 | **Scope reconciliation.** Linked the durable curriculum rebuild plan as a parallel workstream. Surface rows remain the capability inventory; frontend status changes require frontend Packet-0 evidence and curriculum-dependent surfaces additionally require CR-0/C0 source baseline and structured-content evidence. | Brain / ctopod |
| v0.2 | 2026-08-25 | Added the current frontend rebuild directive and linked the durable implementation plan. Academy is the experience reference only; EDU OS capability rows remain the inventory and are reinterpreted only through Packet-0 evidence. Curriculum redesign and deployment remain outside this ledger update. | Brain / ctopod |
| v0.1 | 2026-07-01 | Initial authoring (S-46, LIVING). The full-6-product frontend surface inventory, assembled from the seven-axis vault sweep, every entry grounded in a locked vault doc. Part A references the R39 locked invariants; Part B inventories B1 learning-methods, B2 P1 student, B3 P2 faculty, B4 P3/P4/P5 school, B5 minister/government, B6 parent/guardian, B7 quintuple-internal, B8 cross-cutting (auth/brand/DS/B2C) — each with vault-doc, renders, build-status, BUILT/FRESH, and the hard surface-grain governance constraint; Part C applies the demo live-vs-stubbed filter over the complete set (Minister-Slice subset: Student loop + moat-visible + Minister proof+dashboard + School-rostering live; Teacher TBD; P3/P5/Parent/Quintuple post-subset). Records the R34-gate dependency on T-6.3 and the R34/R36 PMO-register cross-ref debt. Companion ledger to R39. | Founder (AG) — with Chief Product Architect |
