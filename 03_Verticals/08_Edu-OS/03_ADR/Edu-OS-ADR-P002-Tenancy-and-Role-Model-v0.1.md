---
title: "Edu OS — Tenancy & Role Model (Four-Layer Authorization)"
type: vertical-adr
status: locked
version: v0.5
last_updated: 2026-07-06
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

**LIVING** (v0.3). This ADR rules the Edu OS authorization architecture: the tenancy boundary, the four-layer access model, the enforcement-point separation, the target membership schema, and the strict subset built for the Tamil Nadu Education Minister demo. It inherits the fiduciary boundary locked in **A1 ([[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]])** and reshapes the Academy substrate (SPEC-DM-001) toward institution-readiness. It does **not** author migration DDL — that is A4 (schema refactor build). This ADR decides; A4 builds.

## 2. Context (established, not re-derived)

The built Academy substrate is a single `users.role` enum (`student|trainer|admin`), one user → one tenant → one role, with 44 RLS policies across 23 tables bound to flat `is_*()` helpers, and `current_tenant_id()` reading tenant from the JWT — including a `user_metadata.tenant_id` fallback that is user-writable (a latent isolation hole). There is no institution entity beyond `tenants`, no functional-permission layer, no scope hierarchy, no relationship model, and no minor/guardian path (the system is 18+-only). SPEC-DM-001's more elegant design (tenant-scoped roles, an assessor capability) is partly aspirational; the code is flatter. Edu OS requires an institution-grade authorization model that Personas 2–5 all depend on. This ADR rules that model and sequences a forward-compatible first slice for the demo.

## 3. Decision — The Four-Layer Authorization Model

Evaluated against a seven-axis access-control spectrum and deliberately narrowed to four enforced layers plus relationship-scoped RLS. Each layer answers a distinct question and is enforced at a distinct point. **The layers are not collapsed into RLS.**

**D1 — Role (RBAC): *who you are.*** Tenant-scoped positional identity. No global roles — a role grants rights only within `institution = tenant`. Roles: `student`, `faculty`, `institution-admin` (principal), `registrar`, `HOD`, `counsellor/mentor`, `guardian`. Counsellor/mentor added per Q-A2-1: a dedicated counsellor is a standalone non-teaching identity, while a faculty member acting as mentor is `faculty` + a `mentor↔student` relationship, not a new role. All other administrative titles resolve to Skills on an existing role (D2).

**D2 — Skill (SKBAC): *what you can trigger.*** Which features/actions a role-holder may invoke, gated by `role + tenant subscription plan + compliance`. **This is the layer the built code and SPEC-DM-001 mislabel "capability"** (`is_assessor`, `assess`, `approve`, `publish-AQAR`). They are relabelled **Skills**. Skills are not positional and not row-level; they gate functional surfaces. Per Q-A2-1, these administrative titles are Skills on an existing role, not base roles: `manage-admissions` (admissions-officer → registrar/institution-admin); the compliance bundle `publish-AQAR | generate-SSR | run-OBE-attainment` (IQAC/compliance-officer → faculty/HOD/admin); and `class-coordination` (class-rep = `student` + this Skill, section-scoped).

**D3 — Capability (CapBAC): *what an agent/service is authorised to do.*** The AGENT/SERVICE token layer — the AI tutor and the government aggregator carrying scoped, verifiable authority. **Net-new; not in current code.** Cryptographic infrastructure (OAuth2 / DIDs / macaroons) is **deferred to Phase-2**. For the demo, the tutor's Capability *is* the already-locked corpus boundary (tutor scoped to the uploaded chapter only). This is the layer at which A1's machine-level guarantees are enforced (§7).

**D3-ACQUISITION (S-53 amendment)** — HOW the government-aggregator Capability is acquired, distinct from what it authorises (above). Production token infrastructure (OAuth2 / DIDs / macaroons) remains Phase-2-deferred. For the Stage-3 demo the Capability is acquired as a SERVICE IDENTITY: a dedicated LOGIN role (`edu_os_govt_svc`) that is a SET-capable member of the non-login `quintuple_govt_aggregator` role and holds NO other privilege (no base-table, MV, or schema access). The govt endpoint's own connection assumes this identity, then `SET ROLE quintuple_govt_aggregator` per transaction to EXECUTE the two release functions. PROVEN (S-53): the owner role and the authenticated role both CANNOT reach the aggregator; only `edu_os_govt_svc` can, and it can touch no base row (`has_table_privilege` = false). Migration: platform 0072. Mechanism (aggregate-only, k-anon≥10, DP ε-budget, audit log) is ADR-P001 §4.3, deployed + proven S-34 — NOT re-decided here. This records ACQUISITION only.

**D4 — Scope (SBAC): *where it applies.*** The organisational reach of a grant: `tenant → department → course → section → cohort → subject-domain`. Its own dimension, distinct from Skill. The **`subject-domain`** terminus — designed here, previously un-instantiated — is realized for curriculum access by `curriculum_allocations` (R29 §4.1: class `org_unit` → `curriculum_source`) enforced through the **Curriculum-Access SBAC overlay** (R22 §5: `can_read_source()` on `chunks`). The institution allocates curriculum to a class; the student never self-enrolls (S-10/S-42). This instantiates the dimension without adding an axis — it is Scope resolving to allocated sources.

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

## 8. Minor / Guardian (designed; build-sequencing → A4)

The model is designed unconditionally — A1 makes it mandatory for Edu OS minors: the `guardianships` relationship table, a `dob`/age attribute on the student profile, verifiable-guardian-consent gating routed through the institution (A1), and a guardian **comprehension-only** read scope (progress/mastery/certificates — never signals or inference, per the locked line).

**Build sequencing is resolved at A4-planning** (data-model & RLS), alongside the one-pass demo-data seed, when both the final schema and the onboarding state are known. **Default: the minister demo runs on synthetic data**, keeping the guardian-consent pipeline off the demo critical path and building it with the first real institution. If real consented-minor data is in scope by demo day, the age-gate + `guardian↔child` link + consent gating move onto the build path — a firm checkpoint at A4-planning, not open-ended drift.

## 9. Open Questions

- **Q-A2-1 (RESOLVED v0.2):** Remaining titles bucketed — counsellor/mentor → Role; admissions/IQAC-compliance/class-rep → Skills (D1/D2).
- **Q-A2-2 (deferred → A4-planning):** Real vs synthetic demo data. Default synthetic; firm checkpoint at A4, not a blocker on this ADR.
- **Q-A2-3:** Next free ADR P-number — proposed P002; confirmed at authoring by listing `03_ADR`.
- **Q-A2-4 (S-53, OPEN — founder/policy)** — HUMAN-BIND of the government-aggregator Capability: what real-world entity holds it. Three options, trade-offs:
  · Central-government single national aggregator — simplest; one principal,
    one trust boundary; but concentrates national data access in one identity.
  · Per-state education-department principals (federated) — each state sees only
    its own aggregate; matches Indian education federalism; more principals to
    govern.
  · Ministry-scoped identity — a named ministry principal; between the two.
  DEMO RESOLUTION (S-53): a single representative "Ministry" principal bound to
  `edu_os_govt_svc` → `quintuple_govt_aggregator` — sufficient to demonstrate the channel. PRODUCTION
  human-bind stays OPEN pending Stage-4 GTM (which state / which ministry informs
  it). This is a founder/policy decision, not technical — do NOT resolve here.

## 10. CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v0.4 | 2026-07-05 | **D3-ACQUISITION + Q-A2-4 human-bind opened (S-53).** D3-ACQUISITION: refined to two-role service-identity path — `edu_os_govt_svc` (LOGIN, SET-capable member) → `quintuple_govt_aggregator` (non-login, EXECUTE-scoped). Migration platform 0072. Proven: only `edu_os_govt_svc` can reach the aggregator; owner/authenticated roles cannot. Q-A2-4: demo binds single Ministry principal to `edu_os_govt_svc`; production decision founder/policy. Mechanism unchanged from ADR-P001 §4.3. | Founder (AG) — with Chief Product Architect |
| v0.5 | 2026-07-06 | **D4-SCOPE REALIZED — the four-layer model is now BUILT + DB-PROVEN LIVE (S-55/S-56).** Status/mechanism refresh only — NO decision re-opened, no D-layer added, body unchanged; the ADR remains `locked`. D4 Scope (subject-domain authorization), designed-only through v0.4, is now realized and proven on the hosted government substrate: `curriculum_allocations` + `can_read_source()` + the `chunks` RLS student-limb (T-6.9; migrations platform 0080/0081), proven live (S-55) — un-allocated principal DB-refused (0 rows), allocated principal reads only its allocated source, cross-scope read refused BY THE DB. With D3-ACQUISITION (v0.4) already proven, all four authorization layers are now deployed + DB-enforced in-India (ap-south-1), not merely designed — the tenancy ADR self-attests the moat is realized, the frontend consumed the existing contract surfaces with no auth-model amendment. Recorded here for DD provenance; the operative build-state lives in R33 (T-6.9 done) + the S-55 recap. Production token infra (OAuth2/DIDs/macaroons) remains Phase-2-deferred (unchanged). | Founder (AG) — with Chief Product Architect |
| v0.3 | 2026-06-30 | **D4 Scope — `subject-domain` instantiated (Arc-2 vault #3, S-42).** Annotated the designed-but-un-instantiated `subject-domain` Scope terminus as now realized for curriculum access via `curriculum_allocations` (R29 §4.1) + the Curriculum-Access SBAC overlay (R22 §5, `can_read_source()` on `chunks`). Executes the S-42 founder ruling (institution allocates curriculum to classes; student never self-enrolls, S-10). No new axis — Scope resolving to allocated sources. Minor-bump (this ADR's cadence). | Founder (AG) — with Chief Product Architect |
| v0.2 | 2026-06-20 | Status draft→living. Q-A2-1 resolved (counsellor/mentor → Role; admissions/IQAC/class-rep → Skills). §8 reframed: minor/guardian designed unconditionally, build-sequencing deferred to A4 with synthetic-demo default (Q-A2-2). | Founder (AG) — with Chief Product Architect |
| v0.1 | 2026-06-20 | Initial draft. Four-layer authorization model (Role/Skill/Capability/Scope) + relationship-RLS; enforcement-point separation; target membership schema; minister slice; A1 cross-reference. §8 (minor/guardian) held conditional on real-vs-synthetic demo-data input. | Founder (AG) — drafted with Chief Product Architect |
