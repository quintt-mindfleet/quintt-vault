---
title: "Edu OS — Refactor Plan (BUILT Inventory → Scope)"
type: vertical-kb
status: locked
version: v0.1.1
last_updated: 2026-06-24
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [masterpod]
related:
  - "[[Edu-OS-Migration-and-Drift-Reconciliation-Plan-v0.1]]"
  - "[[Edu-OS-Consolidated-Schema-and-ERD-v0.1]]"
  - "[[Edu-OS-RLS-Policy-Design-v0.1]]"
  - "[[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]]"
  - "[[Edu-OS-SPEC-P001-Assessment-and-Remediation-v0.1]]"
  - "[[Edu-OS-Consent-and-Guardian-Authorization-v0.1]]"
  - "[[Edu-OS-Audit-Observability-and-Risk-Governance-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/08_Build-Guides/Edu-OS-Refactor-Plan-v0.1.md
tags: [edu-os, build-guide, refactor, built-inventory, keep-wire-extend-rebuild, migration]
---

# Edu OS — Refactor Plan (BUILT Inventory → Scope)

> The disposition of the deployed Academy P1-substrate against the R21/R22/R23 target. Every
> deployed component is tagged KEEP / WIRE / EXTEND / REBUILD (R23 §9 vocabulary) and cross-referenced
> to its migration step (R23 M1–M10). Coverage is BUILT: net-new (FRESH) tables are named for
> completeness but owned by R29.

## §1 — Scope & Placement
R28 converts the registered deployed-vs-target deltas (R21 §10, R22 §8) and the migration sequence
(R23 M1–M10) into an engineering refactor inventory. It owns the **disposition of existing code**;
it does not own FRESH net-new build (R29), SQL/DDL (R29), model infra (R30), or deployment
sequencing (R31). It inherits R23's destructive-change discipline rather than redefining it.

## §2 — Disposition Vocabulary (R23 §9)
- **KEEP** — at/near target; retain as-is.
- **WIRE** — exists; connect to new structures (authz, hardened tenant resolution, regenerated helpers).
- **EXTEND** — exists; extend to reach target.
- **REBUILD** — replace to reach target (structural change).
- *(FRESH — net-new, no deployed counterpart; out of R28's BUILT scope → R29, listed in §4 for completeness.)*

## §3 — Refactor Disposition Inventory
**Platform / DB**
| Deployed component | Target | Disposition | Step |
|---|---|---|---|
| `users.role` enum | membership-based authz (ADR-P002) | **REBUILD** | M2 |
| `current_tenant_id()` w/ `user_metadata.tenant_id` fallback | fallback removed (isolation hole closed) | **EXTEND** (harden) — security-critical | M3 |
| `dpdpa_consents` boolean | consent event-ledger (R26) | **REBUILD** | M4 |
| `progress` (lesson-grain) | module/concept-grain + state (R11) | **REBUILD** | M5 |
| `audit_log` (generic action+payload) | hash-chained ledger (R27) | **EXTEND** | M6 |
| `profiles` (missing `dob`) | `dob` added | **EXTEND** | M7 |
| orphan `student_profile` ALTER | **dropped as void B2C dead code** (ADR-P004 D2; no data migration — synthetic-only) | **VOID**/drop | M10 |
| 44 bespoke RLS policies / 23 tables | ~4 shape templates (R22) | **REBUILD** | M9 |
| flat `is_*()` helpers | regenerated `has_role`/`in_scope`/`is_guardian_of`/`teaches` (R22 §3) | **REBUILD** | M1 |
| content tables (chapters/sections/concepts) | unchanged | **KEEP** | — |
| assessment-engine substrate (server-side scoring, key-stripping) | unchanged (R11 BUILT) | **KEEP** | — |
| `payments` table + `routes/payments.ts` + `PaymentRepository` + Razorpay webhook (deployed B2C surface) | **removed** — no replacement (B2C void) | **VOID** (CODIFY-2 demolition; ADR-P004 D6) | M10 |
| `command_read_log` (command-plane read log, C6; distinct from `audit_log` C4) | WIRE | M6 |
| `placement_outcomes` (assessor post-enrollment placement, C7) | KEEP | — |
| `signals` (comprehension-signal store, C8; R11 remediation depends on it) — consent-scope wired + write-time behavioural-exclusion gate | KEEP/WIRE | M4/M6 |

**API**
| Deployed component | Target | Disposition | Step |
|---|---|---|---|
| student API + endpoints | membership authz + hardened tenant resolution | **WIRE** | M2/M3 |
| auth/tenant middleware (incl. `auth.ts` hardcoded tenant-fallback) | scoped-JWT + hardened tenant resolution; **remove the fabricated-tenant fallback** (api-side instance of the platform `user_metadata` isolation-hole closure above — same M3 security-critical class; ADR-P002 fiduciary boundary) | **WIRE/EXTEND** (harden) — security-critical | M3 |

**Tutor**
| Deployed component | Target | Disposition | Step |
|---|---|---|---|
| LCM Brain/Eyes/Hands | unchanged (R12 BUILT) | **KEEP** | — |
| retrieval (pgvector HNSW+BM25→RRF) | unchanged | **KEEP** | — |
| corpus + Two-Consumer Split | unchanged | **KEEP** | — |
| tutor audit-write (G2 hard-stop) | hash-chained audit (R27) | **WIRE** | M6 |

**Frontend / Infra**
| Deployed component | Target | Disposition | Step |
|---|---|---|---|
| content-delivery UI | unchanged | **KEEP** | — |
| anti-piracy layers L4–L7 (R14 BUILT) | unchanged | **KEEP** | — |
| model infra (LiteLLM→Bedrock, swap seam) | unchanged | **KEEP** | — |
| deployment pipeline | → R31 | (deferred) | — |

## §4 — FRESH Net-New (named for completeness; owned by R29, not R28)
Authz tables (`memberships`/`skill_grants`/`org_units`/`scope_bindings`/`guardianships`/
`teaching_assignments`/`reachable_scope_mv`) → wired by M2; `assessment_attempts`/`completions` → M5;
consent-ledger tables (R26) → M4; audit-chain/`framework_crosswalk`/`ai_risk_register` (R27) → M6;
child-data plane → M7; government-aggregate + DP-budget → M8; P2–P5 domain tables → R16–R19/R29.
These have no deployed counterpart and are built fresh in R29.

## §5 — Destructive-Change Discipline (inherited from R23)
Every **REBUILD** follows R23's sequence: backfill → verify → retain read-only → cutover → drop (no
data loss). Verification gates apply: drift-baseline-clean, **G5 command-isolation**, RLS parity,
backfill parity, no-regression smoke. R28 does not redefine these; it points each REBUILD at them.

## §6 — BUILT/FRESH Boundary
The line is mechanical: a deployed counterpart exists → R28 tags it (KEEP/WIRE/EXTEND/REBUILD); no
deployed counterpart → R29 builds it FRESH. R28 + R29 together must cover the full target with no
gap and no overlap (the coverage check in §7).

## §7 — Open Flags
- ~~Orphan `student_profile` (M10): consolidate-vs-drop needs a live-data check before cutover.~~ **RESOLVED (ADR-P004 D2):** dropped as void B2C dead code; no live-data check (synthetic-only surface, no consolidation).
- **KEEP/FRESH coverage check:** reconcile R28's KEEP set against R29's FRESH set so no target
  component falls between the two docs — a joint completeness gate at R29 authoring.
- SQL/DDL for all REBUILD/EXTEND/FRESH → R29; model infra → R30; deployment sequencing → R31.

## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v0.1.1 | 2026-06-24 | ADR-P004 B2C-excision conformance. §3: `payments` deployed surface (table + routes + PaymentRepository + Razorpay webhook) tagged **VOID** — CODIFY-2 demolition, D6; orphan `student_profile` redirected REBUILD/cleanup → **VOID**/drop (D2, align R23 M10 v0.1.1). API auth/tenant-middleware row extended to name the `auth.ts` **fabricated-tenant fallback** for removal — the api-side instance of the platform `user_metadata` isolation-hole closure (line 49), same M3 security-critical class (a deployed code path that fabricates the tenant boundary the fiduciary model forbids). §7: `student_profile` consolidate-vs-drop flag RESOLVED (dropped, no live-data check). `certificates`/`enrollments`/`capstone_submissions` dispositions are R29 §2-owned (coverage-check); reframed there. Patch-bump (Authoring-Protocol §8). | Founder (AG) — with Chief Product Architect |
| v0.1 | 2026-06-20 | Inventory completeness: added command_read_log (WIRE), placement_outcomes (KEEP), signals (KEEP/WIRE + write-time behavioural-exclusion gate) to §3 — resolves the three dispositions flagged in R29 §2; R28/R29 coverage now agree. | Founder (AG) — with Chief Product Architect |
| v0.1 | 2026-06-20 | Initial Refactor Plan. Tags every deployed Academy P1-substrate component KEEP/WIRE/EXTEND/REBUILD (R23 §9 vocabulary) against the R21/R22/R23 target, cross-referenced to M1–M10. Priority refactors: M3 tenant-isolation hardening (security), M1 helper regeneration, M2 membership authz. FRESH net-new named but routed to R29. Inherits R23 destructive-change discipline. Opens tier 9. | Founder (AG) — drafted with Chief Product Architect |
