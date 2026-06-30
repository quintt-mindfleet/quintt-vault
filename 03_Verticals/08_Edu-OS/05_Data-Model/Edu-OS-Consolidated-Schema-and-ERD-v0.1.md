---
title: "Edu OS — Consolidated Schema & ERD"
type: vertical-kb
status: locked
version: v0.1.2
last_updated: 2026-06-30
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [ctopod, masterpod]
related:
  - "[[Edu-OS-Data-Architecture-v0.1]]"
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]"
  - "[[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]]"
  - "[[Edu-OS-System-Architecture-v0.1]]"
  - "[[Edu-OS-Governance-Architecture-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/05_Data-Model/Edu-OS-Consolidated-Schema-and-ERD-v0.1.md
tags: [edu-os, data-model, schema, erd, rls, authorization, multi-tenant]
---

# Edu OS — Consolidated Schema & ERD

> The authoritative target entity model for Edu OS: every table, its class, key columns, and
> BUILT/FRESH tag, plus the ERD. The BUILT baseline is the canonical `SPEC-DM-001` design (the
> Accepted Academy schema), restated and tagged `BUILT`; the live deployment's divergences are
> recorded in §10 and routed to R23/R28 — they are **not** reconciled here. Entity-model
> granularity only — RLS policy SQL is R22, migration DDL + drift reconciliation R23, per-persona
> (P2–P5) domain tables R16–R19.

## §1 — Purpose & Scope
R21 fixes the target schema: the BUILT 27-table substrate + the FRESH authorization tables
(ADR-P002 §5) + the cross-cutting FRESH classes (child-data, consent event-ledger, government
aggregate channel, cross-domain audit). It **defers**: RLS policy SQL → R22; migration ordering +
live-DB drift reconciliation → R23; deployed-vs-spec refactor scope → R28; P2–P5 domain tables →
R16–R19 (via the §8 extension pattern). Governing: ADR-P002 (authz), ADR-P001 (fiduciary), R09
(data plane). **Baseline ruling (this session):** canonical `SPEC-DM-001` is the BUILT target;
deployed deltas are annotated (§10), not resolved here.

## §2 — Schema Conventions (`BUILT` house pattern)
`tenant_id uuid NOT NULL` on every tenant table; tenant + role derived from `auth.uid()`, never
client-supplied; `FORCE ROW LEVEL SECURITY`; `tenant_id` indexed (first column of composite
keys); deny-by-default (no policy ⇒ no access); append-only ledgers = absence of UPDATE/DELETE
policies; no AI logic in the database; RLS enforced before any read/write. **`FRESH`:** the
user-writable `user_metadata.tenant_id` fallback in `current_tenant_id()` is **closed** — tenant
is sourced from `memberships` + server-controlled `app_metadata` only (deployed-delta → R23, §10).

## §3 — BUILT Entity Model (8 classes, 27 tables — target = SPEC-DM-001)
Notation: `table(key columns…)` — note. ⚠ marks a live-deployment divergence detailed in §10.

**C1 · Tenant & Identity** — `tenants(id, name, created_at)` · `users(id, auth_uid, email_pseudonym, created_at)` ⚠ *role enum removed → `memberships` (§4)* · `enrollments(id, tenant_id, user_id, program, status, enrolled_at)` — program ∈ foundations|practitioner|builder; status active→completed (B2C states `onboarding_complete`/`pending_payment` removed per ADR-P004 D6; `enrollments` is the institutional rostering record, not a B2C purchase flow) · `consents(id, tenant_id, user_id, consent_type, action, basis, policy_version, created_at)` — **event-log**, action ∈ grant|withdraw, append-only, current = latest per (user, consent_type); consent_type ∈ personalization|comms|governed_record ⚠ *deployed has `dpdpa_consents` boolean* · `assessor_certifications(id, tenant_id, user_id, assessor_code, status, certified_at)` — status ∈ active|suspended|revoked.

**C2 · Curriculum** — `modules(id, tenant_id, title, order_index, content_ref)` · `lessons(id, tenant_id, module_id→modules, title, order_index, content_ref)` · `assessment_items(item_id, tenant_id, chapter_id, section_ref, type, question_text, options, correct_option, canonical_answer, difficulty, bloom_level, agent_scope:'internal-exclude')` — APPARATUS; never indexed in pgvector · `rubrics(id, tenant_id, program, criteria, weights, version, status)`.

**C3 · Learning State** — `progress(id, tenant_id, user_id, module_id, state, mastery_state_cached, updated_at)` ⚠ *deployed keys (student_id, lesson_id) + mastery boolean — grain mismatch; concept-grain `state` required by R11* · `assessment_attempts(id, tenant_id, user_id, item_ref, answer, is_correct, score, attempted_at)` ⚠ *absent in deployed* · `completions(id, tenant_id, user_id, scope, completed_at)` ⚠ *absent in deployed* · `certificates(id, tenant_id, user_id, verify_code, issued_at)`. *(mastery = derived, cached on `progress.mastery_state_cached` — not a table.)*

**C4 · Tutor Runtime** — `sessions(id, tenant_id, user_id, started_at)` · `audit_log` → §7 · `escalation_queue(id, tenant_id, session_id, turn_id, abstention_reason, query_hash, state, assigned_mentor, resolution, resolved_by, created_at, resolved_at)` — state ∈ open|assigned|resolved|reopened · `system_errors(id, tenant_id?, level, message)`.

**C5 · Vector** — `chunks(id, tenant_id, file_path, chunk_index, content, embedding vector(768), agent_scope)` — UNIQUE(tenant_id, file_path, chunk_index); HNSW cosine; `agent_scope` fail-closed gate at index-build.

**C6 · Command / Engagement** — `gamification_events(id, tenant_id, pseudonym_id, points_earned, reason)` — pseudonymous, no PII · `command_read_log(id, tenant_id, user_id, accessed_table, query_executed)` · aggregation views (`metrics_*`) → §6.

**C7 · Assessor** — `capstone_submissions(id, tenant_id, student_id, rubric_id→rubrics, artifact_url, version)` · `viva_records(id, submission_id→capstone_submissions, audio_url, duration_seconds)` — IMMUTABLE · `assessor_assignments(id, tenant_id, …)` · `placement_outcomes(id, tenant_id, …)` — *(full columns → R23).*

**C8 · Student Data / Onboarding** — `profiles(id→users, tenant_id, first_name?, last_name?, dob)` — **`FRESH`: `dob`/age added** (ADR-P002 §8 age-gate) ⚠ *deployed `profiles` has no dob; orphan `student_profile` ALTER exists* · `signals(id, tenant_id, consent_id→consents, key, value)` — comprehension-only; **no behavioural inference** (Locked #2) ⚠ *deployed `consent_id`→`dpdpa_consents`* · **`payments` table VOID** (ADR-P004 D6 — B2C/Razorpay surface; target-only, never deployed → no migration; if a `payments` table exists in any environment it drops in R23 M10 cleanup)

## §4 — Authorization Tables (`FRESH` — ADR-P002 §5 instantiated)
- `memberships(id, user_id, tenant_id, role, status, created_at)` — **replaces `users.role`**; one row per (user, tenant, role); role ∈ student|faculty|institution-admin|registrar|HOD|counsellor-mentor|guardian. Tenant from here + `app_metadata` only.
- `skill_grants(id, membership_id→memberships, skill, granted_by, created_at)` — SKBAC; skill ∈ take-assessment|view-cohort-progress|manage-admissions|publish-AQAR|generate-SSR|run-OBE-attainment|class-coordination|assess|approve|publish (enforced app/API).
- `org_units(id, tenant_id, type, parent_id→org_units, name)` — Scope tree; type ∈ dept|course|section|cohort|subject_domain; self-referential.
- `scope_bindings(id, membership_id→memberships, org_unit_id→org_units)` — SBAC reach.
- `curriculum_allocations(id, tenant_id, org_unit_id→org_units, curriculum_source_id→curriculum_sources, allocated_by→users, status, …)` — **`FRESH` (S-42)**; binds a class (`org_unit`) to the curriculum source(s) it may read — the institution's curriculum allocation. Backs `can_read_source()` (R22 §5 Curriculum-Access SBAC overlay); instantiates the ADR-P002 §3 D4 `subject-domain` Scope terminus. `curriculum_source_id` → R34 §4.1 curriculum-grain. Admin-scoped DEFINER write (ADR-P005 `provision_membership` pattern); the student never self-enrolls.
- `guardianships(id, tenant_id, guardian_user_id→users, student_user_id→users, verified, …)` — ReBAC → Scope via RLS.
- `teaching_assignments(id, tenant_id, teacher_user_id→users, org_unit_id→org_units, …)` — ReBAC → Scope via RLS.
- `reachable_scope_mv` — **materialised reachable-scope set** per membership (R09 SBAC perf; denormalises `org_units` reachability). Refresh strategy → R22.
- **Helpers (regenerated):** `has_role(role, scope?)`, `has_skill(skill)`, `in_scope(org_unit)`, `is_guardian_of(student)`, `teaches(student)` — the ~4 stereotyped RLS shapes call these. Capability (CapBAC: tutor, govt-aggregator) is a service-boundary token, not a table — crypto deferred Phase-2 (ADR-P002 D3).

## §5 — Child-Data & Consent (`FRESH`)
The `consents` event-ledger carries guardian-consent types and verifiable-consent fields
(`verified`, `verifier`, `method`); `profiles.dob` drives the <18 age-gate (DPDPA "child");
`guardianships.verified` gates all child-data processing; the guardian read scope is
**comprehension-only** (progress/mastery/certificates — never `signals` or any inference, Locked
#2). Child rows are separated from adult records (data class). Consent flow / verifiable
parental consent / withdrawal → R26.

## §6 — Government Aggregate Channel (`FRESH` — moat)
Aggregation views sit **above** RLS (extending the BUILT `metrics_*` + `quintuple_command_ro`),
returning **aggregate statistics only — never individual records** (ADR-P001), under the
`govt-aggregator` CapBAC token. A `govt_release_log` + **release-budget tracker** carries the
DP-seam (ε-budget, min-cell suppression) on top of k-anonymity — designed now, implemented
Phase-2 (ADR-P001 v1.0.1). Every invocation logged.

## §7 — Audit Substrate (`FRESH` synthesis)
`audit_log(seq_id, tenant_id, actor, action, payload jsonb, {session_id, turn_id, query_hash, retrieved_chunk_ids, similarity_scores, decision, abstention_reason}?, hash_prev, hash_self, anchor_ref, timestamp)` — **append-only / IMMUTABLE**, write-before-act. Unifies the deployed
generic form (`action`, `payload`) with the canonical tutor-turn fields and adds R10's
**hash-chain + anchor** columns. Cross-domain (every persona writes here). Detail → R10/R27.

## §8 — ERD & Persona-Extension Pattern
Spine: `users` ← `memberships` ← (`skill_grants`, `scope_bindings`); `org_units` self-referential;
`guardianships`/`teaching_assignments` edge `users`↔`users`/`org_units` and resolve Scope in RLS
joins; all tenant tables FK `tenant_id`→`tenants` and carry RLS. **Persona extension (deferred):**
P2–P5 add domain tables in their own specs (R16–R19) against this foundation — each new table
carries `tenant_id`, an RLS class (§9), and a BUILT/FRESH tag; no persona table may introduce a
behavioural-inference column (Locked #2).

## §9 — RLS Class Map
8 BUILT classes — TENANT-READ, STUDENT-SELF, APPEND-ONLY LEDGER, APPARATUS, VECTOR, COMMAND,
ASSESSOR, ESCALATION — plus `FRESH` classes **AUTHZ-MEMBERSHIP**, **CHILD-DATA**,
**GOVT-AGGREGATE**. All collapse to ~4 stereotyped policy shapes calling the §4 helpers (not
bespoke per-table policies). Policy SQL → R22.

## §10 — Deployed-Delta Register (→ R23 migrate / R28 refactor scope)
| Target (this doc) | Deployed (`01_platform.md`) | Reconciliation |
|---|---|---|
| `consents` event-log | `dpdpa_consents` boolean | R23 migrate to event-log |
| `users` (no role) + `memberships` | `users.role` enum (student\|trainer\|admin) | R23 role→memberships; R28 scope |
| `current_tenant_id()` app_metadata-only | reads `user_metadata` fallback — **isolation hole** | R23 close fallback (security-critical) |
| `progress` module/concept-grain + `state` | lesson-grain + `mastery boolean` | R23 grain reconcile |
| `audit_log` generic + turn + hash-chain | `action` + `payload` only | R23 extend |
| `assessment_attempts`, `completions` | absent | R23 build |
| ~4 RLS shapes + new helpers | 44 bespoke policies / flat `is_*()` across 23 tables | R22 regenerate; R23 |
| `profiles.dob`; no orphan | no `dob`; orphan `student_profile` ALTER | R23 add dob; resolve orphan |
| authz tables (§4) | none built | R23 build (FRESH) |

> **ADR-P004 conformance (not deployed-delta):** the `payments` table is VOID (removed from §3 C8) and `enrollments.status` drops its B2C states (`onboarding_complete`/`pending_payment`) — both per ADR-P004 D6. These are target-model changes, not deployed-vs-target divergences; the orphan `student_profile` row above is resolved as void B2C dead code in R23 M10 (thin `profiles` is canonical).

## §11 — BUILT vs FRESH map
| Element | BUILT | FRESH |
|---|---|---|
| 8 classes / 27-table substrate | Yes (canonical SPEC-DM-001) | concept-grain progress; dob |
| House RLS conventions | Yes | user_metadata fallback closed |
| Consent | event-log (canonical) | guardian types + verifiable fields |
| Authz (role/skill/scope/relationship) | flat role enum | memberships/skill_grants/org_units/scope_bindings/guardianships/teaching_assignments + reachable_scope_mv |
| Audit | append-only immutable | cross-domain + hash-chain/anchor |
| Command read-lane | Yes | government aggregate views + DP-budget |
| Child-data plane | — | Yes (MVP-required) |

## §12 — Cross-References
Depends on: R09 (data plane), ADR-P002 (authz), ADR-P001 (fiduciary), R10 (audit). Feeds: R22
(RLS policy), R23 (migration + drift), R28 (refactor scope), R11 (concept-grain progress), R26
(consent flow), R16–R19 (persona domain tables via §8).

## §13 — Open Flags
- `reachable_scope_mv` refresh strategy → R22.
- Orphan `student_profile` migration is **void B2C dead code** (ADR-P004 D2/D6): R23 M10 drops the orphan ALTER; thin `profiles` (C8) is canonical. No `student_profile`↔`profiles` data migration — the orphan targets a table that does not exist in target.
- Full column-level DDL for the assessor set (`assessor_assignments`, `placement_outcomes`) and per-table constraints → R23.

## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v0.1.2 | 2026-06-30 | **§4 — `curriculum_allocations` registered (Arc-2 vault #5, S-42).** Added the FRESH authz-binding table to the Authorization inventory (after `scope_bindings`): class (`org_unit`) → `curriculum_source` it may read, backing R22's Curriculum-Access SBAC overlay (`can_read_source()`, R22 §5) and instantiating the ADR-P002 §3 D4 `subject-domain` Scope terminus; FK → R34 §4.1. Closes the Arc-2 cross-doc set (R29 / R22 / ADR-P002 / R34 / R21). Schema-inventory registration only — no DDL authored here (R23 owns migrations); R21 annotate-don't-resolve invariant preserved. NB: C2 still lacks the R34 curriculum-grain tables (`curriculum_sources`/`chapters`/`sections`) — a pre-existing R21↔R34 gap, out of Arc-2 scope, flagged for separate reconciliation. Patch-bump (Authoring-Protocol §8). | Founder (AG) — with Chief Product Architect |
| v0.1.1 | 2026-06-24 | ADR-P004 B2C-surface excision (D6). Removed the `payments` table from §3 C8 (B2C/Razorpay; target-only, never deployed). Stripped the B2C states `onboarding_complete`/`pending_payment` from `enrollments.status` — the table is the institutional rostering record. §10/§13: the orphan `student_profile` ALTER reclassified as void B2C dead code (R23 M10 drops it; thin `profiles` canonical) — not a naming reconciliation. `certificates` (C3) and `capstone_submissions` (C7) retained (D4 fork-B / D7). Patch-bump (locked-doc, Authoring-Protocol §8); R21's annotate-don't-resolve invariant preserved — divergence resolution stays in R23. | Founder (AG) — with Chief Product Architect |
| v0.1 | 2026-06-20 | Initial Edu OS consolidated target schema. BUILT 27-table / 8-class substrate restated from canonical SPEC-DM-001 (baseline ruling); FRESH authorization tables instantiated from ADR-P002 §5 (memberships/skill_grants/org_units/scope_bindings/guardianships/teaching_assignments + reachable_scope_mv + regenerated helpers); FRESH child-data + consent event-ledger, government aggregate channel + DP-budget, cross-domain hash-chained audit; RLS class map (8 BUILT + 3 FRESH → ~4 shapes); deployed-delta register routed to R23/R28; persona-extension pattern defers P2–P5 tables to R16–R19. | Founder (AG) — drafted with Chief Product Architect |
