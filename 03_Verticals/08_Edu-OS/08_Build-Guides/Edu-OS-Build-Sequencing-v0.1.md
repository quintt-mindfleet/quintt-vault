---
title: "Edu OS — Build Sequencing"
type: vertical-kb
status: living
version: v0.1
last_updated: 2026-06-21
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [ctopod, masterpod]
related:
  - "[[Edu-OS-Migration-and-Drift-Reconciliation-Plan-v0.1]]"
  - "[[Edu-OS-Contract-Registry-v0.1]]"
  - "[[Edu-OS-Refactor-Plan-v0.1]]"
  - "[[Edu-OS-Fresh-Build-Guide-v0.1]]"
  - "[[Edu-OS-Environment-Config-Deployment-v0.1]]"
  - "[[Edu-OS-ADR-P003-Coordination-and-Master-Orchestrator-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/08_Build-Guides/Edu-OS-Build-Sequencing-v0.1.md
tags: [edu-os, build-guide, build-sequence, milestones, dependency-order, qa-gates]
---

# Edu OS — Build Sequencing

> The dependency-ordered build roadmap from the deployed Academy substrate to the complete 5+1 Edu
> OS MVP: the milestone phases, what gates each, the env/deploy state each needs, and the critical
> path. **Design grain:** R31 fixes the *build order and its gates*; the sprint/task breakdown
> (agile execution) is the input it hands the Stage-2 technical PMO. R31's authoring is the first
> end-to-end walk of the whole dependency graph.

## §1 — Scope & Placement
R31 owns the dependency-ordered build sequence: the milestone roadmap, per-phase gates, env/deploy
readiness per phase, and the critical path. It synthesises — does not redefine — the migration
sequence (R23 M1–M10), the refactor dispositions (R28), the FRESH builds (R29), the contract surface
(R24), the env/deploy substrate (R30), and the persona specs (R11–R20) gated by ADR-P003. It does
**not** own the literal migration/build code (R29 + repos), the sprint/task breakdown and tech-stack
instantiation (Stage-2 technical PMO), or the frontend component-system scope (frontend-scoping
session). Coverage `BOTH`.

## §2 — Sequencing Principle
- **Dependency-driven, not calendar-driven** (Locked #7) — runway/demo pressure does not reorder.
- **Vertical capability slices** — each milestone lights up parts of several of the 5 repos at once,
  not whole-repo-at-a-time.
- **Security foundations first** — authz (M2) + tenant isolation (M3) precede any persona that
  touches tenant data; the moat (government channel) is built only after consent, audit, and
  aggregation exist.
- **Contracts frozen before consumers** — a layer builds against a frozen R24 contract; contract
  drift = build fail (R24 §2).
- **Frontend last, against frozen contracts** (§7).
- **QA in parallel** — every milestone carries its gates; no milestone closes red (§4).

## §3 — The Build Sequence (milestone roadmap)

**Phase 0 — Baseline & Freeze.**
Drift detection (R23 §4): snapshot live schema, replay migrations, diff; resolve every delta to zero
— **no build proceeds on an unverified baseline.** Stand up dev + staging to parity (R30); the
LiteLLM→Bedrock seam live; config/secrets in place. Freeze contracts (R24): BUILT (C1–C10, G1–G3) +
FRESH shapes (C11–C17); contract-test discipline armed in CI.
*Gate:* drift baseline = zero · environments parity-verified · contract-tests green.

**Phase 1 — Security & Data Spine.**
M1 helpers (`has_role`/`in_scope`/`is_guardian_of`/`teaches`/`has_skill`) → M2 authz tables
(`memberships`/`skill_grants`/`org_units`/`scope_bindings`/`guardianships`/`teaching_assignments`/
`reachable_scope_mv`; backfill from `users.role`; drop `users.role`) → **M3 tenant-isolation
hardening** (`current_tenant_id()` → memberships + `app_metadata` only; `user_metadata` fallback
removed — the security-critical close). API auth/tenant middleware WIRE (C9 propagation, G1
scoped-JWT) follows M2/M3. Contracts in play: C9, G1, C16 (authz admin).
*Gate:* G5 command-isolation · destructive-change discipline on the `users.role` drop (backfill →
parity → cutover → drop).

**Phase 2 — Core Domain.**
M4 consent event-ledger (migrate `dpdpa_consents`; rebind `signals.consent_id`; the **signals
write-time behavioural-exclusion gate**) → M7 child-data plane (`profiles.dob`, child separation,
guardian comprehension-only grants, verifiable consent — needs M4). M5 progress regrain (concept/
section + state; `assessment_attempts`, `completions`) — unlocks R11 concept-level remediation. M6
audit hash-chain (`hash_prev`/`hash_self`/`anchor_ref`; backfill from genesis) → tutor audit-write
WIRE (G2 hard-stop on the real chain) + **real retrieval wired** (BUILT mock → pgvector HNSW+BM25→
RRF). M8-*lane* (`govt-aggregator` role, `govt_release_log`, DP-budget, above-RLS scaffolding — needs
M2). Contracts: C15 (guardian/consent), C17 (X-domain audit), C4, C8 (AuditEvent v2), C14 (CapBAC
seam).
*Gate:* backfill parity (consent, progress cutovers) · no-regression smoke (tutor retrieval, audit-
before-respond, abstention).

**Phase 3 — Persona Builds.**
P2–P5 + Master Orchestrator: FRESH domain tables (R29 pkt 3) + reasoners; the ADR-P003 eight-field
spec-contract per persona; the D-5 evaluator seam (P3/P4 MVP-stub); RLS-at-creation per R22 shapes.
Gated by **ADR-P003 (locked)**; Orchestrator co-located in `tutor` (MVP) with its own CapBAC token.
Contracts: C11 (persona invocation), C12 (coordination), C14 (per-persona tokens).
*Gate:* per-persona invariant tests (comprehension-only, aggregate-only where applicable, HITL on
outputs, scope-isolation D-7 CI-gate).

**Phase 4 — Holistic RLS Regeneration (M9, runs last).**
Drop the 44 bespoke policies; apply the ~4 R22 shape templates via the regenerated helpers; FORCE
RLS; index every predicate column — across the *full* schema (BUILT-reconciled + FRESH persona
tables now all present). FRESH tables built in Phases 2–3 carry RLS-at-creation; M9 is the final
consolidation + global FORCE/index pass (R23: depends on M1, M2, and every table existing).
*Gate:* **RLS parity** — every table denies cross-tenant; deny-by-default holds; the ~4 shapes
reproduce and tighten prior intent. (The largest gate; deliberately late — surfaced so it is planned,
not discovered.)

**Phase 5 — Government Channel Surfacing & Cleanup.**
The govt aggregate *surfacing* views (above-RLS, reading persona MVs `kpi_aggregates`/
`faculty_ops_analytics_mv` — k-floored, de-identified, every read logged to `govt_release_log`) —
completing the M8 channel begun in Phase 2. C13 (government aggregate); de-identification-gated, not
consent-gated (ADR-P001 — moat independent of consent rates). M10 cleanup (orphan `student_profile`).
*Gate:* k-floor + de-identification verified · G5 command-isolation re-checked on the govt lane (the
highest-precision leak surface).

**Phase 6 — Frontend (lane flagged → frontend-scoping session).**
Built against the now-frozen R24 contracts (C1 student API, C11 persona surfaces, C15 guardian/
consent, C16 authz admin). Emergent-designed; FRESH role/persona UIs (P2–P5, government/management/
parent/teacher) + integration. Disposition deferred (§7).

## §4 — QA & Verification Gates (parallel)
R23 §7 (build halts on failure): drift-baseline-clean → G5 command-isolation → RLS parity → backfill
parity → no-regression smoke. Edu OS additions:
- **Compliance-invariant tests** (assertions the system *cannot* violate): aggregate-only on govt/
  management lanes, no-behavioural-inference (the signals write-time gate), consent-gating fail-
  closed, guardian-consent for minors, teacher-in-the-loop on persona outputs.
- **RAGAS faithfulness gate (≥0.90)** on the tutor — FRESH (claimed in BUILT, never built).
- **Contract-tests** (R24 §2) — code↔contract drift = build fail.
- **Coverage standard** — agent execution, orchestration/routing, resilience/fault-tolerance, API/
  HTTP, governance/metering, schema/validation, E2E, observability, security/auth — at reference-
  suite depth.
QA runs in parallel; a milestone closes only on its gates green. Detailed test plan → Stage-2 PMO.

## §5 — Env/Deploy Readiness per Phase (R30)
- **Phase 0:** dev + staging to parity; inference seam live; config/secrets in place.
- **Phases 1–2:** single-instance dev sufficient; **Redis deferrable.**
- **Phase 3:** **Redis introduced** — the Orchestrator's shared circuit-breaker/rate/dispatch state
  needs it once async coordination is live.
- **Phase 5:** production stood up before the government lane; residency pin (`ap-south-1`) across
  data/cache/inference; MV refresh worker live.
- Throughout: per-repo independent deploy with the mandatory test-gate (R30 §6).

## §6 — Critical Path & Parallelism
- **Critical path:** drift-clean → M1 → M2 → M3 → core domain → personas → **M9 (RLS regen)** → govt
  surfacing. M9's lateness makes it the longest pole on the data side; the RLS-parity gate is the
  last large risk retired.
- **Parallelizes:** M4/M5/M6 after baseline; persona builds across P2–P5 once the foundation is in;
  frontend after its consumed contracts freeze.
- **Serializes hard:** M3 before any persona; M9 after all tables; govt surfacing after personas.

## §7 — Frontend Lane (flagged)
R31 sequences the four backend repos fully and **places** the frontend lane last but does not
sequence its internals — that needs the **frontend-scoping session**. Open for it: the P1 BUILT-UI
KEEP-vs-redesign call (R28 tags it KEEP; the Edu OS feel may warrant a redesign); the FRESH role
surfaces (P2–P5 + government/management/parent/teacher — no BUILT counterpart); the Emergent
component-system (one component-per-type, role-skeleton reuse, 2–3 variations); the contract-binding
(Emergent output must consume the frozen R24 contracts, not drift). Hard constraint here: **build
against frozen contracts.**

## §8 — BUILT vs FRESH
| Element | BUILT | FRESH |
|---|---|---|
| Reconciliation sequence M1–M10 | reconciles BUILT | toward FRESH targets |
| Refactor dispositions | Yes (R28) | — |
| Persona builds (P2–P5 + Orchestrator) | — | Entire |
| Government channel | M8-lane routed | surfacing views FRESH |
| Contract surface | C1–C10, G1–G3 | C11–C17 |
| QA gates | partial (G5) | RLS parity, compliance-invariant, RAGAS, contract-tests |
| Frontend | P1 UI (KEEP) | P2–P5 + role surfaces (scoping session) |

## §9 — Governance Alignment
- **Security-first ordering** — M3 (tenant isolation) precedes any persona handling tenant data.
- **Moat after prerequisites** — the government channel surfaces only after consent (M4), audit (M6),
  aggregation (persona MVs), and the k-floor exist; no phase exposes an individual record to the
  government lane (Locked #1).
- **Invariants are gates, not prose** — the compliance-invariant tests (§4) enforce Locked #1/#2/#3
  at build time.
- **No behavioural inference at any phase** — the signals write-time exclusion gate (M4/M6) is a
  build control (Locked #2).

## §10 — Cross-References & Open Flags
**Depends on:** R23, R24, R28, R29, R30, R11–R20, ADR-P003, ADR-P001. **Feeds:** the Stage-2
technical PMO (sprint/task breakdown + tech-stack instantiation).
**Open flags:**
- **Frontend-scoping session** (§7) — required before the Phase-6 lane executes.
- **R23 M8 clarification (carried):** R23's M8 blurs the govt *lane* (core, needs M2) and the
  *surfacing views* (post-persona). R31 splits them (Phase 2 / Phase 5); the R23 wording fix is
  queued for the VMA housekeeping pass.
- **M9 lateness** — the RLS-parity gate is the last large risk; surfaced so it is planned for.
- **Demo-data seed** (synthetic vs real student data) → separate project (R23 §8); out of scope.

## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-06-21 | Initial Build Sequencing (design grain). End-to-end dependency walk → Phase 0–6 roadmap (baseline/freeze → security spine M1–M3 → core domain M4–M8-lane → personas → holistic RLS regen M9-last → govt surfacing + cleanup → frontend). Per-phase contract-freeze (R24) and QA gates (R23 §7 + compliance-invariant + RAGAS + contract-tests). Env/deploy readiness per phase (R30; Redis at Phase 3). Critical path with M9 lateness surfaced. Frontend lane placed + flagged → frontend-scoping session. Walk findings: M9 after personas; govt channel in two phases (M8-lane / surfacing) — R23 M8 wording fix queued for VMA pass. Atomic register transition R31 planned→draft. | Founder (AG) — with Chief Product Architect |
