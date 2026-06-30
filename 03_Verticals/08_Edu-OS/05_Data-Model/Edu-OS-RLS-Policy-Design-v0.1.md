---
title: "Edu OS — RLS Policy Design"
type: vertical-kb
status: locked
version: v0.1.2
last_updated: 2026-06-30
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [ctopod, masterpod]
related:
  - "[[Edu-OS-Consolidated-Schema-and-ERD-v0.1]]"
  - "[[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]]"
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]"
  - "[[Edu-OS-Data-Architecture-v0.1]]"
  - "[[Edu-OS-Governance-Architecture-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/05_Data-Model/Edu-OS-RLS-Policy-Design-v0.1.md
tags: [edu-os, data-model, rls, authorization, security, multi-tenant]
---

# Edu OS — RLS Policy Design

> The database-enforced authorization layer for Edu OS: the ~4 stereotyped policy shapes that
> cover every table in R21, the FRESH overlays (scope, relationship, child-data, government
> aggregate), and the table→shape assignment. Policy SQL is given as parameterized **templates**;
> the literal `CREATE POLICY` DDL that instantiates them — and the 44→4 migration — is R23. Only
> **Role + Scope + Relationships** are enforced here; Skill is an application/API gate and
> Capability a service-boundary check (ADR-P002 §4), not RLS.

## §1 — Purpose & Scope
R22 fixes the RLS design: enforcement posture, the helper layer, the ~4 shape templates, the
FRESH overlays, the per-table assignment matrix, and the indexing requirements. It **defers**:
literal `CREATE POLICY` DDL + migration ordering + the 44→4 reconciliation → R23; the
deployed-vs-target refactor scope → R28; Skill enforcement (app/API) and Capability enforcement
(service boundary) → out of RLS by design (ADR-P002 §4). Governing: ADR-P002 (enforcement
separation + helpers), R21 (class map + tables), ADR-P001 (child/government constraints).

## §2 — Enforcement Posture (`BUILT` + `FRESH`)
`FORCE ROW LEVEL SECURITY` on every tenant table (owners constrained too); **deny-by-default**
(no policy ⇒ no access); RLS evaluated before any read/write. Append-only ledgers are immutable
by the **absence** of UPDATE/DELETE policies (plus a block trigger). **`FRESH`:** tenant identity
resolves from `memberships` + server-controlled `app_metadata` only — the user-writable
`user_metadata.tenant_id` fallback in `current_tenant_id()` is **removed** (closes the live
isolation hole; deployed-delta → R23). RLS carries **Role + Scope + Relationship** filters only;
**Skill** (`has_skill`) gates functional surfaces at the app/API layer, and **Capability**
(tutor / govt-aggregator tokens) is verified at the service/agent boundary — neither is an RLS
predicate.

## §3 — Helper Layer (ADR-P002 §5, regenerated)
RLS predicates call only these: `current_user_id()`, `my_tenants()`, `has_role(role, org_unit?)`,
`in_scope(org_unit)`, `is_guardian_of(student)`, `teaches(student)`. They read `memberships`,
`scope_bindings`, `reachable_scope_mv`, `guardianships`, `teaching_assignments`, and `curriculum_allocations` (the latter backs `can_read_source(source_id)` — §5 Curriculum-Access). `has_skill(skill)`
exists but is **app/API-side**, never in a policy. Regenerating these replaces the deployed flat
`is_trainer()/is_admin()/is_student()` helpers (→ R23).

## §4 — The Four Stereotyped Shapes (target templates)
**S1 · Tenant-Read** — readable by any member of the tenant.
```sql
USING (tenant_id = ANY (my_tenants()))
```
**S2 · Self-or-Elevated** — owner row access, plus scoped faculty / teacher / guardian.
```sql
USING (
  tenant_id = ANY (my_tenants())
  AND (
        user_id = current_user_id()
     OR (has_role('faculty', :org) AND in_scope(:org))
     OR has_role('institution-admin', :org)
     OR teaches(user_id)
     OR is_guardian_of(user_id)        -- guardian: comprehension-only columns (§5)
      )
)
WITH CHECK (tenant_id = ANY (my_tenants()) AND user_id = current_user_id())
```
**S3 · Append-Only Ledger** — insert only; immutable; read scoped to the writer/consumer.
```sql
FOR INSERT WITH CHECK (tenant_id = ANY (my_tenants()))
-- no UPDATE, no DELETE policy (immutability); SELECT scoped per consumer
```
**S4 · Service / Role-Restricted** — apparatus, assessor, command/government.
```sql
USING (
  tenant_id = ANY (my_tenants())
  AND (has_role('assessor', :org) OR current_setting('role') = 'service_role')
)
-- government aggregate: SELECT on aggregation VIEWs only, role quintuple_command_ro /
-- govt-aggregator; base tables denied; cross-tenant by design (§5)
```

## §5 — FRESH Overlays
- **Scope-bound (SBAC).** Faculty/HOD/registrar access is filtered by `in_scope(org_unit)` resolved through `reachable_scope_mv` — never unbounded tenant-wide.
- **Curriculum-Access (SBAC, FRESH — S-42).** Which *curriculum source* (textbook) a reader may read is filtered by `can_read_source(source_id)`: TRUE iff the source is bound via `curriculum_allocations` to an `org_unit` the reader reaches — student via `scope_bindings`, faculty via `teaching_assignments` (both resolved through `reachable_scope_mv`); `institution-admin` reads tenant-wide (it performs the allocation). The school allocates curriculum; the student never self-enrolls (S-10/S-42). This is the curriculum half of SBAC — it narrows *which sources within the tenant*, never widening tenant boundaries. Enforces "the database makes it impossible" for curriculum access: a class is refused a textbook its school has not allocated it, at the DB layer.
  - **Tutor-plane boundary (→ SPEC-P002).** The tutor agent retrieves `chunks` under its own CapBAC principal (ADR-P002 D3), *not* the student's RLS session, so chunks-RLS under the tutor principal would read tenant-wide. Curriculum-access on the **tutor retrieval path** is therefore enforced by passing the student's reachable-source scope into the retrieval query (SPEC-P002 §6), not by the tutor's own principal. RLS on `chunks` governs *direct* reads (student/faculty/admin); the retrieval-query scope governs the *agent* read. Both must hold for the moat invariant.
- **Relationship (ReBAC→RLS).** `is_guardian_of` / `teaches` are row filters folded into S2; no separate ReBAC service.
- **Child-data.** A guardian's S2 access is **comprehension-only**: `progress`, `mastery`, `certificates` only — never `signals` or any derived inference (Locked #2) — and is gated on `guardianships.verified`. Child rows never expose inference columns to any role.
- **Government aggregate.** S4-government: `SELECT` on aggregation views only, under the `govt-aggregator` role, sitting **above** per-tenant RLS, with the DP release-budget check (ADR-P001 v1.0.1); base-table access denied; every read logged.

## §6 — Table → Shape Assignment
| R21 class | Tables | Shape(s) |
|---|---|---|
| TENANT-READ | tenants, modules, lessons, rubrics | S1 (read); S4 (admin write) |
| STUDENT-SELF | users, enrollments, consents, progress, assessment_attempts, completions, certificates, sessions, gamification_events, profiles, signals | S2 |
| APPEND-ONLY | audit_log, command_read_log, govt_release_log | S3 |
| APPARATUS | assessment_items, rubrics (write) | S4 (service-role) |
| VECTOR | chunks | S1-base (tenant membership) + **Curriculum-Access overlay** (`can_read_source` via `chunks.chapter_id → chapters.source_id`; §5) + `agent_scope` hard filter (build-time gate). Tutor retrieval-path scope → SPEC-P002 §6. |
| COMMAND / GOVT-AGGREGATE | aggregation views, command_read_log | S4-government |
| ASSESSOR | capstone_submissions, viva_records, assessor_assignments, placement_outcomes | S4 (assessor + scope) |
| AUTHZ-MEMBERSHIP | memberships, skill_grants, org_units, scope_bindings, guardianships, teaching_assignments | S2-admin (institution-admin/registrar write; self-read) |
| CHILD-DATA | child-flagged rows across STUDENT-SELF | S2 + comprehension-only overlay |

## §7 — Performance & Indexing (research-flagged at-risk)
Every column used in an RLS predicate is indexed: `tenant_id` (B-tree, first column of composite
keys), `user_id`, `org_unit_id`, and the relationship FK columns. The Scope hierarchy is
**denormalised into `reachable_scope_mv`** so `in_scope()` is a set-membership lookup, not a
recursive CTE per query; refresh on membership/scope/org-unit change (trigger or short-interval
job — strategy finalised here, value in R23). Multi-predicate policies (scope + relationship +
agent_scope) are the planner-cost risk; the ~4-shape collapse and the materialised set keep plans
flat. Target: RLS-benchmarked to ~10K tenants; the connection pooler must propagate per-request
tenant context.

## §8 — Deployed-Delta (→ R23 / R28)
44 bespoke policies across 23 tables collapse to the ~4 shapes above; flat `is_*()` helpers →
the §3 set; the `user_metadata.tenant_id` fallback is removed; the new AUTHZ / CHILD-DATA /
GOVT-AGGREGATE tables receive policies from their creating migration. Literal `CREATE POLICY`
generation and the cutover sequence are R23.

## §9 — BUILT vs FRESH map
| Element | BUILT | FRESH |
|---|---|---|
| FORCE RLS, deny-by-default, tenant_id predicate | Yes | user_metadata fallback removed |
| Append-only ledger via no-UPDATE/DELETE | Yes | govt_release_log added |
| Tenant-read / self / apparatus patterns | Yes (44 bespoke) | collapsed to ~4 shapes + new helpers |
| Scope-bound, relationship, child-data, govt overlays | — | Yes |
| Materialised reachable-scope set | — | Yes (perf) |

## §10 — Cross-References
Depends on: R21 (tables/classes), ADR-P002 (enforcement + helpers), ADR-P001 (child/govt). Feeds:
R23 (literal DDL + 44→4 migration), R28 (refactor scope), R22-consumers R16–R19 (persona tables
inherit a shape).

## §11 — Open Flags
- `reachable_scope_mv` refresh mechanism (trigger vs scheduled) — decided at R23 against the live load profile.
- Guardian comprehension-only column set is enforced via S2 column restriction; the exact column allow-list is pinned when the child-data flow is authored (R26).

## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v0.1.2 | 2026-06-30 | **Curriculum-Access SBAC overlay added; `chunks` reassigned (Arc-2 vault #2, S-42).** Executes the S-42 founder vision ruling (school allocates which class reads which textbook; student never self-enrolls, S-10). §3: `can_read_source(source_id)` helper added (reads `curriculum_allocations`, #1 / R29 v0.1.3). §5: new Curriculum-Access SBAC limb — the curriculum half of Scope, narrowing sources within the tenant; institution-admin tenant-wide; includes the tutor-plane boundary (retrieval-path scope per SPEC-P002 §6, since the tutor's CapBAC principal would otherwise read tenant-wide). §6: `chunks` VECTOR row S1+agent_scope → S1-base + Curriculum-Access overlay + agent_scope. No new shape (taxonomy preserved); chunks NOT collapsed to S2 (no owner row). Single-tenant demo invisible; adversarially provable with a second un-allocated principal. Load-bearing isolation control — founder-ratified S-42. Patch-bump (Authoring-Protocol §8). | Founder (AG) — with Chief Product Architect |
| v0.1.1 | 2026-06-24 | ADR-P004 B2C-excision conformance (§6). Removed `payments` from the STUDENT-SELF table→shape assignment (table VOID per D6; R21 v0.1.1). `certificates` retained in STUDENT-SELF and the child-data comprehension-only overlay (D4 fork-B). Single-row edit; the ~4 shape templates, helpers, overlays, and the deployed 44→4 collapse are unaffected. Patch-bump (Authoring-Protocol §8). | Founder (AG) — with Chief Product Architect |
| v0.1 | 2026-06-20 | Initial Edu OS RLS policy design. Enforcement posture (FORCE RLS, deny-by-default, user_metadata fallback removed); regenerated helper layer; the four stereotyped shape templates (tenant-read / self-or-elevated / append-only / service-role) with parameterized SQL; FRESH overlays (scope-bound SBAC, relationship ReBAC→RLS, child-data comprehension-only, government aggregate); table→shape assignment matrix; indexing/perf requirements incl. materialised reachable-scope set; deployed 44→~4 collapse routed to R23/R28. Skill (app/API) and Capability (service boundary) explicitly out of RLS. | Founder (AG) — drafted with Chief Product Architect |
