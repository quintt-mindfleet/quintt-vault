---
title: "MindFleet Academy Platform — PMO & Master Index"
type: vertical-kb
status: living
version: v1.2
last_updated: 2026-11-06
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
itself (chapters, frameworks, assessment banks — `03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/01_AI-Governance-Programme/`)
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
7. **`public.offers` table missing from migrations** — 2026-11-06 audit confirms still open.
   Highest-priority platform gap. Not found in any migration file. Likely production blocker
   for catalogue if the code depends on it.
8. **Enrollment status mismatch (TS union vs DB check constraint)** — 2026-11-06 audit confirms
   still open. Code drift persists between `EnrollmentRepository` TS union and DB check 0022.
9. **INC-001 (`POST /v1/admin/students` 500)** — 2026-11-06 audit: unverified. Needs admin
   context to test. Still open.
10. **TU-E8 (RAGAS quality gate)** — 2026-11-06 audit: needs latest report verification. Was
    waivered for launch in August. Still Amber.
11. **OpenAPI CI lane** — 2026-11-06 audit: still not wired. Schema generation behind code.
12. **Frontend screen-level tracking unit** — 2026-11-06 audit confirms the "13/24 screens"
    count is stale. The app is materially more complete. A full route enumeration is needed
    to establish the true screen count. See Execution Register v1.29 §0.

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
| v1.2 | 2026-11-06 | **2026-11-06 AUDIT RECONCILIATION.** Register updated against FULL-STACK-AUDIT-2026-11-06.md (M41, new audit across all 5 repos). §4: registered M41 (FULL-STACK-AUDIT-2026-11-06) as external evidence artifact. §6: updated all open items with 2026-11-06 audit findings — ADR P-001 marked resolved (was open), per-repo PMO staleness flagged again (was "reconciled" in Aug — now materially stale again), public.offers confirmed still missing (new item 7), enrollment status mismatch confirmed still open (new item 8), INC-001 unverified (new item 9), TU-E8 needs latest report (new item 10), OpenAPI CI lane still not wired (new item 11), frontend screen count stale (new item 12). §7: updated production reconciliation — Fly.io → EC2 confirmed, deployed SHAs recorded. Execution Register bumped to v1.29. | masterpod (Strategy & Capital) |
| v1.1 | 2026-08-12 | Reconciliation event (2026-08-12): registered FULL-STACK-AUDIT-2026-08-12.md as M37 (external-to-vault evidence artifact, referenced by repo path not wikilink). §6 updated: item 2 marks the 5-PMO staleness RESOLVED (all reconciled this date, audit-cited); item 5 corrects PL-E4 to BUILT (ingest pipeline live, 1253 chunks); new item 6 flags SPEC-DM-001 §4.2 RLS-helper mismatch as PROPOSAL (PL-E8-S6). Execution Register bumped to v1.2. | ctopod (Engineering) |
| v1.0 | 2026-08-12 | Initial authoring, built on the Edu-OS R01 pattern per AG request. Consolidates Master-KB document index + Spec Registry + 5 PMOs + session recaps into one stage-tracked register. Flags PMO staleness, ADR-P001 deviation, AP-053 gate, PL-E4 gap, and Edu-OS relationship tension as open items. | ctopod (Engineering) |
