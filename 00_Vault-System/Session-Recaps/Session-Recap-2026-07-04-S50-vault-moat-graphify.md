---
type: session-recap
status: locked
version: v1.0
session_id: S-50
date: 2026-07-04
stage: 3 (Development)
phase: 6 (Frontend) — OPEN, gate NOT run (UNCHANGED since S-49; no build this window)
resumed_from: S-49
scope: Edu OS vault + tooling; company moat touched /01_Canonical (done in a separate chat)
---

# Session Recap S-50 — Vault Product-Model Batch + Certificate Option-1 + Graphify Eval/Drop

## RESUME-HERE
- **NEXT DEV CHAT: open with `resume S-50`** (NOT S-49 — S-50 carries the vault amendment
  `c588f51` + the 6 cleaned AGENTS.md that S-49 predates).
- **DEV lane (primary — carried forward from S-49 UNCHANGED; S-50 did no build):**
  **Defect-2b (frontend)** — replace the `⛨ governed` text-prefix hack in `TutorChatModal`
  with a properly styled **governed-abstain bubble** (renders off a `kind:"abstain"`
  discriminant — NEVER text-sniff the body; now a locked frontend invariant in AGENTS.md).
  THEN **eyeball the abstain path on screen** (photosynthesis / off-curriculum query).
  Answer path is browser-proven; abstain path has NEVER been watched render.
- **Before first packet:** confirm a working executor is available.

## HEADs
- **Vault:** `c588f51` on origin/main (PUSHED) — S-50 corrective. Prior `cc97702` (S-50
  product-model batch) also pushed.
- **Code repos — UNCHANGED since S-49 (no build this window):**
  - edu-os-frontend: fe511e2
  - edu-os-tutor:    4b9d1f2
  - edu-os-api:      15 commits ahead of remote (S-48 carry, still owed a push)
  - edu-os-platform: prior-carry commits (owed a push)

## Completed ledger (this window)
1. Memory-governance overhaul — deterministic. Three disjoint stores (vault=design SSoT /
   recap=volatile build-state / memory=spine+WHY only). Memory freed 30 -> 24.
2. Vault product-model batch — COMMITTED & PUSHED (cc97702). R02 v0.1.1 (preparation-layer
   thesis; study-gate; scope-tiering), SPEC-P001 v0.3.3 (study-gate reframe + AR-D6 content
   bar), SPEC-P002 v0.1.1 (§6a Adaptive Comprehension Loop — the product core), SPEC-P003
   v0.1.3 (variable-N lesson template).
3. Vault corrective batch — COMMITTED & PUSHED (c588f51). Certificate Option-1 (institution-
   issued completion record RETAINED as internal validation) corrected across R02 §6 +
   SPEC-P001 §1; four-block -> variable-N reconciled across R39/R40. §1 duplication repaired;
   two same-day v0.3.3 changelog rows collapsed. Took 3 writes (overreach -> duplication ->
   clean) — all caught pre-push.
4. Vault completeness sweep — CLEAN across P3 (SPEC-P007), P5 (SPEC-P009), Scope-Map, R24
   Contracts (C1 confirms "certificate (institution-issued)"), Governance. Vault dev-ready.
5. Company MOAT definition — done in a SEPARATE chat (Fable-reasoned, Opus-documented into
   /01_Canonical). Five Principles (State Continuity / Context Compounding / Governance
   Invariance / Closed-Loop Intelligence / Purpose Alignment); threshold-leverage thesis;
   Ashby variety-reduction mechanism; Mobius = the Governance Cycle's formal signature.
   CARRY ONLY — canonized there, not this chat's artifact.
6. Graphify eval + DROP. Installed graphifyy-0.9.5; ran structural-only on edu-os-api. AST
   pass = ACCURATE symbol index (409 nodes; captured .provisionMembership(), rlsMiddleware(),
   TenantContext) but ZERO typed call-edges (input/output_tokens: 0). Call/impact graph needs
   the semantic LLM pass = EGRESS. DROPPED for B2G governance-purity; rg + R24 cover the need.
   Purge verified clean (zero traces; no install ever ran — no AGENTS.md/plugin/hook injected;
   ~/.graphify absent).
7. 6 AGENTS.md regenerated + pasted — stable-spine, ALL graph references stripped. Master
   (+ invariant #8 = product model) + platform/api/tutor/frontend/infra. api+tutor authored
   fresh (had none). Navigation = rg + R24, read-file-to-act.
8. [SAFETY] Backup off-machine — CLOSED. eduos-verified-20260701-232021.sql (restore-proven
   in S-49) copied to Drive. The one open safety gap is closed.

## Decisions / rulings (this window)
- Certificate = Option 1 (ratified). FOUR distinct concepts, never conflated: (a) external
  board exam untouched; (b) in-app assessment = study-gate, not a certificate; (c) institution-
  issued completion record RETAINED (internal validation, SPEC-P004/ADR-P004 D4); (d) go-live
  certification distinct. Edu OS issues no exam credential, self-issues no B2C cert.
- Variable-N lesson template (SPEC-P003 v0.1.3): Hook x1 -> [Content+Activity] xN -> Closer x1
  -> Assessment x1; N human-authored per chapter. LessonRenderer rework now DESIGN-BACKED.
- §6a adaptive tutor loop = product core. Knowledge-driven (probe-and-check), never behavioural
  — the moat-preserving line.
- Graphify DROPPED. Local pass = symbol-index only; call-graph requires egress; rejected for a
  governance-first B2G codebase. Symbol-dictionary need DEFERRED -> TypeDoc at MVP-freeze.
- Company moat = Five Principles (engineering canon), DISTINCT from the five cultural Values
  (Canonical-Facts §6). Both being five = brand convergence, not a rename. (Other chat.)

## Carries / open threads
- [INFRA] Persisted-volume fix — S-48 root cause, still owed. Backup gives RECOVERY; the volume
  fix gives PREVENTION. Not a safety gap anymore (backup closed), but a reliability one.
- [GIT] Push debt: edu-os-api 15 commits ahead; edu-os-platform prior-carry — owed a push.
- [FRONTEND] AR-Q3 conditional — api needs a has_assessment signal so "Continue to Assessment"
  renders conditionally.
- [CORPUS] 2 zero-vector + 1 orphan chunk + §1.2 dirty-data — re-ingest lane (edu-os-platform);
  pre-existing ingestion artifact, not corruption.
- [ONBOARDING] Symbol dictionary -> TypeDoc at MVP-freeze (Stage-4; deferred, not built).
- AG vault call: 4-block content-op — NARROWED by S-50's variable-N ruling (LessonRenderer now
  design-backed, SPEC-P003 v0.1.3).
- [TUTOR] development -> main branch reconcile.
- [CARRY] T-1.4b half-2 — api ES256 verification vs hosted rotated key, before api serves
  hosted traffic.
- [CARRY] Credential rotations (litellm-master + Bedrock-bearer) — coordinated, private-only.

## Phase-6 gate
NOT run. 0/10 rows gate-closed (correct — R33 flips rows at PHASE GATE only). No R33/R36 status
flips this window (no build work). Phase-6 build progress = the S-49 ledger; S-50 added vault
design + tooling only.
