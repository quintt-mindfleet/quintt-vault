---
title: "Edu OS — P1 Learning Experience & Progression (SPEC-P003)"
type: vertical-kb
status: locked
version: v0.1.3
last_updated: 2026-07-02
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [masterpod]
related:
  - "[[Edu-OS-SPEC-P001-Assessment-and-Remediation-v0.1]]"
  - "[[Edu-OS-SPEC-P002-Tutor-Retrieval-Corpus-v0.1]]"
  - "[[Edu-OS-Consolidated-Schema-and-ERD-v0.1]]"
  - "[[Edu-OS-Contract-Registry-v0.1]]"
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]"
  - "[[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/02_Specs/Edu-OS-SPEC-P003-Learning-Experience-and-Progression-v0.1.md
tags: [edu-os, spec, p1, learning-experience, progression, sequencing]
---

# Edu OS — P1 Learning Experience & Progression (SPEC-P003)

> The student learning journey: institutional rostering/enrollment, module/lesson rendering, the soft-gate
> progression model, time-tracking, and concept-mastery-gated unlocking. The built Academy
> learning core and lesson/module architecture are restated here tagged `BUILT`; never
> cross-referenced. The mastery model is R11; the tutor is R12; gamification/viva/capstone and
> anti-piracy are R14; schema is R21.

## §1 — Scope & Placement
R13 governs the P1 learning experience: the enrollment→active journey, lesson rendering (the
component model), soft-gate progression with time-tracking, module sequencing, and
concept-mastery-gated unlocking through to module completion. It **inherits** comprehension-only
(ADR-P001), the `student` role (ADR-P002), the formative mastery model (R11), the tutor (R12), the
`modules/lessons/progress/completions/enrollments` schema (R21), and C1 contracts. It does **not**
own: the mastery/remediation model → R11; the tutor → R12; gamification/viva/capstone/anti-piracy
→ R14; certificate issuance → R14; DDL → R21.

## §2 — Learning Journey (`BUILT` + `FRESH`)
State machine (institutional, ADR-P004 D2/D6): `rostered → enrolled → active → completed`. The
institution **rosters** the student (provisioning, not self-signup — the B2C `account`/`plan`/
`payment` states are **void**) and **enrolls** them in a program. A thin institutional profile
(name; `profiles.dob` for the age-gate) and an active `governed_record` consent are required
before `active` — consent still gates activation, but it is collected through the institutional
roster, not a student self-onboarding flow. **`FRESH`:** for under-18 students the age-gate
(`profiles.dob`) and verifiable **guardian consent** routed through the institution (R09/R26)
gate a minor reaching `active`; roles are tenant-scoped (ADR-P002).

## §3 — Lesson Rendering: Component Model (`BUILT`)
Curriculum is **content-as-data** — markdown rendered as modules → lessons → segments. A lesson follows a **fixed template with a variable body** (Option B, founder-settled): **HookBlock ×1** (mandatory, engage) → **[ContentBlock + ActivityBlock] ×N** (mandatory paired repeat — teach then apply/revise-check) → **SessionCloser ×1** (mandatory, synthesise) → **Assessment ×1** (mandatory, the study-verification gate — SPEC-P001). The system **enforces the template shape** (Hook, Closing, Assessment are mandatory-singular; ContentBlock and ActivityBlock are paired and repeat together); the block **count N is human-authored per chapter by pedagogical weight** at authoring time, **not** algorithm-computed (the textbook is a one-time upload; the lesson is authored once and served forever). The renderer is preset-aware but **pedagogy-agnostic** — the same enforcement logic applies across N and regardless of course depth. **ActivityBlocks are formative revise-checks and the comprehension probes that drive the adaptive tutor loop (SPEC-P002 §6a — the Activity-checkpoint cadence); they are never the gate.** The Assessment is the gate (SPEC-P001). This supersedes the prior fixed-four composition (one HookBlock / ContentBlock / ActivityBlock / SessionCloser); the four block *types* are unchanged built primitives — only their arrangement is now template-variable, with Assessment added as the terminal gate.

## §4 — Soft-Gate Progression (`BUILT` + `FRESH` Locked-#2 reframe)
Progression is **Option A — soft gate** (`BUILT`): content streams at reading pace, an action is
required before advancing, the continue control appears only when conditions are met, and **no
countdown timer is ever shown** — the student is engaged, not policed. Per-component minimum-time
enforcement (HookBlock 3 min; each ContentBlock derived at ~200 WPM; each ActivityBlock per segment; SessionCloser 2 min) — applied **per block instance across the template's N repeats**, not to a fixed count. Time-tracking (`time_entered/exited/spent_seconds`) posts to
`PATCH /v1/progress/{moduleId}`.

**`FRESH` (Locked #2):** time-on-task is an **operational** progress/pacing signal **only** — it
never feeds behavioural or predictive inference about a minor. The single intervention trigger is
**low concept-mastery** (→ R11 remediation), never "disengagement." The built "flag a fast-skimmer
for intervention" idea is retired as behavioural; it has no place in this model.

## §5 — Sequencing & Mastery-Gated Unlocking (`BUILT` + `FRESH`)
Modules are ordered (`order_index`); a module unlocks when the prior module is **complete**
(`BUILT` mastery-gated unlocking). **`FRESH`:** "complete" = **every concept mastered** (R11 AR-D2,
concept = section), retiring the 95% module-average gate (Locked #6). Within a module, a failed
concept runs the **re-teach-that-concept → retake-that-concept** loop (R11 + R12 §6) before the
module can complete; the whole chapter is never re-gated.

## §6 — Module Completion & Progression State
All concepts mastered → module complete → append `completions` → next module unlocks →
`progress.state` advances. All modules complete → certificate eligibility (issuance is R14/the
summative path). `progress.mastery_state_cached` is derived from `assessment_attempts` (R11), a
cache rebuildable at any time — never a source of truth.

> **As-built grain reconcile (S-43, code-as-SSoT).** The *intent* above holds verbatim in
> the build; two artifact names are reconciled to the as-built schema (R21 / platform 0004,
> 0039–0042). (a) The built `progress` table is **lesson-grain** (`PK (student_id, lesson_id)`,
> `status ∈ started|completed`) — there is no module-grain `progress.state` column; "`progress.state`
> advances" is realised as the **`completions` ledger** (the module-completion row this section
> already names) plus lesson-grain `progress` rows rolled up to the module on read. (b) The
> mastery cache is **`concept_progress`** (per-section: `mastered`, `cycles_used`, `status`), not a
> `progress.mastery_state_cached` column (which does not exist as-built); mastery is **binary per
> concept** (a module is mastered iff every concept is mastered, SPEC-P001 AR-D2) — the derived
> cache, rebuildable from `assessment_attempts`, is unchanged in spirit. No design change: the
> progression *logic* is as specified; only the two artifact names are aligned to what governs.

## §7 — Crash-Course Adaptation (`BUILT`)
Crash courses use the same component model and soft-gate mechanics with shorter modules
(fewer segments, lower total minutes) and a flat module listing; minimum times scale with segment
length. The renderer is unchanged.

## §8 — Surfaces (C1 consumption)
The frontend consumes the C1 typed client (modules nav, lesson view, progress/mastery indicators,
student dashboard, enrollment — the B2C payment surface is void, ADR-P004 D6); it never calls the tutor directly (relays through `api`
per C2). `tenant_id`/role are resolved server-side (C9), never sent by the client.

## §9 — Comprehension-Only Alignment
Every progression signal — mastery, completion, time-on-task — is **comprehension/operational**;
no behavioural or predictive inference (Locked #2). De-identified **aggregate concept-mastery** is
the natural outcomes feed to ADR-P001's aggregate-only government channel — never individual
cross-institutional records.

## §10 — BUILT vs FRESH map
| Element | BUILT | FRESH |
|---|---|---|
| Enrollment state machine | Yes | under-18 age-gate + guardian consent |
| Component model (Hook/[Content+Activity]×N/Closer + Assessment gate; template-variable, §3) | Yes | variable-N + Assessment terminal (FRESH) |
| Soft-gate progression + time-tracking | Yes | time-on-task = operational-only (Locked #2 reframe) |
| Mastery-gated unlocking | Yes | concept-level gate (R11); 95% average retired |
| Crash-course adaptation | Yes | — |
| Progression outcomes | per-module | concept-mastery; aggregate-only government feed |

## §11 — Cross-References
Depends on: R11 (mastery), R12 (tutor remediation), R21 (schema), ADR-P001/P002, C1/C9. Feeds:
R14 (gamification/viva/capstone/certificate, anti-piracy), R15 (parent–teacher alerts), R26
(guardian consent in onboarding).

## §12 — Open Flags
- Spaced-repetition scheduling (retention) is a BUILT-research candidate; if adopted it is operational, not behavioural → confirm scope in R14/Phase-2.
- Certificate issuance lives in the summative path (R14); R13 owns only eligibility signalling.

## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v0.1.3 | 2026-07-02 | **Fixed-four → fixed-template-variable-N lesson composition (patch-bump, S-50 coordinated batch).** §3: the lesson is a fixed template with a variable body — HookBlock×1 (mandatory) → [ContentBlock+ActivityBlock]×N (mandatory paired repeat) → SessionCloser×1 (mandatory) → Assessment×1 (mandatory, the gate, SPEC-P001). System enforces template shape; N is human-authored per chapter by pedagogical weight, not algorithm-computed. ActivityBlocks clarified as formative revise-checks + the comprehension probes driving the SPEC-P002 §6a adaptive loop (Activity-checkpoint cadence) — never the gate. Block *types* unchanged built primitives; only arrangement is now variable + Assessment added terminal. §4 time-enforcement reconciled to per-instance-across-N. §10 map row reconciled. Supersedes the prior fixed-four composition. Conforms to R02 v0.1.1, SPEC-P001 v0.3.3, SPEC-P002 v0.1.1. | Founder (AG) — with Chief Product Architect |
| v0.1.2 | 2026-06-30 | **§6 as-built grain reconcile (S-43, code-as-SSoT) — no design change.** The progression *logic* in §6 is unchanged; two artifact names are aligned to the as-built schema (R21 / platform 0004, 0039–0042): (a) `progress` is **lesson-grain** (`PK (student_id, lesson_id)`, `status started\|completed`) with no module-grain `progress.state` column — module completion is the `completions` ledger plus a lesson→module read-rollup; (b) the mastery cache is **`concept_progress`** (per-section binary mastery, SPEC-P001 AR-D2), not a non-existent `progress.mastery_state_cached` column. Discharges the reconcile the 0039 migration comment anticipated. Surfaced by the T-6.10 api read-path rewrite (edu-os-api 3482354) which corrected code that referenced the non-existent columns. Patch-bump (Authoring-Protocol §8). | Founder (AG) — with Chief Product Architect |
| v0.1.1 | 2026-06-24 | ADR-P004 B2C-excision conformance. §2 learning-journey state machine reframed institutional: `rostered → enrolled → active → completed` — B2C `account`/`plan`/`payment` states void (D6); the self-onboarding mechanic (profile upsert as a self-service step) reframed to institutional rostering/provisioning (D2). The `governed_record` + guardian-consent activation gate is **retained** (DPDP fiduciary spine), re-attributed to institutional collection. §8 C1 surface: `payment` removed. §1 lead reframed. Progression/mastery spine unchanged. Patch-bump (Authoring-Protocol §8). | Founder (AG) — with Chief Product Architect |
| v0.1 | 2026-06-20 | Initial P1 Learning Experience & Progression spec. BUILT: enrollment state machine, content-as-data component model (Hook/Content/Activity/Closer), soft-gate progression + per-component time-tracking, mastery-gated unlocking, crash-course adaptation, C1 surfaces. FRESH: under-18 onboarding age-gate + guardian consent; concept-level unlocking (R11) retiring the 95% average; **time-on-task reframed as operational-only (Locked #2)** with low-mastery as the sole intervention trigger; aggregate-only outcomes feed. | Founder (AG) — drafted with Chief Product Architect |
