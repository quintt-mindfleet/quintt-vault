---
title: "MindFleet Academy Platform — Programme Charter"
type: programme-charter
status: active
version: v1.0.2
last_updated: 2026-06-02
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
agent_scope: internal-exclude
persona_routing:
  - pmopod
parent_document: "[[Operations-and-PMO-Blueprint-v1.0]]"
related:
  - "[[MindFleet-Academy-Platform-Programme-Tracker.xlsx]]"
  - "[[MindFleet-Academy-Platform-Blueprint]]"
  - "[[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]"
  - "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]"
  - "[[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]]"
  - "[[Academy-Platform-ADR-P004-Repo-Topology-v1.0]]"
  - "[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]]"
  - "[[Academy-Platform-Tutor-Architecture-v1.0]]"
  - "[[Academy-Platform-System-Architecture-v1.0]]"
  - "[[Operations-and-PMO-Blueprint-v1.0]]"
  - "[[Master-P0-P1-P2-Action-Register-v1.0]]"
vault_path: "Quintuple-KB/07_Operations/Vertical-Operations/MindFleet-Academy-Platform/MindFleet-Academy-Platform-Programme-Charter-v1.0.md"
tags: [programme-charter, academy-platform, type-a, pmo, workstreams, active]
---

> **FLAG — parent_document:** [[Operations-and-PMO-Blueprint-v1.0]] is the governing methodology authority (Type A Strategic Programme structure defined in §3A S1). No programme portfolio index exists in the vault at this time. When one is authored, update this `parent_document` link accordingly.

> **FLAG — Education Lead:** The role-to-person mapping for the Education function lead is not formalised at v1.0. All Workstream and Governance sections use role labels only. Bind a name here only when formalisation is complete and ratified.

---

## §1 — Programme Identity & Mandate

| Field | Value |
|---|---|
| **Programme name** | MindFleet Academy Platform Build |
| **Classification** | Type A Strategic Programme — [[Operations-and-PMO-Blueprint-v1.0]] §3A S1 |
| **Programme owner** | Founder |
| **Engineering co-lead** | CTO–Engineering |
| **Programme status** | 🟡 AMBER — Architecture wave complete (M1 confirmed); build-spec authoring not yet started |
| **Phase 1 scope** | Single-tenant B2C: grounded AI Tutor (read-only, curriculum-grounded Q&A); Learning Core (modules, progress, 95% mastery gate, assessments, certificates); Gamification; Human Escalation Queue; Observability |
| **Phase 2 scope** | Multi-college / SSO / admin portal; agentic Tutor capability; multi-agent coordination; reranking v2 — **out of Phase 1 scope** (Workstream F) |

### Strategic Rationale

The MindFleet Academy Platform is not a content delivery vehicle. The curriculum — AI Risk Landscape and Data Governance Foundations — is teachable through any LMS. The strategic differentiator is the **live governed AI Tutor**: a running system that embodies the Eight Pillars of Data Governance, the Quintuple Governance Cycle, and the AI Governance Framework as operational behaviour — not as slides.

A student interacting with the Tutor is not reading about responsible AI deployment. They are experiencing it: sources cited on every non-trivial claim (AGF Rule 5), principled abstention on out-of-corpus queries (AGF Rule 6), an immutable per-turn audit trail (AGF Rule 1), a RAGAS-verified grounding pipeline that can be inspected. The Tutor IS the curriculum made tangible. That is the moat — and it is not replicable by a content reskin.

Phase 1 delivers this capability as a B2C single-tenant product. The same architecture — with multi-tenancy seams built from day one — is the foundation for Phase 2 college deployment.

**Governing product vision:** [[MindFleet-Academy-Platform-Blueprint]]

---

## §2 — Programme Governance

### Authority Model

This charter governs the **build programme** — workstreams, milestones, RAID, ownership, and cadence. It does not govern architecture.

**Architecture decisions are ratified in the ADRs and component specs — not here.** The programme executes against the locked Tech KB canon. Any build discovery that suggests an architectural change requires:
1. A formal ADR amendment (for locked docs) or component spec amendment (for living specs)
2. Founder gate-review and explicit ratification
3. A version increment on the affected document

The charter references architecture; it does not own it.

### Role-Based Ownership

Ownership in this programme is role-based. Do not bind personal names in this canonical document at v1.0.

| Role | Programme responsibilities |
|---|---|
| **Founder** | Programme owner. Gate-review authority on all milestones and launch gates. Architecture ratification. RAID escalation decisions. Cowork packet issuance. Charter amendment authority. |
| **CTO–Engineering** | Engineering co-lead. Build execution ownership across Workstreams C (specs), D (technical gates), and E (engineering build). Tech KB co-authorship per [[Platform-Architecture-ADR-v1.0]] §4.3. |
| **Education** | Curriculum content ownership. Assessment bank stewardship. RAGAS golden set authoring. Two-Consumer Split apparatus content ownership (answer keys, rubrics, trainer notes). |
| **Counsel** | Legal instrument ownership: Enrollment Agreement, Bedrock DPA. DPDPA compliance sign-off. |
| **Content** | Curriculum vault maintenance. `agent_scope: tutor` tagging discipline. Ingest contract compliance per [[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]]. |

> **FLAG — Education Lead:** Role-to-person mapping for the Education function is pending formalisation. Do not bind a personal name here at v1.0.

---

## §3 — Workstreams

The programme is structured into six workstreams (A–F). This charter describes each at **workstream level only**: objective, scope, and key dependencies. Task-level detail and current status live in the live tracker — duplicating that detail here guarantees drift.

**Task-level detail and status for all workstreams: see [[MindFleet-Academy-Platform-Programme-Tracker.xlsx]].**

---

### Workstream A — Architecture & Canon

**Objective:** Establish and lock the complete Tech KB as the development-ready architectural specification set — the single source of truth the engineering team builds against.

**Scope:**
- Five locked architecture documents: P-001 (Inference Model Portability), P-002 (Vector Store), P-003 (RAG Pipeline), Corpus-Boundary (Allowlist Ingest Contract), Tutor-Architecture
- System-Architecture (integrator topology, living)
- Academy-Platform-Master-KB (front door / map-of-content, **pending**)

**Status at M1:** Largely complete. Five docs locked; System-Architecture at living. Master-KB is the sole outstanding deliverable in this workstream — its absence means the Tech KB lacks a navigable front door, but it does not block engineering.

**Key dependency:** Master-KB must be authored before the Tech KB is fully linked. Separate Cowork packet.

*Task-level detail and status: see the live tracker.*

---

### Workstream B — Canon Defects

**Objective:** Resolve outstanding canonical ambiguities and doctrine inconsistencies before build-spec authoring begins. Unresolved defects propagate forward into component specs and create contradictions the engineering team has to disambiguate mid-build.

**Scope:**

| Defect | Nature | Priority |
|---|---|---|
| **GOV-CYC-5v6** | 5-vs-6-stage Governance Cycle discrepancy between parent doctrine and G2 canon. Founder ruling required. No document citing Governance Cycle stage count is stable until resolved. | **P0 — blocks downstream specs** |
| **GAP-04** | Blueprint D2 reads "Grounded RAG over the full vault." Architecture enforces "full curriculum vault" (C3 corpus only). Wording remediation required to prevent misinterpretation. | P1 |
| **Q-2** | AI-ML-Infrastructure §2.1 embedding binding understates Academy adoption. Amendment to broaden the binding to include Academy corpus (P-001 NOTE-A). | P1 |
| **Q-3** | AI-ML-Infrastructure §3.4 corpus registry does not enumerate C3 (Academy Tutor corpus) explicitly. Amendment to add it as the third corpus. | P1 |

**Key dependency:** GOV-CYC-5v6 Founder ruling is a hard prerequisite for any component spec that references the Governance Cycle stage count. It is the first action in this workstream.

*Task-level detail and status: see the live tracker.*

---

### Workstream C — Build Specifications

**Objective:** Author the component-level specifications that translate the locked architecture into build-ready engineering contracts. Architecture is locked; specs provide per-component detail (interfaces, data contracts, failure modes, SLOs, observability hooks) that engineering requires to build without ambiguity.

**Scope (priority order):**

| Priority | Specification | Governing authority |
|---|---|---|
| **1 — FIRST** | Assessment Engine spec | [[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]] §Two-Consumer Split mandates a separate non-RAG apparatus delivery path. This spec must be authored before any assessment-related build work begins. |
| 2 | Application Data Model + RLS spec (FLAG-DATA-MODEL) | [[Academy-Platform-System-Architecture-v1.0]]; [[Academy-Platform-ADR-P002-Vector-Store-v1.0]] D3 |
| 3 | Backend Services spec: Learning Core, certificate engine, escalation queue (FLAG-BACKEND) | [[MindFleet-Academy-Platform-Blueprint]] §5, §11, D5, D7 |
| 4 | Frontend spec: React 19 + TanStack Start / Cloudflare Workers (FLAG-FRONTEND) | Blueprint §3.1 |
| 5 | API / Auth Gateway spec: Supabase Auth, DPDPA consent capture (FLAG-GATEWAY) | Blueprint §3.1, D10 |
| 6 | Observability spec: Langfuse self-hosting, Metabase dashboard design, RAGAS pipeline (FLAG-OBS) | Blueprint §7; Tutor-Architecture §6; P-003 D-d |
| 7 | Engineering Governance spec: CI/CD, test coverage, PR process | [[Academy-Platform-System-Architecture-v1.0]] FLAG-ENG-GOV |

**Key dependency:** Assessment Engine spec is the highest-priority item in this workstream — it is also Launch Gate LG-1. All Backend specs are gated on the Data Model spec. GOV-CYC-5v6 resolution (Workstream B) is a prerequisite for any spec citing Governance Cycle stage count.

*Task-level detail and status: see the live tracker.*

---

### Workstream D — Launch Gates (P0)

**Objective:** Clear all pre-launch conditions that are not engineering build tasks. These are the gates that must be true before Phase 1 ships — independent of whether the engineering build is complete.

**Scope:**

| Gate item | Description |
|---|---|
| **810-bank conformance recon** | Determine whether the existing 810-question assessment bank (referenced in [[Academy-Platform-ADR-P002-Vector-Store-v1.0]]) conforms to the RAGAS schema (question + ground-truth answer + source chunk triples). This recon determines the RAGAS golden set authoring path: adaptation vs. from-scratch effort. First action in this workstream. |
| **RAGAS golden set authoring** | Author the golden Q&A set required for (a) P-003 D-d abstention threshold calibration and (b) the Phase-1 RAGAS release gate. Effort scope is determined by the 810-bank recon. This is the Phase 1 launch-gate hard dependency (see Risk R-01). |
| **Abstention threshold calibration** | Execute the P-003 D-d 5-step RAGAS calibration cycle against the golden set. Replace initial placeholder values (similarity_score_floor = 0.70, min_chunk_count = 2) with operating values. Calibration drives abstention behaviour in production. |
| **Bedrock DPA** | Execute the AWS Data Processing Agreement for Bedrock (Mumbai ap-south-1). Required for DPDPA compliance sign-off before any production inference on student data. Must be initiated in parallel with the RAGAS golden set work — do not sequence them. |

**Key dependency:** RAGAS golden set authoring cannot begin until the 810-bank conformance recon is complete. Threshold calibration cannot begin until the golden set is authored. Bedrock DPA must be initiated independently in parallel (separate lead time risk). All four items must clear before Phase 1 ships (see §5).

*Task-level detail and status: see the live tracker.*

---

### Workstream E — Engineering Build

**Objective:** Build and deploy the Phase 1 platform against the locked architecture and the build specifications authored in Workstream C.

**Scope:**

| Build item | Governing architecture |
|---|---|
| **Corpus index pipeline** | Ingest curriculum vault (`agent_scope: tutor` documents only) → heading-aware chunking (P-003 D-a: 256–512 tokens, 10–20% overlap) → nomic-embed-text v1.5 embedding → pgvector HNSW index → Postgres BM25 FTS index. Gate: queryable C3 index passing ingest contract compliance checks. | 
| **Tutor runtime** | LiteLLM gateway → AWS Bedrock-Claude (Sonnet / Haiku, Mumbai ap-south-1) → hybrid retrieval (P-003 D-b: dense+sparse+RRF) → Governance Cycle per-turn (5 stages) → abstention contract (P-003 D-d calibrated thresholds) → audit log write (AGF Rule 1 hard stop). Gate: end-to-end query path functional; RAGAS CI gate passing. |
| **Frontend build** | React 19 + TanStack Start / Cloudflare Workers; student UI; module navigation; assessment delivery; certificate display; gamification UI. |
| **Backend build** | Learning Core (modules, progress, 95% mastery gate — Blueprint D7); Assessment delivery (non-RAG path per Two-Consumer Split); certificate engine (PDF + unique verify URL — Blueprint §11); human escalation queue (Blueprint D5); gamification event emit (Trophy.so pseudonymous — Blueprint D4). |
| **Multi-tenancy** | `tenant_id` + RLS on all application and pgvector tables (P-002 D3; Blueprint D10). Phase 1 single-tenant in operation; seams validated and audited. |
| **Observability standup** | Langfuse (LLM traces, abstention rate, cost/latency per turn); Metabase OSS (progress dashboards, completion funnel); RAGAS CI gate wired to build pipeline. |
| **Phase-1 release gate** | All RAGAS CI gate dimensions pass (faithfulness, answer relevance, context precision, context recall — above calibrated thresholds). All four P0 launch gates clear. DPDPA review complete. Accessibility review complete. |

**Key dependencies:** (1) Tutor runtime cannot be tested end-to-end until the index pipeline is complete (D-01). (2) Abstention thresholds cannot be set to operating values until the RAGAS golden set is authored and calibration is complete (D-02). (3) Backend build for assessment features is gated on the Assessment Engine spec (D-03). (4) Production inference is gated on Bedrock DPA (D-04).

*Task-level detail and status: see the live tracker.*

---

### Workstream F — Phase 2

**Objective:** Plan Phase 2 capability extensions to the Phase 1 platform. Out of Phase 1 scope — included here for planning visibility and to ensure Phase 1 build decisions do not foreclose Phase 2 options.

**Scope:**

| Phase 2 item | Notes |
|---|---|
| **Reranking v2** | Integrate a managed reranker / cross-encoder candidate (vendor TBD; ADR-gated per P-003 D-c). Trigger: RAGAS context-precision falling below Phase 1 release threshold post-launch. Requires ADR amendment before implementation; P-001 portability rules bind any future reranker. |
| **Layer-7 Coordination** | Multi-agent orchestration architecture for voice cascade and multi-model routing (FLAG-COORD in [[Academy-Platform-System-Architecture-v1.0]]). A Layer-7 spec and ADR are required before any Phase 2 multi-agent build begins. |
| **Multi-college / SSO / admin portal** | Per-college white-labeling, SSO, college-admin dashboards, per-institution content authoring (Blueprint §9, Phase 2 multi-tenancy features; FLAG-ADMIN). |
| **Agentic Tutor capability** | TAP profile expansion beyond the v1 read-only constraint. A new ADR is required before implementation ([[Academy-Platform-Tutor-Architecture-v1.0]] §TAP). |

**Key dependency:** Phase 1 must be complete and live in production before Phase 2 workstreams are formally initiated. Each Phase 2 item requires its own spec or ADR amendment before build.

*Task-level detail and status: see the live tracker.*

---

## §4 — Milestones

Per [[Operations-and-PMO-Blueprint-v1.0]] §3A S1: **milestones are gates, not calendar dates.** A milestone is confirmed complete when its gate criteria are met — a target date is a planning estimate, not the gate itself.

| Milestone | Gate criteria | Status |
|---|---|---|
| **M1 — Architecture Wave Complete** | All 6 Tech KB documents authored; 5 locked, 1 living. No open architecture decisions that are build-blocking. | ✅ **COMPLETE** — P-001, P-002, P-003, Corpus-Boundary, Tutor-Architecture all locked; System-Architecture living. Master-KB pending (does not block M1). |
| **M2 — Build-Spec Set Complete** | Assessment Engine spec locked. All FLAG-* component specs (DATA-MODEL, BACKEND, FRONTEND, GATEWAY, OBS, ENG-GOV) authored and locked. Canon defects (GOV-CYC-5v6, GAP-04, Q-2, Q-3) all resolved. | ⏳ Not started (Workstream B in progress) |
| **M3 — RAGAS Golden Set + Calibration** | 810-bank conformance recon complete. RAGAS golden Q&A set authored. P-003 D-d abstention thresholds calibrated (placeholder values replaced with operating values). Bedrock DPA executed. | ⏳ Not started — Workstream D |
| **M4 — Tutor Path Build Complete** | Index pipeline operational (C3 index built, queryable, passing ingest contract checks). Tutor runtime operational (full end-to-end query path: retrieve → approve → reason → cite → log → respond / abstain). RAGAS CI gate passing on current build. | ⏳ Not started — Workstream E |
| **M5 — Phase 1 Release Gate Pass + Launch** | All four P0 Launch Gates clear (§5). RAGAS CI gate passes all four dimensions. DPDPA review complete. Accessibility review complete. B2C student cohort enrolled and deployed. | ⏳ Not started |

---

## §5 — Launch Gates (P0)

Phase 1 does **not** ship until all four Launch Gates clear. These are hard stops — not quality targets, not aspirational criteria. A build that completes Workstream E but has not executed the Bedrock DPA does not ship.

| Gate | Gate criterion | Status | Governing source |
|---|---|---|---|
| **LG-1 — Assessment Engine Spec** | Assessment Engine spec authored and locked. The non-RAG apparatus delivery path is fully specified and build-ready. | ⏳ Not started | [[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]] §Two-Consumer Split |
| **LG-2 — RAGAS Golden Set + Calibration** | RAGAS golden Q&A set authored (question + ground-truth answer + source chunk triples). P-003 D-d abstention thresholds calibrated against the golden set. RAGAS CI gate wired to build pipeline. | ⏳ Not started | [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]] D-d; Tutor-Architecture §6 |
| **LG-3 — Bedrock DPA** | AWS Data Processing Agreement for Bedrock (Mumbai ap-south-1) executed. DPDPA compliance sign-off obtained from Counsel. | ⏳ Not started | [[MindFleet-Academy-Platform-Blueprint]] §12 (DPDPA compliance layer) |
| **LG-4 — Phase-1 RAGAS Release Gate** | RAGAS CI gate passes on the production build: faithfulness, answer relevance, context precision, and context recall all above calibrated thresholds. Build pipeline fails and does not deploy on gate failure. | ⏳ Not started | [[Academy-Platform-Tutor-Architecture-v1.0]] §6; [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]] D-d |

---

## §6 — RAID Log

The canonical RAID for the programme. The live tracker [[MindFleet-Academy-Platform-Programme-Tracker.xlsx]] mirrors this RAID for operational tracking and live status updates. Per [[Operations-and-PMO-Blueprint-v1.0]] §3A S1: Risks, Issues, and Dependencies reviewed weekly; Assumptions reviewed monthly.

### Risks

| ID | Risk description | Probability | Impact | Mitigation | Owner |
|---|---|---|---|---|---|
| R-01 | **RAGAS golden set from-scratch effort.** The 810-question assessment bank (referenced in P-002) likely does not conform to the RAGAS schema (question + ground-truth answer + source chunk triples). A bank of questions alone is not a golden set. If the bank does not conform, the golden set must be authored from scratch — a significant Education effort that directly blocks M3 and M5 (Launch Gate LG-2). | High | High | Initiate 810-bank conformance recon immediately as the first action in Workstream D. Scope from-scratch authoring effort in parallel as the worst-case assumption. Do not treat golden set authoring as a short task. | Education + Founder |
| R-02 | **Bedrock DPA lead time.** AWS DPA processes may carry non-trivial lead time. Initiating the DPA late makes it a launch blocker even if all engineering is complete. | Medium | High | Initiate Bedrock DPA process in Workstream D immediately — in parallel with golden set authoring, not sequenced after it. Counsel owns execution; Founder unblocks. | Counsel + Founder |
| R-03 | **nomic self-host concurrency ceiling.** Mac Mini Pro running nomic-embed-text v1.5 locally (P-001 NOTE-A) may have concurrency limits that constrain index pipeline throughput or real-time embedding performance under load. | Medium | Medium | Benchmark embedding throughput early in Workstream E (index pipeline build phase). Identify the ceiling before it is a launch blocker. Mitigation path: API-based embedding fallback per P-001 portability design (portable; does not require a re-architecture). | CTO–Engineering |
| R-04 | **Single-tenant Phase 1 assumption breaks.** If a college pilot is requested before Phase 2 multi-tenancy features are built, significant rework is required — the multi-tenant seams exist (Phase 1 built them), but the features do not. | Low | High | Hold Phase 1 scope boundary. Any college pilot request before Phase 2 triggers a formal scope change requiring Founder gate approval and a Phase 2 timeline acceleration decision. Commercial pipeline should route college interest to Phase 2 waitlist. | Founder |

### Assumptions

| ID | Assumption | Confidence | Validation plan |
|---|---|---|---|
| A-01 | Single-tenant Phase 1 scope holds through launch — no college pilot deployment before Phase 2 multi-tenancy features are built. | High | Confirmed at Blueprint level (D10 Phase 1 / Phase 2 split). Monitor via commercial pipeline; escalate if a college pilot is formally requested. |
| A-02 | The 810-question assessment bank exists and is retrievable. Whether it conforms to the RAGAS schema is unknown (TBD). | Medium | 810-bank conformance recon is the first action in Workstream D. Result directly determines R-01 severity. |
| A-03 | AWS Bedrock Mumbai ap-south-1 is available for Academy production inference without additional AWS agreement beyond the DPA. | High | Validate during Bedrock DPA initiation (Workstream D). |
| A-04 | The curriculum vault content is sufficient in scope and depth to support a RAGAS golden set that produces reliable calibration signals. | Medium | Validate during initial RAGAS calibration cycle. If coverage is insufficient, Education must commission additional curriculum content before Phase 1 launch. |

### Issues

| ID | Issue | Raised | Impact | Action | Owner | Target resolution |
|---|---|---|---|---|---|---|
| I-01 | **GOV-CYC-5v6 — doctrine contradiction.** The Governance Cycle stage count is inconsistent between parent doctrine (6 stages in one formulation) and G2 canon (5 stages: Draft / Approve / Execute & Monitor / Audit / Learn). Tutor-Architecture and System-Architecture (both living) cite the 5-stage count. Any future component spec that references the Governance Cycle inherits the ambiguity until a Founder ruling resolves it. | 2026-06-02 | Medium — downstream specs citing the Governance Cycle are unstable until resolved | Founder ruling required. First action in Workstream B. | Founder | Pending Founder ruling |

### Dependencies

| ID | Dependency | Required from | Required by | Status |
|---|---|---|---|---|
| D-01 | **Tutor runtime ← Index pipeline.** The Tutor runtime cannot be tested end-to-end without a queryable C3 corpus index. | Workstream E — index pipeline build | Workstream E — Tutor runtime testing | ⏳ Not started |
| D-02 | **Abstention calibration ← RAGAS golden set.** P-003 D-d threshold calibration requires the golden set to exist and to have sufficient breadth for RAGAS metrics to be meaningful. | Workstream D — RAGAS golden set | Workstream D — threshold calibration; Workstream E — RAGAS CI gate | ⏳ Not started |
| D-03 | **Assessment Engine build ← Assessment Engine spec.** Engineering cannot begin apparatus delivery implementation until the non-RAG delivery path is fully specified (Two-Consumer Split). | Workstream C — Assessment Engine spec (LG-1) | Workstream E — Backend build | ⏳ Not started |
| D-04 | **Production inference ← Bedrock DPA.** Running the Tutor against student data in production requires Bedrock DPA execution and DPDPA sign-off. | Workstream D — Bedrock DPA (LG-3) | Workstream E — Phase-1 release gate | ⏳ Not started |

---

## §7 — Live Tracking & Cadence

### Two-Layer Tracking Pattern

| Layer | Document | Purpose | Update discipline |
|---|---|---|---|
| **Canonical governance** | This charter (versioned markdown) | Programme definition: workstreams, milestones, RAID, launch gates, ownership model, cadence | Amended only via versioned charter update (Founder-approved, CHANGELOG entry). The team does **not** edit the charter operationally. |
| **Live operational tracking** | [[MindFleet-Academy-Platform-Programme-Tracker.xlsx]] | Task-level status, RAG health per task, workstream progress, RAID live updates | Team-maintained. Updated as tasks progress. Single source of operational truth for day-to-day build management. |

**Discipline:** The team edits the tracker; the charter changes only via versioned amendment. If the tracker and the charter appear to conflict, the charter governs intent and the tracker governs current operational state — the conflict is an issue to escalate, not resolve by editing the charter.

### Programme Review Cadence

**Weekly programme review (Founder-set)** (status pulled from the live tracker; RAID + milestone review)

Format per [[Operations-and-PMO-Blueprint-v1.0]] §3A S1:

```
Programme: MindFleet Academy Platform Build
Week of: [DATE]
Status: 🟢 GREEN / 🟡 AMBER / 🔴 RED
Last week: [completed workstream items; milestones confirmed]
This week: [planned workstream items; gate targets]
Milestones: [next milestone; gate criteria progress]
RAID update: [new risks / issues / dependencies; resolved items]
Decisions needed: [Founder decisions required this week]
```

**RAG status definitions** (per PMO Blueprint §3A S1):
- 🟢 **GREEN:** On track. No blockers. Next milestone gate achievable without intervention.
- 🟡 **AMBER:** At risk. A blocker exists; mitigation plan is in place. Founder awareness required; action not yet required.
- 🔴 **RED:** Blocked. Cannot progress without a Founder decision or external unblocking.

**48-hour escalation protocol:** Any 🔴 RED item that cannot be resolved within 48 hours of being flagged is escalated to the Founder within that window — not held for the next weekly review. Per [[Operations-and-PMO-Blueprint-v1.0]] §5.3.

---

## §8 — Relationship to the Tech KB

This programme builds what the six locked and living architecture documents specify. The architecture is development-ready. The programme executes against it — it does not modify it. Any build discovery suggesting an architectural change requires a Founder gate-review and a formal ADR or spec amendment.

| Tech KB document | Status | What this programme builds against it |
|---|---|---|
| [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]] | **Locked** | LiteLLM gateway (mandatory abstraction layer); AWS Bedrock-Claude Sonnet + Haiku (Mumbai ap-south-1); nomic-embed-text v1.5 local inference (Mac Mini Pro); model-swap seam architecture |
| [[Academy-Platform-ADR-P002-Vector-Store-v1.0]] | **Locked** | pgvector HNSW cosine 768-dim; Supabase Postgres India region; `tenant_id` + RLS at vector layer; no second datastore in Phase 1 |
| [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]] | **Locked** | Heading-aware chunking (256–512 tokens, 10–20% overlap); hybrid dense+sparse retrieval + RRF fusion; configurable RAGAS-calibrated abstention thresholds; RAGAS CI gate (Phase 1 release gate) |
| [[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]] | **Locked** | Allowlist ingest (`agent_scope: tutor` fail-closed); Two-Consumer Split (Tutor RAG path vs. Assessment Engine non-RAG path); scaffolding exclusion; chunk metadata schema |
| [[Academy-Platform-Tutor-Architecture-v1.0]] | **Living** | Tutor LCM (Brain / Eyes / Hands); Governance Cycle per-turn (5 stages); AGF Rules 1/5/6; per-turn audit log schema (10 required fields); abstention contract; TAP v1 read-only profile |
| [[Academy-Platform-System-Architecture-v1.0]] | **Living** | Platform topology; 8-Layer Architecture mapping; 19-component inventory (9 specified, 10 forward-ref); request lifecycle; multi-tenancy seams; all FLAG-* forward references that Workstream C must close |

### Repository Topology

Locked at 5 repos (academy-frontend, -api, -tutor, -platform, -infra) per ADR-P-004 (2026-06-02). academy-admin is a Phase-2 seam. See ADR-P-004 for folded concerns (corpus, command, contracts, qa) and the infra/qa split path.

**Governing document:** [[Academy-Platform-ADR-P004-Repo-Topology-v1.0]]

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0.2 | 2026-06-02 | Repo topology locked at 5 per ADR-P-004. Repository Topology subsection added to §8. ADR-P-004 added to `related` frontmatter. AP-035 topology-lock task added to Programme Tracker. | Anand Ganesan (Founder & MD) |
| v1.0.1 | 2026-06-02 | Activated. Founder gate-review pass — Type A methodology fidelity ([[Operations-and-PMO-Blueprint-v1.0]] §3A S1), workstream-level drift guard, role-based ownership with Education-lead + parent_document FLAGs retained. `type: programme-charter` accepted as new doc class. Cadence confirmed weekly (Founder-set). FIX-A applied (Workstream F reranker vendor de-named: "Cohere Rerank / cross-encoder" → "managed reranker / cross-encoder candidate, vendor TBD, ADR-gated per P-003 D-c" — P-003 did not name a vendor). FIX-B applied (M2 milestone glyph: 🟡 → ⏳ for gate-semantic consistency with M3/M4/M5). Founder approved 2026-06-02; Education-lead person-mapping deferred pending formalisation. | Anand Ganesan (Founder & MD) |
| v1.0 | 2026-06-02 | Initial draft. Type A Strategic Programme Charter authored per [[Operations-and-PMO-Blueprint-v1.0]] §3A S1. Documents: §1 Programme Identity (mandate, strategic rationale, Phase 1/2 scope boundary); §2 Governance (authority model, role-based ownership table, Education-lead FLAG); §3 Workstreams A–F (workstream-level only — no task-level AP-NNN detail; live tracker referenced for status); §4 Milestones M1–M5 (gate criteria; M1 confirmed complete; M2–M5 not started); §5 Launch Gates P0 (4 hard gates: LG-1 Assessment Engine spec, LG-2 RAGAS golden set + calibration, LG-3 Bedrock DPA, LG-4 Phase-1 RAGAS release gate); §6 RAID (4 risks including R-01 RAGAS from-scratch as highest-risk item; 4 assumptions; 1 open issue GOV-CYC-5v6; 4 dependencies); §7 Live Tracking & Cadence (two-layer pattern; weekly programme review format per PMO Blueprint §3A S1; 48-hour escalation protocol per PMO Blueprint §5.3); §8 Tech KB relationships (6 docs linked with build scope). Status: draft — Founder gate-review required before programme activation. | Anand Ganesan (Founder & MD) via Cowork |
