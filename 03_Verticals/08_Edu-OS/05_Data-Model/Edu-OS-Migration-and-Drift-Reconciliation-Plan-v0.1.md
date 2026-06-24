---
title: "Edu OS — Migration & Live-DB Drift-Reconciliation Plan"
type: vertical-kb
status: locked
version: v0.1.1
last_updated: 2026-06-24
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [ctopod, masterpod]
related:
  - "[[Edu-OS-Consolidated-Schema-and-ERD-v0.1]]"
  - "[[Edu-OS-RLS-Policy-Design-v0.1]]"
  - "[[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]]"
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]"
  - "[[Edu-OS-Data-Architecture-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/05_Data-Model/Edu-OS-Migration-and-Drift-Reconciliation-Plan-v0.1.md
tags: [edu-os, data-model, migration, drift, reconciliation, rls, build]
---

# Edu OS — Migration & Live-DB Drift-Reconciliation Plan

> The ordered, gated path from the deployed Academy database to the R21/R22 target. It prescribes
> a live-vs-migrations drift diff as its first step, sequences the known deltas (R21 §10 + R22 §8)
> into dependency-ordered migrations with destructive-change discipline, and defines the
> verification gates. Plan only — the literal new-migration SQL files are build output (R29/repo);
> KEEP/WIRE/EXTEND/REBUILD inventory tagging is R28.

## §1 — Purpose & Scope
R23 fixes the reconciliation plan: drift detection, the migration sequence, ordering/reversibility,
destructive-change discipline, and verification gates. It **defers**: literal migration SQL →
build (R29 + repo); BUILT-inventory scope tagging → R28; consent-flow detail → R26; audit
hash-chain implementation → R27. Coverage `BUILT` (deployed → target). Governing: R21 (target
schema), R22 (target RLS), ADR-P002/P001.

## §2 — The Three-Layer Reality
- **Deployed** (`01_platform.md`): flat — single `users.role` enum, ~22 tables, 44 bespoke RLS policies across 23 tables, `current_tenant_id()` with a user-writable `user_metadata.tenant_id` fallback, `dpdpa_consents` boolean, lesson-grain `progress`, generic `audit_log`, an orphan `student_profile` ALTER (B2C dead code, ADR-P004 — dropped in M10).
- **Target baseline** (canonical SPEC-DM-001, R21): 27-table / 8-class elegant model.
- **Target authz** (ADR-P002, R21 §4 / R22): membership-based four-layer model + relationship RLS.

R23 moves *deployed → target*. The canonical/authz layers are the destination; the deployed layer is the start line.

## §3 — Authoring & Execution Boundary (`BUILT`, PL-D2)
The platform layer **authors** migration files and owns their correctness; infra CI/CD **executes**
them (gated `db push`, rollback-capable). Engineers never trigger production migrations directly.

## §4 — Step 1 (mandatory): Drift Detection
Before any reconciliation migration: (a) snapshot the **live** Supabase schema; (b) replay the
committed migrations to a clean database; (c) **schema-diff** the two. Every difference is *manual
drift* — resolve each by either adopting it into a migration or reverting it. Known drift to close:
the orphan `20260616121438_add_onboarding_jsonb` (ALTERs a non-existent `student_profile`; only
`profiles` exists — **void B2C dead code per ADR-P004; M10 drops it, no data migration**) and confirmation of migrations `0001/0007/0010` contents. **No reconciliation
proceeds on an unverified baseline.**

## §5 — Reconciliation Migration Sequence (dependency-ordered)
| # | Migration | Type | Depends on |
|---|---|---|---|
| M1 | Regenerate helper functions (`has_role`, `in_scope`, `is_guardian_of`, `teaches`, `has_skill`) | additive | — |
| M2 | Authz tables (`memberships`, `skill_grants`, `org_units`, `scope_bindings`, `guardianships`, `teaching_assignments`, `reachable_scope_mv`); backfill `memberships` from `users.role`; **then** drop `users.role`. **ADR-P004 D6:** reconcile `enrollments.status` to the institutional set (`active`/`completed`) — migrate any `onboarding_complete`/`pending_payment` rows forward (→ `active`) and drop the two B2C states; `enrollments` is retained as the rostering record. | additive → destructive | M1 |
| M3 | Harden `current_tenant_id()` → `memberships` + `app_metadata` only (remove `user_metadata` fallback) | destructive (security) | M2 |
| M4 | `consents` event-log; migrate `dpdpa_consents` (boolean → grant events); rebind `signals.consent_id`; retire `dpdpa_consents` after cutover | additive → destructive | — |
| M5 | Regrain `progress` to concept/section + `state`; migrate lesson-grain rows; add `assessment_attempts`, `completions` | additive → destructive | — |
| M6 | Extend `audit_log` (actor, `hash_prev`, `hash_self`, `anchor_ref`, turn fields); preserve immutability; backfill hash-chain from genesis | additive | — |
| M7 | Child-data plane: `profiles.dob`, child separation/flag, guardian comprehension-only grants, verifiable-consent fields | additive | M4 |
| M8 | Government aggregate **lane** (core): `govt-aggregator` role + `govt_release_log` + DP-budget cols + above-RLS grant scaffolding. Aggregate **surfacing views** read persona MVs and are built post-persona (R31: lane Phase-2 / needs M2; surfacing Phase-5). | additive | M2 |
| M9 | **RLS regeneration**: drop the 44 bespoke policies; apply the ~4 R22 shape templates via new helpers; `FORCE RLS`; index all predicate columns | destructive → additive | M1, M2, all tables |
| M10 | Cleanup (ADR-P004 D2/D6): **drop the orphan `student_profile` ALTER as void B2C dead code** — thin `profiles` (R21 C8) is canonical, no `student_profile`↔`profiles` data migration (the orphan targets a table absent from target). Drop a `payments` table if present in any environment (B2C surface VOID; target-only). The orphan/payments drops are **dependency-free** (dead-code removal, not reconciliation); the M4–M7 dependency applies only to any residual cleanup that touches reconciled tables. | corrective | M4–M7 (orphan/payments drops: none) |

RLS regeneration (M9) runs **last** — it depends on the helpers (M1) and every table existing in target form.

## §6 — Destructive-Change Discipline
For `users.role → memberships` (M2), `dpdpa_consents → consents` (M4), and `progress` regrain (M5):
**backfill → verify parity → retain old read-only → cutover → drop.** A dual-read/retain window
spans each cutover; the old structure is dropped only on row-count + value parity. No data loss, no
big-bang.

## §7 — Verification Gates (build halts on failure)
1. **Drift baseline clean** (§4) — diff resolved to zero before sequence starts.
2. **G5 command-isolation** verified against SPEC-DM-001 §10 — the cross-tenant lane is the
   highest-precision leak surface; `quintuple_command_ro`/`govt-aggregator` reach views only,
   never base tables.
3. **RLS parity** — every table denies cross-tenant access; deny-by-default holds; the ~4 shapes
   reproduce (and tighten) prior intent.
4. **Backfill parity** — counts/values match before any drop.
5. **No-regression smoke** — tutor retrieval, audit-write-before-respond, abstention all intact.

## §8 — Demo-Data (scope boundary)
The target schema and the **guardian-consent pipeline are sequenced as MVP-required**
(completeness-first; ADR-P001/R09) — independent of any demo. The **demo-data seed** (synthetic
vs real student data) is a demo-execution concern and is **out of this project's scope**; the
schema supports a one-pass seed, but its content and strategy live in the separate demo project.

## §9 — Deferrals
Literal new-migration SQL files → build (R29 + repo). BUILT-inventory KEEP/WIRE/EXTEND/REBUILD
tagging → R28. Consent flow → R26. Audit hash-chain implementation → R27.

## §10 — BUILT vs FRESH map
| Element | BUILT | FRESH |
|---|---|---|
| Migration authoring/execution boundary | Yes (PL-D2) | — |
| Deployed schema + 44 policies | Yes (start line) | — |
| Drift-diff method | — | Yes (prescribed first step) |
| Reconciliation sequence M1–M10 | reconciles BUILT | toward FRESH targets (R21/R22) |
| Destructive-change discipline; verification gates | partial (G5) | Yes (parity windows, RLS parity, hash-chain backfill) |

## §11 — Cross-References
Depends on: R21 (target schema), R22 (target RLS), ADR-P002 (authz), ADR-P001 (govt/child). Feeds:
R28 (refactor inventory/scope), R29 (literal migration build), R26 (consent flow), R27 (audit impl).

## §12 — Open Flags
- Live-vs-migrations diff output is unknown until run (§4); migrations `0001/0007/0010` contents confirmed there.
- `reachable_scope_mv` refresh mechanism (trigger vs scheduled) is finalised here against the live load profile.
- Hash-chain genesis/anchor cadence (M6) pinned with R27.

## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v0.1.1 | 2026-06-24 | ADR-P004 B2C-surface excision. M10 redirected: the orphan `student_profile` ALTER is **void B2C dead code** — dropped, no `student_profile`↔`profiles` data migration (thin `profiles` canonical); `payments` table dropped if present (target-only VOID). Orphan/payments drops flagged **dependency-free**. M2 extended: `enrollments.status` reconciled to the institutional set (`active`/`completed`), B2C states migrated forward and dropped, table retained as rostering record. §4/§2 orphan annotated as B2C dead code (drift-detection gate intact). The api-ci unblock — `student_profile`↔`profiles` resolution — lands here (R21 holds target only; resolution stays in R23 per R21's annotate-don't-resolve invariant). Patch-bump (Authoring-Protocol §8). | Founder (AG) — with Chief Product Architect |
| v0.1 | 2026-06-20 | Initial migration & drift-reconciliation plan. Three-layer reality; authoring/execution boundary (PL-D2); mandatory live-vs-migrations drift diff as Step 1 (orphan `student_profile` known drift); dependency-ordered reconciliation sequence M1–M10 (helpers → authz tables → tenant hardening → consent event-log → progress regrain → audit extension → child-data → government aggregate → RLS regeneration → cleanup); destructive-change discipline (backfill→verify→cutover→drop); verification gates incl. G5 isolation + RLS parity; demo-data seed scoped out, guardian-consent pipeline sequenced MVP-required. Closes the data-model tier. | Founder (AG) — drafted with Chief Product Architect |
