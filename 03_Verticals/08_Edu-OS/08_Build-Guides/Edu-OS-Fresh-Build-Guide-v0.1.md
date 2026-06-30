---
title: "Edu OS — Fresh-Build Guide"
type: vertical-kb
status: locked
version: v0.1.3
last_updated: 2026-06-30
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [masterpod]
related:
  - "[[Edu-OS-Refactor-Plan-v0.1]]"
  - "[[Edu-OS-Migration-and-Drift-Reconciliation-Plan-v0.1]]"
  - "[[Edu-OS-Consolidated-Schema-and-ERD-v0.1]]"
  - "[[Edu-OS-RLS-Policy-Design-v0.1]]"
  - "[[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]]"
  - "[[Edu-OS-Consent-and-Guardian-Authorization-v0.1]]"
  - "[[Edu-OS-Audit-Observability-and-Risk-Governance-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/08_Build-Guides/Edu-OS-Fresh-Build-Guide-v0.1.md
tags: [edu-os, build-guide, fresh-build, ddl, coverage-check, schema]
---

# Edu OS — Fresh-Build Guide

> The physical DDL for all net-new (FRESH) tables. BUILT-code disposition is R28; the migration
> sequence is R23; logical entity models are R21 (foundational) and R16–R19 (persona-domain). R29
> physicalises the FRESH entities and cross-references R23 for the M-step that builds each.
> Executable migrations are generated from R23+R28+R29 into the code repo, not duplicated here.
> **Built across three packets: (1) coverage check + conventions [this], (2) core FRESH DDL,
> (3) persona-domain FRESH DDL.**

## §1 — Scope & Placement
R29 owns the physical schema of FRESH tables only. It depends on R21 (logical model + FRESH
additions §4–§7), R16–R19 (persona-domain entities), R22 (RLS shapes), R26 (consent), R27 (audit/
governance), and R23 (migration ordering). It does not own BUILT-code disposition (R28), the
migration sequence (R23), model infra (R30), or deployment (R31).

## §2 — KEEP / FRESH Coverage Check (joint R28/R29 completeness gate)
Every target table is classified to exactly one owner; the union equals the full R21 + R16–R19
target with no gap and no overlap.

**R28-owned (existing deployed code — KEEP/WIRE/EXTEND/REBUILD):**
| Table | Disposition | Step |
|---|---|---|
| tenants, enrollments (institutional rostering — B2C `pending_payment` status void, ADR-P004 D6), assessor_certifications | KEEP | — |
| users (`.role` removed) | REBUILD/EXTEND | M2 |
| modules, lessons, assessment_items, rubrics | KEEP | — |
| progress (regrain) | REBUILD | M5 |
| certificates | KEEP (institution-issued completion record — ADR-P004 D4 fork-B; B2C product void) | — |
| sessions, escalation_queue, system_errors | KEEP | — |
| audit_log (hash-chain extension) | EXTEND | M6 |
| chunks | KEEP | — |
| gamification_events | KEEP | — |
| capstone_submissions (re-grained to the work-submission lane + teacher verify, `ai_use_disclosure` retained — ADR-P004 D7), viva_records, assessor_assignments | KEEP | — |
| placement_outcomes (assessor post-enrollment placement, C7) | KEEP | — |
| profiles (`dob` added) | EXTEND | M7 |
| ~~payments~~ | **VOID** (B2C surface; deployed code removed in CODIFY-2 — R28 §3, ADR-P004 D6) | M10 |
| command_read_log (command-plane read log, C6; distinct from audit_log C4) | WIRE | M6 |
| signals (comprehension-signal store, C8; R11 remediation depends on it) | KEEP, access-restricted; WIRE to R26 consent + **write-time behavioural-exclusion gate** | M4/M6 |

**R29-owned (FRESH net-new tables):**
| Table | Source | Packet | Step |
|---|---|---|---|
| memberships, skill_grants, org_units, scope_bindings, guardianships, teaching_assignments | R21 §4 / ADR-P002 | 2 | M2 |
| reachable_scope_mv (MV) | R21 §4 / R22 | 2 | M2 |
| consent_purposes, consent_events, guardianship_verifications | R26 / R21 §5 | 2 | M4 |
| assessment_attempts, completions | R21 C3 | 2 | M5 |
| framework_crosswalk, ai_risk_register | R27 | 2 | M6 |
| govt_release_log, dp_budget, above-RLS aggregate views | R21 §6 | 2 | M8 |
| P2: curriculum_maps, content_authoring, assessment_authoring, faculty_workload, faculty_ops_analytics_mv | R16 | 3 | — |
| P3: compliance_obligations, compliance_assessments, compliance_exceptions, regulatory_reports | R17 | 3 | — |
| P4: kpi_aggregates, decision_criteria, decision_evaluations, management_views | R18 | 3 | — |
| P5: applications, applicant_profiles, lifecycle_states, admission_decisions, eligibility_checks | R19 | 3 | — |

**Coverage assertion:** every R21 class (C1–C8) table and every R16–R19 persona table is owned by
exactly one of R28 or R29 above — no gap, no overlap. (`command_read_log`/`placement_outcomes`/
`signals` resolved to R28; R28's §3 inventory to be amended to list them — §4.)

## §3 — Standard Column & RLS Convention (all FRESH tables unless noted)
- **PK:** `id uuid PRIMARY KEY DEFAULT gen_random_uuid()`.
- **Tenant isolation:** `tenant_id uuid NOT NULL REFERENCES tenants(id)` on every tenant-scoped
  table; indexed; the base RLS predicate.
- **Timestamps:** `created_at timestamptz NOT NULL DEFAULT now()`; `updated_at timestamptz` on
  mutable tables. **Append-only ledgers** (consent_events, assessment_attempts, compliance_assessments,
  decision_evaluations) omit `updated_at`, no UPDATE/DELETE grant.
- **RLS:** enabled on every table; the R22 shape (S1/S2/S3/S4) attached per table and named in
  packets 2–3.
- **Indexing:** every RLS-predicate column and every FK column indexed (R22).
- **Naming:** snake_case; FKs `<entity>_id`.

## §4 — Core FRESH DDL
> Design-grain DDL per §3 (standard `id`/`tenant_id`/timestamps omitted; only significant schema
> shown). Executable migrations are generated into the code repo per R23 ordering. RLS shapes
> (S1–S4) per R22; the regenerated helpers (`has_role`/`in_scope`/`is_guardian_of`/`teaches`) are
> built in M1 and read the authz tables below; RLS is applied in M9.

### 4.1 Authorization (M2)
**`memberships`** (RLS S2) — a user's role within a tenant; replaces `users.role`.
`user_id uuid NOT NULL → users(id)`; `role text NOT NULL` CHECK ∈ {student,teacher,guardian,faculty,compliance,management,admin,assessor}; `org_unit_id uuid → org_units(id)` (nullable); `status text NOT NULL DEFAULT 'active'` ∈ {active,suspended}; `valid_from/valid_to timestamptz`. UNIQUE(`tenant_id`,`user_id`,`role`,`org_unit_id`); idx (`tenant_id`,`user_id`),(`org_unit_id`),(`role`). Backs `has_role()`.

**`org_units`** (RLS S1) — org hierarchy.
`name text NOT NULL`; `unit_type text NOT NULL` ∈ {dept,cohort,section,program}; `parent_id uuid → org_units(id)` (self-ref); `path ltree`. idx (`tenant_id`),(`parent_id`),GIST(`path`).

**`scope_bindings`** (RLS S4) — binds a membership to a scope (SBAC).
`membership_id uuid NOT NULL → memberships(id)`; `scope_type text NOT NULL` ∈ {tenant,org_unit,subject_domain}; `scope_ref uuid`. idx (`tenant_id`,`membership_id`),(`scope_type`,`scope_ref`). Backs `in_scope()`.

**`skill_grants`** (RLS S4) — triggerable feature/skill grants (SKBAC).
`membership_id uuid NOT NULL → memberships(id)`; `skill text NOT NULL`; `granted_by uuid → users(id)`; `status text DEFAULT 'active'`. idx (`tenant_id`,`membership_id`),(`skill`). Backs `has_skill()` (app/API-side, not RLS).

**`guardianships`** (RLS S2) — guardian↔child (ReBAC).
`guardian_user_id uuid NOT NULL → users(id)`; `child_user_id uuid NOT NULL → users(id)`; `relationship text NOT NULL` ∈ {parent,legal_guardian}; `verified boolean NOT NULL DEFAULT false`; `verified_at timestamptz`. UNIQUE(`tenant_id`,`guardian_user_id`,`child_user_id`); idx (`tenant_id`,`guardian_user_id`),(`tenant_id`,`child_user_id`),(`verified`). Backs `is_guardian_of()`.

**`teaching_assignments`** (RLS S2) — teacher↔section (ReBAC).
`teacher_user_id uuid NOT NULL → users(id)`; `org_unit_id uuid NOT NULL → org_units(id)`; `subject_domain text`; `valid_from/valid_to timestamptz`. idx (`tenant_id`,`teacher_user_id`),(`org_unit_id`). Backs `teaches()`/`in_scope()`.

**`curriculum_allocations`** (RLS S2-admin) — binds a class (`org_unit`) to the curriculum source(s) it may access; the institution's "this class gets this textbook." The school allocates curriculum; the student never does (S-42 founder vision ruling — students are institution-rostered, never self-enrolled, per S-10). Instantiates the ADR-P002 D4 `subject-domain` Scope dimension (designed, previously un-instantiated).
`org_unit_id uuid NOT NULL → org_units(id)`; `curriculum_source_id uuid NOT NULL → curriculum_sources(id)` (→ R34 §4.1); `allocated_by uuid → users(id)`; `status text NOT NULL DEFAULT 'active'` ∈ {active,suspended}; `valid_from/valid_to timestamptz`. UNIQUE(`tenant_id`,`org_unit_id`,`curriculum_source_id`); idx (`tenant_id`,`org_unit_id`),(`curriculum_source_id`). Institution-admin/registrar write (own-tenant), via an admin-scoped DEFINER seam mirroring `provision_membership` (ADR-P005 pattern). Backs the curriculum-access RLS scoping (R22 `chunks` shape — amendment #2): a `chunks` row is readable iff its source (`chunks.chapter_id → chapters.source_id`) is allocated to an `org_unit` the reader reaches via `scope_bindings` (student) or `teaching_assignments` (faculty); institution-admin reads tenant-wide.

**`reachable_scope_mv`** (MATERIALIZED VIEW) — flattened reachable scope per user for fast RLS.
Derived: `org_units`(hierarchy) ⋈ `scope_bindings` ⋈ `teaching_assignments`. Cols: `tenant_id`,`user_id`,`reachable_org_unit_id`,`scope_type`. UNIQUE idx (`tenant_id`,`user_id`,`reachable_org_unit_id`) for CONCURRENT refresh; refresh on authz change (cadence → R23/R30). Queried by `in_scope()`; access via the calling function (MV carries no RLS).

### 4.2 Consent (M4)
**`consent_purposes`** (RLS S1) — purpose catalogue + lawful basis (R26 §3, machine-readable).
`purpose_key text NOT NULL`; `description text`; `lawful_basis text NOT NULL` ∈ {consent,legal_obligation,contractual,legitimate_use}; `consent_gated boolean NOT NULL`. UNIQUE(`tenant_id`,`purpose_key`); seeded from R26 §3 per tenant.

**`consent_events`** (RLS S3 append-only) — the consent ledger (R26 §5).
`principal_user_id uuid NOT NULL → users(id)`; `guardian_user_id uuid → users(id)` (minors); `purpose_key text NOT NULL → consent_purposes`; `event_type text NOT NULL` ∈ {granted,scope_modified,withdrawn,expired,re_granted}; `scope jsonb`; `lawful_basis text`; `attestation_ref text`; `audit_ref uuid`; `occurred_at timestamptz NOT NULL DEFAULT now()`. No `updated_at`; no UPDATE/DELETE. idx (`tenant_id`,`principal_user_id`,`purpose_key`),(`event_type`),(`occurred_at`). Read: principal/guardian own + compliance. Current state via derived `consent_state_mv` (latest per principal,purpose).

**`guardianship_verifications`** (RLS S4) — attestation refs (R26 §4).
`guardianship_id uuid NOT NULL → guardianships(id)`; `verified_by_user_id uuid → users(id)`; `method text NOT NULL` ∈ {institution_attested,digilocker,aadhaar}; `attestation_ref text`; `verified_at timestamptz NOT NULL DEFAULT now()`. idx (`tenant_id`,`guardianship_id`). Sets `guardianships.verified`.

### 4.3 Audit & Governance (M6/M8)
**`framework_crosswalk`** (RLS S4) — framework→clause→control→evidence→status (R27 §4).
`framework text NOT NULL`; `clause_ref text NOT NULL`; `required_control text`; `edu_os_control_ref text`; `evidence_ref text`; `status text NOT NULL` ∈ {met,partial,gap,na}. idx (`tenant_id`,`framework`),(`status`).

**`ai_risk_register`** (RLS S4) — persona→Annex-III→tier→controls (R27 §5).
`persona text NOT NULL` ∈ {P1,P2,P3,P4,P5,orchestrator}; `annex_iii_category text`; `risk_tier text NOT NULL` ∈ {high,limited,minimal}; `controls_ref text`; `review_status text`. idx (`tenant_id`,`persona`),(`risk_tier`). Seeded from R27 §5.

**`govt_release_log`** (RLS S4, append-only) — government aggregate releases (R21 §6 / ADR-P001 L1).
`aggregate_query_ref text`; `k_anon_floor int NOT NULL`; `dp_epsilon_spent numeric`; `released_by uuid → users(id)`; `released_at timestamptz NOT NULL DEFAULT now()`. No UPDATE/DELETE. idx (`tenant_id`,`released_at`).

**`dp_budget`** (RLS S4) — differential-privacy budget (ADR-P001 DP-seam).
`scope_ref text NOT NULL`; `epsilon_total numeric NOT NULL`; `epsilon_spent numeric NOT NULL DEFAULT 0`; `period text`. UNIQUE(`tenant_id`,`scope_ref`,`period`).

**Above-RLS aggregate views** (R21 §6) — the de-identified, aggregate-only views feeding the government channel (moat Layer-1). SECURITY-restricted views that compute aggregates only (no individual rows), enforce the k-anonymity floor (suppress sub-k cells), and draw from `dp_budget`; every release writes `govt_release_log`. The sole cross-tenant aggregate-release path. Not base tables — definitions per ADR-P001.

### 4.4 Learning-State (M5)
**`assessment_items`** (baseline academy table, 0003 — NOT FRESH; pin only) — the M5 amendment adds one column: `section_ref text` (nullable; concept-tag per AR-D1; added 0039, idx `assessment_items_section_idx`). Built shape: PK `id`; `lesson_id uuid NOT NULL → lessons(id)`; `type text` CHECK ∈ {multiple-choice,code,open-response}; `question text`; `answer_schema jsonb`. No `tenant_id` column — tenant-scoped transitively via `lesson_id → lessons`. Listed here for the concept-linkage only; full DDL is baseline, not this inventory's to own.

**`assessment_attempts`** (RLS append-only; built 0039) — per-attempt ledger (R11; absent in deployed).
PK `id uuid`; `tenant_id uuid NOT NULL → tenants(id)`; `student_id uuid NOT NULL → users(id)`; `assessment_item_id uuid → assessment_items(id)` (nullable, FK ON DELETE SET NULL — attempt survives item deletion); `section_ref text NOT NULL`; `attempt_number int NOT NULL`; `score numeric`; `passed boolean`; `responses jsonb` (server-scored); `occurred_at timestamptz NOT NULL DEFAULT now()`. No UPDATE/DELETE grant. idx `(tenant_id,student_id,section_ref)`,`(occurred_at)`. Read: `student_id=current_user_id() OR is_guardian_of(student_id) OR is_trainer() OR is_admin()`, tenant-scoped.

**`concept_progress`** (RLS; built 0039–0042) — per-concept mastery cache (R13 §3).
PK `(student_id, section_ref)` — natural key, no surrogate; `tenant_id uuid NOT NULL → tenants(id)`; `student_id uuid NOT NULL → users(id)`; `section_ref text NOT NULL`; `mastered boolean NOT NULL DEFAULT false`; `cycles_used int NOT NULL DEFAULT 0`; `status text NOT NULL DEFAULT 'pending'` CHECK ∈ {pending,remediating,mastered,escalated}; `updated_at timestamptz NOT NULL DEFAULT now()`. idx `(tenant_id,status)` (struggle/escalation scan). Mutable cache (no immutability trigger); UPSERT only via the `record_assessment_outcome()` DEFINER seam — not source of truth. Read: `student_id=current_user_id() OR is_guardian_of(student_id) OR is_trainer() OR is_admin()`, tenant-scoped.

**`completions`** (RLS; built 0039) — concept/module completion (R11/R13).
PK `id uuid`; `tenant_id uuid NOT NULL → tenants(id)`; `student_id uuid NOT NULL → users(id)`; `module_id uuid → modules(id)` (nullable); `section_ref text` (nullable — concept-level sets it, module-level uses `module_id`); `completion_type text NOT NULL` CHECK ∈ {concept,module}; `mastery_state text`; `completed_at timestamptz NOT NULL DEFAULT now()`. idx `(tenant_id,student_id,module_id)`. Read: same M5 read-scope (`student_id` self OR guardian OR trainer OR admin), tenant-scoped.

## §5 — Persona-Domain FRESH DDL (P2–P5)
> Physical schema for the persona-domain entities defined at spec grain in R16–R19. Standard columns
> per §3. Locked-decision controls (ruling A, k-floor, no-applicant-scoring, human-decided,
> comprehension-only) are enforced **structurally** in the schema and noted per table.

### 5.1 Faculty Operations — P2 (R16)
**`curriculum_maps`** (RLS S1 published / S2 draft) — concept/section → curriculum-standard/outcome.
`org_unit_id uuid → org_units(id)`; `concept_ref text`; `curriculum_standard text`; `outcome_ref text`; `authored_by uuid → users(id)`; `state text` ∈ {draft,published}. idx (`tenant_id`,`org_unit_id`),(`concept_ref`).

**`content_authoring`** (RLS S2) — faculty content, draft→review→publish + versioning.
`author_user_id uuid NOT NULL → users(id)`; `content_ref text`; `state text NOT NULL` ∈ {draft,peer_review,published}; `version int NOT NULL DEFAULT 1`; `org_unit_id uuid → org_units(id)`. idx (`tenant_id`,`author_user_id`),(`state`). Published rows feed the P1 corpus.

**`assessment_authoring`** (RLS S2) — faculty items/rubrics + review.
`author_user_id uuid NOT NULL → users(id)`; `assessment_item_ref uuid → assessment_items(id)`; `rubric_ref uuid → rubrics(id)`; `state text NOT NULL` ∈ {draft,review,published}; `org_unit_id uuid → org_units(id)`. idx (`tenant_id`,`author_user_id`),(`state`).

**`faculty_workload_mv`** (MATERIALIZED VIEW) — operational workload per faculty.
Over `teaching_assignments` + authoring tables: `tenant_id`,`teacher_user_id`,`org_unit_id`,`section_count`,`content_load`,`assessment_load`. Operational/aggregate; **no faculty performance score (ruling A)**. Refresh → R23/R30.

**`faculty_ops_analytics_mv`** (MATERIALIZED VIEW) — aggregate comprehension analytics per section.
`tenant_id`,`teacher_user_id`,`org_unit_id`,`concept_mastery_distribution jsonb`,`content_coverage`,`assessment_outcome_aggregate`. **Aggregate-only, comprehension-only — no individual student behavioural data, no faculty performance evaluation (ruling A, Locked #2); k-floored where cohort-derived.**

### 5.2 Compliance — P3 (R17) — all RLS S4 (compliance/DPO)
**`compliance_obligations`** — obligations per framework.
`framework text NOT NULL`; `obligation_ref text NOT NULL`; `description text`; `crosswalk_ref text` (→ `framework_crosswalk`); `status text`. idx (`tenant_id`,`framework`).

**`compliance_assessments`** (append-only) — evaluator outputs.
`obligation_ref uuid → compliance_obligations(id)`; `verdict text` ∈ {met,partial,gap}; `evidence jsonb`; `gaps jsonb`; `evaluator_ref text`; `assessed_at timestamptz NOT NULL DEFAULT now()`. No UPDATE/DELETE. idx (`tenant_id`,`obligation_ref`),(`assessed_at`).

**`compliance_exceptions`** — flagged gaps (individual-grain, compliance-role-only).
`obligation_ref uuid → compliance_obligations(id)`; `subject_ref text`; `severity text`; `status text` ∈ {open,resolved}; `flagged_at timestamptz NOT NULL DEFAULT now()`. idx (`tenant_id`,`status`). Minimal individual disclosure for fiduciary duty (R17 §3.8).

**`regulatory_reports`** — human-filing drafts.
`framework text`; `report_type text`; `content jsonb`; `status text` ∈ {draft,filed}; `prepared_by uuid → users(id)`; `period text`. idx (`tenant_id`,`framework`,`period`).

### 5.3 Management — P4 (R18) — all RLS S4 (management); **aggregate-only**
**`kpi_aggregates`** (MATERIALIZED VIEW) — aggregate KPI cells, **k-floored**.
`tenant_id`,`metric_key`,`dimension text`,`value numeric`,`cohort_n int`,`period text`. **Cells with `cohort_n` below the ADR-P001 k-floor are suppressed/coarsened at materialisation.** Refresh → R23/R30.

**`decision_criteria`** — institutional decision parameters.
`criterion_key text NOT NULL`; `value jsonb`; `description text`. idx (`tenant_id`,`criterion_key`).

**`decision_evaluations`** (append-only) — evaluator outputs.
`decision_ref text`; `options jsonb`; `ranking jsonb`; `tradeoffs jsonb`; `evaluated_at timestamptz NOT NULL DEFAULT now()`. No UPDATE/DELETE. idx (`tenant_id`,`evaluated_at`).

**`management_views`** — aggregate dashboard definitions.
`view_key text NOT NULL`; `config jsonb`; `role_scope text`. idx (`tenant_id`,`view_key`). **No definition may resolve to individual student or faculty rows (P4 no-individual-lane).**

### 5.4 Admissions & Lifecycle — P5 (R19)
**`applicant_profiles`** (RLS S2 + consent-gating overlay) — applicant PII, **minimised, consent-gated**.
`user_id uuid → users(id)` (nullable for prospects); `display_name text`; `contact jsonb` (minimised); `dob date`; `guardian_user_id uuid → users(id)`. **Minor data behind `guardianships.verified` + active consent (R26); stated-criteria fields only (data-minimisation).** idx (`tenant_id`,`user_id`).

**`applications`** (RLS S2) — application records + workflow.
`applicant_ref uuid → applicant_profiles(id)`; `program_ref uuid → org_units(id)`; `state text NOT NULL` ∈ {submitted,under_review,decided,enrolled,withdrawn}; `submitted_at timestamptz`. idx (`tenant_id`,`state`),(`applicant_ref`).

**`lifecycle_states`** (RLS S2) — lifecycle state machine; **operational status only**.
`user_id uuid NOT NULL → users(id)`; `state text NOT NULL` ∈ {prospect,applicant,admitted,enrolled,active,completed,withdrawn,alumni}; `entered_at timestamptz NOT NULL DEFAULT now()`. **No predictive/behavioural column exists (no dropout/attrition inference — Locked #2).** idx (`tenant_id`,`user_id`),(`state`).

**`admission_decisions`** (RLS S4) — **human-authored**, audited.
`application_ref uuid → applications(id)`; `decision text NOT NULL` ∈ {admit,reject,waitlist}; `decided_by_user_id uuid NOT NULL → users(id)`; `rationale_ref text`; `audit_ref uuid`; `decided_at timestamptz NOT NULL DEFAULT now()`. **`decided_by_user_id` is always a human — no AI-authored decision by construction (R19; EU-AI-Act high-risk avoidance).** idx (`tenant_id`,`application_ref`).

**`eligibility_checks`** (RLS S2/S4) — **deterministic** criteria results, **not scores**.
`application_ref uuid → applications(id)`; `criteria_key text NOT NULL`; `criteria_met boolean NOT NULL`; `checked_at timestamptz NOT NULL DEFAULT now()`. **Boolean criteria-met only — no applicant score/ranking column exists.** idx (`tenant_id`,`application_ref`).

## §6 — Open Flags (resolve before/with packet 2)
- **`signals` write-time gate:** a Locked #2 enforcement control — write-time validation that no
  behavioural payload enters the comprehension-signal store (implemented in R28's `signals` WIRE,
  not by deprecation).
- MV refresh cadence (`reachable_scope_mv`, `faculty_ops_analytics_mv`, `kpi_aggregates`) → R23/R30.

## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v0.1.3 | 2026-06-30 | **§4.1 — `curriculum_allocations` added (Arc-2 vault #1, S-42).** FRESH authz-binding table: class (`org_unit`) → curriculum source(s) it may access — the institution's "this class gets this textbook." Executes the S-42 founder vision ruling (school allocates curriculum; the student never self-enrolls, per S-10) and instantiates the previously-un-instantiated ADR-P002 D4 `subject-domain` Scope dimension. FK → R34 `curriculum_sources`; admin-scoped DEFINER write (ADR-P005 `provision_membership` pattern). Backs the R22 `chunks` curriculum-access RLS scoping (amendment #2). Patch-bump (Authoring-Protocol §8). | Founder (AG) — with Chief Product Architect |
| v0.1.2 | 2026-06-26 | **§4.4 Learning-State (M5) — full built-reconcile to ground-truth** (STEP-0 verified vs migrations 0003/0039–0044 + live information_schema). Owed `concept_progress` + `assessment_items.section_ref` pin added (T-2.4/T-2.10 DOD-reconcile); in the same pass corrected design-grain drift the inventory carried since v0.1 — `user_id→student_id`, `concept_ref→section_ref` across all M5 entries (per the 0039 reconcile comment); `concept_progress` PK is natural `(student_id, section_ref)`, not `UNIQUE(tenant_id,user_id,concept_ref)`; `assessment_attempts`/`completions` carry surrogate PK `id`; `assessment_items` reduced to pin-only (baseline 0003, no `tenant_id`, tenant-scoped via `lesson_id`); read-scope corrected to include the `is_guardian_of` limb added by 0044 (M7). SSoT-honesty close: inventory now matches what governs, byte-for-byte. Patch-bump (Authoring-Protocol §8). | Founder (AG) — with Chief Product Architect |
| v0.1.1 | 2026-06-24 | ADR-P004 B2C-excision conformance (§2 coverage check). `payments` flipped **KEEP → VOID** (deployed B2C surface; demolished in CODIFY-2 per R28 §3, D6) — the load-bearing fix: the coverage check no longer instructs retention of a voided table. `certificates` KEEP annotated institution-issued completion record (D4 fork-B). `enrollments` KEEP annotated institutional rostering (B2C `pending_payment` void, D6). `capstone_submissions` KEEP annotated work-submission re-grain + `ai_use_disclosure` retained (D7). FRESH DDL (§3–§5) unaffected — no FRESH table carries B2C surface. R28/R29 coverage now agree post-excision. Patch-bump (Authoring-Protocol §8). | Founder (AG) — with Chief Product Architect |
| v0.1 | 2026-06-20 | Packet 3/3: persona-domain FRESH DDL (P2–P5, §5) — locked decisions enforced structurally (ruling A, k-floor, human-decided admissions, boolean-not-score eligibility, no prediction column, consent-gated minimised applicant data). Resolved R28-completeness flag cleared. R29 complete (3/3 packets). | Founder (AG) — with Chief Product Architect |
| v0.1 | 2026-06-20 | Packet 2/3: core FRESH DDL — authz (M2), consent (M4), audit/governance (M6/M8), learning-state (M5) at design grain per §3; RLS shapes + regenerated helpers cross-referenced. Flags renumbered §4→§6 (§5 reserved for persona DDL, packet 3). | Founder (AG) — with Chief Product Architect |
| v0.1 | 2026-06-20 | Initial Fresh-Build Guide, packet 1 of 3: scope, joint R28/R29 KEEP/FRESH coverage check (full target classification, no gap/overlap), standard column/RLS convention. Three previously-flagged dispositions resolved to R28 (command_read_log WIRE, placement_outcomes KEEP, signals KEEP-restricted + write-time behavioural-exclusion gate). R28 inventory-completeness amendment flagged. Core + persona DDL in packets 2–3. | Founder (AG) — drafted with Chief Product Architect |
