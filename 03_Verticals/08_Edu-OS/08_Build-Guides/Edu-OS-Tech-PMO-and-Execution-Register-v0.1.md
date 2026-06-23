---
title: "Edu OS — Technical PMO & Execution Register"
type: vertical-kb
status: active
version: v1.7
last_updated: 2026-06-23
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [ctopod, masterpod]
related:
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
  - "[[Edu-OS-Migration-and-Drift-Reconciliation-Plan-v0.1]]"
  - "[[Edu-OS-Refactor-Plan-v0.1]]"
  - "[[Edu-OS-Fresh-Build-Guide-v0.1]]"
  - "[[Edu-OS-Environment-Config-Deployment-v0.1]]"
  - "[[Edu-OS-Build-Sequencing-v0.1]]"
  - "[[Session-Recap-2026-06-22-tech-pmo-stage3-genesis]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/08_Build-Guides/Edu-OS-Tech-PMO-and-Execution-Register-v0.1.md
tags: [edu-os, tech-pmo, execution-register, build, stage-2]
---

# Edu OS — Technical PMO & Execution Register

> The Stage-2 execution authority. The EXECUTION register that takes the locked
> Edu OS design to development-ready ("green"). It CONSUMES the locked vault and
> never re-decides design. It consolidates R23 (M-steps), R28 (BUILT
> disposition), R29 (FRESH), R30 (env/deploy), R31 (build sequencing) into one
> task register and fills the four instantiation seams those docs defer to
> Stage-2. Distinct from R01 (design register): R01 tracks doc status; R33 tracks
> build tasks, sequencing, test/evidence. Where a build task needs a design
> decision the vault lacks → STOP and flag a vault gap (§7); never decide design
> here.

## §1 — Purpose & Placement
R33 is the single Edu OS execution register for taking the locked P1 design (and
the FRESH P2–P5 + Orchestrator design) to green.
- **Consumes, never re-decides.** Every task references locked design (R02–R32);
  design changes go through vault amendment-discipline, not here.
- **Consolidates deferred instantiation.** R30 §11 and R31 §10 defer instantiation
  "→ Stage-2 technical PMO." R33 is that target.
- **Two-register model.** R01 = DESIGN register; R33 = EXECUTION register. R33
  does not replace R01.

## §2 — Method Spine (R28 §2 disposition vocabulary, locked)
Every task carries one disposition against the as-built baseline: **KEEP** (retain)
· **WIRE** (connect) · **EXTEND** (extend) · **REBUILD** (replace) · **FRESH**
(net-new, R29-owned). This locked vocabulary governs every row; the
Aligned/Migrate/Wire/Net-new scoping labels are retired in its favour.

## §3 — Definition of "Green" (per-task contract)
A task is green only when it carries and satisfies all of: (1) disposition (§2);
(2) R31 phase 0–6 + R23/R28 M-step where applicable; (3) definition-of-done;
(4) dependency edge; (5) a named test/evidence artifact (first-class, not a
Stage-3 afterthought). **CI gate (R30 §6):** build → test-gate → deploy →
health-check → rollback. No deploy without the repo suite + compliance-invariant
assertions: tenant-isolation/RLS, aggregate-only, no-behavioural-inference,
consent-gates. The /proof standard is the floor; the infra repo (proof apparatus,
empty per R30 §9) is itself a build lane.

## §4 — Execution Register Schema
Task row: `Task-ID (T-<phase>.<n>) | Phase (0–6) | Milestone (M1–M10 or —) | Lane
(platform/api/tutor/infra/frontend/all) | Disposition | Definition-of-done | Depends-on
| Test/Evidence | Status (planned→in-progress→green)`. Rows populated per phase
in subsequent passes (§5).

## §5 — Phase 0–6 Lane Skeleton (instantiates R31 §3)
### Phase 0 — Baseline & Freeze
Drift→zero delta (R23); dev+staging parity; LiteLLM→Bedrock seam live; contracts frozen (R24). No build proceeds on an unverified baseline.

| Task-ID | Phase | Milestone | Lane | Disposition | Definition-of-done | Depends-on | Test/Evidence | Status |
|---|---|---|---|---|---|---|---|---|
| T-0.0 | 0 | — | all | KEEP+FRESH | Edu-OS platform/api/tutor/frontend cloned from academy-* with full git history; Edu-OS-infra greenfield; academy-* untouched and serving the /proof deployment | — | repo manifest; git-log history-preservation proof; academy /proof smoke pass | done |
| T-0.1 | 0 | — | platform | KEEP | live schema snapshotted; committed migrations replayed to a clean DB; schema-diff resolved to zero unexplained delta (each delta adopted or reverted); orphan 20260616121438_add_onboarding_jsonb ALTER logged to M10; migrations 0001/0007/0010 confirmed | T-0.0 | schema-diff report (zero unexplained delta); drift-resolution log — satisfies R23 §7 gate 1 | done — runtime proof → T-0.2 |
| T-0.2 | 0 | — | infra | FRESH | dev and staging stood up on one managed stack (same Postgres+pgvector, Redis, inference seam, RLS posture); environments differ only in scale tier, data, secrets; no environment-specific code paths | T-0.0, T-0.1, T-0.3, T-0.4 | parity-check report across all five stack components | in-progress — local + hosted ap-south-1 parity PROVEN (from-zero migrate, 22/2/44 both; b571d08); OUTSTANDING: dev+staging split per row-def (one managed stack + branches — reconcile vs definition) |
| T-0.3 | 0 | — | tutor | KEEP+FRESH | LiteLLM gateway deployed; BUILT LLMProvider interface retained as the swap seam; FRESH config-driven multi-provider factory makes provider/model swappable per environment; Bedrock reached via LiteLLM pinned ap-south-1; BUILT retry/backoff posture in place | T-0.0, T-0.4 | provider-swap test (config flip, no code change); ap-south-1 region assertion; healthCheck pass | in-progress — LLM seam LIVE-PROVEN (real Mistral L3 turn via LiteLLM/Mantle proxy, in-region, mock off, 200 OK; infra 356e15a/12d8bc8); OUTSTANDING: FRESH multi-provider factory + provider-swap test |
| T-0.4 | 0 | — | all | KEEP+FRESH | 12-factor config externalized; secrets sourced from secrets-manager (DB, JWT-signing, inference-provider, govt-release creds); tenant_id resolves from the app_metadata claim only and config never reintroduces the user_metadata fallback (the code removal itself is M3); MOCK_RETRIEVAL forced off outside unit tests | T-0.0 | config-surface inventory per environment; secrets-manager wiring proof; static assertion that no user_metadata fallback path exists in config resolution; MOCK_RETRIEVAL=off check | in-progress — MOCK forced off (LLM_ALLOW_MOCK=false, loud-throw); embedding endpoint externalized (4f91945); OUTSTANDING: secrets-manager wiring + M3 user_metadata fallback removal |
| T-0.5 | 0 | — | all | KEEP+FRESH | openapi.yaml established as SSOT (types generated, not hand-kept); BUILT C1-C10 and G1-G3 absorbed with status; FRESH C11-C17 declared as shapes (bodies finalised later per §6 spec-map); contract-test discipline armed in CI so code-vs-contract drift fails the build | T-0.0 | frozen openapi.yaml; R24 registry statuses; green contract-test run; generated-types no-drift check | in-progress — freeze done 9a9a151/f203220; OUTSTANDING: CI contract-test armed |
| T-0.6 | 0 | — | infra | KEEP+FRESH | per-repo pipeline build → test-gate → deploy → health-check → rollback-on-failure; mandatory test-gate blocks any deploy without the repo suite plus compliance-invariant assertions (tenant-isolation, aggregate-only, no-behavioural-inference, consent-gates); RAGAS faithfulness gate ≥0.90 FRESH in the tutor repo | T-0.0, T-0.2, T-0.5 | green per-repo gate run (all five stages exercised); four compliance-invariant assertions passing; RAGAS gate present in tutor | in-progress — W1a-W1d CI substrate (uniform typecheck+ci x3; Option-A loud-skip DB-gating both governance suites, gate-flip proven both directions) + W2-lead migration 0012 chunks grant proven (42501 clears, tenant-isolation subtests execute); commits platform 5451f5c/802840f/71815f2, tutor 0bdb3da/35da1de/ceb6a58/9844c21, api d209cda/e294e10/6d0333f/89d6d49; OUTSTANDING: per-repo orchestrator (build->test-gate->deploy->health->rollback) + 3 armed-pending compliance assertions + RAGAS >=0.90 (tutor) + hosted ap-south-1 gate run |

*Phase-0 Gate:* drift baseline = zero · environments parity-verified · contract-tests green (R31 §3 / R23 §7).
### Phase 1 — Security & Data Spine
M1 helpers → M2 authz tables + cutover → M3 tenant-isolation hardening (the security-critical close); API auth/tenant middleware WIRE follows M2/M3. Single-instance dev sufficient; Redis deferrable (R31 §5). Contracts in play: C9, G1, C16.

| Task-ID | Phase | Milestone | Lane | Disposition | Definition-of-done | Depends-on | Test/Evidence | Status |
|---|---|---|---|---|---|---|---|---|
| T-1.1 | 1 | M1 | platform | REBUILD | helper functions has_role/in_scope/is_guardian_of/teaches/has_skill regenerated (additive) to the R22 authz model; they back the four-layer authz and the RLS shapes M9 later applies | T-0.1 | per-predicate unit tests across role/scope/guardian/teaching/skill fixtures; additive-only migration (no drops) | planned |
| T-1.2 | 1 | M2 | platform | REBUILD | authz tables created (memberships, skill_grants, org_units, scope_bindings, guardianships, teaching_assignments, reachable_scope_mv); memberships backfilled from users.role; backfill parity verified before any drop | T-1.1 | backfill-parity report (R23 §7 gate 4); additive migration applied | planned |
| T-1.3 | 1 | M2 | platform | REBUILD | all readers cut over to memberships; users.role dropped only after parity confirmed; destructive-change discipline followed (backfill → parity → cutover → drop) | T-1.2 | no-users.role-references proof (CI grep); destructive migration applied post-parity; no-regression smoke (R23 §7 gate 5) | planned |
| T-1.4 | 1 | M3 | platform | EXTEND | current_tenant_id() resolves tenant_id from memberships + app_metadata claim only; user_metadata fallback removed, plus the api rls.ts hardcoded-UUID tenant fallback (a silent cross-tenant default) and the ephemeral-key / default-key JWT fallbacks (tutor jwt.service, api KMS auto-gen) removed (destructive-security; disposition-reconciliation 2026-06-22); the T-0.4 config constraint now enforced in code | T-1.3 | security test — a user_metadata-only JWT yields no tenant access (proves fallback gone); current_tenant_id() unit test resolves from app_metadata + memberships only; no-regression smoke | planned |
| T-1.5 | 1 | — | api | WIRE | API auth/tenant middleware wired to the new authz spine — C9 tenant propagation (Supabase Auth → tenant_id bound → RLS before any read/write) and G1 per-turn scoped-JWT (retrieval-read-only, minutes TTL, tenant+uid claims); BUILT RS256 auth retained and extended to propagate memberships-based tenant context | T-1.4, T-0.5 | middleware integration test (request without valid tenant context denied); G1 scoped-JWT verified (TTL + read-only scope + cross-repo public-key verification); cross-tenant request blocked at the DB | planned |

*Phase-1 Gate:* G5 command-isolation verified · destructive-change discipline on the users.role drop (backfill → parity → cutover → drop) (R31 §3 / R23 §7).
### Phase 2 — Core Domain
M4 consent event-ledger (+ the signals write-time behavioural-exclusion gate) → M7 child-data plane; M5 progress regrain (unlocks concept-level remediation); M6 audit hash-chain → tutor audit-write WIRE + real-retrieval WIRE; M8 government-aggregator lane (core). Spans platform + tutor. Contracts in play: C15, C17, C4, C8 (AuditEvent v2), C14.

| Task-ID | Phase | Milestone | Lane | Disposition | Definition-of-done | Depends-on | Test/Evidence | Status |
|---|---|---|---|---|---|---|---|---|
| T-2.1 | 2 | M4 | platform | REBUILD | consents event-ledger created (R26); dpdpa_consents migrated boolean→grant events; signals.consent_id rebound to the ledger; dpdpa_consents retired after cutover with backfill parity verified first | T-0.1 | backfill-parity report (consent events reconcile to prior boolean state); cutover migration applied; dpdpa_consents retired post-parity | planned |
| T-2.2 | 2 | M4 | platform | WIRE | write-time gate on signals rejects behavioural/psychological-inference fields (Locked #2 hard line) while permitting comprehension/academic signals; enforced at the write boundary not by downstream filtering; consent-scope wired to the M4 ledger | T-2.1 | exclusion test — a behavioural-inference signal write is rejected and a comprehension/academic write succeeds; consent-scope test — a signal write without valid consent_id is rejected | planned |
| T-2.3 | 2 | M7 | platform | EXTEND | profiles.dob added; child separation/flag established; guardian comprehension-only grants folded into the M2 guardianships table; verifiable-consent fields added; system moves from 18+-only to minor/guardian-capable | T-2.1 | minor/guardian fixture tests (a minor requires a guardian grant; guardian access is comprehension-only with no behavioural surface); verifiable-consent field validation | planned |
| T-2.4 | 2 | M5 | platform | REBUILD | progress regrained to concept/section + state; lesson-grain rows migrated; assessment_attempts and completions added; unlocks R11 concept-level remediation (Locked #6) | T-0.1, T-2.10 | backfill-parity report (lesson-grain → concept-grain counts reconcile); remediation smoke — a failed concept re-teaches only that concept, never the chapter | planned |
| T-2.5 | 2 | M6 | platform | EXTEND | audit_log extended (actor, hash_prev, hash_self, anchor_ref, turn fields); immutability preserved; hash-chain backfilled from genesis; chain verifiable end-to-end | T-0.1 | hash-chain integrity test (tampering any record breaks the chain); genesis-backfill verification; append-only immutability assertion | planned |
| T-2.6 | 2 | M6 | tutor | WIRE | tutor audit-write wired to the real hash-chain (M6); G2 hard-stop enforced — an audit-write failure yields decision error with no response, on the real chain not a stub; and the api adds POST /v1/tutor/audit (currently absent → 404) with the tutor emitting a real audit_ref (currently a faked turn-timestamp) — disposition-reconciliation 2026-06-22 | T-2.5 | G2 hard-stop test (induced audit-write failure → decision error, no answer emitted); audit-before-respond ordering verified against the live chain | planned |
| T-2.7 | 2 | — | tutor | KEEP+WIRE | BUILT retrieval engines (VectorService/KeywordService/RrfEngine — design KEEP) un-mocked and wired to live pgvector; MOCK_RETRIEVAL off; HNSW+BM25→RRF (k=60, top_k=8, floor 0.70, min_chunk_count 2) returns grounded tenant-scoped agent_scope=tutor chunks; verified against a seeded test corpus — production-corpus ingestion depends on R34 (Gap-A); chunks table EXTENDed with chapter_id/section fields for section-anchoring, and the grounding section_heading stub and the litellm hardcoded mock-response fallback removed — disposition-reconciliation 2026-06-22 | T-0.4 | retrieval integration test on seeded corpus (RRF returns grounded chunks; similarity_floor + min_chunk_count enforced; agent_scope gate fail-closed); MOCK_RETRIEVAL=off confirmed | planned |
| T-2.8 | 2 | M8 | platform | WIRE+FRESH | govt-aggregator role (FRESH); govt_release_log (FRESH); DP-budget columns ε/min-cell (FRESH); above-RLS grant scaffolding; extends the BUILT command-plane quintuple_command_ro/command_read_log (WIRE); lane core only — surfacing views are Phase 5 | T-1.3 | role-isolation test (govt-aggregator reaches scaffolding only, never base tables — G5 precursor); govt_release_log write test; DP-budget column presence | planned |
| T-2.9 | 2 | M6 | platform | FRESH | framework_crosswalk and ai_risk_register tables created (R27 DDL per R29 §4.3); ai_risk_register.persona NOT NULL constrained to {P1,P2,P3,P4,P5,orchestrator} seeded from R27 §5; RLS-at-creation (R22 shape); table DDL is Phase-2 but CONTENT population (crosswalk mappings, risk entries) is COUNSEL-GATED — blocked on R26/R27 external sign-off (lawful-basis matrix, framework crosswalk, AI-risk register) | T-0.1 | table-creation migration; RLS-isolation test; persona-enum constraint test; counsel-gate flag recorded (content population gated on R26/R27 sign-off — a register-level dependency, not a code test) | planned |
| T-2.10 | 2 | — | platform | FRESH | curriculum-grain tables chapters/sections/concepts created per R13 — the entity concept-level remediation re-teaches and that M5 regrains progress to; RLS-at-creation; absent from the BUILT substrate (VAULT GAP — R29 FRESH-DDL inventory must add this DDL; design exists in R13); content population via R34 lesson ingestion | T-0.1 | tables created with RLS-isolation; concept/section entities resolvable so M5 and remediation can reference them; blocked pending the R29 amendment | blocked — R29 amendment |

*Phase-2 Gate:* backfill parity (consent, progress cutovers) · no-regression smoke (tutor retrieval, audit-before-respond, abstention) (R31 §3 / R23 §7).
### Phase 3 — Persona Builds
CapBAC mint/verify seam (C14) → P2–P5 FRESH domain tables (RLS-at-creation + structural invariant controls) + per-persona reasoners (ADR-P003 eight-field spec-contract, C11) → Master Orchestrator (C12, tutor-co-located, CapBAC) + D-5 evaluator seam (P3/P4 MVP-stub). All FRESH; gated by ADR-P003 (locked). Contracts: C11, C12, C14. Reasoner/Orchestrator bodies in R16–R20/ADR-P003; R29 provides the table DDL.

| Task-ID | Phase | Milestone | Lane | Disposition | Definition-of-done | Depends-on | Test/Evidence | Status |
|---|---|---|---|---|---|---|---|---|
| T-3.1 | 3 | — | tutor | FRESH | CapBAC capability-token mint/verify seam built (C14, ADR-P002 D3) — scoped verifiable authority issued to tutor / govt-aggregator / persona reasoners / Orchestrator; mint + verify interface live; crypto (OAuth2/DID/macaroon) deferred to authz Phase-2 (seam-now, interface stable) | T-1.4 | mint/verify unit test (a scoped token verifies for its scope, is rejected out-of-scope); seam-stability assertion (a future crypto backend swaps in without interface change) | planned |
| T-3.2 | 3 | — | platform | FRESH | P2 Faculty Ops FRESH tables — curriculum_maps, content_authoring, assessment_authoring, faculty_workload + faculty_workload_mv + faculty_ops_analytics_mv (R16/R29 §5); standard convention (R29 §3); RLS-at-creation shapes S1/S2; schema-level controls — faculty_workload_mv has NO faculty-performance-score column (ruling A); faculty_ops_analytics_mv aggregate-only, comprehension-only, k-floored | T-1.1, T-1.4 | RLS-isolation test; schema assertion — no performance-score column on faculty_workload_mv; aggregate-only + k-floor assertion on faculty_ops_analytics_mv; D-7 scope-isolation CI-gate | planned |
| T-3.3 | 3 | — | platform | FRESH | P3 Compliance FRESH tables — compliance_obligations, compliance_assessments (append-only, no UPDATE/DELETE grant), compliance_exceptions (individual-grain), regulatory_reports (R17/R29 §5); RLS-at-creation shape S4; compliance_exceptions reachable by the compliance role only | T-1.1, T-1.4 | RLS-isolation test; append-only assertion on compliance_assessments (UPDATE/DELETE denied); compliance-role-only access test on compliance_exceptions; D-7 gate | planned |
| T-3.4 | 3 | — | platform | FRESH | P4 Management FRESH tables — kpi_aggregates, decision_criteria, decision_evaluations (append-only), management_views (R18/R29 §5); RLS-at-creation shape S4; aggregate-only lane — management_views enforce the no-individual-lane rule (no view resolves to an individual student or faculty row) | T-1.1, T-1.4 | RLS-isolation test; append-only assertion on decision_evaluations; no-individual-lane assertion on management_views (an individual-resolution query returns no individual rows); D-7 gate | planned |
| T-3.5 | 3 | — | platform | FRESH | P5 Admissions FRESH tables — applications, applicant_profiles, lifecycle_states, admission_decisions, eligibility_checks + consent-overlay table (6 total per R29 §5; R19); RLS shapes S2/S4 + consent overlay; schema-level controls — admission_decisions.decided_by_user_id always references a human (HITL); eligibility_checks boolean criteria-met only (no score/ranking column); lifecycle_states has no predictive/behavioural column | T-1.1, T-1.4, T-2.1 | RLS-isolation test; schema assertions — no score/ranking on eligibility_checks, no predictive/behavioural column on lifecycle_states; HITL assertion — admission_decisions requires a human decided_by_user_id; consent-overlay enforcement test | planned |
| T-3.6 | 3 | — | tutor | FRESH | P2 Faculty Ops reasoner — instantiates the ADR-P003 eight-field spec-contract (C11); domain per R16; reads/writes P2 tables (T-3.2); uses its CapBAC token (T-3.1); invariants — comprehension-only, no faculty performance scoring, aggregate analytics k-floored, teacher-in-the-loop on outputs | T-3.2, T-3.1 | per-persona invariant tests (comprehension-only output; no performance-score emission; HITL gate); C11 contract-conformance test; CapBAC-scoped invocation test | planned |
| T-3.7 | 3 | — | tutor | FRESH | P3 Compliance reasoner — ADR-P003 contract (C11); domain per R17; produces append-only compliance_assessments into T-3.3 tables; uses CapBAC token (T-3.1); invariants — compliance-role scope, individual-grain exceptions role-only, HITL on outputs | T-3.3, T-3.1 | invariant tests (compliance-scope isolation; exceptions role-only; HITL); C11 conformance; CapBAC-scoped invocation | planned |
| T-3.8 | 3 | — | tutor | FRESH | P4 Management reasoner — ADR-P003 contract (C11); domain per R18; aggregate-only with no individual resolution; produces append-only decision_evaluations; uses CapBAC token (T-3.1); invariants — aggregate-only, no-individual-lane, HITL on outputs | T-3.4, T-3.1 | invariant tests (aggregate-only output; no individual resolution; HITL); C11 conformance; CapBAC-scoped invocation | planned |
| T-3.9 | 3 | — | tutor | FRESH | P5 Admissions reasoner — ADR-P003 contract (C11); domain per R19; admission decisions human-authored (reasoner proposes, human decides — HITL); eligibility boolean-only (no scoring/ranking); no predictive/behavioural inference; uses CapBAC token (T-3.1) | T-3.5, T-3.1 | invariant tests (no autonomous admission decision; boolean-only eligibility; no predictive output); C11 conformance; CapBAC-scoped invocation | planned |
| T-3.10 | 3 | — | tutor | FRESH | Master Orchestrator — FRESH reasoner co-located in tutor (MVP); own CapBAC token (T-3.1); C12 coordination envelope — deterministic, bounded, logged handoff with explicit routing + conflict resolution across P1–P5; no open-ended agent loops | T-3.6, T-3.7, T-3.8, T-3.9, T-3.1 | C12 coordination test (routing deterministic + bounded; every handoff logged; conflict resolution deterministic); no-open-ended-loop assertion (bounded step count); CapBAC-scoped invocation | planned |
| T-3.11 | 3 | — | tutor | FRESH | D-5 evaluator seam for P3/P4 as an MVP-stub — the evaluator producing compliance_assessments (P3) and decision_evaluations (P4) is stubbed (deterministic placeholder outputs); seam interface stable for the full evaluator later; outputs append-only into the P3/P4 tables | T-3.3, T-3.4, T-3.7, T-3.8 | stub-output test (well-formed append-only records emitted); seam-stability assertion (full evaluator swaps in without interface change) | planned |

*Phase-3 Gate:* per-persona invariant tests — comprehension-only · aggregate-only where applicable · HITL on outputs · scope-isolation D-7 CI-gate (R31 §3).

### Phase 4 — Holistic RLS Regeneration (M9, runs last)
Drop the 44 bespoke policies; apply the ~4 R22 shape templates via the regenerated M1 helpers; FORCE RLS; index every predicate column — across the full schema (BUILT-reconciled + all FRESH persona tables now present). FRESH tables carry RLS-at-creation; M9 is the final consolidation + global FORCE/index pass. Runs last by construction (R23: depends on M1, M2, and every table existing).

| Task-ID | Phase | Milestone | Lane | Disposition | Definition-of-done | Depends-on | Test/Evidence | Status |
|---|---|---|---|---|---|---|---|---|
| T-4.1 | 4 | M9 | platform | REBUILD | drop the 44 bespoke RLS policies across the 22 BUILT base tables; apply the ~4 R22 shape templates (S1–S4) via the regenerated M1 helpers across the full schema (BUILT-reconciled + all FRESH persona/core tables); every table receives exactly one shape; the shapes reproduce and tighten prior policy intent | T-1.1, T-1.3, all Phase-2/3 table tasks (every table must exist) | policy-equivalence test — the ~4 shapes reproduce and tighten the intent of the 44 originals; 44 bespoke policies confirmed dropped; no table left without a shape | planned |
| T-4.2 | 4 | M9 | platform | REBUILD | FORCE RLS on every table; index every RLS-predicate column and FK column; deny-by-default holds globally | T-4.1 | FORCE-RLS verification across all tables (no unforced or bypass leakage); predicate-column + FK index-coverage check | planned |

*Phase-4 Gate:* RLS parity — every table denies cross-tenant access · deny-by-default holds · the ~4 shapes reproduce and tighten prior intent (the largest gate; deliberately late) (R31 §3 / R23 §7 gate 3).
### Phase 5 — Government Channel Surfacing & Cleanup
Production stood up first (parity, ap-south-1 residency across data/cache/inference, MV-refresh worker live); then the M8 aggregate surfacing views (above-RLS over persona MVs, k-floored, de-identified, DP-budget, every read logged) completing the channel begun in Phase 2; then M10 cleanup. C13. De-identification-gated, not consent-gated (ADR-P001 — moat independent of consent rates).

| Task-ID | Phase | Milestone | Lane | Disposition | Definition-of-done | Depends-on | Test/Evidence | Status |
|---|---|---|---|---|---|---|---|---|
| T-5.1 | 5 | — | infra | FRESH | production environment stood up (R30 §2 parity) before the government lane; ap-south-1 residency pin enforced across data + cache + inference; MV-refresh worker live (reachable_scope_mv, faculty_ops_analytics_mv, kpi_aggregates on configured cadence) | T-0.2, T-4.2 | production parity-check; residency assertion (ap-south-1 across data/cache/inference, no cross-region egress); MV-refresh worker run (staleness bounded to cadence) | planned |
| T-5.2 | 5 | M8 | platform | FRESH | above-RLS aggregate surfacing views over the persona MVs (P4 kpi_aggregates, P2 faculty_ops_analytics_mv); k-anonymity floor enforced; de-identified; DP release-budget (ε/min-cell) enforced; every read logged to govt_release_log; C13; completes the M8 channel; de-identification-gated, not consent-gated (ADR-P001) | T-2.8, T-3.2, T-3.4, T-4.2, T-5.1 | k-floor test (sub-threshold cells suppressed); de-identification test (no PII, no individual resolution); DP-budget test (ε/min-cell enforced + tracked); govt_release_log write-on-every-read test; G5 command-isolation re-check (views only, never base tables) | planned |
| T-5.3 | 5 | M10 | platform | REBUILD | resolve the student_profile/profiles inconsistency; drop the orphan 20260616121438_add_onboarding_jsonb ALTER (logged in T-0.1, deferred to M10 per R23); schema reconciled to target with no orphan artifacts | T-2.1, T-2.3 | orphan ALTER confirmed dropped; student_profile/profiles consolidated; final schema-diff clean | planned |

*Phase-5 Gate:* k-floor + de-identification verified · G5 command-isolation re-checked on the govt lane (the highest-precision leak surface) (R31 §3).
### Phase 6 — Frontend (FLAGGED — gated on the frontend-scoping session)
Built against the now-frozen R24 contracts: reconcile (deployed↔local → one source) → re-contract (typed client off frozen OpenAPI) → wire (real data) → extend (P2–P5 + role surfaces + government channel + corrected remediation + minor/guardian + lesson/multimodal) → harden (DS realignment, 37 TS errors, zero→tests). Not greenfield — migrate/wire/extend of the BUILT shell. Per-task disposition is DEFERRED to §7 / the frontend-scoping session, which also resolves the open repo-topology question (one frontend repo vs two) and the emergent design. Lesson/multimodal surfaces additionally gated on R34/R35 (Gap-A/Gap-B). Every row is status blocked — frontend-scoping session.

| Task-ID | Phase | Milestone | Lane | Disposition | Definition-of-done | Depends-on | Test/Evidence | Status |
|---|---|---|---|---|---|---|---|---|
| T-6.1 | 6 | — | frontend | deferred (§7) | reconcile the deployed↔local divergence into a single source of truth (deployed lags local per the 2026-06-19 audit); resolve the open repo-topology question — one frontend repo or two | frontend-scoping session | single reconciled source; repo-topology decision recorded | blocked — scoping |
| T-6.2 | 6 | — | frontend | deferred (§7) | regenerate the typed client off the frozen R24 OpenAPI, replacing the BUILT hand-written 4-endpoint untyped contract; frontend consumes the frozen contract surface | T-0.5, T-6.1 | generated typed client against R24 OpenAPI; no hand-kept contract drift | blocked — scoping |
| T-6.3 | 6 | — | frontend | deferred (§7) | bind real data — replace the ~2–3 real bindings and remaining stubs with real API calls against C1 and the backend contracts | T-6.2, backend green (Phases 1–5) | real-data integration (stubs eliminated; live API calls verified) | blocked — scoping |
| T-6.4 | 6 | — | frontend | deferred (§7) | FRESH role/persona UIs (P2–P5 faculty/compliance/management/admissions + government/management/parent/teacher) + government channel surface + corrected concept-level remediation flow (Locked #6) + minor/guardian flows; lesson/multimodal surfaces gated on R34/R35 | T-6.3, C11/C15/C16 frozen, R34/R35 | per-persona + role surfaces; remediation + minor/guardian flows; lesson/multimodal surfaces deferred to R34/R35 | blocked — scoping |
| T-6.5 | 6 | — | frontend | deferred (§7) | design-system realignment (resolve the DS-001 drift teal→gold+purple+green); fix the 37 TS errors; establish frontend test coverage (BUILT zero → suite) | T-6.4 | DS-aligned components; zero TS errors; frontend test suite green | blocked — scoping |

*Phase-6 Gate:* built against frozen R24 contracts; per the frontend-scoping-session output (resolves repo-topology, per-task disposition, emergent design) — Phase 6 cannot start until that session lands (R31 §3 / §7).
## §6 — Deferred-Seam Instantiation (R30/R31 flags → tasks)
- **S1 — Tech-stack.** Cloud accounts/services, hosting (lean: Supabase Pro /
  Bedrock / Render / Vercel), CI, observability (R30 §11.1); scale/prod inference
  budget (§11.2).
- **S2 — Frontend-scoping session** (R31 §7) — precedes Phase 6.
- **S3 — Redis introduction** (R31 §5) — at Phase 3; deferred through Phase 1–2.
- **S4 — MV refresh mechanism + worker** (R23/R30) — live before Phase 5.

## §7 — Architecture-Gap Closures (design prerequisites — STOP-and-flag)
Two gaps surfaced in Stage-2 scoping that the locked vault does not design. Per
single-source they are VAULT DESIGN, authored as new register items before their
build tasks:
- **Gap-A — Content ingestion pipeline → new vault item (proposed R34).** Corpus
  seeding (PDF/EPUB ingest + native authored format) converging on the locked
  corpus schema (R12). Vault deferred it (R12 §6). Gates real-retrieval wiring
  (R30 §9) + the lesson lane.
- **Gap-B — Multimodal layer → new vault item (proposed R35).** Figure/equation
  corpus elements (retrievable+citable+surfaceable), the voice/video governed
  modality ("render, never invent" — R12 §7), and the lesson-playback manifest.
  The figure-corpus extension touches R12/R21/R22 → amendment-discipline (surface
  blast radius first).
These two are the first Stage-2 activity; their build tasks slot into Phase 0
(ingestion/retrieval) and Phase 6 (lesson/multimodal).

## §8 — Demo-Data Seed (deferred task)
One-pass demo-data seed (ADR-P002 §8), sequenced at data-model/RLS readiness
(Phase 1–2). **Synthetic by default** (Q-A2-2). Comprehensive at the
institution/fiduciary level (student→guardian→teacher→school); the minister
surface is **aggregate-only, k-floored, comprehension-only, base-table-denied**
(ADR-P001 / ADR-P002 / R22 §5) — the boundary narrated as the moat, never
individual records. Align demo chapter 11th vs 12th-CS at seed scoping.

## §9 — Governance Alignment
No design re-decision (§1). Compliance-invariant CI gates (§3) enforce Locked #1
(aggregate-only), Locked #2 (no behavioural inference), consent-gates,
tenant-isolation on every deploy. Evidence first-class — the infra/proof apparatus
is a build lane, not a Stage-3 afterthought.

## §10 — Cross-References
Consumes: R01 · R23 · R28 · R29 · R30 · R31 · R24 · R02–R22/R25–R32. Feeds: Stage-3.

## §11 — Open Flags
- Gap-A (R34) + Gap-B (R35) design authoring — the immediate next Stage-2 work.
- Per-phase task population (§5) — subsequent register passes.
- Frontend-scoping session (S2) — pending.
- EPUB + one-chapter ingestion spike — validates Gap-A/Gap-B on real content.

## §12 — Execution Risks & Checkpoints (Stage-2 close-out · reverse-brainstorm)

Enumerated failure modes of this execution plan and the checkpoint that catches each. Scoped to implementation/execution.

**Critical-path external dependencies** — longer lead time than the build that consumes them; must run in parallel from the Stage-2/3 boundary:
- **Counsel sign-off (R26/R27 → T-2.9 content).** Tables are Phase-2; the lawful-basis matrix, framework crosswalk, and AI-risk-register content require external legal sign-off. Started late, P3-Compliance and the government lane are empty shells. → Open the counsel track now; track as critical-path.
- **Frontend-scoping session.** Gates all of Phase 6 and the one-repo-vs-two decision. → Must conclude by the time Phase 5 lands, so Phase 6 starts without a stall.
- **R34/R35 (lesson ingestion + multimodal gap designs).** Gate the tutor lesson lane and T-2.7's real-corpus validation. → R34 + a one-chapter real-corpus spike before T-2.7 is credited green.

**High-blast-radius checkpoints:**
- **M9 (T-4.1) — the largest gate.** 44 bespoke policies → ~4 shapes, full schema, runs last; a non-faithful shape is a silent cross-tenant leak or a persona-breaking over-restriction. → Differential policy-equivalence: snapshot the 44 originals' effective access matrix pre-M9, replay post-M9, assert equivalence-or-tightening per table, on production-shaped data — not deny-by-default on fixtures.
- **Disposition-inventory staleness.** The KEEP/WIRE/EXTEND map rests on the 2026-06-19 snapshot; one KEEP (retrieval) was already found mocked. → Phase-0 disposition-reconciliation gate: validate each KEEP/WIRE against the actual cloned code before Phases 1+ commit.
- **Infra/CI is a prerequisite, not a parallel nicety (T-0.6).** Every gate's evidence assumes a test/CI apparatus that is greenfield. → Infra-green is a hard Phase-0 exit; no downstream green is creditable until it exists.

**Silent-failure watches:**
- Managed-parity drift (T-0.2/T-5.1): no-env-specific-code-paths can break via managed-service version skew → recurring CI parity-check, not one-time.
- Orchestrator-in-tutor coupling (T-3.10): the D-7 scope-isolation gate must cover that shared-process boundary explicitly.

**Deferred-seam landing map (reconciles §6 at Stage-2 close):** the §6 seams are now instantiated into the phase plan — S1 tech-stack/cloud/CI → T-0.2/T-0.6/T-5.1; Redis → Phase 3 (R31 §5); MV-refresh → T-5.1; frontend-scoping → remains open (Phase-6 gate). §6 retains the seam definitions; this is their landing map.

**Disposition reconciliation (2026-06-22) — §12 checkpoint result.** Validated R28's KEEP/WIRE/EXTEND/REBUILD/FRESH map against the 2026-06-19 as-built audit (clone-source repos, byte-identical to the clones). ~16 dispositions confirmed; the 2 known-stale already corrected (retrieval, corpus-boundary → T-2.7). Findings folded into the register:
- Curriculum grain (chapters/sections/concepts) absent — designed in R13, omitted from R29's FRESH DDL inventory, unbuilt. Concept-level remediation (Locked #6) and M5 concept-regrain depend on it. New row T-2.10 (FRESH); VAULT GAP flagged — R29 FRESH-DDL inventory must add chapters/sections/concepts (design exists in R13); coupled to R34 lesson ingestion.
- T-1.4 / M3 expanded: remove the api rls.ts hardcoded-UUID tenant fallback (a silent cross-tenant default — leak) and the ephemeral-key / default-key JWT fallbacks, in addition to user_metadata.
- T-2.6 expanded: api adds POST /v1/tutor/audit (currently 404) + real audit_ref.
- T-2.7 expanded: chunks EXTEND (chapter_id/section fields); remove the grounding section_heading stub and the litellm mock-response fallback.
- placement_outcomes: R28 tagged it KEEP; it exists in no migration — phantom; dropped from the KEEP inventory.
Gate result: disposition map validated; genesis (T-0.0) clear on the corrected map.

## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-06-22 | Scaffold authored. Stage-2 execution register opened (R33): purpose/placement; R28 disposition method spine; migration-aware definition-of-green + CI compliance-invariant gates; register schema; Phase 0–6 lane skeleton instantiating R31; deferred-seam items S1–S4; architecture-gap closures registered as design prerequisites (Gap-A→R34, Gap-B→R35); deferred synthetic demo-data seed with aggregate-only minister constraint. Per-task population deferred to per-phase passes. | Founder (AG) — with Chief Product Architect |
| v0.2 | 2026-06-22 | Phase 0 (Baseline & Freeze) populated: 7 task rows T-0.0–T-0.6 (repo genesis, drift→zero, dev+staging parity, LiteLLM→Bedrock seam, config/secrets model, contract freeze, CI test-gate) with disposition, definition-of-done, dependency edges, named test/evidence, and the Phase-0 gate. Resolved fallback-removal sequencing: config-constraint Phase-0 vs code-removal M3 (R30 §3 / R23 M3). §4 Lane enum extended with 'all' for cross-cutting tasks. | Founder (AG) — with Chief Product Architect |
| v0.3 | 2026-06-22 | Phase 1 (Security & Data Spine) populated: 5 task rows T-1.1–T-1.5 — M1 helpers (REBUILD); M2 split into additive backfill (T-1.2) and gated destructive users.role drop (T-1.3) (REBUILD); M3 tenant-isolation hardening with user_metadata fallback removal (EXTEND); post-M2/M3 API auth/tenant middleware WIRE (C9 + G1). Phase-1 gate recorded (G5 command-isolation + destructive-change discipline). | Founder (AG) — with Chief Product Architect |
| v0.4 | 2026-06-22 | Phase 2 (Core Domain) populated: 8 task rows T-2.1–T-2.8 across platform + tutor — M4 consent ledger (REBUILD) + signals write-time behavioural-exclusion gate as a dedicated row (WIRE, Locked #2); M7 child-data plane (EXTEND); M5 progress regrain (REBUILD, unlocks concept-level remediation); M6 audit hash-chain (EXTEND) → tutor audit-write WIRE + real-retrieval WIRE (KEEP+WIRE, seeded-corpus scoped, production ingestion flagged depends-R34); M8 govt-aggregator lane core (WIRE+FRESH). Reconciled R28 retrieval-KEEP vs as-built-mocked vs R31 real-retrieval-wired. Phase-2 gate recorded. | Founder (AG) — with Chief Product Architect |
| v0.5 | 2026-06-22 | Phase-2 correction (caught via R29 §2/§4.3): added T-2.9 — the M6 FRESH compliance tables framework_crosswalk and ai_risk_register (R27) were absent from the original Phase-2 M6 population, which covered only the audit_log hash-chain extension (T-2.5). Table DDL is Phase-2; content population flagged COUNSEL-GATED on R26/R27 sign-off. | Founder (AG) — with Chief Product Architect |
| v0.6 | 2026-06-22 | Phase 3 (Persona Builds) populated: 11 task rows T-3.1–T-3.11 (all FRESH) — CapBAC mint/verify seam C14 placed at first-consumption as the Phase-3 foundational row (AG ruling); P2–P5 data layers with structural invariant controls as schema-level assertions (no faculty perf-score, append-only ledgers, no-individual-lane, HITL admission decisions, boolean-only eligibility, no predictive columns); P2–P5 reasoners instantiating the ADR-P003 C11 contract; Master Orchestrator (C12, CapBAC, tutor-co-located); D-5 evaluator seam P3/P4 MVP-stub. Reasoner/Orchestrator bodies referenced to R16–R20/ADR-P003 (not restated). Phase-3 gate recorded. | Founder (AG) — with Chief Product Architect |

| v0.7 | 2026-06-22 | Phase 4 (Holistic RLS Regeneration, M9) populated: T-4.1 (drop 44 bespoke policies → apply ~4 R22 shapes via regenerated helpers across the full schema, REBUILD) + T-4.2 (FORCE RLS + predicate/FK indexing). Gate = RLS parity. Anchor method corrected to exact-string replace after the Phase-2 forward-span regex incident (non-uniform §5 placeholder tokens). | Founder (AG) — with Chief Product Architect |
| v0.8 | 2026-06-22 | Phase 5 (Government Channel Surfacing & Cleanup) populated: T-5.1 (production standup + ap-south-1 residency pin + MV-refresh worker live — 'production+residency first', FRESH), T-5.2 (M8 above-RLS aggregate surfacing views over persona MVs — k-floored, de-identified, DP-budget, govt_release_log; C13; de-identification-gated not consent-gated per ADR-P001), T-5.3 (M10 orphan cleanup). Gate = k-floor + de-identification + G5 command-isolation re-check. Heading-anchored, next-heading-bounded replace (span-safe). | Founder (AG) — with Chief Product Architect |
| v0.9 | 2026-06-22 | Phase 6 (Frontend) populated as a FLAGGED phase: 5 rows T-6.1–T-6.5 (reconcile → re-contract → wire → extend → harden) — migrate/wire/extend of the BUILT shell, not greenfield. Per-task disposition DEFERRED to §7 / frontend-scoping session; every row status blocked-scoping. Open repo-topology question (one frontend repo vs two) surfaced; lesson/multimodal surfaces gated on R34/R35. §5 phase population now COMPLETE (Phases 0–6, 42 task rows). | Founder (AG) — with Chief Product Architect |
| v1.0 | 2026-06-22 | §5 phase population complete (Phases 0–6, 42 task rows T-0.0–T-6.5). Added §12 Execution Risks & Checkpoints (Stage-2 reverse-brainstorm): critical-path external deps (R26/R27 counsel, frontend-scoping, R34/R35); M9 differential-equivalence, disposition-reconciliation, and infra-prerequisite checkpoints; deferred-seam landing map reconciling §6. Register finalized; status draft→active. | Founder (AG) — with Chief Product Architect |
| v1.1 | 2026-06-22 | Disposition-reconciliation amendment (§12 gate, pre-genesis): validated R28's map vs the 2026-06-19 audit. Added T-2.10 (FRESH curriculum grain chapters/sections/concepts — gates concept-level remediation; VAULT GAP flagged on R29). Expanded T-1.4 (api hardcoded-UUID + ephemeral-key fallbacks), T-2.6 (api POST /v1/tutor/audit + real audit_ref), T-2.7 (chunks EXTEND + section_heading/mock stubs). T-2.4 depends-on T-2.10. placement_outcomes KEEP corrected (phantom). §12 reconciliation record added. | Founder (AG) — with Chief Product Architect |
| v1.2 | 2026-06-22 | Phase-0 build progress: T-0.0 genesis done (5 edu-os repos cloned from local academy-* with full history; infra greenfield); T-0.1 platform drift-freeze done (orphan add_onboarding_jsonb removed — it broke from-zero db:migrate; runtime proof deferred to T-0.2 per the provisioned-DB dependency). FINDING for T-0.2: migrate.ts is destructive (DROP SCHEMA CASCADE) and the clone may carry academy's DATABASE_URL — .env must be repointed/neutralized before any migrate. | Founder (AG) — with Chief Product Architect |
| v1.3 | 2026-06-22 | Stage-2 closure. Corrected T-4.1 BUILT base-table count 23->22 (drift-freeze reconciliation: the pre-freeze audit's 23 counted the orphan student_profile removed in T-0.1; a clean from-zero migrate yields 22 base tables + 2 views + 44 policies, empirically confirmed). Added session-recap cross-reference. R33 is the locked Stage-2 execution-plan deliverable; Stage-3 consumes it without re-deciding the plan. | Founder (AG) - with Chief Product Architect |
| v1.4 | 2026-06-23 | Stage-3 Phase-0 build progress (first Stage-3 entry; v1.3 predated S-01/S-02). Logged factually — NO status-token flips (rows flip at the Phase-0 gate on infra/CI-green, against FULL definitions): T-0.0/T-0.1 remain done. T-0.3 PARTIAL — tutor LLM seam de-leaked (response model literal → config-sourced; mock → LLM_ALLOW_MOCK loud-fail gate; silent Claude default removed), commits aa3a12a + ac0ede0; OUTSTANDING vs row def: multi-provider factory, deployed gateway. T-0.4 PARTIAL — .env scaffold + verified model id (mistral.mistral-large-3-675b-instruct, ON_DEMAND/ap-south-1/residency-clean); OUTSTANDING: secrets-manager, MOCK off. T-0.2/T-0.5 unchanged (planned vs full def). Sovereignty breach CLOSED — academy-origin remotes cut, packages renamed edu-os-* (api a4e68f2 / tutor 352c79e / platform 0527f55). NEW register gaps: in-region LiteLLM proxy box (Half-2, founder-infra); academy_* live-schema table names (DD-optics); route drift /api/tutor/query vs /v1/tutor/turn (line-122 BROKEN, T-0.5 lane); T-2.10 status/text mismatch (row reads planned, text reads blocked — Phase-2 hygiene). Empirical residency map captured (apac.* bounded vs global.* worldwide; frontier Claude in ap-south-1 = global-only) → seeds R34/R35. | Founder (AG) — with Chief Product Architect |
| v1.5 | 2026-06-23 | Stage-3 Phase-0 build progress (S-05). Logged factually — NO status-token flips (rows flip at the Phase-0 gate on infra/CI-green, against FULL definitions). T-0.3 advanced to LLM-SEAM-LIVE: edu-os-infra LiteLLM proxy stood up on Bedrock Mantle (bedrock_mantle/, ap-south-1, OpenAI-compatible), tutor seam proven end-to-end (real Mistral Large 3 turn through proxy, mock off, JWT-authed, role-aliased; proxy 200 OK) — commits infra 356e15a/12d8bc8, tutor env-only; OUTSTANDING vs row def: FRESH multi-provider factory, provider-swap test, secrets-manager. T-0.4 advanced: embedding endpoint externalized in platform upsert.ts (hardcoded api.nomic.ai → NOMIC_BASE_URL; explicit EMBED_PROVIDER selector; models externalized; per-branch loud-throw) — commit 4f91945; OUTSTANDING vs row def: secrets-manager wiring, MOCK_RETRIEVAL forced off, M3 fallback removal. REGISTER GAPS CLOSED: in-region LiteLLM proxy box (resolved by Mantle — no proxy-box needed); T-0.2 Half-2 hosted ap-south-1 parity DONE (b571d08, 22/2/44 verified) — prior 'founder-infra blocked' cleared. NEW REGISTER GAPS: (1) @academy/contracts git-dep — R36 logged it CLOSED (api a4e68f2) but a Codify context summary reported api still pins git+...academy-platform.git#main; CONTRADICTION — verify before trusting either; if live, it violates LOCAL-only + sovereignty. (2) platform has no .env.example (env contract undocumented — T-0.6 prerequisite). (3) api unbootstrapped (no node_modules/dist, empty .env → loud-throw) — a T-0.6 CI signal. (4) tutor healthCheck() hits /health not /health/liveliness (false-negative DOWN). (5) G2 audit completion needs api service + audit-write validated against migrated schema → Phase-1 (T-1.4 audit lane). (6) generate-test-env.ts over-writes .env + rotates keys each run → dedicated mint-jwt.ts. (7) vestigial @aws-sdk/client-bedrock-runtime dep in tutor (grep-clean in src/). ENV RECOVERY: local Supabase renamed academy-platform → edu-os-platform (config.toml project_id, 1d2cbf7), stray infra supabase/ removed (f9d2c5d); OrbStack now sovereign-named (edu-os-infra: litellm; edu-os-platform: Supabase stack). Phase-0 exit remains gated on T-0.6 (CI) — the sole unbuilt Phase-0 task. | Founder (AG) — with Chief Product Architect |
| v1.6 | 2026-06-23 | Stage-3 Phase-0 build progress (S-06). Status-cell refresh (live in-progress per adopted cadence; NO DONE flips — rows flip together at the Phase-0 gate against full definitions). T-0.6 planned -> in-progress: W1a-W1d CI substrate (uniform typecheck+ci x3; Option-A loud-skip DB-gating on both governance suites, gate-flip proven both directions) + W2-lead migration 0012 (service_role SELECT/INSERT/UPDATE on public.chunks — the schema's one documented table-grant exception; 42501 clears, tenant-isolation subtests execute); commits platform 5451f5c/802840f/71815f2, tutor 0bdb3da/35da1de/ceb6a58/9844c21, api d209cda/e294e10/6d0333f/89d6d49. T-0.2 corrected (hosted parity DONE; prior 'founder-infra blocked' stale-cleared). T-0.3 -> LLM-seam-live-proven. T-0.4 -> MOCK forced off. Frontmatter version corrected v1.4->v1.6 (was stale; changelog already at v1.5). Phase-0 gate OUTSTANDING: T-0.6 orchestrator + 3 armed-pending assertions + RAGAS + hosted run; T-0.4 secrets-manager; T-0.3 multi-provider factory + swap test; T-0.2 dev/staging split. | Founder (AG) — with Chief Product Architect |
| v1.7 | 2026-06-24 | Stage-3 Phase-0 build progress (S-09). T-0.6 spine complete: step-2b orchestrator (deploy/health/rollback, infra bae6b85), step-3 RLS-causal grant-posture rebuild (platform 7826295/aa9ffcf/801110b), hosted grant convergence (Mumbai anon-DELETE hole closed), step-4 RAGAS gate armed-pending (tutor efcda76), step-5a hosted RLS GREEN, step-5b live health sweep. NO status flips — rows flip together at the Phase-0 gate after closeout reconciliation. 4 items vs full DOD reconciled (T-0.2 staging, T-0.3 factory+swap-test, T-0.4 secrets-manager, T-0.5 CI-contract-test). ECC/HS256 auth divergence headline (isolation logic proven under legacy HS256 verifier — migrate to ECC at T-1.4). | Founder (AG) — with Chief Product Architect |
