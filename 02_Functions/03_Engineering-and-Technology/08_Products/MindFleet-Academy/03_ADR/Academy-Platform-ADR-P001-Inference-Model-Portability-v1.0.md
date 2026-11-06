---
title: "Academy Platform ADR P-001 — Inference Model Portability"
type: vertical-adr
status: locked
version: v1.0.2
canon_version: v1.0
last_updated: 2026-08-10
locked_date: 2026-06-01
owner: Anand Ganesan (Founder & MD)
co_authors:
  - Mano (CTO — co-author per Platform-Architecture-ADR §4.3)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[Vault-Master-Architecture-v1.2]]"
  - "[[Platform-Architecture-ADR-v1.0]]"
  - "[[Multi-Model-Hybrid-LCM-v1.0]]"
  - "[[AI-ML-Infrastructure-Architecture-v1.0]]"
  - "[[AI-Governance-Framework-v1.0]]"
  - "[[MindFleet-Academy-Platform-Blueprint]]"
  - "[[academy-platform-research-report-v1.0]]"
  - "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]"
  - "[[Vertical-Core-Docs-Linkage-Registry-v1.0]]"
vault_path: Quintuple-KB/03_Verticals/03_MindFleet-Academy-Platform/03_ADR/Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0.md
tags: [vertical-adr, academy-platform, inference, model-portability, bedrock, litellm, sub-adr, locked]
persona_routing:
  - ctopod
  - masterpod
  - pmopod


> **Programme link (2026-10-30).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 30 October 2026 — hosting, region, DNS, palette, sequence — sits in `02_Functions/03_Engineering-and-Technology/`:
> [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] · [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] · [[AI-Governance-Experience-v1.0]] · [[academy-platform-completion-tracker]] · [[Build-Packets-Index-v1.0]] · [[Vertical-Core-Docs-Linkage-Registry-v1.0]]
> Where this document and those disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.** The join is maintained in [[Vertical-Core-Docs-Linkage-Registry-v1.0]], which records every divergence explicitly rather than editing this document's frozen decisions.

# Academy Platform ADR P-001 — Inference Model Portability

> **Sub-ADR under** [[Platform-Architecture-ADR-v1.0]] (umbrella). Governs inference model
> selection, AI gateway architecture, and embedding model for the MindFleet Academy
> Intelligent Tutor. Status: **DRAFT — awaiting Mano co-review + Founder approval.**
>
> **Authority:** Platform-Architecture-ADR §4.3 — sub-ADRs under the umbrella are
> co-authored by Mano (CTO); approved by Founder.

---

## Intent

Define the inference model architecture for the MindFleet Academy Intelligent Tutor such that:

1. **Phase 1 governance requirements are satisfied** — in-region inference (Mumbai ap-south-1), no prompt logging/training, DPDPA reasonable security measures met from first deploy.
2. **Vendor lock-in is architecturally prevented** — all model calls route through an AI gateway; the model backend is a swappable configuration parameter, not a hardwired application dependency.
3. **Sovereignty destination is defined and achievable** — a self-hosted open-source inference backend becomes available via a gateway configuration change (not an architectural change), gated on eval-equivalence demonstration.
4. **Embedding consistency** is maintained across MFQ and Academy Tutor infrastructure via a single canonical embedding model (nomic-embed-text v1.5).

---

## Scope

**This ADR governs:**
- The inference model(s) used by the Academy Tutor RAG generation step (Phase 1 and Phase 2 swap path)
- The embedding model used for the Academy Tutor RAG corpus
- The AI gateway layer through which all model calls are routed
- The model swap protocol and its governance gate

**This ADR does NOT govern:**
- MFQ persona pod inference (Layer B internal) — governed by [[Multi-Model-Hybrid-LCM-v1.0]] §1.2; open-source-only rule; separate threat model
- Qdrant-backed MFQ persona LTM/STM/audit collections — governed by [[Vector-Memory-Architecture-ADR-v1.0]]
- The RAG retrieval pipeline internals (chunking, hybrid retrieval, reranking) — to be governed by a future P-003 RAG Pipeline ADR
- The vector store technology choice — governed by [[Academy-Platform-ADR-P002-Vector-Store-v1.0]]

---

## Context

### Layer Distinction: Academy Tutor vs. MFQ Persona Pods

The MindFleet Academy Tutor is a student-facing B2C product (Layer A). Its inference model selection is **not governed by** [[Multi-Model-Hybrid-LCM-v1.0]] §1.2.

**Verbatim operative clause — Multi-Model-Hybrid-LCM §1.2 ("Why Open-Source-Only"):**

> "Closed-API models (OpenAI, Anthropic, Google) are **explicitly out of scope for MFQ v1.0 persona pods**. They remain in scope for **vault authoring** (Founder's Claude / ChatGPT usage during Phase 5) — but no MFQ-operational persona pod calls a closed-weight API."

**Document scope (title preamble):** "Per-persona open-source large-model assignment for **MindFleet for Quintuple**." §1.2 Reason 3 makes the boundary explicit: "**Data sovereignty: MFQ is Quintuple's internal deployment only.** Closed-API models egress reasoning context to vendor infrastructure. This is a Closed-IP violation by definition."

**Reading:** §1.2's open-source-only rule binds **MFQ v1.0 persona pods** — Quintuple's internal AI OS. The Academy Tutor is not an MFQ persona pod; it is a student-facing B2C product outside Quintuple's internal deployment. §1.2 does not bind it. Bedrock-Claude is **PERMITTED** — not a deviation, not an exception, not a violation of any canon rule.

**Voluntary sovereignty commitment:** The Academy Tutor nonetheless adopts the same model-sovereignty intent that §1.2 embeds for the internal OS: self-hosted open-source inference is the target architecture. The LiteLLM gateway portability seam + eval-gated migration path is the mechanism. This is a design commitment, not a compliance obligation.

### Why Bedrock-Claude is the Phase 1 Backend

Three considerations make Bedrock-Claude (Sonnet-tier, Mumbai ap-south-1) the Phase 1 inference backend:

1. **In-region inference is mandatory from Phase 1.** Blueprint D3 is a locked decision: "AWS Bedrock, Mumbai (ap-south-1) — in-region inference from Phase 1 (governance-purity)." Self-hosted inference at production quality requires GPU infrastructure not available within the Phase 1 window.

2. **Quality threshold.** The Academy Tutor must produce accurate, well-cited responses. Hallucination on a governance platform is brand-ending (Blueprint §4, Risk Register). Bedrock-Claude Sonnet-tier meets the faithfulness ≥ 0.9 requirement established in Blueprint §4.2 without the ops overhead of Phase 1 self-hosted GPU inference.

3. **Governance credibility.** Bedrock does not store or use prompts for training (Blueprint §12, Research Report §B1). In-region inference with no logging satisfies DPDPA data minimisation and reasonable security measures (AIGF §2.2).

The Academy Tutor is outside §1.2's operative scope; no deviation framing is needed or appropriate. The LiteLLM gateway ensures the voluntary sovereignty destination (self-hosted open-source inference) is achievable via a configuration change when Phase 2 GPU infrastructure is available.

**Residency clarification (v1.0.2):** The DPDPA in-region requirement this ADR satisfies was always "in-region inference," not literally on-prem hardware. Fly Mumbai (bom) satisfies this identically to on-prem — governance intent (Bedrock creds never exposed to app code, in-region inference) is unchanged.

---

## Decision

| Component | Phase 1 Decision | Phase 2+ Destination |
|---|---|---|
| **Inference backend** | AWS Bedrock, Mumbai (ap-south-1) — Claude Sonnet-tier (generation), Claude Haiku-tier (cost-optimised paths) | Self-hosted open-source model — destination UNASSIGNED pending a future hardware decision. Mac Mini Pro is no longer the implicit target; this ADR does not name a replacement. Flag for a future amendment when Phase 2 infra is actually scoped. |
| **AI gateway** | LiteLLM (self-hosted) — deployed on Fly.io Mumbai (bom), org 'personal', alongside academy-api/academy-tutor per standard Fly deploy target set. PERMANENT — not interim. On-prem experimental track (Mac Mini Pro) formally closed, superseded. All model calls route through LiteLLM; no direct Bedrock calls from application code | LiteLLM (unchanged) — swap is a gateway config change only |
| **Embedding model** | nomic-embed-text v1.5, self-hosted (existing Mac Mini Pro per AI-ML-Infra §2.1) | nomic-embed-text v1.5 (unchanged — vault-wide consistency) |
| **Model swap gate** | Eval-equivalence on golden Q&A set (faithfulness ≥ 0.9) + Founder approval before any swap | — |

---

## Architecture

```
Academy Tutor Query
      │
      ▼
LiteLLM Gateway (self-hosted · Fly.io Mumbai, bom)
  ├─ Phase 1: → AWS Bedrock Mumbai (ap-south-1)
  │               Claude Sonnet / Haiku
  │               No prompt logging · No training
  │
  └─ Phase 2+: → Self-hosted open-source model
                  (swap = config change in LiteLLM)

Embedding Service (separate)
  nomic-embed-text v1.5 · self-hosted · Mac Mini Pro
  768-dim · Cosine · 8192 ctx
  (existing AI-ML-Infra §2.1 deployment)

Every model call → Langfuse (audit substrate)
  tenant_id · student_id · model_version · prompt ·
  retrieved_chunk_ids · answer · citations ·
  style_mode · confidence · abstained · latency_ms ·
  token_cost · timestamp
```

**Seam architecture:** The LiteLLM gateway exposes a unified OpenAI-compatible API to the RAG generation layer. Application code calls LiteLLM; LiteLLM routes to Bedrock (Phase 1) or a self-hosted model (Phase 2+). Model identity is never exposed to application code. Style-mode routing (Sonnet vs. Haiku for cost-optimised paths) is configured in LiteLLM, not in application code.

---

## Canon Inheritance

| Claim | Source | Trace status |
|---|---|---|
| In-region inference mandatory from Phase 1 | Blueprint D3 | ✅ VERIFIED — "AWS Bedrock, Mumbai (ap-south-1) — in-region inference from Phase 1 (governance-purity)" — locked decision |
| All model calls route through LiteLLM; no direct Bedrock calls from app code | Blueprint §3.2 seam 3, §16 | ✅ VERIFIED — "all model calls route through LiteLLM — never call Bedrock directly from app code — so model, cost, and guardrails are centrally controllable" |
| Bedrock: no prompt logging, no training | Blueprint §12, Research Report §B1 | ✅ VERIFIED — "AWS Bedrock (inference, Mumbai, no logging/training)" (Blueprint §12); "Bedrock does not store/log prompts or use them for training" (Research Report §B1) |
| Embeddings = nomic-embed-text v1.5, self-hosted | AI-ML-Infra §2.1 + Founder commission | ✅ VERIFIED — §2.1 binding for MFQ Qdrant collections; Founder commission at P-001 explicitly extends scope to Academy Tutor pgvector corpus. See NOTE-A below. |
| §1.2 does not bind the Academy Tutor; Bedrock-Claude is PERMITTED | Multi-Model-Hybrid-LCM §1.2 | ✅ VERIFIED — Verbatim §1.2 operative clause: "Closed-API models (OpenAI, Anthropic, Google) are explicitly out of scope for **MFQ v1.0 persona pods**." Document scope: "Per-persona open-source large-model assignment for MindFleet for Quintuple." The Academy Tutor is not an MFQ persona pod; §1.2 does not bind it. Bedrock-Claude is PERMITTED. The Tutor voluntarily adopts the sovereignty intent (open-source destination via LiteLLM portability seam). See NOTE-B below. |
| Bedrock as third-party data processor: DPA required | AIGF §2.2 | ✅ VERIFIED — DPDPA requires "Written Data Processing Agreements with any third-party data processor." AWS (Bedrock) is a data processor for Academy student query data. DPA required before Phase 1 launch. |
| In-region inference = reasonable security measure under DPDPA | AIGF §2.2 | ✅ VERIFIED — "Reasonable security measures appropriate to the data category." In-region inference (ap-south-1) with no logging minimises cross-border transfer risk. Aligns with DPDPA security obligation and MEITY responsible-AI alignment (AIGF §2.4). |

### NOTE-A — Embedding Scope Boundary (FIX-2)

AI-ML-Infra §2.1 binds nomic-embed-text v1.5 to "all MFQ Qdrant collections." The Academy Tutor corpus uses pgvector (not Qdrant); §2.1 does not literally reach it. The Tutor **ADOPTS** the §2.1 standard model — the same model, the same dimensionality, the same self-hosted deployment — with the scope extension to the pgvector Tutor corpus made explicitly by Founder commission at P-001 authoring. This is an adoption, not a literal application of §2.1. **Queued follow-up:** AI-ML-Infra §2.1 should be amended to either (a) broaden the binding to "all retrieval corpora" (corpus-agnostic) or (b) enumerate the Academy Tutor pgvector corpus explicitly. Separate Cowork packet; not blocking this ADR.

### NOTE-B — Multi-Model-Hybrid-LCM §1.2 Scope (FIX-1: Verbatim + Path Taken)

**Verbatim operative clause (Multi-Model-Hybrid-LCM §1.2, "Why Open-Source-Only"):**
> "Closed-API models (OpenAI, Anthropic, Google) are **explicitly out of scope for MFQ v1.0 persona pods**. They remain in scope for **vault authoring** (Founder's Claude / ChatGPT usage during Phase 5) — but no MFQ-operational persona pod calls a closed-weight API."

**Document scope (preamble):** "Per-persona open-source large-model assignment for **MindFleet for Quintuple**."

**Reason 3 (data sovereignty, verbatim):** "**MFQ is Quintuple's internal deployment only.** Closed-API models egress reasoning context to vendor infrastructure. This is a Closed-IP violation by definition."

**Reading:** §1.2 applies specifically to MFQ persona pods (internal AI OS). The Academy Tutor is not an MFQ persona pod — it is a student-facing B2C product. The Tutor is outside §1.2's operative scope. Bedrock-Claude requires no exception, no deviation approval, no time-boxing. It is simply PERMITTED.

**Voluntary commitment (design, not compliance):** The Academy Tutor adopts the same sovereignty intent — open-source self-hosted inference as the destination. The LiteLLM portability seam + eval-gated migration path is the architectural mechanism. This is a design choice that aligns with the canon's intent without being bound by its operative scope.

**FIX-1 path taken: PATH 1 — §1.2 does not bind the Academy Tutor. Bedrock is PERMITTED. No exception framing.**

---

## Alternatives Considered

**1. Self-hosted open-source inference from Phase 1 (e.g., Llama 3.1 70B on local GPU)**
Rejected. GPU infrastructure setup would consume the Phase 1 window. Quality at tutor precision requirements is achievable but the ops overhead is disproportionate for a 2–3 week Phase 1. Scheduled for re-evaluation at Phase 2 when GPU infrastructure is available.

**2. Direct Bedrock calls from application code (no gateway)**
Explicitly rejected per Blueprint §3.2 seam 3. Without a gateway, a model swap requires application code changes — preventing the configuration-only swap that is this ADR's core governance property.

**3. OpenAI GPT-5.x family (via OpenAI API or Azure)**
Not selected for Phase 1. Research Report §B1 notes "data-residency-at-rest now available in India (inference still runs on US infra)." In-region inference is weaker than Bedrock Mumbai for Phase 1 governance requirements. Viable as a future LiteLLM routing option.

**4. Google Gemini Flash (cheapest tier)**
Not the primary for Phase 1. India inference residency weaker than Bedrock Mumbai in Phase 1. Viable as a future cost-optimised path in LiteLLM routing table — does not require architectural change to enable.

**5. Non-nomic embedding models (text-embedding-3, BGE-M3, Cohere embed-v4)**
Blueprint §3.1 and Research Report §B2 list these as options. Rejected in favour of vault-wide embedding consistency: nomic-embed-text v1.5 is the canonical model per AI-ML-Infra §2.1 (as extended by Founder commission to Academy Tutor corpus). Using a different embedding model for the Academy Tutor corpus would fragment the vault's vector space.

---

## Consequences

**Positive:**
- Vendor lock-in is architecturally prevented — LiteLLM makes any model swap a configuration change
- In-region inference (ap-south-1) satisfies DPDPA reasonable security measures from Phase 1 launch
- Embedding consistency across MFQ persona LTM collections and Academy Tutor corpus (same model, same vector space, same dimensionality)
- Sovereignty destination (self-hosted open-source) is defined and achievable without future architectural rework
- No prompt logging/training by Bedrock — student queries protected from data re-use

**Risks:**
- Bedrock Mumbai availability is an external AWS dependency; mitigation: LiteLLM fallback routing to Claude direct API (secondary route, documented in Runbook)
- nomic-embed-text v1.5 self-hosted adds ops overhead; mitigated by existing Mac Mini Pro infrastructure (AI-ML-Infra §2.1 deployment already operational)
- Phase 1 inference cost is variable; budget floor must be configured in LiteLLM before launch; Langfuse tracks per-turn cost

**Launch Gate — Phase 1 BLOCKED until resolved (FIX-3):**
Phase 1 launch is **GATED** on a DPDPA-compliant AWS Data Processing Agreement covering Bedrock inference (Mumbai, ap-south-1) being executed **before any student query data flows through it**. AWS (Bedrock) processes student query text at inference time — it is a data processor under AIGF §2.2; a written DPA is mandatory. This is a legal action (counsel/legalpod), not an engineering action. Open question to resolve with law firm: does the standard AWS Customer Agreement / DPA cover Bedrock inference, or is a Bedrock-specific or Mumbai-region-specific addendum required? Must close before M5 hardening milestone.

**Open items (not blocking this ADR):**
- AI-ML-Infra §2.1 amendment to formalise nomic-embed-text v1.5 adoption for Academy Tutor pgvector corpus (separate Cowork packet; ctopod/Founder)
- Phase 2 self-hosted inference model selection and GPU provisioning — deferred to Phase 2 Engineering Governance
- LiteLLM fallback Runbook — to be authored in `06_Runbooks/`

---

## Interfaces

| Interface | Description |
|---|---|
| RAG generation layer → LiteLLM | OpenAI-compatible REST API; LiteLLM routes to Bedrock (Phase 1) |
| LiteLLM → Bedrock (ap-south-1) | AWS SDK; Global cross-region inference; Claude Sonnet / Haiku |
| Embedding service → pgvector | nomic-embed-text v1.5 local API → 768-dim float32 vectors → pgvector HNSW index |
| LiteLLM → Langfuse | Every model call logged (model_version, prompt, answer, citations, cost, latency) |
| Abstention / low-confidence → human escalation queue | Blueprint §4.1 step 6; D5 — student never left without an answer |

---

## Failure Modes

| Failure | Impact | Mitigation |
|---|---|---|
| Bedrock Mumbai API unavailability | Tutor inference unavailable | LiteLLM fallback to Claude direct API (secondary route); Runbook |
| nomic-embed-text service down | RAG retrieval broken (no embeddings for hybrid search) | Supervisord restart SOP; health check probe alerts |
| LiteLLM gateway crash | All model calls fail | Supervisord/systemd; automatic restart; health check probe |
| Model swap eval failure (faithfulness < 0.9 on golden Q&A set) | Swap to self-hosted model blocked | Gate is enforced — swap blocked until equivalence demonstrated; Founder approval required |
| Bedrock billing spike | Cost overrun | LiteLLM per-model rate limits configured at Phase 1 launch; Langfuse cost alert threshold |

---

## Observability

Every model call logged per Blueprint §4.3 audit substrate:

`tenant_id · student_id (pseudonymous) · question · retrieved_chunk_ids · retrieved_text · model_version · answer · citations · style_mode · confidence/abstained · latency_ms · token_cost · timestamp`

- **Langfuse:** model cost per turn, p50/p95 latency, abstention rate, per-model routing decisions, session grouping by cohort
- **Metabase:** aggregate cost and performance dashboard for Founder review
- **Model version logged per turn** — enables post-hoc analysis of model swap impact on quality metrics; critical for swap gate evaluation

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0.2 | 2026-08-10 | LiteLLM hosting formalized as Fly Mumbai (bom), permanent — supersedes on-prem/Mac Mini Pro track (closed, not deferred). Phase 2 self-hosted inference destination now explicitly unassigned pending future hardware decision; Mac Mini Pro no longer implicit target; no replacement named. Founder ruling 2026-08-10. | Anand Ganesan (Founder & MD) |
| v1.0.1 | 2026-06-01 | **Locked.** Founder solo-approved 2026-06-01. Claude gate-review passed: FIX-1 PATH 1 — §1.2 scoped to MFQ persona pods (verbatim), Academy Tutor out of scope, Bedrock PERMITTED (not an exception); FIX-2 nomic adopted by Founder commission (§2.1 does not literally reach pgvector corpus; adoption framing); FIX-3 Bedrock DPA = Phase-1 Launch Gate (Phase 1 blocked until DPA executed); FIX-4 §3.4 corpus-derivation principle extended to third corpus (P-002). Mano engineering co-review deferred — solo-approval operating reality; logged here per COP. Queued canon follow-ups Q-1..Q-4 recorded in ADR notes; not yet executed. | Anand Ganesan (Founder & MD) |
| v1.0.1 | 2026-06-02 | Gate-review fixes (Step-3.1.B-REVISE): FIX-1 — verbatim §1.2 operative clause quoted; PATH 1 taken (§1.2 binds MFQ persona pods only; Academy Tutor is outside scope; Bedrock PERMITTED — not an exception); all "waypoint exception" language removed; NOTE-B rewritten. FIX-2 — NOTE-A rewritten: Tutor ADOPTS §2.1 standard by Founder commission (§2.1 does not literally reach pgvector corpus; adoption framing replaces "extends binding"). FIX-3 — Bedrock DPA elevated from Open item to Launch Gate in Consequences (Phase 1 blocked until DPA executed). Queued follow-ups (AI-ML-Infra §2.1 amendment, §3.4 amendment, Corpus Boundary doc) recorded but not executed here. Status: draft. | Founder via Cowork (build-governance engine) |
| v1.0 | 2026-06-02 | Initial draft. Establishes inference model portability architecture: Bedrock-Claude Mumbai (Phase 1), LiteLLM gateway (all phases), nomic-embed-text v1.5 (all phases), self-hosted open-source destination (Phase 2+). Claim-trace against Blueprint D3, AI-ML-Infra §2.1, Multi-Model-Hybrid-LCM §1.2, AIGF §2.2. Awaiting Mano co-review + Founder approval. | Founder via Cowork (build-governance engine) |
