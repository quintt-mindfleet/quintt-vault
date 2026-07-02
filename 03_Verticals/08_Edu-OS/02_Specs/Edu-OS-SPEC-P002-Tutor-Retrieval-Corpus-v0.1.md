---
title: "Edu OS — P1 Tutor / Retrieval / Corpus (SPEC-P002)"
type: vertical-kb
status: locked
version: v0.1.1
last_updated: 2026-07-02
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [masterpod]
related:
  - "[[Edu-OS-AI-RAG-Tutor-Architecture-v0.1]]"
  - "[[Edu-OS-SPEC-P001-Assessment-and-Remediation-v0.1]]"
  - "[[Edu-OS-Consolidated-Schema-and-ERD-v0.1]]"
  - "[[Edu-OS-Contract-Registry-v0.1]]"
  - "[[Edu-OS-Governance-Architecture-v0.1]]"
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]"
  - "[[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/02_Specs/Edu-OS-SPEC-P002-Tutor-Retrieval-Corpus-v0.1.md
tags: [edu-os, spec, p1, tutor, retrieval, corpus, rag, governance-first]
---

# Edu OS — P1 Tutor / Retrieval / Corpus (SPEC-P002)

> The governed Persona-1 Tutor service: retrieval, grounded reasoning, corpus boundary,
> abstention, citations, the section-scoped remediation invocation, and audit emit. The built
> Academy tutor (`academy-tutor`) is restated here tagged `BUILT`; never cross-referenced. It
> wires R11's concept-level remediation (AR-D3/AR-Q2) and executes the retrieval-calibration task
> R08 routed here. Does not own assessment/mastery (R11), DDL (R21/R23), or other personas.

## §1 — Scope & Placement
R12 governs the P1 Tutor: the C2 provider behaviour, C3 retrieval (Eyes), grounded reasoning
(Brain), the corpus boundary, abstention, citations, the section-scoped remediation invocation,
and the per-turn audit emit. It **inherits** comprehension-only (ADR-P001), the tutor Capability =
corpus boundary (ADR-P002 D3), the unified data/audit substrate (R21), the AI-plane architecture
(R08), and contracts C2/C3/C4/C5/C7/C11/C14/C17. It does **not** own: assessment/mastery model →
R11; schema/migration → R21/R23; persona reasoners P2–P5 → R16–R19; Orchestrator → R20.

## §2 — Service Composition (LCM, `BUILT`)
**Brain** — LiteLLM gateway → in-region Bedrock (strong/fast dual-model), model-swap seam; the
service never calls the model backend directly. **`FRESH`:** gateway guardrails (PII redaction +
jailbreak detection, R08 §4) given minors. **Eyes** — C3 direct pgvector HNSW + Postgres BM25
read under a scoped JWT. **Hands** — **audit-write only** (read-only v1 constraint); no tool
actions.

## §3 — Turn Pipeline (C2 provider — the 5-stage cycle)
`POST /v1/tutor/turn` runs one governed turn: **Draft** (assemble context — `history` last-3
summaries + retrieval request) → **Approve** (abstention gate: if fewer than `min_chunk_count`
clear `similarity_floor`, **abstain before any Brain call**) → **Execute & Monitor** (reason over
retrieved context only; cite every claim; real-time grounding check) → **Audit** (write the
immutable per-turn record **before** the response is surfaced — hard-stop on failure) → **Learn**
(offline RAGAS, §8). Response: `{decision: respond|abstain|error, answer?, citations?,
abstention_reason?, audit_ref, escalation_triggered}` (C2). `BUILT`.

## §4 — Retrieval (C3)
Hybrid HNSW cosine (dense) + Postgres BM25 (sparse) → **RRF** (k=60, equal weight); `top_k=8`,
`similarity_floor=0.70`, `min_chunk_count=2`; `agent_scope='tutor'` physical fail-closed gate +
tenant RLS; scoped JWT `retrieval-read-only`, TTL ≤5 min (G1). `BUILT`. **`FRESH` — section-scoped
mode:** an optional `section_ref` predicate added on top of the `agent_scope`/tenant filters,
invoked by the remediation flow (§6) to scope a re-teach to a single concept. Chunks already carry
`section_ref`/`section_heading` (section-anchored chunking), so this is a **filter, not a
re-index**. **Calibration task (R08 §13, executed here):** `similarity_floor=0.70` is a
calibration *hypothesis* — calibrate per nomic embedding-prefix (`search_query:` /
`search_document:`) against the golden set; **track abstention rate as a first-class metric.** A
cross-encoder reranker remains a flagged Phase-1.5 A/B option (R08); RRF-only ships Phase-1.

## §5 — Corpus Boundary
Two-Consumer Split (`BUILT`): the Tutor grounds on **canon only** via pgvector; the assessment
apparatus reads via a separate non-RAG direct path — never pgvector. Canon chunk shape
`{chapter_id, section_heading, source_path, section_ref, tenant_id, agent_scope:'tutor'}`;
allowlist fail-closed (INDEX iff `agent_scope=='tutor'`; exclude otherwise) at index-build; a
build MANIFEST and an ingest-time leakage-grep plus the query-time boundary check (dual gate,
both required). Section-anchored chunking (512 tok / 15% overlap / 768 ceiling) is what makes
§4's section-scoped mode possible. **`FRESH`:** P1's `agent_scope='tutor'` is one of the
per-persona corpus partitions (R08 §9); no cross-persona bleed.

## §6 — Section-Scoped Remediation Invocation (`FRESH` — wires R11)
Per R11 AR-D3: a failed concept triggers a **remediation cycle** = a Tutor invocation scoped to
that concept's `section_ref`. The Tutor re-teaches **only that concept** (§4 section-scoped
retrieval, corpus-bounded), and the student retakes only that concept's items (R11). The call
path: `api` invokes C2/C11 with a `section_ref` scope parameter; the Tutor retrieves
section-scoped, reasons, cites, and audits as any turn. Cycles are bounded by
`remediation_cycle_cap` (R11 AR-D4); on exhaustion the concept is `escalated` to the teacher
(C7). The fail → re-teach-concept → retake-concept loop is in scope (vault completeness); the
demo corpus/seed is not (separate project).

## §6a — Adaptive Comprehension Loop (`FRESH` — knowledge-driven)

The product-core teaching loop. Distinct from §6 (which is assessment-gate remediation, triggered by a failed assessment): §6a is the **in-lesson** loop that fires during teaching, at the Activity checkpoints of the lesson template (SPEC-P003). The Tutor teaches a concept grounded (§3/§7) → **probes** via the Activity comprehension-check → the student's response is a **state-of-knowledge signal** (ADR-P001 §5 PERMITTED — an assessment/mastery outcome, never a state-of-mind inference). If the concept is demonstrated, advance. If not (**score not met = the current teaching method was not efficient for this student**), the Tutor **switches teaching method** and re-teaches the **same certified content a different way** — a different `style_mode` (§9), tutor-selected on the gap. The switch changes **pedagogy only, never source**: every re-teach turn stays grounded, cited, and abstains on insufficient grounding exactly as any turn (§3/§7). The in-lesson loop is bounded by an **in-lesson re-teach cap (default 2, tunable per tenant plan)**; on exhaustion the concept is escalated to the teacher (C7), mirroring the AR-D4 assessment-gate escalation.

**Detection is strictly knowledge-driven — the moat-preserving line.** "Non-understanding" is detected ONLY from a demonstrated comprehension result (the probe/Activity outcome), NEVER from any behavioural, emotional, or psychological inference about the student. The Tutor has no signal of student state-of-mind and cannot acquire one: this is architecturally incapable of behavioural inference (ADR-P001 §5 PROHIBITED; the Permitted Comprehension-Signal Catalogue is a closed allow-list that structurally refuses any non-comprehension key). The adaptive loop consumes only the comprehension signals that already exist — it adds no new signal class.

## §7 — Reasoning, Citations & Pedagogy
The Brain reasons strictly over retrieved context — **no parametric-knowledge claims** — and
attributes every claim to `{chapter_id, section_heading, source_path}`; insufficient grounding
yields a well-formed abstention, never a guess. Intelligence line is **comprehension/operational
only** (Locked #2). Pedagogical stance (R08 §10): probe, withhold direct answers where
pedagogically correct, diagnose the failed concept, resist sycophancy; efficacy is measured by
aggregate concept-mastery, never engagement.

## §8 — Audit & Evaluation
Per-turn audit is written **before** the response (G2 hard-stop) to the unified substrate (R21 §7
/ C17): turn fields `{session_id, turn_id, query_hash, retrieved_chunk_ids, similarity_scores,
decision, abstention_reason}` + `actor` + hash-chain. Langfuse traces per turn. Offline **RAGAS CI
gate** — faithfulness ≥0.90 + context precision + context recall + answer relevance — pass/fail
(`BUILT`); **`FRESH`:** component-level eval (retrieval vs generation) + SafeRAG adversarial tests
in CI (R08 §8). Abstentions on out-of-scope/apparatus-seeking queries are **positive** eval
results.

## §9 — Style Modes & History
`style_mode ∈ standard|simple|exam-prep|eli5|conversational|quiz-me` (default `standard`); no
style applied on abstain. Modes are **student-selectable at any time** (the student may toggle
freely — agency preserved) **and tutor-selectable on an unmet probe** (§6a: the Tutor switches the
mode on a demonstrated comprehension gap, since an unmet probe means the current method was not
efficient). The tutor-triggered switch is an added layer on top of student selection, not a
replacement for it. `history` = last-3 prior-turn summaries only — raw text never stored.
`BUILT` (student-select) + `FRESH` (tutor-select-on-gap, §6a).

## §10 — Failure Modes
Audit-write failure → `decision: error` (hard-stop; `system_errors` + alert) — **not** an
abstention. Insufficient grounding → `decision: abstain` → C7 escalation emit (never leave a
student without a path to an answer). `BUILT`.

## §11 — BUILT vs FRESH map
| Element | BUILT | FRESH |
|---|---|---|
| LCM Brain/Eyes/Hands (read-only) | Yes | gateway guardrails |
| 5-stage turn pipeline, abstention, citations | Yes | — |
| HNSW+BM25→RRF, params, agent_scope gate, G1 JWT | Yes | section-scoped mode; floor/prefix calibration |
| Corpus boundary (dual gate, MANIFEST) | Yes | per-persona partition |
| Remediation invocation | — | section-scoped re-teach (wires R11) |
| Audit | turn-scoped | unified substrate + hash-chain |
| RAGAS gate | Yes | component-level + SafeRAG |

## §12 — Cross-References
Depends on: R08 (AI plane), R21 (chunks/audit schema), R10 (governance cycle), ADR-P001/P002,
C2/C3/C4/C5/C7/C11/C17, R11 (remediation trigger). Feeds: R11 (→living once AR-Q2 wired here),
R13 (learning experience), R30 (model infra).

## §13 — Open Flags
- `similarity_floor` / embedding-prefix calibration is an empirical task on the golden set (executed here; values pinned post-calibration).
- Finer-than-section concept granularity (sub-section) → Phase-2 (R11 AR-Q4).
- Cross-encoder reranker → Phase-1.5 A/B on RAGAS context-precision (R08).

## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v0.1.1 | 2026-07-02 | **Adaptive comprehension loop (patch-bump, S-50 coordinated batch).** Added §6a — the in-lesson, knowledge-driven adaptive teaching loop (product core): teach → probe at Activity checkpoints → state-of-knowledge signal (ADR-P001 §5 permitted) → on unmet probe, tutor switches teaching method (a different §9 style_mode) and re-teaches the same certified content differently → re-probe → in-lesson cap 2 (tunable) → escalate to teacher (mirrors AR-D4). Pedagogy-only switch; grounding/citation/abstention preserved every turn. Detection strictly knowledge-driven, architecturally incapable of behavioural/emotional inference (the moat-preserving line). §9 updated: style modes are student-selectable AND tutor-selectable-on-unmet-probe (student agency retained; tutor-switch is an added layer). Distinct from §6 assessment-gate remediation. Conforms to ADR-P001, the R02 v0.1.1 product model, and SPEC-P001 v0.3.3. | Founder (AG) — with Chief Product Architect |
| v0.1 | 2026-06-20 | Initial P1 Tutor/Retrieval/Corpus spec. BUILT governed-tutor restated (LCM read-only Hands; 5-stage C2 turn pipeline; HNSW+BM25→RRF retrieval with locked params, agent_scope gate, G1 scoped JWT; Two-Consumer corpus boundary with dual gate + MANIFEST; style modes; failure modes). FRESH: gateway guardrails; section-scoped retrieval mode + the section-scoped remediation invocation wiring R11 AR-D3/AR-Q2; similarity_floor/embedding-prefix calibration task; per-persona corpus partition; unified hash-chained audit; component-level + SafeRAG eval. Resolves the parked decision spine (audit/drift/synthetic resolved upstream). | Founder (AG) — drafted with Chief Product Architect |
