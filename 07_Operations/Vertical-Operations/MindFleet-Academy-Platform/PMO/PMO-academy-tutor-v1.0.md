---
title: "PMO — Academy Tutor (academy-tutor) Story Register"
type: pmo-story-register
status: living
version: v1.3
last_updated: 2026-08-13
owner: "Anand Ganesan"
classification: internal
agent_scope: internal-exclude
related:
  - "[[BUILD-TU-001-academy-tutor-v1.0]]"
  - "[[Academy-Platform-Tutor-Spec-v1.0]]"
  - "[[Academy-Platform-Tutor-Architecture-v1.0]]"
  - "[[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]"
  - "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]"
  - "[[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]]"
  - "[[Operations-and-PMO-Blueprint-v1.0]]"
  - "[[PMO-academy-api-v1.0]]"
vault_path: "07_Operations/Vertical-Operations/MindFleet-Academy-Platform/PMO/PMO-academy-tutor-v1.0.md"
tags:
  - pmo
  - story-register
  - academy-tutor
  - ai-tutor
  - rag
  - governance
---

# PMO — Academy Tutor (academy-tutor) Story Register

> Story IDs follow the scheme `TU-E{n}-S{m}`.
>
> **Est** column: `TEAM-TO-SIZE` — the engineering team sizes each story before
> sprint assignment.
>
> **FLAG-B RESOLVED (AG):** Inline §3.1 charter sufficient for v1; no standalone `04_Personas/` charter required. (SPEC-TU-001 §12; Tutor-Architecture v1.0.5)
>
> **AP-045** — Golden Q&A set (PL-E8-S4) must be delivered before TU-E8-S2 can
> activate real-corpus RAGAS gate. Use synthetic stub for CI baseline until then.
>
> Governance PMO: [[Operations-and-PMO-Blueprint-v1.0]]

---

## TU-E1 — Persona Identity & RAG Corpus Boundary

Source: SPEC-TU-001 §1 Purpose & Scope; §2 Service Composition (LCM); Tutor-Architecture Architecture §3.1 Persona Identity (D1); Tutor-Architecture Canon Inheritance

### TU-E1-S1 — Persona CHARTER implementation

| Field | Value |
|---|---|
| KB-cite | SPEC-TU-001 §2 Service Composition (LCM); Tutor-Architecture Architecture §3.1 Persona Identity (D1); SPEC-TU-001 §12 Forward Refs / Open |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-TU-001-academy-tutor-v1.0.md` |
| AC | **FLAG-B RESOLVED (AG): inline §3.1 charter sufficient; no standalone 04_Personas/ charter required.** Persona identity enforced at prompt layer per Tutor-Architecture §3.1 (v1.0.5); unit test: persona present in every non-abstain response |
| Owner | Anand (ruling); Mano (implementation) |
| Dep | — |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.3 (charter.ts exists) |
| Prog-ref | — |

### TU-E1-S2 — Corpus boundary enforcement (D11)

| Field | Value |
|---|---|
| KB-cite | Tutor-Architecture Canon Inheritance; KB §7 D11 (RAG Corpus Boundary); Tutor-Architecture Architecture §3.2 LCM Decomposition (D3) |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-TU-001-academy-tutor-v1.0.md` |
| AC | `corpus-boundary.ts` enforces curriculum-only retrieval: curriculum chapters + named frameworks (AI Risk Periodic Table, 8 Pillars, LCM, NIST/EU/DPDPA layers) pass; any operational vault doc chunk (HR, Finance, Legal, PMO, personas, platform-governance) → apparatus-leakage hard-stop; unit test: operational chunk → hard-stop; curriculum chunk → passes |
| Owner | Mano |
| Dep | PL-E4-S1 (pgvector provisioned); PL-E4-S2 (corpus indexed) |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.3 (boundary via gate) |
| Prog-ref | — |

### TU-E1-S3 — Leakage-grep pre-commit hook wiring

| Field | Value |
|---|---|
| KB-cite | Tutor-Architecture Canon Inheritance; SPEC-TU-001 §1 Purpose & Scope |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-TU-001-academy-tutor-v1.0.md` |
| AC | `academy-tutor` wired to consume PL-E4-S5 leakage-grep pre-commit hook; any attempt to add operational doc to canon corpus triggers hook; integration test: operational doc in ingest path → hook fires, ingest blocked |
| Owner | Mano |
| Dep | TU-E1-S2; PL-E4-S5 complete |
| Est | TEAM-TO-SIZE |
| Status | Not Started — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.3 (leakage-grep hook absent — blocked on PL-E4-S5) |
| Prog-ref | — |

---

## TU-E2 — C2 Turn Pipeline — 5-Stage Governance Cycle

Source: SPEC-TU-001 §3 C2 Provider Behaviour — POST /v1/tutor/turn; Tutor-Architecture Architecture §3.3 Governance Cycle Runtime (D2) + 8 Pillars Embodiment

### TU-E2-S1 — Stage 1 Draft: context assembly

| Field | Value |
|---|---|
| KB-cite | SPEC-TU-001 §3 C2 Provider Behaviour — POST /v1/tutor/turn; Tutor-Architecture Architecture §3.3 Governance Cycle Runtime (D2) + 8 Pillars Embodiment — Governance Cycle — Per-Turn Mapping |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-TU-001-academy-tutor-v1.0.md` |
| AC | Stage 1 assembles: (a) last-3 history summaries from TU-E5 (TU-D2); (b) C3 retrieval chunks from TU-E3; context passed to Stage 2; timing ≤ 100 ms p95 for Stages 1–2 combined |
| Owner | Mano |
| Dep | TU-E3-S2; TU-E5-S2 |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.3 |
| Prog-ref | — |

### TU-E2-S2 — Stage 2 Approve: abstention gate

| Field | Value |
|---|---|
| KB-cite | SPEC-TU-001 §3 C2 Provider Behaviour — POST /v1/tutor/turn; SPEC-TU-001 §4 G1 JWT Consumption + C3 Invocation; Tutor-Architecture Interfaces §4.2 Abstention Contract (D4 — STRICT) |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-TU-001-academy-tutor-v1.0.md` |
| AC | If retrieved chunk count < min_chunk_count (2): abstain immediately; no Brain call; AGF Rule 6 (disclose uncertainty) surfaced to student; style mode NOT applied on abstain; if chunk count ≥ 2: proceed to Stage 3; unit test: both branches |
| Owner | Mano |
| Dep | TU-E2-S1; TU-E3-S3 |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.3 |
| Prog-ref | — |

### TU-E2-S3 — Stage 3 Execute & Monitor: LLM call

| Field | Value |
|---|---|
| KB-cite | SPEC-TU-001 §3 C2 Provider Behaviour — POST /v1/tutor/turn; Tutor-Architecture Architecture §3.2 LCM Decomposition (D3) |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-TU-001-academy-tutor-v1.0.md` |
| AC | LLM called with: persona (TU-E1-S1), style mode (TU-E4), context (Stage 1 output); AGF Rule 5 (cite every claim) — citations from retrieved chunks in response; LLM provider [PROPOSED — TU-OPEN-002]; hallucination monitor wired (Tutor-Architecture Failure Modes); **LAUNCH-NOTE:** live student traffic to Bedrock is LAUNCH-BLOCKED until AP-053 clears (TU-E8-S5); synthetic/test data permitted pre-DPA (ADR P-001 FIX-3) |
| Owner | Mano |
| Dep | TU-E2-S2; TU-E4-S1; TU-OPEN-002 resolved |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.3 |
| Prog-ref | — |

### TU-E2-S4 — Stage 4 Audit: G2 hard-stop write

| Field | Value |
|---|---|
| KB-cite | SPEC-TU-001 §7 C4 Audit Write — Hard-Stop (G2); Tutor-Architecture Architecture §3.3 Governance Cycle Runtime (D2) + 8 Pillars Embodiment |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-TU-001-academy-tutor-v1.0.md` |
| AC | Stage 4 writes audit_log in committed transaction (PL-E7-S1 substrate) before any response is returned; DB failure → 500, Founder alert (PL-E7-S2), no response; TU-D4: this is an error, not an abstention; unit test: mock DB failure → 500 confirmed |
| Owner | Mano |
| Dep | TU-E6-S1; PL-E7-S1 complete |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.3 (audit stage delegated upstream to relay — side-effect-free tutor) |
| Prog-ref | — |

### TU-E2-S5 — Stage 5 Learn: RAGAS offline pipeline

| Field | Value |
|---|---|
| KB-cite | SPEC-TU-001 §10 RAGAS CI Gate — P-003 D-C1; Tutor-Architecture Architecture §3.3 Governance Cycle Runtime (D2) + 8 Pillars Embodiment |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-TU-001-academy-tutor-v1.0.md` |
| AC | Stage 5 (async, offline): RAGAS eval runs against completed turns; metrics feed TU-E8-S1 CI gate; Stage 5 never blocks student response; initial run uses synthetic stub until AP-045 golden set delivered (TU-E8-S2) |
| Owner | Mano |
| Dep | TU-E8-S1; TU-E2-S4 |
| Est | TEAM-TO-SIZE |
| Status | Not Started — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.3 (Stage 5 RAGAS offline pipeline depends on TU-E8-S1, ARCH-ONLY) |
| Prog-ref | AP-045 |

---

## TU-E3 — G1 JWT Consumption + C3 Vector Retrieval

Source: SPEC-TU-001 §4 G1 JWT Consumption + C3 Invocation

### TU-E3-S1 — G1 JWT validation

| Field | Value |
|---|---|
| KB-cite | SPEC-TU-001 §4 G1 JWT Consumption + C3 Invocation |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-TU-001-academy-tutor-v1.0.md` |
| AC | On every C2 request: validate G1 JWT; scope must be `retrieval-read-only`; TTL ≤ 5 min; claims tenant_id + auth.uid() must match request context; expired → 401; wrong scope → 401; missing → 401; valid → proceed to retrieval |
| Owner | Mano |
| Dep | AP-E2-S1 deployed |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.3 |
| Prog-ref | — |

### TU-E3-S2 — C3 vector retrieval (locked params)

| Field | Value |
|---|---|
| KB-cite | SPEC-TU-001 §4 G1 JWT Consumption + C3 Invocation; ADR P-002 |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-TU-001-academy-tutor-v1.0.md` |
| AC | C3 retrieval executes with locked params: top_k=8, similarity_floor=0.70, min_chunk_count=2; queries pgvector HNSW (PL-E4-S1); tenant_id from G1 JWT claims passed to query; retrieval p95 ≤ 50 ms; corpus boundary checked (TU-E1-S2) before returning chunks; **LAUNCH-NOTE:** live student traffic to Bedrock (Stage 3, TU-E2-S3) is LAUNCH-BLOCKED until AP-053 clears (TU-E8-S5); synthetic/test data permitted pre-DPA (ADR P-001 FIX-3) |
| Owner | Mano |
| Dep | TU-E3-S1; TU-E1-S2; PL-E4-S1 complete; PL-E4-S2 run at least once |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.3 (params match ADR P-003 D-B1: top_k=8, 0.70, min_chunk_count=2, RRF k=60) |
| Prog-ref | — |

### TU-E3-S3 — min_chunk_count abstention trigger test

| Field | Value |
|---|---|
| KB-cite | SPEC-TU-001 §4 G1 JWT Consumption + C3 Invocation; Tutor-Architecture Interfaces §4.2 Abstention Contract (D4 — STRICT) |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-TU-001-academy-tutor-v1.0.md` |
| AC | Unit test: retrieval returns 0 chunks → Stage 2 abstains; retrieval returns 1 chunk (below floor) → Stage 2 abstains; retrieval returns 2 chunks → Stage 3 proceeds; abstention response includes AGF Rule 6 uncertainty disclosure |
| Owner | Mano |
| Dep | TU-E3-S2; TU-E2-S2 |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.3 |
| Prog-ref | — |

---

## TU-E4 — Style Modes (TU-D1 — Prompt-Layer Only)

Source: SPEC-TU-001 §5 Style Modes — TU-D1 (Prompt-Layer Only)

### TU-E4-S1 — 6 style mode prompt templates

| Field | Value |
|---|---|
| KB-cite | SPEC-TU-001 §5 Style Modes — TU-D1 (Prompt-Layer Only) |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-TU-001-academy-tutor-v1.0.md` |
| AC | `style-modes.ts` implements all 6 modes: `standard`, `simple`, `exam-prep`, `eli5`, `conversational`, `quiz-me`; prompt-layer only — retrieval, citation, abstention paths identical across all modes; mode injected at Stage 3 Execute; invalid mode → fallback to `standard` |
| Owner | Mano |
| Dep | TU-E2-S3 |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.3; TU-E4-S1-T-BUG1 closed |
| Prog-ref | — |

**Tasks:**
- **TU-E4-S1-T-BUG1:** fix style-mode registry naming mismatch — `exam`/`quiz` registered vs API `exam-prep`/`quiz-me`; `getTemplate` falls back to `standard` (4 of 6 modes effective); ref AUDIT §3.6 (top-10 gap #8). **CLOSED 2026-08-12 — template names aligned to contract (exam-prep/quiz-me); all 6 modes now resolve distinctly, live-verified with distinct exam-prep and quiz-me responses. Commit: 2c573ce.**

### TU-E4-S2 — Per-mode faithfulness ≥ 0.90 baseline

| Field | Value |
|---|---|
| KB-cite | SPEC-TU-001 §5 Style Modes — TU-D1 (Prompt-Layer Only) |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-TU-001-academy-tutor-v1.0.md` |
| AC | RAGAS eval: faithfulness score ≥ 0.90 for each of 6 style modes against synthetic baseline; baseline established with synthetic Q&A; upgraded to real corpus when AP-045 delivered (TU-E8-S2); CI gate fails if any mode drops below 0.90 |
| Owner | Mano |
| Dep | TU-E4-S1; TU-E8-S1 |
| Est | TEAM-TO-SIZE |
| Status | Not Started — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.3 (RAGAS faithfulness gate absent; see TU-E8) |
| Prog-ref | AP-045 |

### TU-E4-S3 — Mode-agnostic retrieval/citation/abstention identity test

| Field | Value |
|---|---|
| KB-cite | SPEC-TU-001 §5 Style Modes — TU-D1 (Prompt-Layer Only) |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-TU-001-academy-tutor-v1.0.md` |
| AC | Automated test: same query run across all 6 modes; retrieval results identical; citation sources identical; abstention decision identical; only prompt template differs; test green |
| Owner | Mano |
| Dep | TU-E4-S1; TU-E3-S2 |
| Est | TEAM-TO-SIZE |
| Status | Not Started — not audited at this granularity (FULL-STACK-AUDIT-2026-08-12.md §2.3) |
| Prog-ref | — |

---

## TU-E5 — History Construction (TU-D2)

Source: SPEC-TU-001 §6 History Construction — TU-D2

### TU-E5-S1 — Output-derived summary builder

| Field | Value |
|---|---|
| KB-cite | SPEC-TU-001 §6 History Construction — TU-D2 |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-TU-001-academy-tutor-v1.0.md` |
| AC | `history-builder.ts` builds output-derived summary per turn: (a) canon-topic label; (b) cited section_headings; (c) decision (respond / abstain / escalate); extractive Phase-1 (no generative summary); summary written to DB as part of Stage 4 audit record |
| Owner | Mano |
| Dep | TU-E2-S4 (audit record is write destination) |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.3 |
| Prog-ref | — |

### TU-E5-S2 — Last-3 history window

| Field | Value |
|---|---|
| KB-cite | SPEC-TU-001 §6 History Construction — TU-D2 |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-TU-001-academy-tutor-v1.0.md` |
| AC | On each turn: fetch last 3 output-derived summaries for session (tenant_id + auth.uid() scoped); inject into Stage 1 Draft context; turns > 3 in past are not loaded; unit test: 5-turn session → only last 3 summaries injected |
| Owner | Mano |
| Dep | TU-E5-S1 |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.3 (history max(3) live) |
| Prog-ref | — |

### TU-E5-S3 — query_hash DPDPA-clean storage test

| Field | Value |
|---|---|
| KB-cite | SPEC-TU-001 §6 History Construction — TU-D2 |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-TU-001-academy-tutor-v1.0.md` |
| AC | Test: raw query text is never written to DB; only SHA-256 query_hash stored; DPDPA compliance confirmed by DB schema inspection; audit record contains query_hash, not query_text; test green |
| Owner | Mano |
| Dep | TU-E5-S1; TU-E2-S4 |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.3 (sanitize regex; hash-only) |
| Prog-ref | — |

**Epic closure:**
- **TU-E5 → Done. CLOSED 2026-08-13 — session-scoped history (query_hash SHA-256, 150-char response summaries, 3-turn recent-topics digest, 30-day auto-purge per DPDPA, SPEC-TU-001 §7). First fix landed digest computation but not generation-layer injection — caught by transcript review, not test suite. Second fix injects the digest into the actual LLM prompt. Live-verified: 'why though?' follow-up correctly referenced 'the seven characteristics of trustworthy AI' from turn 1, not a generic answer. This was the highest-priority finding in the build — resolves the gap between 'answers correctly' and 'converses like a tutor.'**

---

## TU-E6 — C4 Audit Write — G2 Hard-Stop

Source: SPEC-TU-001 §7 C4 Audit Write — Hard-Stop (G2); SPEC-TU-001 §9 Decision: error vs abstain — TU-D4; AGF Rule 1 (immutable audit log hard stop)

### TU-E6-S1 — G2 audit_log write (hard-stop)

| Field | Value |
|---|---|
| KB-cite | SPEC-TU-001 §7 C4 Audit Write — Hard-Stop (G2); AGF Rule 1 (immutable audit log hard stop) |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-TU-001-academy-tutor-v1.0.md` |
| AC | `g2-write.ts` writes to audit_log (PL-E7-S1 substrate) in committed transaction; record written BEFORE any response returned; DB failure → 500, Founder alert (PL-E7-S2), no response surfaced; audit record is append-only (immutable); unit test: mock DB failure → 500 + no response confirmed |
| Owner | Mano |
| Dep | PL-E7-S1 complete |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.3 (G2 hard-stop proven; relay does it, tutor side-effect-free); TU-E6-S1-T-BUG1/T-BUG2 closed |
| Prog-ref | — |

**Tasks:**
- **TU-E6-S1-T-BUG1:** fix `model` field hardcode in tutor response — `tutor.controller.ts:118,148` emits `anthropic.claude-3-haiku-20240307-v1:0` while provider default is `anthropic.claude-3-5-sonnet-20240620-v1:0`; C4 contract says "model (Bedrock ARN)" — cited model ≠ invoked model; ref AUDIT §3.1 (top-10 gap #7). **TU-E6-S1-T-BUG1 CLOSED 2026-08-12 — model field now reflects actual invoked model (live-verified: 'bedrock-sonnet'). TU-E6-S1-T-BUG2 CLOSED 2026-08-12 — audit_ref is now a 26-char monotonic ULID (live-verified: 01jvrqh8e1020DQHE0KPHHQVRQ). Commits: 5554207.**
- **TU-E6-S1-T-BUG2:** fix `audit_ref` non-UUID — currently `'turn-'+Date.now()` in tutor controller and relay; C4 says `turn_id (UUID, monotonic)`; ref AUDIT §3.3 (top-10 gap #7)

### TU-E6-S2 — TU-D4 error vs abstain distinction

| Field | Value |
|---|---|
| KB-cite | SPEC-TU-001 §9 Decision: error vs abstain — TU-D4 |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-TU-001-academy-tutor-v1.0.md` |
| AC | Code and tests enforce: `audit_fail` → error path (500, system_error written); `abstain` → governance outcome (correct low-evidence response, NOT a 500); the two paths are strictly distinct; unit test covers both branches; no code path conflates them |
| Owner | Mano |
| Dep | TU-E6-S1; TU-E2-S2 (abstention path) |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.3 (TU-D4 error-vs-abstain distinction live) |
| Prog-ref | — |

### TU-E6-S3 — C4 Langfuse co-emit

| Field | Value |
|---|---|
| KB-cite | SPEC-TU-001 §7 C4 Audit Write — Hard-Stop (G2); Tutor-Architecture Observability |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-TU-001-academy-tutor-v1.0.md` |
| AC | `c4-emit.ts` emits C4 trace to Langfuse after G2 write commits; trace spans: G1 validation, C3 retrieval, Stage 1–5 timing, G2 write; 8 Pillars mapping spans: P2 Lineage, P3 Quality, P4 Security, P5 Access, P8 Compliance |
| Owner | Mano |
| Dep | TU-E6-S1 |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.3 (C4 contract present; Langfuse infra ARCH-ONLY per §2.4 IN-E5) |
| Prog-ref | — |

### TU-E6-S4 — C4 co-emit integration test (PL-E7-S3)

| Field | Value |
|---|---|
| KB-cite | SPEC-TU-001 §7 C4 Audit Write — Hard-Stop (G2) |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-TU-001-academy-tutor-v1.0.md` |
| AC | PL-E7-S3 integration test (AP-side) + TU-side: full turn completes → C4 trace confirmed in Langfuse; trace contains all required spans; integration test green |
| Owner | Mano |
| Dep | TU-E6-S3; PL-E7-S3 complete; AP-E5-S3 complete |
| Est | TEAM-TO-SIZE |
| Status | Not Started — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.3 (Langfuse co-emit integration unverified) |
| Prog-ref | — |

---

## TU-E7 — C7 Escalation Emit (TU-D3)

Source: SPEC-TU-001 §8 C7 Escalation Emit — TU-D3

### TU-E7-S1 — C7 fire-and-forget escalation emit

| Field | Value |
|---|---|
| KB-cite | SPEC-TU-001 §8 C7 Escalation Emit — TU-D3 |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-TU-001-academy-tutor-v1.0.md` |
| AC | `c7-emit.ts` emits C7 payload to `academy-api` escalation endpoint (AP-E6-S2) asynchronously; emit is fire-and-forget (student response never blocked); C7 payload contains: session context, turn_id, escalation reason, tenant_id |
| Owner | Mano |
| Dep | AP-E6-S2 deployed |
| Est | TEAM-TO-SIZE |
| Status | Done — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.3; root cause AP-E5-S1-T-BUG1 closed 2026-08-12 (cross-ref) |
| Prog-ref | — |

**Tasks:**
- **TU-E7-S1-T-NOTE:** escalation.service is dead code; relay owns G3 but the reason-string mismatch means no escalation row is ever created. Root cause tracked at AP-E5-S1-T-BUG1 (relay G3 reason-string mismatch, ref AUDIT §3.2). Fix there; do not duplicate. **Root cause (AP-E5-S1-T-BUG1) CLOSED 2026-08-12 — see PMO-academy-api-v1.0.md for evidence. Remaining open item: no scope_out classifier exists (tutor only emits no_chunks/low_score) — tracked separately, not part of this bug.**

### TU-E7-S2 — Bounded retry (TU-D3)

| Field | Value |
|---|---|
| KB-cite | SPEC-TU-001 §8 C7 Escalation Emit — TU-D3 |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-TU-001-academy-tutor-v1.0.md` |
| AC | On C7 emit failure: bounded retry implemented (max retries [PROPOSED — team confirm]); after max retries: emit failure written to system_errors (PL-E7-S2); student response already returned at this point (fire-and-forget) |
| Owner | Mano |
| Dep | TU-E7-S1; PL-E7-S2 complete |
| Est | TEAM-TO-SIZE |
| Status | Not Started — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.3 (escalation service dead code — bounded retry not implemented) |
| Prog-ref | — |

### TU-E7-S3 — Student response non-blocking test

| Field | Value |
|---|---|
| KB-cite | SPEC-TU-001 §8 C7 Escalation Emit — TU-D3 |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-TU-001-academy-tutor-v1.0.md` |
| AC | Test: simulate C7 emit failure (mock AP-E6-S2 unavailable); confirm student response is returned before/independently of emit result; response timing not degraded by emit failure; test green |
| Owner | Mano |
| Dep | TU-E7-S2 |
| Est | TEAM-TO-SIZE |
| Status | Not Started — not audited at this granularity (FULL-STACK-AUDIT-2026-08-12.md §2.3) |
| Prog-ref | — |

### TU-E7-S4 — C7 ↔ AP-E6-S2 integration test

| Field | Value |
|---|---|
| KB-cite | SPEC-TU-001 §8 C7 Escalation Emit — TU-D3; SPEC-AP-001 §3 Endpoint Surface — Escalation (C7 / G3) |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-TU-001-academy-tutor-v1.0.md` |
| AC | Integration: tutor triggers C7 emit → AP-E6-S2 receives payload → escalation record created with state=`open`; AP-E6-S1 G3 state machine confirms valid state; integration test green |
| Owner | Mano |
| Dep | TU-E7-S1; AP-E6-S2 deployed |
| Est | TEAM-TO-SIZE |
| Status | Not Started — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.3 (escalate POST endpoint does not exist in api — blocked on AP-E5/TU-E7 G3 bug) |
| Prog-ref | — |

---

## TU-E8 — RAGAS CI Gate + Observability

Source: SPEC-TU-001 §10 RAGAS CI Gate — P-003 D-C1; ADR P-003; ADR P-001; Tutor-Architecture Observability

**Epic status (corrected 2026-08-13):** **NOT launch-gate-ready.** First real scored run
completed 2026-08-13 (commit `99006f2`, academy-tutor, `ragas-report-AP-S5.json`). **Gate:
FAIL.** Faithfulness 0.957 PASS, contextRecall 1.000 PASS, answerRelevancy 0.835 FAIL,
contextPrecision 0.242 FAIL (dominant blocker — retrieval returning ~76% non-golden chunks
despite 100% recall). Root cause under investigation: retrieval top_k / reranker calibration,
not a model or generation defect (faithfulness passing rules that out). Cross-ref
[[Academy-Platform-Tech-PMO-and-Execution-Register-v1.0]] §3 TU-E8 / §4 item 1.

### TU-E8-S1 — RAGAS eval harness setup

| Field | Value |
|---|---|
| KB-cite | SPEC-TU-001 §10 RAGAS CI Gate — P-003 D-C1; ADR P-003 |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-TU-001-academy-tutor-v1.0.md` |
| AC | `evals/ragas/` harness configured (framework [PROPOSED — TU-OPEN-005 resolved]); CI lane runs RAGAS eval on every PR to `academy-tutor`; synthetic Q&A stub used as baseline until AP-045 delivered; metrics tracked: faithfulness, answer relevance, context utilisation; CI gate fails below threshold |
| Owner | Mano |
| Dep | TU-OPEN-005 resolved; TU-E2-S5 |
| Est | TEAM-TO-SIZE |
| Status | Not Started — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.3 (no RAGAS harness exists) |
| Prog-ref | — |

### TU-E8-S2 — Golden Q&A set wiring (AP-045 — BLOCKED)

| Field | Value |
|---|---|
| KB-cite | SPEC-TU-001 §10 RAGAS CI Gate — P-003 D-C1; PL-E8-S4 |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-TU-001-academy-tutor-v1.0.md` |
| AC | **BLOCKED until AP-045 golden Q&A set delivered (PL-E8-S4).** On delivery: `evals/golden-qa/` populated; RAGAS harness switches from synthetic stub to golden set; per-mode faithfulness ≥ 0.90 gate activated on real corpus; TU-E4-S2 upgraded |
| Owner | Anand (AP-045 delivery) |
| Dep | PL-E8-S4 complete (AP-045 delivered) |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.3 (golden seed authored: 5 of N cases, harness NOT built, no CI gate — #1 ranked launch gap; see §5 item 1). **Partial-closure note 2026-08-12: content substrate COMPLETE — 32 cases, 100% chapter coverage (30/30), all live-verified against the real tutor. Remaining gap for this story is the RAGAS harness + CI gate (Phase 4), NOT case authoring.** |
| Prog-ref | AP-045 |

### TU-E8-S3 — ADR P-001 embedding drift detection

| Field | Value |
|---|---|
| KB-cite | ADR P-001; Tutor-Architecture Observability |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-TU-001-academy-tutor-v1.0.md` |
| AC | Embedding model observability per ADR P-001 wired: drift detection monitor active; alert on retrieval quality degradation (RAGAS context-utilisation drop); model version logged in C4 trace; any model update requires full index rebuild (ADR P-002) |
| Owner | Mano |
| Dep | TU-E6-S3 (C4 traces emit); TU-E8-S1 |
| Est | TEAM-TO-SIZE |
| Status | Not Started — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.3 (embedding drift monitor ARCH-ONLY) |
| Prog-ref | — |

### TU-E8-S4 — 8 Pillars per-turn metrics

| Field | Value |
|---|---|
| KB-cite | Tutor-Architecture Architecture §3.3 Governance Cycle Runtime (D2) + 8 Pillars Embodiment — 8 Pillars of Data Governance™ Embodiment; Tutor-Architecture Observability |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-TU-001-academy-tutor-v1.0.md` |
| AC | Per-turn Langfuse spans tagged with 8 Pillars mapping: P2 Lineage (retrieved chunk provenance), P3 Quality (faithfulness score from RAGAS), P4 Security (G1 JWT validation event), P5 Access (RLS context), P8 Compliance (query_hash-only storage confirmation); dashboard visible in Langfuse |
| Owner | Mano |
| Dep | TU-E6-S3; TU-E8-S1 |
| Est | TEAM-TO-SIZE |
| Status | Not Started — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.3 (Langfuse ARCH-ONLY; 8-Pillars per-turn metrics not built) |
| Prog-ref | — |

### TU-E8-S5 — AP-053 Bedrock DPA clearance — live student traffic gate (LAUNCH-BLOCKING)

| Field | Value |
|---|---|
| KB-cite | ADR P-001 FIX-3; SPEC-TU-001 §3 C2 Provider Behaviour — POST /v1/tutor/turn; SPEC-TU-001 §4 G1 JWT Consumption + C3 Invocation |
| File-ref | `03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-TU-001-academy-tutor-v1.0.md` |
| AC | **LAUNCH-BLOCKING.** AP-053 Bedrock DPA must clear before `academy-tutor` processes live student traffic through Stage 3 LLM calls (TU-E2-S3) and live retrieval pipeline (TU-E3-S2); synthetic and test data are permitted at any time pre-DPA (ADR P-001 FIX-3); sign-off by Anand; cross-ref AP-E8-S4, PL-E8-S5 |
| Owner | Anand |
| Dep | TU-E2-S3 complete; TU-E3-S2 complete; AP-E8-S4 |
| Est | — |
| Status | Not Started |
| Prog-ref | AP-053 |

---

## CHANGELOG

| Version | Date | Author | Change |
|---|---|---|---|
| v1.3 | 2026-08-13 | Vault Agent (Hands) | **TU-E8 correction packet.** Added epic-level TU-E8 status note: NOT launch-gate-ready; first real scored run completed 2026-08-13 (commit `99006f2`, `ragas-report-AP-S5.json`), gate FAIL — faithfulness 0.957 PASS, contextRecall 1.000 PASS, answerRelevancy 0.835 FAIL, contextPrecision 0.242 FAIL (dominant blocker; root cause under investigation: retrieval top_k / reranker calibration, not model/generation defect). Removed the false "93.75% pass" framing (that figure was the error-share of the crashed 30/32 run, never a pass rate). Cross-ref register §3/§4. |
| v1.2 | 2026-08-13 | ctopod (Engineering) | **TU-E5 → Done.** Epic closure note added under TU-E5: session-scoped history (query_hash SHA-256, 150-char response summaries, 3-turn recent-topics digest, 30-day auto-purge per DPDPA). First fix landed digest computation but not generation-layer injection — caught by transcript review; second fix injects the digest into the actual LLM prompt. Live-verified 'why though?' follow-up referenced turn-1 topics. |
| v1.1 | 2026-08-12 | ctopod (Engineering) | **TU-E8-S2 partial-closure note.** Content substrate COMPLETE: golden Q&A set now 32 cases, 100% chapter coverage (30/30), all live-verified (commits 2ea0c61, 025c1db; 3 stale chunk IDs refreshed after scaffold-skip re-ingest). Status stays Built-not-aligned — harness + CI gate remain Phase 4, not case authoring. |
| v1.1 | 2026-08-12 | ctopod (Engineering) | **TU-E6-S1 → Done; TU-E4-S1 → Done.** TU-E6-S1-T-BUG1 CLOSED 2026-08-12 (model field reflects actual invoked model, live 'bedrock-sonnet'; commit 5554207). TU-E6-S1-T-BUG2 CLOSED 2026-08-12 (audit_ref is 26-char monotonic ULID, live 01jvrqh8e1020DQHE0KPHHQVRQ; commit 5554207). TU-E4-S1-T-BUG1 CLOSED 2026-08-12 (template names exam-prep/quiz-me; all 6 modes distinct, live-verified; commit 2c573ce). |
| v1.1 | 2026-08-12 | ctopod (Engineering) | **TU-E7-S1 → Done.** Root cause (AP-E5-S1-T-BUG1) closed 2026-08-12 — see PMO-academy-api-v1.0.md for live row evidence. TU-E7-S1-T-NOTE updated: remaining open item is the scope_out classifier (tutor emits no_chunks/low_score only) — tracked separately, not part of this bug. |
| v1.1 | 2026-08-12 | ctopod (Engineering) | PMO reconciliation against FULL-STACK-AUDIT-2026-08-12.md §2.3: TU-E1-S1/S2 Done, S3 Not Started (leakage hook absent); TU-E2-S1–S4 Done (5-stage pipeline live), S5 Not Started (RAGAS offline ARCH-ONLY); TU-E3 S1–S3 Done (params match ADR P-003 D-B1); TU-E4-S1 Done (bug open) + new bug task TU-E4-S1-T-BUG1 (style-registry naming exam/quiz vs exam-prep/quiz-me, AUDIT §3.6), S2/S3 Not Started; TU-E5 S1–S3 Done; TU-E6-S1 Done (bug open) + new bug tasks TU-E6-S1-T-BUG1 (model field hardcode, AUDIT §3.1) and TU-E6-S1-T-BUG2 (audit_ref non-UUID, AUDIT §3.3), S2 Done, S3 Built-not-aligned, S4 Not Started; TU-E7-S1 Done (bug open) cross-ref AP-E5 root cause + note task, S2–S4 Not Started; TU-E8-S2 Built-not-aligned (golden seed 5/N, no harness — #1 launch gap), S1/S3/S4 Not Started, S5 unchanged (AP-053 external). |
| v1.0.1 | 2026-06-05 | Build-governance engine | FLAG-B resolved (AG ruling): §0 banner updated; TU-E1-S1 AC updated (inline charter per §3.1 sufficient); TU-E1-S1 Dep cleared (TU-OPEN-001 closed). |
| v1.0 | 2026-06-04 | Build-governance engine | Initial draft — 8 epics, 34 stories, TU-E{n}-S{m} scheme; AP-053 launch gate relocated from summative capstone to tutor live-traffic path + api relay launch (AP-E5 / AP-E8-S4); synthetic-pre-DPA noted |
