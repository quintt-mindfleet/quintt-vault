---
title: "Edu OS — Tenancy & Role Model (Four-Layer Authorization)"
type: vertical-adr
status: draft
version: v0.1
last_updated: 2026-06-20
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod]
related:
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]"
  - "[[Academy-Platform-Data-Model-and-RLS-v1.0]]"
  - "[[Distributor-OS-Data-Model-and-RLS-v1.0]]"
  - "[[MindFleet-Architecture-Rules-v1.0]]"
  - "[[AI-Governance-Framework-v1.0]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/03_ADR/Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1.md
tags: [edu-os, adr, tenancy, authorization, rbac, rls, role-model]
---

# Edu OS — Tenancy & Role Model (Four-Layer Authorization)

## 1. Status & Scope

**DRAFT** (v0.1). This ADR rules the Edu OS authorization architecture: the tenancy boundary, the four-layer access model, the enforcement-point separation, the target membership schema, and the strict subset built for the Tamil Nadu Education Minister demo. It inherits the fiduciary boundary locked in **A1 ([[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]])** and reshapes the Academy substrate (SPEC-DM-001) toward institution-readiness. It does **not** author migration DDL — that is A4 (schema refactor build). This ADR decides; A4 builds.

## 2. Context (established, not re-derived)

The built Academy substrate is a single `users.role` enum (`student|trainer|admin`), one user → one tenant → one role, with 44 RLS policies across 23 tables bound to flat `is_*()` helpers, and `current_tenant_id()` reading tenant from the JWT — including a `user_metadata.tenant_id` fallback that is user-writable (a latent isolation hole). There is no institution entity beyond `tenants`, no functional-permission layer, no scope hierarchy, no relationship model, and no minor/guardian path (the system is 18+-only). SPEC-DM-001's more elegant design (tenant-scoped roles, an assessor capability) is partly aspirational; the code is flatter. Edu OS requires an institution-grade authorization model that Personas 2–5 all depend on. This ADR rules that model and sequences a forward-compatible first slice for the demo.

## 3. Decision — The Four-Layer Authorization Model

Evaluated against a seven-axis access-control spectrum and deliberately narrowed to four enforced layers plus relationship-scoped RLS. Each layer answers a distinct question and is enforced at a distinct point. **The layers are not collapsed into RLS.**

**D1 — Role (RBAC): *who you are.*** Tenant-scoped positional identity. No global roles — a role grants rights only within `institution = tenant`. Confirmed roles: `student`, `faculty`, `institution-admin` (principal), `registrar`, `HOD`, `guardian`. (Completing the Role-vs-Skill split for the remaining taxonomy titles — mentor/counsellor, admissions-officer, IQAC/compliance-officer, class-rep — is a bounded follow-on noted in §9; the four-layer model itself is settled.)

**D2 — Skill (SKBAC): *what you can trigger.*** Which features/actions a role-holder may invoke, gated by `role + tenant subscription plan + compliance`. **This is the layer the built code and SPEC-DM-001 mislabel "capability"** (`is_assessor`, `assess`, `approve`, `publish-AQAR`). They are relabelled **Skills**. Skills are not positional and not row-level; they gate functional surfaces.

**D3 — Capability (CapBAC): *what an agent/service is authorised to do.*** The AGENT/SERVICE token layer — the AI tutor and the government aggregator carrying scoped, verifiable authority. **Net-new; not in current code.** Cryptographic infrastructure (OAuth2 / DIDs / macaroons) is **deferred to Phase-2**. For the demo, the tutor's Capability *is* the already-locked corpus boundary (tutor scoped to the uploaded chapter only). This is the layer at which A1's machine-level guarantees are enforced (§7).

**D4 — Scope (SBAC): *where it applies.*** The organisational reach of a grant: `tenant → department → course → section → cohort → subject-domain`. Its own dimension, distinct from Skill.

**D5 — Relationships (ReBAC, folded into RLS).** `guardian↔child` and `teacher↔student` relationship tables feed **Scope** as relationship-scoped row filters in RLS joins. **Not a separate axis** — they are how Scope resolves for guardians and teachers.

**Deferred:** Context (ABAC — exam-time / device / IP conditions) → Phase-2.

**Rejected outright:** Risk/Trust behavioural analytics and anomaly engines. This violates the locked no-behavioural-inference-on-minors line and the DPDP moat. It is not modelled. Any infra-security signal lives in the ops layer — never student-facing, never framed as "behavioural."

## 4. Enforcement Points (deliberately separated)

| Layer | Enforced at | Mechanism |
|---|---|---|
| **Role + Scope** | Database | Postgres RLS — `tenant × role × org-unit`. The existing ~44 policies collapse to ~4 stereotyped shapes; regenerate against new helpers, not 44 bespoke rewrites. |
| **Skill** | Application / API | Functional gate + subscription-plan + compliance check. Not RLS. |
| **Capability** | Service / agent boundary | Verified when the tutor or aggregator *acts* — not on user queries. |
| **Relationships** | Database | RLS joins feeding Scope (guardian/teacher row filters). |

This separation is load-bearing: collapsing Skill or Capability into RLS would both over-burden the policy layer and lose the agent-boundary guarantee A1 depends on.

## 5. Target Membership Schema (design-level; DDL is A4)

- **`memberships(id, user_id, tenant_id, role, status, created_at)`** — replaces the single `users.role` enum. One row per `(user, tenant, role)`; a user may hold ≥1 membership. Tenant is sourced here and from server-controlled `app_metadata` only — **the `user_metadata.tenant_id` fallback is closed on this surface** (carried as decided).
- **`skill_grants(id, membership_id, skill, granted_by, created_at)`** — which Skills a membership holds; enforced at app/API.
- **`org_units(id, tenant_id, type, parent_id, name)`** — the Scope hierarchy (`dept|course|section|cohort|subject_domain`), self-referential.
- **`scope_bindings(id, membership_id, org_unit_id)`** — binds a membership to its organisational reach (SBAC).
- **Relationship tables:** `guardianships(id, tenant_id, guardian_user_id, student_user_id, verified, ...)` and `teaching_assignments(id, tenant_id, teacher_user_id, org_unit_id, ...)` — feed Scope via RLS joins.
- **Helpers (regenerated):** `has_role(role, scope?)`, `has_skill(skill)`, `in_scope(org_unit)`, `is_guardian_of(student)`, `teaches(student)`. The 4 policy shapes call these.

## 6. Minister Slice (lock the target above; build only this)

A strict subset of §3–§5, forward-compatible so nothing is thrown away:
- **Roles:** `student` + `faculty` only.
- **Skills:** a handful (e.g., `take-assessment`, `view-cohort-progress`).
- **Scope:** single-tenant + single-subject (no org-unit tree built yet).
- **Capability:** the existing corpus boundary (tutor scoped to the uploaded 12th-CS chapter).
- **Not built:** the full role/skill matrix, crypto tokens, Context, Risk, the org-unit hierarchy.
- **Built:** the `memberships` seam (even with two roles), so the institution build extends rather than replaces.

## 7. Cross-Reference to A1 (Data Governance & Fiduciary)

- `tenant = institution = Data-Fiduciary boundary = the RBAC scope`. Role and Scope never cross the tenant line, which *is* the fiduciary line A1 locked.
- **CapBAC enforces A1 at the machine layer:** the government-aggregator Capability carries A1's aggregate-only constraint as scoped authority; the tutor Capability carries A1's comprehension-only / curriculum-scoped constraint. A1 rules *what is permitted*; D3 is *where that permission is verified when a service acts*.

## 8. Minor / Guardian — CONDITIONAL (pending founder input)

The model is designed here regardless (A1 makes guardian consent mandatory for Edu OS minors): the `guardianships` relationship table, a `dob`/age attribute on the student profile, verifiable-guardian-consent gating routed through the institution (A1), and a guardian **comprehension-only** read scope (guardian sees the child's progress/mastery/certificates — never signals or inference, per the locked line).

**Build timing depends on one fact — is the minister demo on REAL or SYNTHETIC student data?**
- **REAL:** TN 12th-graders are ~17 = DPDP minors. The age-gate + guardian↔child link + guardian consent are **on the critical path** for the demo — and the demo must be guardian-consent-clean, since compliance is the pitch.
- **SYNTHETIC:** the design stays as above, but the build moves to the first real institution; the demo runs on synthetic 18+/consented data.

*This section is held open until the founder answers; everything else in this ADR is complete.*

## 9. Open Questions

- **Q-A2-1:** Role-vs-Skill placement of the remaining taxonomy titles (mentor/counsellor, admissions-officer, IQAC/compliance-officer, class-rep). The four-layer model is settled; only the per-title bucketing is open.
- **Q-A2-2:** Minister demo real vs synthetic (gates §8).
- **Q-A2-3:** Next free ADR P-number — proposed P002; confirmed at authoring by listing `03_ADR`.

## 10. CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-06-20 | Initial draft. Four-layer authorization model (Role/Skill/Capability/Scope) + relationship-RLS; enforcement-point separation; target membership schema; minister slice; A1 cross-reference. §8 (minor/guardian) held conditional on real-vs-synthetic demo-data input. | Founder (AG) — drafted with Chief Product Architect |
