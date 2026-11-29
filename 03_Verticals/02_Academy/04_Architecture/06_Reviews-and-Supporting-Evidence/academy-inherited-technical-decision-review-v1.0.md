---
title: "Academy — Inherited Technical Decision Review"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-inherited-technical-decision-review-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
related: ["[[academy-architecture-reconciliation-register-v0.1]]", "[[academy-authorization-architecture-v1.2]]", "[[academy-tutor-architecture-v1.2]]", "[[academy-corpus-and-persona-knowledge-boundary-v1.1]]", "[[academy-data-boundaries-and-interface-contracts-draft-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/academy-inherited-technical-decision-review-v1.0.md"
tags: [academy, architecture, adr, reconciliation, locked]
---

# Academy — Inherited Technical Decision Review

> **Founder-approved initial review and recommendations, not a controlled amendment or technology selection.** The Founder requested the next authoring batch. This review examines P001, P002, P003 and the historical data/RLS model individually against selected current locked foundations. It does not resolve authority disputes, waive inherited controls, approve products, change locked sources or authorise implementation. Other inherited ADRs, source versions and individual decision rows remain to be reviewed.

## 1. Summary for Founder

The older documents contain useful protections, but some prescribe specific technology or data handling that conflicts or needs reconciliation with the redesigned Academy. **Recommendation:** preserve the underlying privacy, isolation, approved-content and evaluation protections; resolve each incompatible technical clause through an individually scoped controlled amendment after confirming its authority. Do not select a production provider simply because a legacy document named one, and do not remove numerical evaluation gates merely because newer documents leave stack choices open. No immediate selection is required to continue drafting.

| Item | What the older document says | Current source / tension | Approved review recommendation; source amendment remains separate |
|---|---|---|---|
| [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0|P001]] — inference and gateway | Frontmatter `locked` v1.0.2; body calls it draft awaiting co-review/Founder approval. Decision table names Bedrock Claude Mumbai, permanent LiteLLM on Fly Mumbai for all model calls, and Nomic embedding. Architecture diagram also describes logging prompt and answer. | [[academy-tutor-architecture-v1.2|Tutor Architecture]] §2 expressly identifies a conflict between earlier mandatory production LiteLLM and later local-only direction; §3.8 retains AWS-first and location/terms checks. [[academy-persona-foundation-architecture-v1.0|Persona Foundation]] §6 requires separately assessed models and minimised traces, not default full-chat logging. | Confirm status/history and exact inherited obligations. Propose scoped amendment of incompatible production gateway/hosting and blanket content-logging clauses, while retaining independently checked permissions, actual residency/terms review, model suitability, portability and relevant evaluation. No production model, provider, gateway or migration is selected. |
| [[Academy-Platform-ADR-P002-Vector-Store-v1.0|P002]] — corpus store | Frontmatter `locked`; body says draft awaiting co-review/approval. Decision table specifies Supabase Postgres/pgvector India, tenant RLS and a corpus description including an assessment bank; diagram shows reranker. | [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus Boundary]] §§2–3 and Authorization require separately scoped admission and protected assessment material. Current SYS-11 direction is AWS-first, PostgreSQL-centred, but not an approved Supabase production choice. P003 expressly supersedes P002's Phase-1 reranker depiction. | Confirm status and review source-by-source corpus content before any ingest. Do not interpret old assessment-bank wording as permission for Tutor to retrieve keys or protected assessment material. Propose controlled store/corpus amendment if needed; preserve isolation, admission gates and P003 reranker ruling. No Supabase access is authorised. |
| [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0|P003]] — retrieval and evaluation | Frontmatter and body say Accepted; heading-aware chunking, target 512 tokens, 15% overlap, max 768; top-k 8 per path, similarity floor 0.70, minimum 2 chunks; RRF k=60 equal weights; no Phase-1 reranker. Four RAGAS gates use ≥: faithfulness .90, answer relevancy .85, context precision .80, context recall .80, each build before deploy; golden questions cover all modules and abstention. | Current Tutor direction supports proportionate risk-based testing and authorised content, but does not itself amend P003's numerical gates. **D-122/126** prefer minimal representative testing and investigating automation for full scenarios; they do not erase P003. | Carry all accepted numbers and gate framing as inherited constraints unless formally amended. Check measurement definitions, golden set, modern programme scope, feasibility and evidence; propose an explicit replacement only if incompatible, after impact review and Founder approval. No claim the old targets have been validated or tests executed. |
| [[Academy-Platform-Data-Model-and-RLS-v1.0|Historical data/RLS]] | Frontmatter says Accepted v1.2.1 while body §1 says Accepted v1.0 and Founder-locked; §2 assumes phase-one single-tenant operation and identity derived from `auth.uid()`. §4 includes tenant-wide admin and assignment-scoped assessor policies; §5 specifies write-before-respond. | Authorization §§2, 8 requires distinct B2C/each-B2B accounts, separately checked persona/service identities, purpose and scoped privileged/sensitive access; Persona Foundation §6 requires traceable correction and lawful disposal. The [[academy-data-boundaries-and-interface-contracts-draft-v1.0|approved conceptual boundaries]] flag these differences. | Confirm status/version and compare each relevant policy/class, not just platform names. Retain database-enforced deny-by-default, assignment checks, trace integrity and fail-closed obligations; resolve tenant-wide administrative access, actor context and lawful retention/correction via controlled changes. No SQL or schema is approved here. |

## 2. Source and implementation cautions

- P001's historical assertions about provider training, logging, data residency or legal compliance are **not verified current provider terms**. Assess the actual chosen service, data flow, backups and processing location, and obtain qualified privacy/legal/security review. India learner-data storage and AI processing remain the governing target; the limited US/EU fictional-project exception does not automatically include learner records or review conversations.
- P002's printed diagram and P003 disagree on Phase-1 reranking; P003 explicitly records that its no-reranking decision supersedes the older depiction. This is an existing specific reconciliation, not a new amendment in this review.
- P003 specifies a numerical gate on builds before deployment. Its scores do not substitute for permission, privacy, assessment and safety tests, and a model/provider change needs independent evaluation and approval. Do not invent acceptance evidence or a replacement threshold.
- Source status disagreement **does not prove** either P001/P002 was never approved or definitely remains operative unchanged. Review decision history and inherited canon, then document the decision and exact provisions affected. Do not blindly adopt later-sounding policy as automatic supersession.
- Other relevant inherited sources, including P007/P010 voice, assessment integrity and contract registry, are **not fully reconciled** here. Identify and inspect each before decisions within its scope. No all-ADR completion percentage is justified.

## 3. Decision and next authoring work

1. Prepare clause-level change proposals and dependency/impact records for P001, P002 and legacy RLS once authority and affected current sources are verified. Refer any conflict, including those in inherited canon, for human-controlled resolution; preserve previous versions.
2. Carry P003's listed parameters and thresholds into the test/evaluation planning backlog as **inherited, unverified constraints**, not an approved new stack or test result. If the Founder wants to change them, present measured alternatives and a controlled amendment.
3. Draft concrete data, tool and service contracts against the approved conceptual boundaries without implementing them. Specify independently enforced actor and purpose, time-sensitive authorisation, scope, failure, denial review, safe retry, privacy and trace for each.
4. After separately authorised inventory, evaluate actual existing resources and providers. Credit/billing data alone cannot establish live assets, location, rights, availability or credit eligibility.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Reviewed selected legacy P001/P002/P003 and data/RLS clauses against current foundations; documented conflicts and proposed follow-up without amending sources. |
| v1.0 | 2026-11-23 | Founder approved this initial review/contract batch at its stated scope; draft preserved. Source amendments, detailed implementation, tests and release gates remain separate. |
