---
title: "Academy Platform — Tutor Spec (SPEC-TU-001)"
doc_type: Specification
id: SPEC-TU-001
status: Specified
version: v1.0
date: 2026-06-03
owner: "Quintuple Technology Private Limited"
decision_maker: "Founder (AG) — sole approver"
agent_scope: internal-exclude
governs: "academy-tutor repo: C2 provider, C3 reader, C4 co-emitter, C7 emitter — the governed Tutor service"
related:
  - "[[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]"
  - "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]"
  - "[[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]]"
  - "[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0-superseded-2026-11-23]]"
  - "[[Academy-Platform-Tutor-Architecture-v1.0]]"
  - "[[Academy-Platform-Contract-Registry-v1.0]]"
  - "[[Academy-Platform-API-Backend-Spec-v1.0]]"
  - "[[Academy-Platform-Assessment-Engine-v1.0]]"
  - "[[Vertical-Core-Docs-Linkage-Registry-v1.0]]"
---

> **Programme link (2026-10-30).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 30 October 2026 — hosting, region, DNS, palette, sequence — sits in `02_Functions/03_Engineering-and-Technology/`:
> [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] · [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] · [[AI-Governance-Experience-v1.0]] · [[academy-platform-completion-tracker]] · [[Build-Packets-Index-v1.0]] · [[Vertical-Core-Docs-Linkage-Registry-v1.0]]
> Where this document and those disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.** The join is maintained in [[Vertical-Core-Docs-Linkage-Registry-v1.0]], which records every divergence explicitly rather than editing this document's frozen decisions.

# Academy Platform — Tutor Spec (SPEC-TU-001)
## 1. Purpose & Scope
`academy-tutor` is the governed Tutor service. This spec owns: C2 provider behaviour
(POST /v1/tutor/turn), C3 retrieval invocation (Eyes → pgvector), C4 per-turn audit
co-emit (hard-stop write), C7 escalation emit (fire-and-forget on abstain).

Does not own — forward-reference only:
- Retrieval pipeline internals → [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]] (locked)
- Inference / model selection → [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]
- Vector store → [[Academy-Platform-ADR-P002-Vector-Store-v1.0]]
- Corpus membership / ingest / chunking → [[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0-superseded-2026-11-23]] + [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]]
- Assessment → [[Academy-Platform-Assessment-Engine-v1.0]]
- Escalation state / SLA / routing / resolution → [[Academy-Platform-API-Backend-Spec-v1.0]] §4

This spec formalises [[Academy-Platform-Tutor-Architecture-v1.0]] into provider
behaviour; it does not restate architecture rationale.
## 2. Service Composition (LCM)
**Brain** — LiteLLM gateway → Bedrock: Claude 3.5 Sonnet (complex turns), Haiku
(cost-optimised turns), per [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]].
The application MUST NOT call Bedrock directly; all inference routes through LiteLLM.

**Eyes** — C3: direct pgvector + HNSW read of the academy-platform DB, per
[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]; retrieval parameters per
[[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]].

**Hands** — audit-write only (v1 constraint). No tool actions; no external writes
beyond the C4 audit record and the C7 escalation emit.

The 5-stage per-turn Governance Cycle is the internal runtime (see §3). It is NOT
a contract surface.
## 3. C2 Provider Behaviour — POST /v1/tutor/turn
**Receipt & validation.** Mandatory fields: `session_id` (UUID; must resolve to a
live session owned by the caller's tenant); `tenant_id` (gateway-bound — never
trusted from the body; taken from the scoped JWT claim, §4); `query` (non-empty,
length-bounded); `style_mode` (enum, §5, default `standard`); `history` (≤3
prior-turn summaries, §6). Invalid input → `decision: error` (ErrorEnvelope, C8).

**Turn pipeline — Governance Cycle mapping:**

1. **Draft** — Receive query; form the retrieval request.
2. **Approve (abstention gate)** — Invoke C3 (§4). After RRF fusion, if fewer than
   `min_chunk_count = 2` chunks clear `similarity_floor = 0.70` → abstain before
   any generation (`decision: abstain`, reason per §9). No Brain call on abstain.
3. **Execute & Monitor** — Generate via Brain grounded strictly in retrieved chunks;
   attribute every claim to a source chunk (C8 citations); real-time grounding check
   (AGF Rule 5).
4. **Audit** — Write the immutable per-turn log (§7) in academy-tutor's own committed
   transaction before the response is surfaced; hard-stop on failure (§9).
5. **Learn** — Offline only; RAGAS CI gate (§10), not a per-turn runtime stage.

**Response assembly:** `{ decision, answer?, citations?, abstention_reason?,
audit_ref (turn_id), escalation_triggered }` per C2.
## 4. G1 JWT Consumption + C3 Invocation
`academy-tutor` receives the scoped JWT minted by `academy-api` (TTL 5 min; scope
`retrieval-read-only`; claims `tenant_id` + `auth.uid()`). It passes the JWT as the
Supabase auth header on the direct pgvector read — no service-role bypass. RLS
enforces tenant isolation transparently via `auth.uid()`.

**C3 query parameters (locked, [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]]):**
- Hybrid HNSW cosine (dense) + Postgres BM25 FTS (sparse) → RRF fusion (k = 60,
  equal weight — P-003 D-B2)
- `top_k = 8` / path · `similarity_floor = 0.70` · `min_chunk_count = 2` (P-003 D-B1)
- Hard filter: `agent_scope = 'tutor'` (physical exclusion at index-build,
  fail-closed) + tenant RLS
- Returns `{ chapter_id, section_heading, source_path, tenant_id, content, score }`
- No reranking in Phase-1 (P-003 D-B3)

Chunking is an ingest concern ([[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0-superseded-2026-11-23]]
+ P-003); the Tutor consumes the index, it does not chunk.
## 5. Style Modes — TU-D1 (Prompt-Layer Only)
Retrieval, citation, faithfulness, and abstention are identical across all modes;
only the prompt framing differs. Default: `standard`.

| Mode | Changes (prompt only) | Class |
|---|---|---|
| `standard` | Balanced explanation, full reasoning chain, inline citations | voice/level |
| `simple` | Plain language, shorter sentences, jargon reduced or defined, light analogy; first-exposure | voice/level |
| `exam-prep` | Condensed; definitions + key points + "what to remember" framing; revision | voice/level |
| `eli5` | Analogy-first, everyday framing, minimal jargon; maximally accessible — without distorting any governed claim | voice/level |
| `conversational` | Warm, low-formality, relatable register, code-switch-friendly; engagement-forward | voice/level |
| `quiz-me` | Socratic — poses checking questions and guides rather than only explaining; still grounded, cited, abstention-bound | interaction |

**Guardrail (governance-first):** no mode may drop a citation, omit a required
abstention, or soften a governed claim into falsehood. Faithfulness ≥ 0.90 is gated
per mode on the golden set (§10); a mode that fails does not ship.

`quiz-me` changes response behaviour, not just voice — implement as a distinct prompt
pattern, not a tone preset, but it inherits every governance constraint.
## 6. History Construction — TU-D2
At turn close, construct a compact summary from the Tutor's own output (never the
student's raw input): `{ short canon-topic label · cited section_headings · decision }`.
Built extractively Phase-1 (no extra LLM call); may upgrade to a Haiku-generated
summary if continuity proves thin.

The last 3 such summaries form `history` on the next turn. Raw query persists only
as `query_hash` (C4 / DPDPA); raw answer text is not retained beyond the summary.
This preserves conversational continuity while remaining DPDPA-clean (no student PII
in history).
## 7. C4 Audit Write — Hard-Stop (G2)
Per-turn immutable log (Tutor-Arch §6 / P-001 observability):

| Field | Description |
|---|---|
| `turn_id` | UUID; monotonic within session; immutable |
| `tenant_id` | Bound from scoped JWT |
| `student_id` | `auth.uid()` from scoped JWT |
| `query_hash` | SHA-256 of raw query — raw query NOT stored (DPDPA) |
| `retrieved_chunk_ids` | From C3 retrieval |
| `retrieved_text` | Content of retrieved chunks |
| `model_version` | Bedrock ARN used |
| `answer` | Tutor response text |
| `citations` | Citation[] per C8 |
| `style_mode` | Enum from request |
| `decision` | respond \| abstain \| error |
| `abstention_reason` | no_chunks \| low_score \| scope_out \| null |
| `latency_ms` | End-to-end latency |
| `token_cost` | Token usage |
| `timestamp` | ISO-8601 UTC; write time; immutable |

Written in `academy-tutor`'s own committed transaction (G2 Opt A) before the response
surfaces. This is the Tutor's side of the C4 co-emit; `academy-api` writes its
request-side audit per [[Academy-Platform-API-Backend-Spec-v1.0]] G2.

**Write failure → §9 hard-stop:** no response surfaced, `system_errors` record
written, Founder alert triggered.
## 8. C7 Escalation Emit — TU-D3
On abstain, POST the C7 envelope `{ session_id, turn_id, abstention_reason,
query_hash, timestamp }` to `academy-api`'s internal escalation endpoint.

**Fire-and-forget with bounded retry:** the student's abstention response is never
blocked on the emit. On emit failure → `system_errors` log + bounded retry; never
fail the turn. `escalation_triggered` in the C2 response reflects whether emit was
attempted.

State, SLA, routing, and resolution are `academy-api`'s concern
([[Academy-Platform-API-Backend-Spec-v1.0]] §4).
## 9. Decision: error vs abstain — TU-D4
**`abstain`** — a governance outcome, system working correctly. Conditions: `no_chunks`
(retrieval returned fewer than `min_chunk_count` chunks above `similarity_floor`);
`low_score` (chunks returned but scores too low after RRF); `scope_out` (query outside
corpus scope). Apparatus-seeking queries are physically excluded from C3 at index-build,
so they surface as `no_chunks` and are reported as `scope_out`. `abstention_reason` is
populated; valid, surfaced outcome; emits C7 (§8).

**`error`** — a system failure: retrieval timeout / unavailable, embedding service
down, Brain / LiteLLM failure. Returns ErrorEnvelope (C8).

**`audit_fail` → `decision: error` (hard-stop, AGF Rule 1):** audit-write failure is
not an abstention; no response is surfaced, a `system_errors` record is written, and
a Founder alert is triggered. This reconciles the prior C2 schema (which had listed
`audit_fail` under `abstention_reason`); audit failure is an error-class outcome, not
a governance abstention (coupled edit B: C2 in [[Academy-Platform-Contract-Registry-v1.0]]).
## 10. RAGAS CI Gate — P-003 D-C1
4 dimensions, all `≥`, on the golden Q&A set (AP-045):

| Dimension | Threshold |
|---|---|
| Faithfulness | ≥ 0.90 |
| Answer relevancy | ≥ 0.85 |
| Context precision | ≥ 0.80 |
| Context recall | ≥ 0.80 |

Gate on every build before deploy; failure blocks release. The golden set covers all
curriculum modules, abstention cases (out-of-scope + apparatus-seeking queries must
abstain — a correct abstention is a pass), and faithfulness per style_mode (all six
§5 modes must independently clear the faithfulness threshold).
## 11. Failure Taxonomy
Reference [[Academy-Platform-Tutor-Architecture-v1.0]]'s four failure modes —
Hallucination, Apparatus Leakage, Injection-to-Exfiltrate, Persona Drift — and their
architecture-first mitigations. No restatement here.
## 12. Forward Refs / Open
- [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]] — retrieval parameters locked;
  RAGAS-tunable post-launch.
- Persona CHARTER — Founder ruling pending.
- Golden Q&A set (AP-045) — to-author; now scoped to validate all six style modes
  for faithfulness (§5 / §10).
## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-06-03 | Specified. academy-tutor provider behaviour: C2 turn pipeline + abstention gate; G1 JWT C3 invocation against P-003 locked params; six style_modes (TU-D1, prompt-layer, per-mode faithfulness gate); output-derived DPDPA-clean history (TU-D2); C4 hard-stop audit (G2); C7 fire-and-forget emit (TU-D3); error/abstain boundary + audit_fail→error (TU-D4); RAGAS build-gate (P-003 D-C1). Founder-ruled. | Anand Ganesan (Founder & MD) |
