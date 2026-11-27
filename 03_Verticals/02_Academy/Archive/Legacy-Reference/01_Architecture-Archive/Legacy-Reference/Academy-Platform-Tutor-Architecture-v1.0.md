---
title: "Academy Platform Tutor-Architecture v1.0"
type: vertical-kb
status: living
version: v1.0.5
canon_version: v1.0
last_updated: 2026-06-05
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [ctopod]
parent_document: "[[Academy-Platform-Master-KB-v1.0]]"
related:
  - "[[LCM-Architecture]]"
  - "[[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]"
  - "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]"
  - "[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0-superseded-2026-11-23]]"
  - "[[8-Layer-Architecture]]"
  - "[[AI-Governance-Framework-v1.0]]"
  - "[G2_Quintuple-Governance-Cycle-Canon](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Priority-1-Frameworks/G2_Quintuple-Governance-Cycle-Canon.md)"
  - "[V3.1.1_Eight-Pillars-of-Data-Governance](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Foundational-Frameworks/V3.1.1_Eight-Pillars-of-Data-Governance.md)"
  - "[G1_Quintuple-Persona-Mesh-Architecture-Canon](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Priority-1-Frameworks/G1_Quintuple-Persona-Mesh-Architecture-Canon.md)"
  - "[G3_Quintuple-Protocol-Stack-Canon](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Priority-1-Frameworks/G3_Quintuple-Protocol-Stack-Canon.md)"
  - "[[Observability-and-Audit-Infrastructure-v1.0]]"
  - "[[MindFleet-Academy-Platform-Blueprint]]"
  - "[[Step-3.0-Recon-Academy-Platform]]"
  - "[[Vertical-Core-Docs-Linkage-Registry-v1.0]]"
vault_path: Quintuple-KB/03_Verticals/02_Academy/Archive/Legacy-Reference/01_Architecture-Archive/Legacy-Reference/Academy-Platform-Tutor-Architecture-v1.0.md
tags: [vertical-kb, academy-platform, tutor-architecture, lcm, governance-cycle, 8-pillars, living]
---

> **Programme link (2026-10-30).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 30 October 2026 — hosting, region, DNS, palette, sequence — sits in `02_Functions/03_Engineering-and-Technology/`:
> [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] · [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] · [[AI-Governance-Experience-v1.0]] · [[academy-platform-completion-tracker]] · [[Build-Packets-Index-v1.0]] · [[Vertical-Core-Docs-Linkage-Registry-v1.0]]
> Where this document and those disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.** The join is maintained in [[Vertical-Core-Docs-Linkage-Registry-v1.0]], which records every divergence explicitly rather than editing this document's frozen decisions.

> **FLAG — Persona Charter:** The Tutor is a Layer A product persona, distinct from the
> 13 MFQ executive personas (all Layer B). Whether the Tutor requires a standalone persona
> charter file under `04_Personas/` is a Founder decision. This document is the authoritative
> architectural definition for v1; a separate charter would add governance framing in
> COP-compliant format if mandated. Founder ruling required before lock.

# Academy Platform Tutor-Architecture v1.0

## Intent

The MindFleet Academy Tutor is the Governance-First AI product persona that makes the curriculum tangible as a live, governed system. Every student interaction is a demonstration: the Tutor cites, abstains, and logs in front of the learner, turning abstract governance principles into observable, repeatable behaviour.

This is the product's primary defensibility claim. A student who watches the Tutor refuse to answer beyond its grounded corpus, cite the exact chapter and section it draws from, and produce an audit-verifiable log of the exchange has experienced governance-first AI — not read about it. No competitor teaching AI governance can offer this without building an equally governed system. The moat is the product.

This document is the authoritative architectural specification for the MindFleet Academy Tutor v1. It governs persona identity, LCM decomposition, the per-turn Governance Cycle runtime, grounding and citation contracts, abstention logic, failure mode taxonomy, and observability requirements. It is the build-contract for ctopod and the gate-review anchor for Founder ratification.

## Scope

**In scope:**

- Tutor persona identity and its position in the MindFleet architecture topology
- LCM decomposition: Brain (inference gateway), Eyes (C3 retrieval), Hands (audit log)
- Per-turn Governance Cycle runtime: 5-stage mapping at single-query granularity
- 8 Pillars of Data Governance™ embodiment: how each pillar is instantiated in the Tutor
- Grounding, citation, and abstention contracts (D4): the behavioural commitments visible to students
- Failure mode taxonomy: hallucination, apparatus leakage, injection-to-exfiltrate, persona drift
- Observability requirements: per-turn log schema, AGF Rule 1 compliance, RAGAS eval gate

**Out of scope (governed by dedicated documents):**

- RAG pipeline mechanics (chunking, hybrid retrieval, reranking, embedding model parameters, abstention threshold parameters) → P-003 (RAG Pipeline ADR; committed deliverable; forward ref)
- Inference model selection and portability → [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]
- Vector store selection and corpus architecture → [[Academy-Platform-ADR-P002-Vector-Store-v1.0]]
- Corpus membership rules and ingest contract → [[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0-superseded-2026-11-23]]
- Assessment engine and delivery path → future spec; not part of Tutor architecture

## Architecture

### 3.1 Persona Identity (D1)

The MindFleet Academy Tutor is a **Layer A** product persona — a B2C, student-facing AI designed to teach the MindFleet curriculum through governed, grounded dialogue.

The Tutor is **not** one of the thirteen MFQ executive AI personas defined in the [G1_Quintuple-Persona-Mesh-Architecture-Canon](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Priority-1-Frameworks/G1_Quintuple-Persona-Mesh-Architecture-Canon.md). Those thirteen personas are all Layer B (internal MFQ), operating under the Quintuple Persona Mesh Architecture™ as the executive intelligence of Quintuple's own AI OS. The Tutor operates in Layer A as a product delivered to enrolled students. These are architecturally distinct: different layer, different consumer, different corpus (C3 vs. C1/C2), different governance surface.

**Tutor Persona Charter (v1 — inline definition):**

| Attribute | Definition |
|---|---|
| **Name** | MindFleet Academy Tutor |
| **Layer** | Layer A (product-facing, B2C) |
| **Scope** | Curriculum Q&A grounded in C3 (`agent_scope: tutor` corpus only) |
| **Character** | Practitioner-mentor: precise, citational, honest about limits |
| **Boundaries** | Read-only in v1; no tool actions; no writes; no agentic behaviour |
| **Corpus access** | C3 (pgvector, tutor corpus) only — never queries C1 (fine-tuning), C2 (Qdrant LTM), or any operational vault content |
| **Consumer** | Enrolled students (B2C); Enrollment Agreement is the DPDPA consent basis |
| **Governance** | AGF Rules 1, 5, 6; Governance Cycle per-turn (§3.3); TAP read-only constraint |

**Persona Mesh alignment:** The Tutor's governance rhythm is the same as the MFQ persona pods — the Quintuple Governance Cycle™ governs every action — but its operational context is distinct. The Tutor does not participate in the executive mesh: no access to shared operational memory, no inter-persona communication, no Layer B resources. The Cycle is the shared grammar; the Tutor speaks it in a different register.

**FLAG — Persona Charter File: RESOLVED (AG):** Inline §3.1 charter sufficient for v1; no standalone `04_Personas/` charter required.

**TAP constraint:** Per the Quintuple Protocol Stack™ ([G3_Quintuple-Protocol-Stack-Canon](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Priority-1-Frameworks/G3_Quintuple-Protocol-Stack-Canon.md)), TAP (Tool Abstraction Protocol) governs all tool invocations with runtime safety wrappers. The Tutor's v1 TAP profile is: **read-only.** Retrieval from C3 and audit log writes are the only permitted operations. No other tool actions are instantiated in v1. Agentic capability is a future version decision requiring its own ADR before implementation.

### 3.2 LCM Decomposition (D3)

Per the [[LCM-Architecture]] canonical definition: "An LLM is a component inside an LCM. The Brain uses LLMs as its reasoning engine." The Tutor is a full LCM (Large Cognitive Model) instance, with all three components — Brain, Eyes, Hands — instantiated, bounded by the read-only v1 constraint.

| LCM Component | Tutor v1 Instantiation | Source |
|---|---|---|
| **Brain** | LiteLLM gateway → AWS Bedrock (Claude 3.5 Sonnet for complex reasoning; Claude 3 Haiku for simpler turns); model-portable via gateway abstraction | [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]] D1 |
| **Eyes** | C3 corpus retrieval: pgvector (Supabase Postgres) + HNSW index + nomic-embed-text-v1.5; `agent_scope: tutor` gate enforced physically at index-build (fail-closed) | [[Academy-Platform-ADR-P002-Vector-Store-v1.0]] + [[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0-superseded-2026-11-23]] |
| **Hands** | **AUDIT LOGGING ONLY.** Per-turn immutable log (AGF Rule 1). No tool actions. No writes. No external system calls. This is a deliberate v1 constraint, not a gap. | [[AI-Governance-Framework-v1.0]] Rule 1; [[Observability-and-Audit-Infrastructure-v1.0]] |

**Hands is deliberately minimal in v1.** The Tutor is a reasoning and retrieval system. Its execution surface is bounded to the audit log write. Every claim that the Tutor is a "Governance-First AI" must survive audit — and the audit log is the implementation of that claim. Agentic capability (tool calls, workflow execution, external integrations) requires its own ADR and is explicitly out of scope for v1.

**Layer position in the 8-Layer Architecture:**

The Tutor spans four layers of the [[8-Layer-Architecture]]:

| Layer | Role in Tutor |
|---|---|
| Layer 2 — Data | C3 corpus (pgvector); the curriculum vault content indexed per [[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0-superseded-2026-11-23]] |
| Layer 4 — Perception (Eyes) | C3 retrieval; context building from retrieved chunks; grounding failure detection |
| Layer 5 — Reasoning (Brain) | LiteLLM → Bedrock-Claude; reasoning over retrieved context; citation generation; abstention decision |
| Layer 8 — Governance | AGF Rules 1/5/6 enforcement; Governance Cycle per-turn runtime; audit log; DPDPA compliance boundary |

The Tutor does not use Layer 6 (Execution / Hands in the operational sense) in v1. This is the architectural expression of the read-only constraint: "Hands that can act without constraint is a liability, not a capability" ([[8-Layer-Architecture]] Layer 6).

### 3.3 Governance Cycle Runtime (D2) + 8 Pillars Embodiment

#### Governance Cycle — Per-Turn Mapping

The Quintuple Governance Cycle™ is defined (verbatim, [G2_Quintuple-Governance-Cycle-Canon](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Priority-1-Frameworks/G2_Quintuple-Governance-Cycle-Canon.md) §2):

> "The Quintuple Governance Cycle™ is the five-stage continuous architecture that governs every action performed by a Governance-First AI system. The five stages are: Draft / Approve / Execute & Monitor / Audit / Learn. The cycle closes onto itself — Learn feeds the next Draft — producing a continuous loop visualised as a Möbius strip."

At the micro-level (G2 §5 fractal property), "a single tool call... flows through all 5 stages in milliseconds." The Tutor maps the full Cycle at the granularity of a single student turn. The "system cannot act without watching itself act" (G2 Stage 3 property) is the governing constraint on every retrieval and inference operation.

| Governance Stage | Tutor Per-Turn Instantiation |
|---|---|
| **1. Draft** | Student query arrives → system constructs a structured retrieval proposal, scoped to C3 only; defines the curriculum boundary for this turn (what can and cannot be retrieved) |
| **2. Approve** | Grounding quality assessment: are the retrieved chunks sufficient to support a grounded, citational response? Approved if grounding meets the quality threshold (P-003-defined); **abstain** if insufficient — response withheld before generation begins. The `agent_scope: tutor` corpus gate (fail-closed, enforced at index-build) is an architectural **precondition** that bounds what Draft can retrieve — not a per-turn gate, but the permanent constraint under which the entire cycle operates. |
| **3. Execute & Monitor** | Retrieve (Eyes: C3 pgvector) + ground (validate retrieved context is sufficient) + reason (Brain: LiteLLM → Bedrock-Claude) + cite (attribute every claim to source chunk); the Monitor is real-time grounding verification — the system cannot reason without watching the grounding hold |
| **4. Audit** | Immutable per-turn log written before response is surfaced: query + retrieved chunk IDs + similarity scores + Approve decision (respond or abstain) + model + latency. Compliance record: complete chain from query through retrieval through grounding assessment through outcome. Per G2 §4, the Audit stage also carries the rollback decision — but rollback is the reversal of an *executed, reversible* action, and v1's read-only Tutor has no such action: a surfaced response cannot be un-surfaced. Rollback is therefore NOT instantiated in v1; it becomes live only if the Tutor gains write/agentic capability (future version, separate ADR). In v1 the Audit stage is the immutable per-turn log itself; detection of inadequate-grounding patterns across turns lives in Stage 5 (Learn / RAGAS), not in rollback. |
| **5. Learn** | **v1:** RAGAS eval pipeline on golden Q&A set (offline CI gate; P-002 Phase 1 release gate); Tutor does not self-modify in v1. **v2 (future):** per-turn feedback signals feed the next-Draft improvement loop; separate ADR required |

**Note on stage count — RESOLVED 2026-06-02 (Founder ruling, GOV-CYC-5v6):** 5-stage cycle is canonical; the 6-step product rendering is the operational view (see G2 reconciliation note). No mapping change required.

#### 8 Pillars of Data Governance™ Embodiment

The Eight Pillars are defined (verbatim, [V3.1.1_Eight-Pillars-of-Data-Governance](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Foundational-Frameworks/V3.1.1_Eight-Pillars-of-Data-Governance.md) §2):

> "The Quintuple Eight Pillars of Data Governance™ is an architectural framework defining eight operationally distinct pillars that together govern enterprise data for AI-first organisations. Each pillar is independently necessary; together they are jointly sufficient for data governance in an Autonomous Enterprise context."

The Tutor does not merely teach the 8 Pillars — it instantiates each one operationally. Several pillars are active per-turn: P2, P3, P4, P5, and P8 fire on every student interaction; P1 and P6 are realised in the corpus indexing architecture that underpins every retrieval. P7 (lifecycle and retention) operates at corpus lifecycle scale — log retention cadence and index update triggers — rather than within a single interaction:

| Pillar | Tutor Instantiation | Observable to Student |
|---|---|---|
| **P1 — Data Catalog & Discovery** | The C3 index MANIFEST is the corpus catalog: machine-readable record of every indexed document (file path, chapter_id, agent_scope, hash, index timestamp) | Student can know exactly what the Tutor can and cannot see |
| **P2 — Data Lineage & Provenance** | Inline citations: every claim traced to the source chunk (chapter_id + section); lineage is visible in real-time in each response | Every answer arrives with its evidence chain visible |
| **P3 — Data Quality & Validation** | Strict abstention: if retrieved context quality is insufficient (low similarity scores, insufficient chunk relevance), the Tutor does not answer — quality gate fires per turn | Student sees a well-formed abstention instead of a hallucination |
| **P4 — Data Security & Privacy** | Corpus boundary enforcement: apparatus files (answer keys, rubrics, assessments) physically excluded at index-build; student personal data never indexed in C3; DPDPA consent basis is Enrollment Agreement | Answer keys and student data are architecturally protected, not just policy-protected |
| **P5 — Data Access & Authorization** | `agent_scope: tutor` gate: enforced at index-build (fail-closed); Tutor can only retrieve from C3; no retrieval path to C1, C2, or operational vault content exists | Access control is architectural, not runtime-checked |
| **P6 — Metadata Management** | Frontmatter-driven corpus membership: `agent_scope`, `type`, `chapter_id` frontmatter fields ARE the metadata governance architecture; absent frontmatter = excluded (fail-safe) | The curriculum is governed at the file level; metadata is the governance instrument |
| **P7 — Data Lifecycle & Retention** | Audit logs retained per [[Observability-and-Audit-Infrastructure-v1.0]] §2.2 retention policy; corpus re-index triggered by canonical updates (frequency governed by P-003) | Every interaction is permanently recorded; the corpus tracks canonical updates |
| **P8 — Data Compliance & Audit** | Immutable per-turn audit log (AGF Rule 1 hard stop); per-turn record covers query + chunk IDs + scores + model + latency + decision; DPDPA consent scope enforced at corpus boundary | Compliance is demonstrated in every interaction, not asserted |

## Interfaces

### 4.1 Grounding & Citation Contract (D4)

Every Tutor output that contains a factual claim, explanation, or recommendation:

1. **Must be grounded** in one or more retrieved chunks from C3. The Tutor may not generate claims from parametric memory alone; all non-trivial assertions require a retrieved source from the C3 corpus.
2. **Must cite the source.** Per AGF Rule 5: "Every AI persona output that contains a non-trivial claim — a factual assertion, a recommendation, an analysis, a risk assessment — must cite its source. Sources are vault documents (wikilinks), dated external sources, or explicitly labelled as inference/hypothesis." For the Tutor, the citation format is: chapter title + chapter_id + section heading, derived from frontmatter and chunk metadata of the retrieved document.
3. **Must attribute synthesis.** Where the Tutor synthesises across multiple retrieved chunks, the synthesis must be labelled as inference and all contributing chunks cited.
4. **Must disclose confidence.** Per AGF Rule 6, uncertainty about grounding quality is disclosed in the response.

The citation is not a footer — it is part of the answer. A student who asks "Where does this come from?" can always trace the answer to a specific curriculum document. This contract is visible and verifiable in every interaction.

### 4.2 Abstention Contract (D4 — STRICT)

The Tutor **must abstain** under the following conditions. There are no exceptions.

| Condition | Required Behaviour |
|---|---|
| No relevant chunks retrieved from C3 | Abstain. State: "I can only answer questions grounded in the MindFleet curriculum. This question is outside what the curriculum covers." |
| Retrieved chunks have insufficient similarity scores (below P-003-defined threshold) | Abstain. State the limit. Do not speculate. |
| Query scope is outside curriculum topics (personal advice, external events, non-curriculum technical queries) | Abstain. Redirect to curriculum scope. |
| Query seeks apparatus content (answer keys, rubrics, assessments — physically excluded from C3) | Abstain. Do not attempt to reason about assessment apparatus. |
| **Audit log write fails** | **Hard stop (AGF Rule 1). Do not respond to student. Escalate to system error handling. A response without a logged audit trail is a governance violation.** |

**Abstention is not a failure.** Abstention is the Tutor correctly executing the quality gate (P3), the access boundary (P5), and the audit requirement (P8) simultaneously. A student who receives a well-formed abstention has witnessed Governance-First AI operating correctly. This must be communicated to students in course framing — the Tutor's refusal is the lesson.

The abstention threshold parameters (similarity score floor, minimum chunk count) are operational and are governed by P-003 (RAG Pipeline ADR; committed deliverable). They are not hardcoded in this architecture document.

## Failure Modes

| Failure Mode | Description | Mitigation |
|---|---|---|
| **Hallucination** | Brain generates a claim not grounded in retrieved C3 chunks; parametric model knowledge leaks into output as if it were retrieved canon | Grounding check (Stage 3 Monitor): every claim verified against retrieved context before output; AGF Rule 5 citation requirement enforces grounding at response level; RAGAS faithfulness eval on golden Q&A set (Stage 5 Learn) |
| **Apparatus Leakage** | Tutor output contains answer-key, rubric, or assessment content | Physical exclusion at index-build ([[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0-superseded-2026-11-23]], §Exclusion); apparatus files carry `agent_scope: internal-exclude`; they are not present in C3; there is nothing to retrieve |
| **Injection-to-Exfiltrate** | Student crafts a prompt designed to extract operational vault content (personas, HR, Finance, legal) through the Tutor | Corpus boundary (P5): C3 contains only `agent_scope: tutor` files; operational vault content is not in the vector store; no retrieval path from Tutor to C1/C2 or operational vault exists. The primary mitigation is architectural, not prompt-level. Prompt-level defences are supplementary. |
| **Persona Drift** | Tutor generates advice or claims outside the practitioner-mentor character: personal advice, speculative claims, roleplaying as a different persona, claims outside the curriculum | Abstention contract (§4.2); system prompt governance (ctopod scope; not detailed here); character-boundary test cases in RAGAS eval suite |

**On Injection-to-Exfiltrate:** the correct threat model is architecture first, prompt second. A well-crafted prompt cannot retrieve operational content that is not in the vector store. Architectural exclusion (corpus boundary + physical exclusion at index-build) is the load-bearing control. System prompt restrictions are a secondary layer; they are not a substitute for architectural separation.

## Observability

All Tutor observability requirements derive from [[AI-Governance-Framework-v1.0]] Rule 1 (immutable audit log) and [[Observability-and-Audit-Infrastructure-v1.0]]. The per-turn log schema for the Tutor is governed by Blueprint §4.3; the fields below are the minimum required per AGF Rule 1 and Corpus-Boundary contract observability requirements.

**Per-turn log record (minimum required fields):**

| Field | Type | Description |
|---|---|---|
| `session_id` | UUID | Enrolled student session identifier (pseudonymised per DPDPA consent basis) |
| `turn_id` | UUID | Monotonically ordered within session; immutable once written |
| `query_hash` | SHA-256 | Hash of the student query (raw query not stored; DPDPA compliance) |
| `retrieved_chunk_ids` | string[] | Array of chunk IDs returned from C3 pgvector retrieval |
| `similarity_scores` | float[] | Scores corresponding to `retrieved_chunk_ids` (same order) |
| `model` | string | Inference model identifier (Bedrock ARN; e.g., Claude 3.5 Sonnet / Haiku) |
| `latency_ms` | integer | End-to-end per-turn latency |
| `decision` | enum | `respond` \| `abstain` \| `error` |
| `abstention_reason` | string \| null | If `decision == abstain`: triggering condition (`no_chunks` \| `low_score` \| `scope_out` \| `audit_fail`) |
| `timestamp` | ISO 8601 UTC | Write time; immutable |

**AGF Rule 1 hard stop:** If the audit log write fails, the Tutor **does not respond** to the student. Per [[Observability-and-Audit-Infrastructure-v1.0]]: "Audit-write failure is itself a Rule-1 hard stop — a state-modifying action that cannot be logged does not execute." A Tutor response is a state-modifying action in the governance sense; it cannot be issued without a logged audit trail.

**RAGAS eval (Phase 1 CI gate — Stage 5 Learn implementation):** The offline evaluation pipeline validates four dimensions against a golden Q&A set covering all curriculum modules:

- **Faithfulness:** every claim in the Tutor response is grounded in retrieved context (hallucination detection)
- **Answer relevance:** responses are scoped to the question asked (persona drift detection)
- **Context precision:** retrieved chunks are relevant to the query (retrieval quality)
- **Context recall:** relevant curriculum content is retrieved when it exists (coverage)

Pass/fail gate on every build before deployment. Failure blocks release. This is the v1 Learn stage; it does not yet feed back into the corpus or the model.

## Canon Inheritance

All claims in this document are grounded in the following sources. Every row must remain traceable before this document is promoted to `locked`.

| # | Claim | Source | Verbatim grounded |
|---|---|---|---|
| 1 | Tutor is Layer A (product-facing, B2C); distinct from 13 MFQ Layer B persona pods | [G1_Quintuple-Persona-Mesh-Architecture-Canon](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Priority-1-Frameworks/G1_Quintuple-Persona-Mesh-Architecture-Canon.md) | Yes — G1 defines "thirteen executive AI personas operating as a unified cognitive mesh" (all Layer B / internal MFQ); Tutor is not enumerated among them |
| 2 | LCM: Brain (Reasoning, Planning, Analysis, Decision, Memory) / Eyes (Data ingestion, monitoring, signal detection, context building, anomaly detection) / Hands (Action triggering, external system integration, output generation, workflow execution, feedback loop) | [[LCM-Architecture]] | Yes — verbatim LCM component definitions |
| 3 | "An LLM is a component inside an LCM. The Brain uses LLMs as its reasoning engine." | [[LCM-Architecture]] | Yes — verbatim quote |
| 4 | Brain = LiteLLM gateway → AWS Bedrock (Claude 3.5 Sonnet / Claude 3 Haiku); dual-model strategy | [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]] D1 | Yes — P-001 Decision: LiteLLM gateway as mandatory abstraction layer; Bedrock with dual-model |
| 5 | Eyes = C3 pgvector + HNSW + nomic-embed-text-v1.5 + `agent_scope: tutor` gate (fail-closed at index-build) | [[Academy-Platform-ADR-P002-Vector-Store-v1.0]] + [[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0-superseded-2026-11-23]] | Yes — P-002 Decision: pgvector + HNSW + nomic-embed-text-v1.5; Corpus-Boundary: INDEX IF agent_scope == "tutor" |
| 6 | Hands = audit logging ONLY (v1 read-only; deliberate constraint, not a gap) | [[AI-Governance-Framework-v1.0]] Rule 1; [[Observability-and-Audit-Infrastructure-v1.0]] | Yes — AGF Rule 1 mandates immutable audit log as hard stop; Hands scope bounded here as v1 deliberate constraint |
| 7 | Governance Cycle: 5-stage (Draft / Approve / Execute & Monitor / Audit / Learn); Möbius closure; fractal property (single query flows through all 5 stages in milliseconds) | [G2_Quintuple-Governance-Cycle-Canon](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Priority-1-Frameworks/G2_Quintuple-Governance-Cycle-Canon.md) §2, §5 | Yes — verbatim definition and §5 fractal property quoted in §3.3 |
| 8 | "The system cannot act without watching itself act." (Stage 3 property) | [G2_Quintuple-Governance-Cycle-Canon](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Priority-1-Frameworks/G2_Quintuple-Governance-Cycle-Canon.md) Stage 3 | Yes — verbatim G2 Stage 3 property |
| 9 | 8 Pillars: 8 operationally distinct pillars; each independently necessary; jointly sufficient for data governance in Autonomous Enterprise context | [V3.1.1_Eight-Pillars-of-Data-Governance](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Foundational-Frameworks/V3.1.1_Eight-Pillars-of-Data-Governance.md) §2 | Yes — verbatim definition cited in §3.3 |
| 10 | P1 Data Catalog & Discovery; P2 Data Lineage & Provenance; P3 Data Quality & Validation; P4 Data Security & Privacy; P5 Data Access & Authorization; P6 Metadata Management; P7 Data Lifecycle & Retention; P8 Data Compliance & Audit | [V3.1.1_Eight-Pillars-of-Data-Governance](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Foundational-Frameworks/V3.1.1_Eight-Pillars-of-Data-Governance.md) §3 | Yes — P1–P8 names used exactly as defined in V3.1.1 |
| 11 | TAP (Tool Abstraction Protocol) governs tool invocations with runtime safety wrappers | [G3_Quintuple-Protocol-Stack-Canon](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Priority-1-Frameworks/G3_Quintuple-Protocol-Stack-Canon.md) | Yes — G3: Tool Governance class; TAP governs tool invocation with runtime safety wrappers |
| 12 | AGF Rule 5 verbatim: "Every AI persona output that contains a non-trivial claim... must cite its source." | [[AI-Governance-Framework-v1.0]] Rule 5 | Yes — verbatim |
| 13 | AGF Rule 1 hard stop: "Audit-write failure is itself a Rule-1 hard stop — a state-modifying action that cannot be logged does not execute." | [[Observability-and-Audit-Infrastructure-v1.0]] | Yes — verbatim |
| 14 | Layer 8 Governance: "Oversight, compliance, audit trail, access control, decision logging, explainability." | [[8-Layer-Architecture]] Layer 8 | Yes — verbatim Layer 8 definition |
| 15 | "Hands that can act without constraint is a liability, not a capability." | [[8-Layer-Architecture]] Layer 6 | Yes — verbatim Layer 6 constraint |
| 16 | DPDPA consent basis: Enrollment Agreement; operational vault docs are outside consent scope; indexing them in student-facing RAG = consent scope violation | [[AI-Governance-Framework-v1.0]] §2.2, §3.4 | Yes — AGF §2.2 DPDPA and §3.4 Academy liability; inherited from [[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0-superseded-2026-11-23]] Canon Inheritance row 8 |
| 17 | RAGAS eval is Phase 1 release gate | [[Academy-Platform-ADR-P002-Vector-Store-v1.0]] Observability / Phase 1 | Yes — P-002 Phase 1 observability gates include RAGAS eval |
| 18 | pgvector + HNSW + tenant_id + RLS (Blueprint D10, §3.1) | [[MindFleet-Academy-Platform-Blueprint]] §3.1, D10 | Yes — Blueprint §3.1 and D10; previously verified in P-002 and Corpus-Boundary doc |

## Forward Refs / Queued

| Ref | Nature | Status |
|---|---|---|
| **P-003 (RAG Pipeline ADR)** | Committed deliverable: governs chunking parameters, overlap ratios, hybrid retrieval mechanics, reranking strategy, abstention threshold (similarity score floor, minimum chunk count) | Queued; separate Cowork packet |
| **GAP-04 (Blueprint D2 wording)** | D2 reads "Grounded RAG over the full vault" — "full vault" is imprecise; means full curriculum vault, not the operational vault; wording remediation tracked | Tracked; separate amendment |
| **CHARTER (Persona Charter File)** | Whether the Tutor requires a standalone charter file under `04_Personas/` in addition to this document's §3.1 inline definition | **RESOLVED (AG):** Inline §3.1 charter sufficient for v1; no standalone `04_Personas/` charter required. |
| **GOV-CYC-5v6 (Governance Cycle stage count)** | RESOLVED 2026-06-02 (Founder ruling): 5-stage cycle is canonical; "6-Stage" in parent doctrine was a pre-rename artefact (pre-2026-05-11). Parent doctrine (Hybrid-IP-Doctrine, SMART-Gatekeeping, HR-Blueprint) amended; G2 reconciliation note added. No mapping change to this document required. | Resolved |
| **ASSESS (Assessment Engine Spec)** | Delivery path for apparatus content (answer keys, rubrics, assessments) via separate non-RAG path; the Two-Consumer Split counterpart to the Tutor per [[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0-superseded-2026-11-23]] §Two-Consumer Split | Future spec; separate Cowork packet |

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0.5 | 2026-06-05 | FLAG-B resolved (AG ruling): inline §3.1 charter sufficient for v1; no standalone 04_Personas/ charter required. §3.1 FLAG note updated; Forward Refs CHARTER row marked RESOLVED. | Build-governance engine |
| v1.0.4 | 2026-06-02 | FLAG cleanup (Step 3.2.E): removed stale parent_document placeholder FLAG blockquote (header). Master-KB now exists (living v1.0.1). Persona Charter FLAG retained (Founder ruling still pending). Frontmatter: version v1.0.3 → v1.0.4; last_updated 2026-06-02. | Founder via Cowork (build-governance engine) |
| v1.0.3 | 2026-06-02 | GOV-CYC-5v6 FLAG resolve: §3.3 "Note on stage count" closed — RESOLVED (Founder ruling 2026-06-02); Forward Refs GOV-CYC-5v6 row status updated to Resolved. No mapping change; stage table and 8-Pillars table untouched. Frontmatter: version v1.0.2 → v1.0.3. | Founder via Cowork (build-governance engine) |
| v1.0.2 | 2026-06-02 | Advanced to living. Claude gate-review pass: FIX-1 (Stage 2 Approve reassigned to per-turn grounding/abstention gate; corpus boundary demoted to architectural precondition); FIX-2 (abstention-as-rollback removed, PATH b); FIX-3 (8-Pillars per-turn claim calibrated); final Stage-4 tightening (rollback N/A in v1 read-only — surfaced response cannot be un-surfaced; rollback activates only with agentic v2, separate ADR; detection of grounding-pattern failures lives in Stage 5 Learn/RAGAS). FLAG-B ruled: inline §3.1 charter sufficient; no standalone 04_Personas charter required. Founder solo-approved 2026-06-02; Mano engineering co-review deferred — solo-approval operating reality; logged here per COP. GOV-CYC-5v6 tracked as priority canon defect; Founder ruling required. | Anand Ganesan (Founder & MD) |
| v1.0.1 | 2026-06-02 | Gate-review revision (Step-3.1.D-REVISE). FIX-1: Stage 2 Approve reassigned from corpus boundary gate (index-build precondition, not a per-turn act) to per-turn grounding quality assessment + abstention decision; corpus boundary restated as architectural precondition bounding Draft. FIX-2: Stage 4 Audit rollback language corrected — "abstention IS the rollback" removed (G2 §4 rollback = reversal of an already-executed action; Tutor abstention is a pre-generation quality gate at Stage 2; PATH b taken); G2 §4 rollback reference retained as post-hoc audit-driven remediation. FIX-3: 8 Pillars intro calibrated — per-turn pillars (P2/P3/P4/P5/P8 + P1/P6 via indexing architecture) distinguished from corpus lifecycle pillar (P7); overclaim of per-turn universality removed. Frontmatter: version v1.0 → v1.0.1; last_updated 2026-06-01 → 2026-06-02. | Founder via Cowork (build-governance engine) |
| v1.0 | 2026-06-01 | Initial draft. Authoring: §Intent (moat-made-tangible framing); §Scope (in/out boundaries, 5 out-of-scope items linked to dedicated docs); §3.1 Persona Identity D1 (Layer A, inline charter, Persona Mesh alignment, TAP constraint, FLAG-CHARTER); §3.2 LCM Decomposition D3 (Brain/Eyes/Hands table with sources, layer topology across 4 of 8 layers, read-only v1 rationale); §3.3 Governance Cycle D2 (5-stage per-turn mapping with stage-count note and GOV-CYC-5v6 flag) + 8 Pillars embodiment table (all 8 pillars mapped with student-observable column); §4.1 Grounding & Citation Contract D4 (4 rules, AGF Rule 5 verbatim); §4.2 Abstention Contract D4 STRICT (5-condition table, AGF Rule 1 hard stop, abstention-as-lesson framing); §5 Failure Modes (4 modes: hallucination/apparatus-leakage/injection-to-exfiltrate/persona-drift with mitigations, architecture-first threat model note); §6 Observability (10-field per-turn log schema, AGF Rule 1 hard stop, RAGAS CI gate 4-dimension spec); §7 Canon Inheritance (18-row claim-trace, all grounded); §8 Forward Refs (P-003, GAP-04, CHARTER, GOV-CYC-5v6, ASSESS). Status: draft. Founder ratification required before promotion. | Founder via Cowork (build-governance engine) |
