---
title: "MindFleet Academy Platform — PMO & Master Index"
type: vertical-kb
status: living
version: v1.5
last_updated: 2026-11-07
owner: Anand Ganesan (Founder & MD)
decision_maker: "Founder (AG) — sole approver"
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [ctopod, masterpod]
governs: "The complete document register for the MindFleet Academy Platform vertical — every spec, ADR, architecture doc, build guide, PMO, and session recap that exists or is owed, tracked by stage. Single entry point for holistic vertical status."
related:
  - "[[Academy-Platform-Master-KB-v1.0]]"
  - "[[Academy-Platform-Spec-Registry-v1.0]]"
  - "[[Academy-Platform-Tech-PMO-and-Execution-Register-v1.0]]"
  - "[[Operations-and-PMO-Blueprint-v1.0]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: "Quintuple-KB/07_Operations/Vertical-Operations/MindFleet-Academy-Platform/PMO/Academy-Platform-PMO-and-Master-Index-v1.0.md"
tags: [academy-platform, pmo, master-index, register, governance]
---

# MindFleet Academy Platform — PMO & Master Index

> Control surface for the MAP vertical. The single register of every document the MAP
> vertical contains or owes, and the mechanism that keeps actual work aligned to plan.
> Built on the same pattern as [[Edu-OS-PMO-and-Master-Index-v0.1]] (R01). If this index
> and a registered document disagree on status, the document's own frontmatter is
> authoritative and this index is corrected to match.
>
> **This document answers "what exists, what's pending, what's done" for design/spec/
> governance artifacts.** For engineering build-task status (epics, stories, live-system
> state), see [[Academy-Platform-Tech-PMO-and-Execution-Register-v1.0]] (the R33
> equivalent) — the two-register split mirrors Edu-OS exactly: this is the DESIGN
> register, that is the EXECUTION register.

---

## §1 — Charter & Scope Boundary

**In scope:** Every document that governs or records the MindFleet Academy Platform's
design, architecture, decisions, and build-programme tracking. Curriculum canon content
itself (chapters, frameworks, assessment banks — `03_Verticals/02_MindFleet-Academy/`)
is out of scope for this index; only the *platform* that delivers it is tracked here.

**Relationship to Edu-OS:** Edu-OS's own master index (R01) currently states MAP is
"historical reference only... absorbed into Edu-OS documents." This is in tension with
the Decision-Log entry re-establishing Academy as an independent B2C vertical, and with
the fact that AP-S1 through AP-S3 have been live, independent engineering sessions
building and deploying MAP as a going concern. **This index does not resolve that
tension — it is flagged here (§6) as an open item for Strategy**, and this index is built
on the assumption that MAP is currently a live, independently-tracked vertical, consistent
with actual session activity.

**Out of scope:** Runway, capital structure, fundraise sequencing — Strategy & Capital's
lane, not this index.

## §2 — Definition of Terms

`Stage` ∈ `planned | drafting | draft | living | locked | superseded` — mirrors each
document's own frontmatter `status:` field, which is authoritative. `Track` = the folder
the document lives in. `Ref` = canonical doc stem.

A document is **development-ready** when it carries: (1) a stated scope, (2) explicit
decisions or specification content (not placeholders), (3) a `locked` or `living` status,
(4) no open decision blocking downstream build.

## §3 — Documentation Architecture (as it actually exists)

| Folder | Holds |
|---|---|
| `03_Verticals/03_MindFleet-Academy-Platform/` (root) | Master-KB entry point, Blueprint, Research Report |
| `03_Verticals/03_MindFleet-Academy-Platform/02_Specs/` | SPEC-series functional/technical specs + Spec Registry |
| `03_Verticals/03_MindFleet-Academy-Platform/03_ADR/` | Platform ADRs (P-001 through P-006) |
| `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/` | BUILD-series per-repo build guides |
| `03_Verticals/03_MindFleet-Academy-Platform/01_Architecture/` | Corpus Boundary & Ingest Contract, data model docs |
| `07_Operations/Vertical-Operations/MindFleet-Academy-Platform/PMO/` | The 5 per-repo PMOs + this index + the execution register |
| `07_Operations/Session-Summaries/Academy-Platform-Engineering/` | Session recaps (AP-S1, AP-S2, AP-S3…) |

## §4 — Master Register

| ID | Title | Track | Stage | Ref |
|---|---|---|---|---|
| M01 | PMO & Master Index (this doc) | PMO | living | this doc |
| M02 | Tech PMO & Execution Register | PMO | living | [[Academy-Platform-Tech-PMO-and-Execution-Register-v1.0]] |
| M03 | Academy Platform Master KB | root | living | [[Academy-Platform-Master-KB-v1.0]] |
| M04 | MindFleet Academy Platform Blueprint | root | locked | [[MindFleet-Academy-Platform-Blueprint]] |
| M05 | Academy Platform Research Report | root | living | [[academy-platform-research-report-v1.0]] |
| M06 | Spec Registry | 02_Specs | living | [[Academy-Platform-Spec-Registry-v1.0]] |
| M07 | SPEC-CR-001 API Contract Registry | 02_Specs | living v1.0.9 | [[Academy-Platform-Contract-Registry-v1.0]] |
| M08 | SPEC-DM-001 Data Model & RLS | 02_Specs | Accepted v1.2 | [[Academy-Platform-Data-Model-and-RLS-v1.0]] |
| M09 | SPEC-AE-001 Assessment Engine | 02_Specs | Accepted v1.0 | [[Academy-Platform-Assessment-Engine-v1.0]] |
| M10 | SPEC-AP-001 API & Backend Spec | 02_Specs | Accepted v1.0 | [[Academy-Platform-API-Backend-Spec-v1.0]] |
| M11 | SPEC-TU-001 Tutor Spec | 02_Specs | Specified v1.0 | [[Academy-Platform-Tutor-Spec-v1.0]] |
| M12 | SPEC-PL-001 Platform Spec | 02_Specs | Specified v1.0 | [[Academy-Platform-Platform-Spec-v1.0]] |
| M13 | SPEC-FE-001 Frontend Spec | 02_Specs | Specified v1.0 | [[Academy-Platform-Frontend-Spec-v1.0]] |
| M14 | SPEC-IN-001 Infra Spec | 02_Specs | Specified v1.0 | [[Academy-Platform-Infra-Spec-v1.0]] |
| M15 | ADR P-001 Inference Model Portability | 03_ADR | locked v1.0.1 | [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]] — **⚠ live infra deviates, see §6** |
| M16 | ADR P-002 Vector Store | 03_ADR | locked v1.0.1 | [[Academy-Platform-ADR-P002-Vector-Store-v1.0]] |
| M17 | ADR P-003 RAG Pipeline | 03_ADR | locked v1.0.1 | [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]] |
| M18 | ADR P-004 Repo Topology | 03_ADR | locked | [[Academy-Platform-ADR-P004-Repo-Topology-v1.0]] |
| M19 | ADR P-005 Assessment Integrity Model | 03_ADR | locked | [[Academy-Platform-ADR-P005-Assessment-Integrity-Model-v1.0]] |
| M20 | ADR P-006 API Contract Discipline / OpenAPI-First | 03_ADR | locked | [[Academy-Platform-ADR-P006-OpenAPI-First-Contracts-v1.0]] |
| M21 | Academy Platform System Architecture | 01_Architecture | living v1.0.1 | [[Academy-Platform-System-Architecture-v1.0]] |
| M22 | Academy Platform Tutor Architecture | 01_Architecture | living v1.0.3 | [[Academy-Platform-Tutor-Architecture-v1.0]] |
| M23 | Corpus Boundary & Ingest Contract | 01_Architecture | locked v1.0.1/v1.0.2 | [[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]] |
| M24 | BUILD-PL-001 academy-platform | 04_Build-Guides | living | [[BUILD-PL-001-academy-platform-v1.0]] |
| M25 | BUILD-AP-001 academy-api | 04_Build-Guides | living | [[BUILD-AP-001-academy-api-v1.0]] |
| M26 | BUILD-TU-001 academy-tutor | 04_Build-Guides | living | [[BUILD-TU-001-academy-tutor-v1.0]] |
| M27 | BUILD-IN-001 academy-infra | 04_Build-Guides | living | [[BUILD-IN-001-academy-infra-v1.0]] |
| M28 | BUILD-FE-001 academy-frontend | 04_Build-Guides | living | [[BUILD-FE-001-academy-frontend-v1.0]] |
| M29 | PMO — academy-platform (PL-E series) | PMO | living v1.0 | [[PMO-academy-platform-v1.0]] — **stale, see §6** |
| M30 | PMO — academy-api (AP-E series) | PMO | living v1.0 | [[PMO-academy-api-v1.0]] — **stale, see §6** |
| M31 | PMO — academy-tutor (TU-E series) | PMO | living v1.0.1 | [[PMO-academy-tutor-v1.0]] — **stale, see §6** |
| M32 | PMO — academy-infra (IN-E series) | PMO | living v1.0.1 | [[PMO-academy-infra-v1.0]] — **stale, see §6** |
| M33 | PMO — academy-frontend (FE-E series) | PMO | living v1.0 | [[PMO-academy-frontend-v1.0]] — **stale, see §6; untouched in any session to date** |
| M34 | Session Recap AP-S1 (2026-08-09) | Session-Summaries | committed | [[Academy-Platform-Engineering-Session-AP-S1-2026-08-09]] |
| M35 | Session Recap AP-S2 (2026-08-10/11) | Session-Summaries | committed | [[Academy-Platform-Engineering-Session-AP-S2-2026-08-10]] |
| M36 | Session Recap AP-S3 (2026-08-1x) | Session-Summaries | **NOT YET COMMITTED** | pending — pasted to Brain 2026-08-12, awaiting Vault Agent commit |
| M37 | **FULL-STACK AUDIT 2026-08-12** (Architecture vs Codebase vs PMO) — read-only audit of all 5 MAP repos; the reconciliation ground-truth source | **code repo (external to vault)** — `In-house/MindFleet Academy/academy-platform/FULL-STACK-AUDIT-2026-08-12.md` | living (evidence artifact) | Not a vault file — referenced by repo path, NOT a wikilink (avoids dangling link). Reconciles PL-E*/AP-E*/TU-E*/IN-E*/FE-E* epics; drives PMO v1.1 updates + Execution Register v1.2 |
| M38 | AP-S12 Production Commercialisation & Reliability Hardening | Session-Summaries | living | [[MindFleet-Academy-Session-AP-S12-2026-08-20]] |
| M39 | INC-001 Admin Student Provisioning HTTP 500 | PMO | open | [[INC-001-admin-students-500]] |
| M40 | Production Release & Observability Baseline | PMO | living | [[Production-Release-and-Observability-Baseline-v1.0]] |
| M41 | **FULL-STACK AUDIT 2026-11-06** (all 5 repos, live deployment verification) | **code repo (external to vault)** — `In-house/MindFleet Academy/academy-platform/FULL-STACK-AUDIT-2026-11-06.md` | living (evidence artifact) | Not a vault file — referenced by repo path. Reconciles all 5 repos against the Aug 12 register baseline. Key findings: frontend materially beyond "13/24 screens," migration chain through 0102+, Fly.io decommissioned/EC2 active, public.offers still missing, enrollment status mismatch still open, AP-053/TU-E8 not proven complete, OpenAPI CI lane still not wired. Drives Execution Register v1.29 updates. |
| M42 | **DEEP AUDIT 2026-11-06** (repo-by-repo, exhaustive enumeration) | **code repo (external to vault)** — `In-house/MindFleet Academy/academy-platform/DEEP-AUDIT-2026-11-06.md` | living (evidence artifact) | Not a vault file — referenced by repo path. Exhaustive audit with exact counts: 465 commits, 1,659 files, 47 frontend routes, 101 API endpoints, 105 migrations, 42 tables, 91/91 frontend tests passing. Confirms public.offers still missing, TU-E8 still failing, DPA gate not proven. Confirms build packets accurately capture work but PMO registers were never updated. Drives Execution Register v1.30 updates. Also copied into vault PMO folder for preservation. |
| M43 | **ENTERPRISE PRODUCTION READINESS PLAN v1.0** | `07_Operations/Vertical-Operations/MindFleet-Academy-Platform/PMO/Enterprise-Production-Readiness-Plan-v1.0.md` | living (plan) | 87 tasks across 13 enterprise areas. Covers SOC 2, OWASP ASVS, 12-Factor App, GDPR/DPDP, ISO 42001, NIST AI RMF. Four-phase roadmap (32 weeks). Current state assessment maps every enterprise area to exact code state. Priority 1 = Foundation (secrets, SAST, MFA, backup, structured logs, SLOs). Priority 2 = Reliability (circuit breakers, load testing, OpenTelemetry, CI/CD automation, e2e tests). Priority 3 = Compliance (GDPR, DPDP, DPA, PCI scope, RAGAS fix, prompt-injection defense). Priority 4 = AI Governance + Handover (model versioning, cost quotas, bias testing, PRR, runbooks, trust center). |
| M44 | **AWS ACTIVATE CREDIT + SUPABASE MIGRATION v1.0** | `02_Functions/03_Engineering-and-Technology/AWS-Activate-Credit-and-Supabase-Migration-v1.0.md` | living (ADR) | Company-wide AWS infrastructure, not vertical-specific. AWS Activate credit: $1,000, ID 10070096768, valid 2026-11-01 through 2028-12-01. Account 486208158119. Already consuming ~$0.89/mo. 200+ applicable services mapped to platform needs. Supabase migration approved — 5-phase plan: DB (Wk 1-2), storage (Wk 3), auth (Wk 4-5), observability (Wk 6), cache (Wk 7). Accelerates 18 of 87 enterprise readiness tasks. ADR-ENG-002 updated to v1.5. Benefits: single-cloud commitment, enterprise procurement readiness, full infrastructure control, AI cost optimization (Bedrock), DR capabilities, compliance alignment. |

## §5 — Forward-Ref / Not Yet Authored

Pulled from `Academy-Platform-Master-KB-v1.0`'s own Forward-Ref table — carried here so
readiness gaps are visible from this index without a second lookup:

| Flag | Component | Status |
|---|---|---|
| FLAG-OBS | Observability spec (Langfuse topology, Metabase, RAGAS golden Q&A authoring) | ⚑ Spec pending — and per AP-S3, the actual golden Q&A set (AP-045) is also not authored |
| FLAG-COORD | Layer 7 Coordination spec (Phase 2 multi-agent) | ⚑ Phase 2, not blocking |
| FLAG-ADMIN | Trainer/Admin portal spec | ⚑ Phase 2, not blocking |
| AP-048 | Index-build Runbook | Not Started (PMO-academy-platform PL-E8-S1) |
| AP-049 | AI-ML-Infra §3.4 amendment (Academy Tutor as 3rd corpus) | Not Started — Strategy-owned amendment, PROPOSAL-packet territory |

## §6 — Open Items Flagged by This Index

1. **Edu-OS/MAP relationship is unresolved in canon** (§1). Recommend a PROPOSAL packet to
   Strategy to either amend Edu-OS's master index language or formally re-confirm MAP's
   independent-vertical status in a Decision-Log entry Edu-OS's own docs can cite.
2. ~~All five PMOs (M29–M33) were stale; reconciled 2026-08-12~~ — **RECONCILED 2026-08-12**
   against FULL-STACK-AUDIT-2026-08-12.md (M37). **BUT: 2026-11-06 audit (M41) finds the
   registers materially stale again.** The per-repo PMOs (M29-M33) have NOT been updated
   since August. The Execution Register (M02) has been updated to v1.29 with audit findings,
   but the per-repo PMOs still carry August-era status. **A full per-repo PMO reconciliation
   is needed** — the 2026-11-06 audit is high-level and cannot serve as per-story ground truth.
3. ~~ADR P-001 deviation~~ — **RESOLVED 2026-08-13** (ADR P-001 v1.0.3: Bedrock Mantle
   open-weight via academy-litellm, permanent). No longer a deviation.
4. **AP-053 (Bedrock DPA) — NOT PROVEN COMPLETE.** 2026-11-06 audit: no evidence of hard DPA
   gating in code. Legal track was running in parallel since August. Status unknown. Gate
   remains open until legal sign-off and gating logic are verified.
5. **PL-E4 (curriculum ingestion pipeline) is now BUILT** — audit (M37) confirms the
   ingest pipeline is live (47 curriculum files → 1253 chunks in pgvector). Remaining
   sub-gaps: leakage-grep hook (PL-E4-S5) now CI-wired (IN-E4), blue-green swap (PL-E4)
   closed 2026-08-13. See Execution Register v1.29 §3.
6. **RLS-helper spec/DB mismatch (SPEC-DM-001 §4.2)** — 2026-11-06 audit could not verify
   (no DB access). **PROPOSAL-flagged** on [[PMO-academy-platform-v1.0]] PL-E8-S6 — no direct
   spec edit. Still open.
7. **`public.offers` table missing from migrations** — 2026-11-06 deep audit confirms still open.
   `academy-api/src/routes/offers.ts` queries `FROM public.offers`. Frontend calls `apiClient.getOffers()`.
   No migration creates it. Highest-priority platform gap. 105 migration files checked, zero create offers.
8. **Enrollment status mismatch (TS union vs DB check constraint)** — 2026-11-06 deep audit confirms
   still open. Code drift persists between `EnrollmentRepository` TS union and DB check 0022.
9. **INC-001 (`POST /v1/admin/students` 500)** — 2026-11-06 deep audit: unverified. Needs admin
   context to test. Still open.
10. **TU-E8 (RAGAS quality gate)** — 2026-11-06 deep audit: still failing. v3 report: 32 total,
    30 answered, 1 abstained, 1 insufficient, 3 passed / 28 failed. faithfulness 0.971 ✅,
    contextRecall 0.872 ✅, contextPrecision 0.656 ❌ (0.80), answerRelevancy 0.831 ❌ (0.85).
    Still waivered, NOT passing.
11. **OpenAPI CI lane** — 2026-11-06 deep audit: still not wired. Schema generation behind code.
12. **Frontend screen-level tracking unit** — 2026-11-06 deep audit: exact count is **47 route files**.
    Route groups: auth, learning, settings, credentials, faculty (escalation/review — review is placeholder),
    admin (overview/analytics/students/capacity/coupons/orgs), public. The "13/24 screens" count is
    definitively stale. See Execution Register v1.30 §0.
13. **API/Tutor test execution blocked** — pnpm gate (`ERR_PNPM_IGNORED_BUILDS`). Needs `pnpm approve-builds`
    before Vitest can run. No valid pass/fail count for API (101 endpoints) or tutor. Frontend: 91/91 passing.
14. **FDE programme integration partially built but not registered** — Migration `20261104141849` applied to
    production (N-373): `enrollments_program_check` and `certificates_program_check` now `('ai_governance','fde')`,
    `payments.sku` nullable with `('ai_governance','fde','bundle')`, `modules.programme` column added. Frontend:
    `/programmes`, `/programmes/fde`, `/programmes/fde/enrol` routes committed (`2c2f9c6`, N-386) but undeployed
    — r11 excluded them (N-397). API: programme constants, scoped access, 402 gate, bundle ledgering.
    BUILD-CATALOGUE-021 exists as a build packet but is NOT registered in this Master Index. Completion tracker
    I-04 still marked "NOT STARTED" despite schema + API + frontend being partially done. Needs: update I-04 status,
    register BUILD-CATALOGUE-021, add FDE epic row to Execution Register.
15. **Supabase → AWS RDS migration approved but not started** — 2026-11-07. Founder approved migrating the database from
    Supabase to AWS RDS PostgreSQL. $1,000 AWS Activate credit (ID 10070096768, valid through 2028-12-01) covers infrastructure.
    5-phase plan: DB (Wk 1-2), storage (Wk 3), auth (Wk 4-5), observability (Wk 6), cache (Wk 7).
    Accelerates 18 of 87 enterprise readiness tasks. ADR-ENG-002 updated to v1.5. See M44.

---

## §7 — AP-S12 Production Reconciliation (Updated 2026-11-06)

The platform has entered commercial production. The canonical operational records added in AP-S12 are:

| Record | Location | Purpose |
|---|---|---|
| [[MindFleet-Academy-Session-AP-S12-2026-08-20]] | `07_Operations/Session-Summaries/MindFleet-Academy/` | Commercial launch, authentication/email, lessons, hardening, and current status |
| [[INC-001-admin-students-500]] | `07_Operations/Vertical-Operations/MindFleet-Academy-Platform/PMO/` | Open admin student-provisioning incident and migration-0024 remediation |
| [[Production-Release-and-Observability-Baseline-v1.0]] | `07_Operations/Vertical-Operations/MindFleet-Academy-Platform/PMO/` | Exact-SHA release, correlation, resilience, acceptance, and rollback policy |

**Updated 2026-11-06 per audit (M41):** The previous Cloudflare Workers and Fly.io deployment assumptions in the architecture/specification set are now historical. **Current production uses AWS EC2 (15.252.127.16)** for frontend/API deployment. Caddy reverse proxy on port 80/443. Docker compose for frontend (`docker-frontend-1`, port 3000) and API (`docker-api-1`, port 8000→3000). Frontend deployed at `4d774590` (r26), API at `4ad482c` (m6-backend). Fly.io confirmed decommissioned. The learner path is validated; the admin-students incident (INC-001) remains open and unverified (2026-11-06 audit could not test without admin context).

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|---|
| v1.5 | 2026-11-07 | **AWS ACTIVATE CREDIT + SUPABASE MIGRATION.** §4: registered M44 (AWS Activate Credit + Supabase Migration v1.0) — $1,000 credit, ID 10070096768, valid through 2028-12-01. Supabase migration approved, overturning ADR-ENG-002 v1.0 RDS rejection. 5-phase plan: DB (Wk 1-2), storage (Wk 3), auth (Wk 4-5), observability (Wk 6), cache (Wk 7). Accelerates 18 of 87 enterprise readiness tasks. | Anand Ganesan (Founder & MD) |
| v1.4 | 2026-11-07 | **ENTERPRISE READINESS PLAN + FDE REGISTRATION.** §4: registered M43 (Enterprise Production Readiness Plan v1.0) — 87 tasks across 13 enterprise areas covering SOC 2, OWASP ASVS, 12-Factor, GDPR/DPDP, ISO 42001, NIST AI RMF. §6: added new open item 14 (FDE programme integration partially built but not registered — migration applied, frontend routes exist, BUILD-CATALOGUE-021 not in Master Index, I-04 completion tracker still NOT STARTED). Execution Register updated. | masterpod (Strategy & Capital) |
| v1.3 | 2026-11-06 | **2026-11-06 DEEP AUDIT RECONCILIATION.** Register updated against DEEP-AUDIT-2026-11-06.md (M42, deep repo-by-repo audit with exact counts). §4: registered M42 (DEEP-AUDIT-2026-11-06) as external evidence artifact. §6: updated open items with exact deep audit findings — public.offers confirmed (offers.ts queries FROM public.offers, 105 migrations checked, zero create it), TU-E8 confirmed still failing (v3: 3 passed/28 failed/1 insufficient), frontend screen count set to 47 route files, API/tutor test execution blocked by pnpm gate (new item 13). Execution Register bumped to v1.30. | masterpod (Strategy & Capital) |
| v1.2 | 2026-11-06 | **2026-11-06 AUDIT RECONCILIATION.** Register updated against FULL-STACK-AUDIT-2026-11-06.md (M41, new audit across all 5 repos). §4: registered M41 (FULL-STACK-AUDIT-2026-11-06) as external evidence artifact. §6: updated all open items with 2026-11-06 audit findings — ADR P-001 marked resolved (was open), per-repo PMO staleness flagged again (was "reconciled" in Aug — now materially stale again), public.offers confirmed still missing (new item 7), enrollment status mismatch confirmed still open (new item 8), INC-001 unverified (new item 9), TU-E8 needs latest report (new item 10), OpenAPI CI lane still not wired (new item 11), frontend screen count stale (new item 12). §7: updated production reconciliation — Fly.io → EC2 confirmed, deployed SHAs recorded. Execution Register bumped to v1.29. | masterpod (Strategy & Capital) |
| v1.1 | 2026-08-12 | Reconciliation event (2026-08-12): registered FULL-STACK-AUDIT-2026-08-12.md as M37 (external-to-vault evidence artifact, referenced by repo path not wikilink). §6 updated: item 2 marks the 5-PMO staleness RESOLVED (all reconciled this date, audit-cited); item 5 corrects PL-E4 to BUILT (ingest pipeline live, 1253 chunks); new item 6 flags SPEC-DM-001 §4.2 RLS-helper mismatch as PROPOSAL (PL-E8-S6). Execution Register bumped to v1.2. | ctopod (Engineering) |
| v1.0 | 2026-08-12 | Initial authoring, built on the Edu-OS R01 pattern per AG request. Consolidates Master-KB document index + Spec Registry + 5 PMOs + session recaps into one stage-tracked register. Flags PMO staleness, ADR-P001 deviation, AP-053 gate, PL-E4 gap, and Edu-OS relationship tension as open items. | ctopod (Engineering) |
