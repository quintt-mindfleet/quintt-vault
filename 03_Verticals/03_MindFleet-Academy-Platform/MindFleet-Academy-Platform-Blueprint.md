---
title: MindFleet Academy — Platform Blueprint (Phase 1 + Phase 2)
version: v1.0
status: Foundation document — seed for the dedicated platform project
owner: Anand Ganesan (Founder & MD, Quintuple Technology Private Limited)
content_owner: Anand Ganesan → Sharmila (Education Lead) on handoff trigger
build_team: 5 engineers (4 + 1 senior)
date: 2026-05-30
phase1_window: 2–3 weeks
related:
  - MindFleet Academy LMS research report (reference architecture + tech landscape)
  - MindFleet-Academy-B2C-Sprint-15Day-v1.0-superseded-2026-08-21.md
  - MindFleet-Academy-Website-Build-Scope-v1_0.md
  - Academy vault (curriculum canon, 810-question assessment bank, frameworks)
  - "[[Vertical-Core-Docs-Linkage-Registry-v1.0]]"
---

> **Programme link (2026-10-30).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 30 October 2026 — hosting, region, DNS, palette, sequence — sits in `02_Functions/03_Engineering-and-Technology/`:
> [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] · [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] · [[AI-Governance-Experience-v1.0]] · [[academy-platform-completion-tracker]] · [[Build-Packets-Index-v1.0]] · [[Vertical-Core-Docs-Linkage-Registry-v1.0]]
> Where this document and those disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.** The join is maintained in [[Vertical-Core-Docs-Linkage-Registry-v1.0]], which records every divergence explicitly rather than editing this document's frozen decisions.

# MindFleet Academy — Platform Blueprint (Phase 1 + Phase 2)

> The single architecture-and-scope reference for the MindFleet Academy learning platform. This is the seed document for the dedicated build project — comprehensive enough to architect from, structured so each section can be deepened independently. The platform is three things at once: **(1) the product** students learn on, **(2) a live, governed AI system students can walk through** — it must practice the governance it teaches, and **(3) a Phase-2 asset deployable to partner colleges** that justifies the ₹40,000 tier.

---

## 1 — STRATEGIC FRAME

- **The platform is the differentiator, not the content.** Self-paced content is commodity; a *grounded intelligent tutor over a deployed, governed system* is not. The build must exceed — by ~10× — what the marketing promises, so the platform itself becomes the testimonial engine.
- **The promise to students (the floor, never to be undercut):** "Self-paced modules covering the AI Risk Landscape and Data Governance Foundations, with an async doubt forum, and a Foundation Certificate of Completion on finish."
- **Exceed the floor with:** a grounded AI tutor (instant, accurate, cited, 24/7) replacing a slow forum; engaging gamification; observable governance; a fast and trustworthy completion path.
- **Bespoke, fully owned.** No rented LMS core — because Phase 2 deploys the same system to colleges and the platform must serve as a live governance walkthrough. (Rented components are allowed only at the edges, e.g. gamification SaaS in Phase 1, flagged for Phase 2 reconsideration.)
- **The platform teaches what it practices.** Because the curriculum is AI governance and risk, the platform's *own* governance (audit logs, data lineage, model logging, human oversight, consent) is curriculum — built as substrate in Phase 1, surfaced as a walkthrough in Phase 2.

---

## 2 — LOCKED DECISIONS (decision record)

| # | Decision | Resolution |
|---|----------|------------|
| D1 | Build vs rent | **Bespoke**, on the existing stack. Off-the-shelf is reference-only. |
| D2 | Tutor type | **Grounded RAG over the full vault** — not a chatbot. Citation + abstention mandatory. |
| D3 | Inference location | **AWS Bedrock, Mumbai (ap-south-1)** — in-region inference from Phase 1 (governance-purity). |
| D4 | Gamification (Phase 1) | **Trophy.so** SaaS — pseudonymous IDs + events only, **no PII**. Phase-2 reconsideration at multi-tenant. |
| D5 | Doubt resolution | **AI tutor + human-escalation queue** for abstained/low-confidence queries (never leave a student without an answer). |
| D6 | Content ownership | **AG owns**, transfers to **Sharmila** on handoff trigger (module structure templated → she populates). |
| D7 | Completion threshold | **95% mastery** on final assessment + all modules complete. |
| D8 | Hackathons | **Phase 2** enhancement (cohort/event-based; ties to capstone + Builder Cohort + Naan Mudhalvan mandate). |
| D9 | Voice layer | **Phase 2**. |
| D10 | Multi-tenancy | **Seams in Phase 1** (tenant_id + RLS), features in Phase 2. |

---

## 3 — ARCHITECTURE OVERVIEW

### 3.1 Stack (build on existing, add the AI layer)
- **Frontend:** React 19 + TypeScript, TanStack Start (SSR).
- **Runtime/edge:** Cloudflare Workers.
- **Data/auth/storage/realtime:** Supabase (Postgres + Auth + Storage + Realtime).
- **Vectors:** **pgvector** inside the same Supabase Postgres (no second datastore in Phase 1).
- **LLM:** **Claude (Sonnet-tier) via AWS Bedrock, Mumbai**, Global cross-region inference, no prompt logging/training. Haiku-tier for cheap/fast paths.
- **AI gateway:** **LiteLLM** (self-host) — model routing, cost tracking, central guardrails, future model-swap.
- **RAG orchestration:** **LlamaIndex** (or a thin custom pipeline) — cleanest ingestion + source attribution.
- **Reranker:** Cohere Rerank or an open cross-encoder.
- **Embeddings:** start with a strong retrieval model (OpenAI text-embedding-3 / Cohere / open-source BGE-M3); BGE-M3 if self-hosting is preferred for residency.
- **Gamification:** Trophy.so (Phase 1).
- **Observability/analytics:** **Langfuse** (LLM tracing, session grouping, evals) + **Metabase OSS** (dashboards) — both self-hostable on Postgres.

### 3.2 The seams (decide-now architecture, even though Phase 1 is single-tenant)
1. **Multi-tenancy:** `tenant_id` on every table + Postgres **RLS** enforcing isolation at the DB layer. One tenant now (MindFleet B2C); colleges later. *Retrofitting this is expensive — build it in.*
2. **Audit substrate:** an append-only `model_decisions` / audit log capturing every AI interaction (below). This is simultaneously the analytics goldmine and the governance record.
3. **Model gateway:** all model calls route through LiteLLM — never call Bedrock directly from app code — so model, cost, and guardrails are centrally controllable.
4. **Content/curriculum as data:** modules, lessons, questions, and the vault are *data*, not hardcoded — so Phase 2 per-college authoring and curriculum expansion don't require a rebuild.

### 3.3 Logical flow (text diagram)
```
Student → React/TanStack UI (SSR, Cloudflare Workers)
   → Supabase (auth, RLS by tenant_id)
   → Learning core (modules, progress, mastery, assessments)
   → Tutor request → LiteLLM gateway → RAG pipeline:
        vault chunks in pgvector → hybrid retrieve → rerank
        → Claude (Bedrock Mumbai) with grounding + citation + abstention
        → response (styled) + cited sources
   → every turn logged to audit/analytics substrate (Langfuse + Postgres)
   → abstain/low-confidence → human-escalation queue
   → Trophy.so (pseudonymous events) → gamification UI
   → completion (95%) → certificate (PDF + verify URL)
```

---

## 4 — THE INTELLIGENT TUTOR (RAG) — PHASE 1 CORE

> Accuracy is the product. A hallucinating tutor on a governance platform is brand-ending. This is the depth investment of Phase 1.

### 4.1 Pipeline
1. **Ingestion / chunking:** parse the markdown vault; heading-aware/semantic chunking, 256–512 tokens, 10–20% overlap. Keep a **canonical-facts store** separate (definitions, frameworks, the AI Risk Periodic Table, the 8 Pillars) for high-precision retrieval.
2. **Embeddings:** vectorise all chunks → pgvector with HNSW index.
3. **Retrieval:** **hybrid** (Postgres full-text/BM25 + vector cosine) → **rerank** top-K with a cross-encoder/Cohere Rerank.
4. **Generation:** reranked context + canonical facts → Claude with a system prompt that (a) answers *only* from retrieved context, (b) **cites the source chunk/section**, (c) **abstains** ("That's not covered in the curriculum — routing you to a mentor") when evidence is insufficient.
5. **Style control (decoupled):** a swappable register instruction — **ELI5 / Gen-Z slang / exam-depth** — applied to the *same grounded facts*. Never let style alter the facts. (Research caveat: persona prompting can reduce accuracy — keep faithfulness checks running across all styles.)
6. **Human escalation:** abstained or low-confidence answers drop into a queue (Sharmila/mentor closes the loop). The student is never left with nothing.

### 4.2 Evaluation
- **Phase 1:** a **golden Q&A set** (curated from the 810-question bank + expected cited sources) + manual faithfulness spot-checks. Release gate: no shipped answer that contradicts the vault.
- **Phase 2:** automated **RAGAS** in CI — faithfulness > 0.9, answer relevancy > 0.85, context precision > 0.8 — plus prompt-injection/jailbreak guardrail hardening.

### 4.3 What is logged per turn (the substrate)
`tenant_id, student_id (pseudonymous to processors), question, retrieved_chunk_ids, retrieved_text, model_version, answer, citations, style_mode, confidence/abstained, latency_ms, token_cost, escalated_bool, timestamp`. This single table powers analytics, learner modeling (Phase 2), and the governance audit trail.

---

## 5 — LEARNING CORE — PHASE 1

- **Modules:** AI Risk Landscape + Data Governance Foundations, authored from the vault into sequenced, paced lessons (content as data).
- **Progression:** mastery-gated — next module unlocks at threshold.
- **Assessments:** drawn from the existing **810-question bank** with canonical answer keys; immediate explanatory feedback.
- **Completion (D7):** all modules done + final assessment ≥ **95%**.
- **Phase 2 additions:** spaced repetition, adaptive sequencing from learner modeling, full curriculum (all three pillars + Tier 2).

---

## 6 — GAMIFICATION — PHASE 1 (Trophy.so)

- **Mechanics:** XP tied to *real learning checkpoints* (not logins), daily streaks (with freeze logic), progress visualisation, tiered badges, one leaderboard. Cool, Gen-Z frontend feel.
- **Data discipline:** send Trophy **pseudonymous IDs + events only — no PII** (DPDPA processor minimisation).
- **Guardrail:** reward genuine mastery, not just activity (avoids over-justification abandonment).
- **Phase 2 reconsideration:** evaluate migrating gamification in-house (Postgres + Trophy UI Kit) before multi-college deploy — a per-MAU rented dependency conflicts with the owned-system thesis and adds per-student cost across every college. Add leagues/matchmaking/quests/friend-streaks then.

---

## 7 — CHAT CAPTURE & ANALYTICS

- **Phase 1:** capture every turn (§4.3); basic dashboards via Langfuse (LLM traces, abstention rate, top questions, cost/latency) + Metabase (learners, progress, completion funnel).
- **Phase 2:** **learner modeling** — knowledge tracing (BKT/DKT) for per-concept mastery, misconception detection, the learning-pattern/question-quality analysis that drives platform scaling and feeds adaptive sequencing.

---

## 8 — GOVERNANCE OBSERVABILITY (platform-as-live-example)

> "Practice governance now (substrate, Phase 1); showcase it later (walkthrough, Phase 2)."

- **Phase 1 substrate:** immutable audit logs of every model decision (sources, version, confidence, abstention, escalation), data lineage (source doc → chunk → answer), model/version registry, consent records, in-region inference (Bedrock Mumbai), human-oversight queue.
- **Phase 2 walkthrough:** a browsable transparency dashboard mapping the platform's own governance to **NIST AI RMF** (Govern / Map / Measure / Manage) — students literally tour a governed AI system. This becomes premium curriculum and a B2B differentiator.

---

## 9 — MULTI-TENANCY & B2B READINESS

- **Phase 1 (seams):** `tenant_id` everywhere + RLS isolation; curriculum/content as data.
- **Phase 2 (features):** per-college white-labeling (logo/colours/subdomain), SSO, college-admin dashboards, per-institution content authoring, the actual multi-college deployment, xAPI/LRS (Postgres-native) if learning-record portability is needed for B2B/Naan Mudhalvan.

---

## 10 — VOICE LAYER — PHASE 2

- Modular cascade orchestrated by **LiveKit Agents** or **Pipecat**: STT (Deepgram Nova-3 / Whisper) → the same RAG tutor → TTS (ElevenLabs Flash / Cartesia Sonic). Target sub-1.5s end-to-end.
- **Validate Tamil + Indian-English on real audio before committing** any component. Benchmark reference: Supernova-style spoken tutor, with a named MindFleet tutor persona — built better.

---

## 11 — CERTIFICATES

- **Phase 1:** branded PDF + unique ID + public verification URL + DB credential record.
- **Phase 2:** **Open Badges 3.0 / W3C Verifiable Credentials** (tamper-evident, instantly verifiable) — a ₹40k-tier justifier; consider DigiLocker alignment for India credibility.

---

## 12 — DPDPA 2023 COMPLIANCE LAYER

- **Audience: 18+ default.** If any partner college admits under-18s (Phase 2), add **verifiable guardian consent** + a separated child-data pipeline with **zero tracking/profiling/targeted comms** before onboarding.
- **Consent:** granular at signup (processing, analytics, comms) with timestamps; data minimisation throughout.
- **Processors:** Supabase (data, India region), AWS Bedrock (inference, Mumbai, no logging/training), Trophy.so (pseudonymous events only). Document each as a processor.
- **Retention & rights:** retention map (enrolment/assessment, payment, certificate records); access/correction/erasure routes; grievance route to the Data Protection Board.
- **Self-host fonts/assets** (no third-party IP transfer).
- **Note:** penalties are severe (DPDPA max ₹250 cr; ₹200 cr caps for breach-notification and children's-data). Treat children's-data design as conservative-by-default until final rules publish (framework phasing through ~2026–2027).

---

## 13 — HACKATHONS & APPLIED ENGAGEMENT — PHASE 2

- Cohort/event-based building, judged, mentored — incompatible with self-paced Phase 1, ideal for the premium tier.
- **Strategic coherence:** maps to the existing capstone + Builder Cohort → internship pipeline, and to the **Naan Mudhalvan hackathon mandate** (portability for future empanelment). Reuse the vault's hackathon design templates.

---

## 14 — PHASE 1 vs PHASE 2 MASTER SPLIT

| Capability | Phase 1 (2–3 wks) | Phase 2 (B2B-ready / ₹40k) |
|------------|-------------------|-----------------------------|
| Learning core | Modules (2 pillars), 95% mastery gate, 810-bank assessments | Spaced repetition, adaptive sequencing, full curriculum |
| Tutor | Grounded RAG + citation + abstention + style modes + escalation | RAGAS-in-CI, guardrail hardening, multi-model routing |
| Doubt resolution | AI tutor + human-escalation queue | Peer community/forum (if wanted) |
| Gamification | Trophy.so (XP/streaks/badges/leaderboard, no PII) | In-house migration; leagues/quests/friend-streaks |
| Analytics | Full chat capture + basic dashboards | Learner modeling, knowledge tracing, misconception detection |
| Governance | Substrate (audit, lineage, model log, consent, in-region) | Browsable NIST-RMF transparency walkthrough |
| Multi-tenancy | Seams (tenant_id + RLS) | White-label, SSO, admin dashboards, authoring, deploy |
| Voice | — | Cascade tutor (Tamil/Indian-English validated) |
| Certificates | PDF + verify URL | Verifiable credentials (Open Badges 3.0) |
| Engagement | — | Hackathons, capstones, mentorship |
| Inference | Bedrock Mumbai | Bedrock Mumbai (+ per-college residency confirmation) |

---

## 15 — PHASE 1 BUILD PLAN (2–3 WEEKS)

### 15.1 Two parallel workstreams (both must finish together)
- **Engineering (5):** the platform — *a beautiful empty platform is a failure if content lags.*
- **Content (AG → Sharmila):** the two pillars authored into modules + assessments mapped. **This is the long pole.**

### 15.2 Founder-load flag (Founder Risk Model — Vector 4, Strategic Diffusion)
Content + platform architecture + knowledge-base supply + the marketing founder-shoot converge on AG in the same window. Mitigation: scope Phase 1 content to *only the two promised pillars + what completion needs*; define the **Sharmila handoff trigger** (AG templates module structure → Sharmila populates). Hold the 8 hr/week Academy cap; this is the moat-protection discipline.

### 15.3 Milestones
1. **M1 — Foundations (days 1–4):** stack scaffold on existing repo; tenant_id + RLS seams; Bedrock Mumbai + LiteLLM wired; vault ingestion → pgvector; auth + consent (DPDPA) + audit-log substrate. *Content: pillar-one module structure templated.*
2. **M2 — Tutor core (days 4–9):** hybrid retrieval + rerank; grounded generation with citation + abstention; golden-set manual eval; escalation queue. *Content: pillar-one populated, assessments mapped.*
3. **M3 — Learning core (days 7–12):** modules render, progress + 95% mastery gate, assessments, completion → certificate (PDF + verify). *Content: pillar-two populated.*
4. **M4 — Gamification + analytics (days 10–15):** Trophy.so (pseudonymous events), Langfuse + Metabase dashboards, style-mode UI.
5. **M5 — Hardening + launch (days 13–18):** golden-set accuracy pass, a11y, performance, DPDPA review, RLS verification, soft-launch to first cohort.

### 15.4 Done = 
First cohort learning on a platform where the tutor is grounded and cited, completion is real (95%), nothing falls below the promise, and the governance substrate is capturing every decision. This is the testimonial-generating bar.

---

## 16 — TECH-COMPONENT SUMMARY (named)

| Layer | Phase 1 choice | Notes |
|-------|----------------|-------|
| LLM | Claude Sonnet-tier @ Bedrock Mumbai | Haiku-tier for cheap paths; route via LiteLLM |
| RAG | LlamaIndex / thin custom | Cleanest ingestion + attribution |
| Embeddings | text-embedding-3 / Cohere / BGE-M3 | BGE-M3 if self-host for residency |
| Reranker | Cohere Rerank / cross-encoder | +10–30% precision, ~50–100ms |
| Vectors | pgvector (Supabase) | Sufficient well beyond current scale |
| App | React 19 + TanStack Start + CF Workers | Existing stack |
| Data/auth | Supabase (Postgres, RLS) | Multi-tenant seams |
| Gamification | Trophy.so | Pseudonymous; revisit Phase 2 |
| Observability | Langfuse + Metabase OSS | Self-host on Postgres |
| Gateway | LiteLLM | Model-swap, cost, guardrails |
| Voice (P2) | LiveKit/Pipecat + Deepgram + ElevenLabs/Cartesia | Validate Tamil |
| Credentials (P2) | Open Badges 3.0 / VC | DigiLocker alignment optional |

---

## 17 — RISK REGISTER

| Risk | Impact | Mitigation |
|------|--------|------------|
| Tutor hallucination | Brand-ending on a governance platform | Citation + abstention + golden-set gate + escalation |
| Content lags engineering | Empty platform at launch | Parallel workstream; tight scope; Sharmila handoff trigger |
| Founder-load convergence | Launch slip + moat erosion | Vector-4 mitigation; 8 hr/week cap |
| Style prompting degrades accuracy | Wrong answers in casual register | Decouple style from facts; faithfulness checks across all modes |
| Bedrock setup overhead | Eats the 2–3 week window | Wire it in M1; fall back to gateway-routed direct API only if it blocks launch |
| Trophy PII/residency | DPDPA exposure + thesis conflict | Pseudonymous only; Phase-2 in-house migration |
| Multi-tenancy retrofit | Expensive rework | Seams in Phase 1 |
| Under-18 students (Phase 2) | DPDPA children's-data violation | 18+ default; guardian pipeline before any minor onboarding |
| Gamification over-reliance | Churn when rewards lapse | Tie XP to mastery, not activity |

---

## 18 — OPEN ARCHITECTURE QUESTIONS (to deepen in the project)

1. Embedding model final choice — managed vs self-hosted BGE-M3 (residency vs ops cost)?
2. Canonical-facts store design — separate index, structured table, or weighted chunks?
3. Escalation SLA + who staffs the mentor queue at scale?
4. Chunking strategy validation against the actual vault structure (YAML frontmatter, chapter layers).
5. Certificate verification page design + credential schema (forward-compatible with Open Badges 3.0).
6. Trophy.so event model + the Phase-2 in-house migration path.
7. Multi-tenant content model — shared canon vs per-college overrides (white-label authoring).
8. Voice persona + Tamil/Indian-English vendor bake-off (Phase 2).
9. Learner-modeling approach (BKT vs DKT) and the data it needs captured from Phase 1.
10. The governance-walkthrough dashboard UX — what students actually see and tour.

---

## 19 — VISION / STRATEGY / TACTICS / NEXT STEPS

- **Vision:** a bespoke, governed AI learning platform that is simultaneously the product, a live governance teaching artifact, and a multi-college-deployable Phase-2 asset.
- **Strategy:** invest Phase 1 depth in the grounded tutor + real completion + governance substrate (the testimonial engine); defer everything premium/B2B to a Phase 2 that justifies ₹40k; build the seams (multi-tenancy, audit, gateway) now to avoid retrofits.
- **Tactics:** existing stack + pgvector + Bedrock Mumbai + LiteLLM + LlamaIndex; Trophy.so quick-win; Langfuse/Metabase from line one; parallel content workstream with a Sharmila handoff trigger.
- **Immediate next steps:** (1) stand up this doc as the new project; (2) deepen the open questions in §18; (3) template the two-pillar content structure (founder) and trigger the Sharmila handoff; (4) M1 engineering scaffold + Bedrock wiring; (5) golden Q&A set assembled from the 810-bank for the accuracy gate.

---

*End v1.0. This is the foundation; architect deeper in the dedicated project against §18.*
