---
title: "BUILD-TU-001 — Academy Tutor (academy-tutor) Build Guide"
type: build-guide
status: living
version: v1.0.1
last_updated: 2026-06-04
owner: "Anand Ganesan"
classification: internal
agent_scope: internal-exclude
related:
  - "[[SPEC-TU-001-Academy-Platform-Tutor-Spec-v1.0]]"
  - "[[Academy-Platform-Tutor-Architecture-v1.0]]"
  - "[[ADR-P-001-Embedding-Model-v1.0]]"
  - "[[ADR-P-002-Vector-Search-v1.0]]"
  - "[[ADR-P-003-RAGAS-v1.0]]"
  - "[[SPEC-PL-001-Academy-Platform-Spec-v1.0]]"
  - "[[BUILD-AP-001-academy-api-v1.0]]"
  - "[[BUILD-PL-001-academy-platform-v1.0]]"
  - "[[PMO-academy-tutor-v1.0]]"
  - "[[Vertical-Core-Docs-Linkage-Registry-v1.0]]"
vault_path: "03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-TU-001-academy-tutor-v1.0.md"
tags:
persona_routing:
  - ctopod
  - masterpod
  - pmopod
  - build-guide
  - academy-tutor
  - ai-tutor
  - rag
  - governance
  - llm


> **Programme link (2026-10-30).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 30 October 2026 — hosting, region, DNS, palette, sequence — sits in `02_Functions/03_Engineering-and-Technology/`:
> [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] · [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] · [[AI-Governance-Experience-v1.0]] · [[academy-platform-completion-tracker]] · [[Build-Packets-Index-v1.0]] · [[Vertical-Core-Docs-Linkage-Registry-v1.0]]
> Where this document and those disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.** The join is maintained in [[Vertical-Core-Docs-Linkage-Registry-v1.0]], which records every divergence explicitly rather than editing this document's frozen decisions.

# BUILD-TU-001 — Academy Tutor (academy-tutor) Build Guide

## §0 Quick-Start

> **PROPOSED ITEMS** — Cells marked `[PROPOSED — team confirm]` are engineering
> choices not yet locked by the platform spec. All locked items cite their source.
> Resolve PROPOSED items before the relevant epic starts.
>
> **FLAG-B RESOLVED (AG):** Inline §3.1 charter sufficient for v1; no standalone `04_Personas/` charter required. (SPEC-TU-001 §12; Tutor-Architecture v1.0.5)

### Directory Tree

```
academy-tutor/
├── src/
│   ├── persona/
│   │   ├── charter.ts         # TU-D1 persona identity — FLAG-B RESOLVED (AG): inline charter per §3.1
│   │   └── style-modes.ts     # 6 style mode prompt templates (TU-D1)
│   ├── pipeline/
│   │   ├── stage1-draft.ts    # Stage 1: context assembly (history + retrieval)
│   │   ├── stage2-approve.ts  # Stage 2: abstention gate (no Brain call on abstain)
│   │   ├── stage3-execute.ts  # Stage 3: LLM call + monitor
│   │   ├── stage4-audit.ts    # Stage 4: G2 hard-stop audit write
│   │   └── stage5-learn.ts    # Stage 5: RAGAS offline pipeline
│   ├── retrieval/
│   │   ├── c3-retrieval.ts    # C3: top_k=8, similarity_floor=0.70, min_chunk_count=2
│   │   └── corpus-boundary.ts # D11 curriculum-only guard (never operational docs)
│   ├── history/
│   │   └── history-builder.ts # TU-D2: last-3, query_hash SHA-256, output-derived summary
│   ├── audit/
│   │   ├── c4-emit.ts         # C4 co-emit to Langfuse
│   │   └── g2-write.ts        # G2 hard-stop audit_log write
│   ├── escalation/
│   │   └── c7-emit.ts         # C7 fire-and-forget to academy-api (TU-D3)
│   └── index.ts               # C2 provider entry: POST /v1/tutor/turn
├── evals/
│   ├── ragas/                 # RAGAS CI gate harness (ADR P-003 D-C1)
│   └── golden-qa/             # AP-045 golden Q&A set — BLOCKED (PL-E8-S4 pending)
└── package.json
```

> **Grounding note:** Directory tree reflects SPEC-TU-001 §3 C2 Provider Behaviour,
> §4 G1 JWT Consumption + C3 Invocation, and Tutor-Architecture Architecture §3.2
> LCM Decomposition (D3). Layout is PROPOSED; service boundaries are locked.

### Tech Stack (pinned)

| Component | Version / Value | Locked? | Source |
|---|---|---|---|
| Runtime | Node.js / TypeScript | [PROPOSED — team confirm] | SPEC-TU-001 §1 Purpose & Scope |
| Embedding model | nomic-embed-text v1.5, on-prem (Mac Mini Pro) | Yes — re-embedding = full index rebuild | ADR P-002 |
| Embedding dimension | 768 | Yes — locked with embedding model | ADR P-002 |
| Vector store | pgvector HNSW (academy-platform) | Yes — index type locked | ADR P-002 |
| HNSW index | cosine similarity, 768-dim | Yes | ADR P-002 |
| C3 retrieval params | top_k=8, similarity_floor=0.70, min_chunk_count=2 | Yes — locked | SPEC-TU-001 §4 G1 JWT Consumption + C3 Invocation |
| LLM provider | [PROPOSED — team confirm] | No | SPEC-TU-001 §3 C2 Provider Behaviour |
| RAGAS eval framework | [PROPOSED — ADR P-003 D-C1] | No | ADR P-003 |
| History storage | query_hash SHA-256 only (DPDPA-clean) | Yes | SPEC-TU-001 §6 History Construction — TU-D2 |
| Audit persistence | audit_log table (PL-E7-S1 substrate) | Yes — G2 hard-stop | SPEC-TU-001 §7 C4 Audit Write — Hard-Stop (G2) |
| Observability | Langfuse (C4 co-emit) | Yes | SPEC-TU-001 §3 C2 Provider Behaviour |
| G1 JWT source | academy-api AP-E2-S1 | Yes — per-turn, 5 min TTL | SPEC-TU-001 §4 G1 JWT Consumption + C3 Invocation |

### Bootstrap

1. Confirm PL-E4-S1 (pgvector HNSW provisioning) complete before any C3 retrieval test.
2. Confirm PL-E4-S2 (/ingest/canon 7-step pipeline) has run at least once — corpus must be indexed before Stage 2 Approve can return non-abstain results.
3. AP-E2-S1 (G1 JWT mint) must be deployed before TU-E3 integration tests.
4. PL-E7-S1 (audit_log substrate) must be complete before TU-E6 (G2 hard-stop write).
5. FLAG-B RESOLVED (AG): implement persona per §3.1 inline charter (Tutor-Architecture v1.0.5); no standalone `04_Personas/` document required.
6. golden-qa/ directory (AP-045 / PL-E8-S4) must be delivered before RAGAS CI gate can run on real content — stub with synthetic set for CI baseline.

---

## §1 Intent

Build `academy-tutor`, the AI tutor service that implements the 5-stage governance cycle for every student turn. Its responsibilities:

- Accept C2 turn requests from `academy-api` (relayed from students).
- Consume G1 scoped JWTs to access the RAG corpus (C3 retrieval) — curriculum only (D11).
- Drive the 5-stage governance cycle: Draft → Approve (abstention gate) → Execute & Monitor → Audit (G2 hard-stop) → Learn (RAGAS offline).
- Enforce persona identity and 6 style modes (TU-D1, prompt-layer only).
- Maintain DPDPA-clean history (TU-D2): query_hash + output-derived summary, last 3 turns.
- Emit C7 escalations fire-and-forget to `academy-api` when triggered (TU-D3).
- Co-emit C4 audit traces to Langfuse on every turn.
- Never ground on operational vault documents (D11 RAG Corpus Boundary).

Source of truth: SPEC-TU-001 v1.0 + Tutor-Architecture v1.0.4.

---

## §2 Scope

Eight epics cover the `academy-tutor` build.

| Epic | Name | Source |
|---|---|---|
| TU-E1 | Persona Identity & RAG Corpus Boundary | SPEC-TU-001 §1 Purpose & Scope; §2 Service Composition (LCM); Tutor-Architecture Architecture §3.1 Persona Identity (D1); Canon Inheritance |
| TU-E2 | C2 Turn Pipeline — 5-Stage Governance Cycle | SPEC-TU-001 §3 C2 Provider Behaviour — POST /v1/tutor/turn; Tutor-Architecture Architecture §3.3 Governance Cycle Runtime (D2) + 8 Pillars Embodiment |
| TU-E3 | G1 JWT Consumption + C3 Vector Retrieval | SPEC-TU-001 §4 G1 JWT Consumption + C3 Invocation |
| TU-E4 | Style Modes (TU-D1 — Prompt-Layer Only) | SPEC-TU-001 §5 Style Modes — TU-D1 (Prompt-Layer Only) |
| TU-E5 | History Construction (TU-D2) | SPEC-TU-001 §6 History Construction — TU-D2 |
| TU-E6 | C4 Audit Write — G2 Hard-Stop | SPEC-TU-001 §7 C4 Audit Write — Hard-Stop (G2) |
| TU-E7 | C7 Escalation Emit (TU-D3) | SPEC-TU-001 §8 C7 Escalation Emit — TU-D3 |
| TU-E8 | RAGAS CI Gate + Observability | SPEC-TU-001 §10 RAGAS CI Gate — P-003 D-C1; ADR P-003; ADR P-001 |

Detailed story breakdown: [[PMO-academy-tutor-v1.0]]

---

## §3 Non-Goals

The following are explicitly out of scope for `academy-tutor`:

- REST endpoint surface (owned by `academy-api`; tutor is internal service behind C2 relay).
- Assessment scoring — owned by `academy-assessment` (SPEC-AE-001).
- Vector embedding and index management — owned by `academy-platform` (PL-E4; ADR P-002).
- Corpus content authoring — owned by ops / `02_MindFleet-Academy`.
- Escalation state machine (G3) — owned by `academy-api` (AP-E6).
- Infrastructure provisioning — owned by `academy-infra` (BUILD-IN-001).

---

## §4 Architecture

### 4.1 Runtime Model

`academy-tutor` is a stateless service invoked exclusively via the C2 contract from `academy-api`. No direct student-facing HTTP. Per-turn:

1. Validates inbound G1 JWT (scope + TTL).
2. Builds query context (history + C3 retrieval).
3. Drives 5-stage governance cycle (see §4.3).
4. Co-emits C4 audit trace and performs G2 hard-stop write.
5. Returns response to `academy-api`.

No in-memory session state. History is reconstructed per turn from DB (last 3 query_hash + output-derived summaries). Source: SPEC-TU-001 §3; Tutor-Architecture Architecture §3.2 LCM Decomposition (D3).

### 4.2 RAG Corpus Boundary (D11)

Per KB §7 D11 and Tutor-Architecture Canon Inheritance: the tutor grounds **only** on the teachable canon:
- Curriculum chapters
- Named frameworks: AI Risk Periodic Table, 8 Pillars of Data Governance™, LCM, NIST/EU/DPDPA layers

**Never grounded on:** operational vault docs (HR, Finance, Legal, PMO, personas, platform-governance).

`corpus-boundary.ts` enforces this at query time. Leakage-grep pre-commit hook (PL-E4-S5) enforces at ingest time. Both gates required.

### 4.3 Five-Stage Governance Cycle

Per SPEC-TU-001 §3 C2 Provider Behaviour and Tutor-Architecture Architecture §3.3 Governance Cycle Runtime (D2) + 8 Pillars Embodiment:

| Stage | Name | Key behaviour |
|---|---|---|
| Stage 1 | Draft | Assemble context: history (TU-D2, last-3) + C3 retrieval (top_k=8, similarity_floor=0.70) |
| Stage 2 | Approve | Abstention gate: if min_chunk_count < 2, abstain immediately — no Brain call; no style mode applied on abstain |
| Stage 3 | Execute & Monitor | LLM call with persona + style mode; monitor for hallucination signals (Tutor-Architecture Failure Modes) |
| Stage 4 | Audit | G2 hard-stop: write audit_log in committed transaction before any response; failure = 500, Founder alert, no response |
| Stage 5 | Learn | RAGAS offline pipeline (async); updates eval metrics; triggers CI gate review |

Source: Tutor-Architecture Architecture §3.3 Governance Cycle Runtime (D2) + 8 Pillars Embodiment, Governance Cycle — Per-Turn Mapping.

### 4.4 G1 JWT Consumption + C3 Retrieval

Per SPEC-TU-001 §4 G1 JWT Consumption + C3 Invocation:
- Validate G1 JWT: scope must be `retrieval-read-only`; TTL ≤ 5 min; claims tenant_id + auth.uid() must match request context.
- C3 retrieval params (locked): `top_k=8`, `similarity_floor=0.70`, `min_chunk_count=2`.
- If retrieved chunk count < `min_chunk_count`, Stage 2 Approve triggers abstention — no Brain call.
- Vector store: pgvector HNSW on academy-platform (PL-E4-S1). Tutor does not manage the index; only queries it.

### 4.5 Failure Taxonomy

Per SPEC-TU-001 §11 Failure Taxonomy and Tutor-Architecture Failure Modes:

| Failure | Classification | Behaviour |
|---|---|---|
| Hallucination (unsupported claim) | Governance outcome | Stage 2 Approve blocks; abstention returned |
| Apparatus Leakage | Critical: corpus boundary violation | Hard-stop; system_error written; Founder alert |
| Injection-to-Exfiltrate | Critical: adversarial | Hard-stop; system_error; Founder alert |
| Persona Drift | Governance: style mode violation | Logged; RAGAS detects; flagged for review |
| audit_fail | System error (TU-D4) | 500; NOT an abstention |
| abstain | Governance outcome (TU-D4) | Correct response to low-evidence retrieval; not an error |

TU-D4 is strictly enforced: `audit_fail ≠ abstain`. Source: SPEC-TU-001 §9 Decision: error vs abstain — TU-D4.

### 4.6 Test Lanes

| Lane | Coverage | Blocker |
|---|---|---|
| Unit | G1 JWT validation (scope, TTL, claims); abstention trigger (min_chunk_count<2); TU-D4 distinction (error vs abstain); style mode template application | TU-E3, TU-E4, TU-E6 |
| Integration | 5-stage cycle end-to-end; C4 emit; G2 hard-stop path; C7 fire-and-forget; AP-E2 G1 ↔ TU-E3 | TU-E2, TU-E6, TU-E7; AP-E2-S3 |
| RAGAS CI | faithfulness ≥ 0.90 per style mode; abstention rate within bounds; context utilisation | TU-E8; AP-045 golden set (BLOCKED until PL-E8-S4) |

---

## §5 Interfaces

Contract Registry references for `academy-tutor`.

| Contract | Direction | Heading in Registry | Counterpart |
|---|---|---|---|
| C2 | API → Tutor | C2 — Tutor Turn Contract | academy-api (AP-E5-S1) |
| C3 | Tutor → Vector Store | C3 — Retrieval Contract | academy-platform (PL-E4) |
| C4 | Tutor → Langfuse | C4 — Audit Trace Contract | Langfuse (PL-E7-S3) |
| C7 | Tutor → API | C7 — Escalation Emit Contract | academy-api (AP-E6-S2) |
| G1 | API → Tutor (per turn) | G1 — Scoped-JWT Governance Rule | academy-api (AP-E2-S1) |
| G2 | Tutor (audit) | G2 — Audit-Before-Respond Rule | PL-E7-S1 substrate |

Cross-repo dependencies:
- **AP-E2-S1** — G1 JWT mint. TU-E3-S1 validation requires AP-E2 deployed.
- **PL-E4-S1** — pgvector HNSW provisioning. TU-E3-S2 retrieval blocked until complete.
- **PL-E4-S2** — /ingest/canon pipeline. Corpus must be indexed before Stage 2 returns non-abstain.
- **PL-E4-S5** — Leakage-grep pre-commit hook. TU-E1-S3 integration requires PL-E4-S5.
- **PL-E7-S1** — audit_log substrate. TU-E6-S1 (G2 write) blocked until complete.
- **PL-E7-S3** — C4 integration test. TU-E6-S1 confirmation requires PL-E7-S3.
- **AP-E6-S2** — C7 receive endpoint on api. TU-E7-S4 integration requires AP-E6 deployed.
- **PL-E8-S4 / AP-045** — golden Q&A set. TU-E8-S2 RAGAS gate blocked until set delivered.

---

## §6 Failure Modes

| Failure | Trigger | Behaviour | Source |
|---|---|---|---|
| G1 JWT expired or wrong scope | Tutor receives stale / wrong-scope JWT | 401; no retrieval; no Brain call | SPEC-TU-001 §4 G1 JWT Consumption + C3 Invocation |
| min_chunk_count < 2 | Retrieval returns < 2 chunks above floor | Stage 2 Approve: abstention; no LLM call; AGF Rule 6 (disclose uncertainty) | SPEC-TU-001 §4 G1 JWT Consumption + C3 Invocation |
| G2 audit commit failure | DB write error in Stage 4 | Hard stop; 500; Founder alert (PL-E7-S2); no response returned | SPEC-TU-001 §7 C4 Audit Write — Hard-Stop (G2); AGF Rule 1 |
| Apparatus Leakage detected | Operational vault content in retrieval set | Hard stop; system_error; Founder alert; TU-D4: error (not abstain) | Tutor-Architecture Failure Modes; TU-D4 |
| C7 emit failure | academy-api escalation endpoint unavailable | Bounded retry (TU-D3); student response still returned; never blocks | SPEC-TU-001 §8 C7 Escalation Emit — TU-D3 |
| Persona drift | Style mode not applied or wrong persona | RAGAS detects in Stage 5; flagged for review; not a hard-stop | Tutor-Architecture Failure Modes |
| LLM provider unavailable | Stage 3 Execute fails | 503; no audit record (Stage 4 not reached); no C7 emitted | SPEC-TU-001 §11 Failure Taxonomy |

---

## §7 Performance Budget

| Operation | p95 target | Notes |
|---|---|---|
| G1 JWT validation | ≤ 5 ms | Synchronous, in-process |
| C3 retrieval (pgvector HNSW) | ≤ 50 ms | pgvector HNSW cosine; ADR P-002 |
| Stage 1–2 (Draft + Approve) | ≤ 100 ms | Retrieval + abstention check |
| Stage 3 (LLM call) | ≤ LLM provider SLA | Provider SLA [PROPOSED — team confirm] |
| G2 audit write (Stage 4) | ≤ 20 ms | Hard-stop on timeout; committed transaction |
| C4 co-emit (Langfuse) | ≤ 10 ms (async) | Non-blocking after Stage 4 |
| C7 emit | ≤ 5 ms (fire-and-forget) | Bounded retry; never blocks response |

---

## §8 Security and RLS

Per SPEC-TU-001 §4 G1 JWT Consumption + C3 Invocation and Tutor-Architecture Interfaces §4.1 Grounding & Citation Contract (D4):

- **G1 JWT is non-negotiable** — no retrieval without valid in-scope JWT.
- **Corpus boundary (D11)** — `corpus-boundary.ts` filters query results; any operational-doc chunk triggers apparatus-leakage hard-stop.
- **AGF Rule 5 (cite every claim)** — every non-abstain response must carry source citations from the retrieved chunks.
- **AGF Rule 6 (disclose uncertainty)** — every abstention must surface the uncertainty to the student.
- **query_hash only** (SHA-256) in history — raw query text is never persisted (TU-D2 / DPDPA compliance).
- **No cross-tenant retrieval** — G1 JWT claims (tenant_id) passed to pgvector query; RLS enforced at DB layer (SPEC-DM-001 v1.2 §4).

---

## §9 Observability

| Signal | Mechanism | Owner Epic |
|---|---|---|
| Per-turn audit record | audit_log table (PL-E7-S1 substrate) | TU-E6 |
| Per-turn trace | Langfuse C4 co-emit | TU-E6 |
| System errors + Founder alert | system_errors table (PL-E7-S2) | TU-E6 |
| C7 escalation emit log | C7 fire-and-forget emit record | TU-E7 |
| RAGAS eval metrics | RAGAS CI gate (ADR P-003 D-C1) | TU-E8 |
| Embedding drift detection | ADR P-001 observability | TU-E8 |
| 8 Pillars per-turn mapping | Langfuse spans: P2 Lineage, P3 Quality, P4 Security, P5 Access, P8 Compliance | TU-E8 |

---

## §10 Test Strategy

| Epic | Test type | What it proves |
|---|---|---|
| TU-E1 | Unit | Corpus boundary: operational vault chunk → rejected; curriculum chunk → passes |
| TU-E1 | Integration | PL-E4-S5 leakage-grep hook: operational doc ingestion → hook fires |
| TU-E2 | Integration | 5-stage cycle: full turn with mocked LLM; Stage 4 audit commits before response |
| TU-E3 | Unit | G1 JWT: expired → 401; wrong scope → 401; correct JWT → retrieval proceeds |
| TU-E3 | Unit | min_chunk_count < 2 → Stage 2 abstention; ≥ 2 chunks → Stage 3 proceeds |
| TU-E3 | Integration | AP-E2-S3: AP-E2 minted JWT accepted by TU-E3 |
| TU-E4 | Unit | Each of 6 style modes: correct template applied; retrieval and citation paths identical across modes |
| TU-E5 | Unit | History: last-3 window; query_hash SHA-256 stored, not raw query; output-derived summary format correct |
| TU-E6 | Unit | TU-D4: audit_fail → 500 (not abstain); abstain → correct abstention response |
| TU-E6 | Unit | G2 hard-stop: mock DB failure → 500, no response returned |
| TU-E7 | Integration | C7: escalation emitted fire-and-forget; student response not blocked; TU-D3 bounded retry on failure |
| TU-E8 | RAGAS | Per-mode faithfulness ≥ 0.90; abstention rate within bounds; CI gate blocks on degradation |

---

## §11 Definition of Done

| Epic | Done when |
|---|---|
| TU-E1 | Persona charter implemented per §3.1 inline definition (FLAG-B RESOLVED — AG); corpus boundary enforced; leakage-grep hook wired (PL-E4-S5 dep); unit tests green |
| TU-E2 | 5-stage pipeline deployed; Stage 2 abstention path tested; Stage 4 G2 hard-stop tested; integration test green |
| TU-E3 | G1 JWT validation live; C3 retrieval params locked (top_k=8, 0.70, min_chunk_count=2); AP-E2-S3 integration test green |
| TU-E4 | All 6 style modes implemented; per-mode faithfulness ≥ 0.90 baseline established; retrieval/citation/abstention identity test green |
| TU-E5 | TU-D2 history builder live; last-3 window; query_hash only stored; DPDPA-clean confirmed |
| TU-E6 | G2 hard-stop tested (failure path); C4 Langfuse emit confirmed; PL-E7-S3 integration test green; TU-D4 distinction unit test green |
| TU-E7 | C7 emit live; bounded retry confirmed; student response non-blocking confirmed; AP-E6-S2 integration test green |
| TU-E8 | RAGAS harness deployed; CI gate active; golden Q&A set wired (AP-045 dep); embedding drift monitoring active (ADR P-001); 8 Pillars per-turn metrics in Langfuse; **AP-053 Bedrock DPA cleared before tutor serves live student traffic** (Stage 3 LLM calls + live retrieval pipeline) — synthetic/test data permitted pre-DPA (ADR P-001 FIX-3) — LAUNCH-BLOCKING (TU-E8-S5) |

---

## Open Items

| ID | Description | Blocker | Owner |
|---|---|---|---|

| TU-OPEN-002 | LLM provider selection (provider, model, version) | TU-E2-S3 | [PROPOSED — team confirm] |
| TU-OPEN-003 | AP-045 golden Q&A set delivery (PL-E8-S4) — RAGAS CI gate blocked until delivered | TU-E8-S2 | Anand (PL-E8-S4 owner) |
| TU-OPEN-004 | LLM provider SLA (p95 latency for Stage 3) | TU-E2 perf budget | [PROPOSED — team set after provider selection] |
| TU-OPEN-005 | RAGAS framework version selection (ADR P-003 D-C1 pending resolution) | TU-E8-S1 | Mano |
| TU-OPEN-006 | AP-053 Bedrock DPA — confirm clearance before `academy-tutor` serves live student traffic through Stage 3 LLM/Bedrock calls (TU-E2-S3) and live retrieval pipeline (TU-E3-S2); synthetic/test data permitted pre-DPA (ADR P-001 FIX-3); cross-ref AP-E8-S4, PL-E8-S5 | TU-E8-S5 | Anand |

---

## CHANGELOG

| Version | Date | Author | Change |
|---|---|---|---|
| v1.0.1 | 2026-06-05 | Build-governance engine | FLAG-B resolved (AG ruling): inline §3.1 charter sufficient for v1; no standalone 04_Personas/ charter required. §0 banner, directory comment, Bootstrap item 5, §11 TU-E1 DoD updated; TU-OPEN-001 closed and removed from Open Items. |
| v1.0 | 2026-06-04 | Build-governance engine | Initial draft — all 8 epics, §0–§11, full citation set; AP-053 launch gate relocated from summative capstone to tutor live-traffic path + api relay launch (AP-E5 / AP-E8-S4); synthetic-pre-DPA noted |
