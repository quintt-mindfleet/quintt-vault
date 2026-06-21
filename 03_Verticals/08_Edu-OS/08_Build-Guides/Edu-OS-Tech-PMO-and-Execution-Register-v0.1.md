---
title: "Edu OS — Technical PMO & Execution Register"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-06-22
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
(platform/api/tutor/infra/frontend) | Disposition | Definition-of-done | Depends-on
| Test/Evidence | Status (planned→in-progress→green)`. Rows populated per phase
in subsequent passes (§5).

## §5 — Phase 0–6 Lane Skeleton (instantiates R31 §3)
- **Phase 0 — Baseline & Freeze.** Drift→zero delta (R23); dev+staging parity;
  LiteLLM seam live; contracts frozen (R24). [tasks to populate]
- **Phase 1 — Security & Data Spine.** M1 helpers (REBUILD) → M2 authz + cutover
  (REBUILD) → M3 tenant hardening (EXTEND). [tasks to populate]
- **Phase 2 — Core Domain.** M4 consent ledger (REBUILD) → M7 child-data (EXTEND)
  → M5 progress regrain (REBUILD) → M6 audit hash-chain (EXTEND) → M8-lane. [tasks]
- **Phase 3 — Persona Builds.** P2–P5 + Orchestrator FRESH (R16–R20, R32); Redis
  introduced (R31 §5). [tasks to populate]
- **Phase 4 — Holistic RLS Regen.** M9: drop 44 bespoke → ~4 shapes (R22); FORCE
  RLS; index predicates. After all persona tables exist. [tasks to populate]
- **Phase 5 — Govt Channel Surfacing.** Above-RLS aggregate views over persona
  MVs; k-floored + de-identified; DP-budget; M10. Production+residency first. [tasks]
- **Phase 6 — Frontend.** Against frozen R24; reconcile→re-contract→wire→extend→
  harden; P2–P5 + role + lesson/multimodal surfaces (gated on §7). [tasks]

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

## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-06-22 | Scaffold authored. Stage-2 execution register opened (R33): purpose/placement; R28 disposition method spine; migration-aware definition-of-green + CI compliance-invariant gates; register schema; Phase 0–6 lane skeleton instantiating R31; deferred-seam items S1–S4; architecture-gap closures registered as design prerequisites (Gap-A→R34, Gap-B→R35); deferred synthetic demo-data seed with aggregate-only minister constraint. Per-task population deferred to per-phase passes. | Founder (AG) — with Chief Product Architect |
