---
title: "Academy — Inherited Technical Clause Reconciliation Review"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-inherited-technical-clause-reconciliation-review-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-inherited-technical-decision-review-v1.0]]", "[[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]", "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]", "[[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]]", "[[Academy-Platform-Data-Model-and-RLS-v1.0]]", "[[academy-postgresql-enforcement-policy-design-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/03_Architecture-Reviews/academy-inherited-technical-clause-reconciliation-review-v1.0.md"
tags: [academy, architecture, technical, reconciliation, review, locked]
---

# Academy — Inherited Technical Clause Reconciliation Review

> **Founder-approved selected-clause review (D-430); not a source amendment or technology selection.** This follows [[academy-inherited-technical-decision-review-v1.0|the approved initial inherited review]] and compares selected provisions in P001, P002, P003 and the historical data/RLS source with current Academy foundations and policy designs. It is not a full audit of inherited canon, proof of actual AWS/Supabase resources, provider terms, a database test or build readiness. Historical sources remain unchanged; each material conflict needs its own controlled resolution.

## 1. What the Founder needs to know

Older documents contain useful controls but also specific technical choices and status inconsistencies. **Do not simply adopt or discard them.** Preserve isolation, approved-content boundaries, human-controlled changes, required trace and evaluation gates while confirming authority and resolving incompatible clauses individually. In particular, do not choose a production inference gateway, vector store or identity/RLS mechanism merely to make the architecture diagram complete. The present review records evidence and next steps; it does not change the approved rules.

The archival **location** of these documents is not by itself proof that every decision was revoked. P001/P002 frontmatter calls them locked while their body banners say draft awaiting co-review/Founder approval; G1/G2/G5 in the legacy data model and P003 explicitly describe Founder decisions. Their provenance and authority need individual investigation, not an automatic conclusion from either label.

## 2. Specific provisions and reconciliation work

| ID | Historical clause and evidence | Current boundary / actual tension | Recommended authoring and verification |
|---|---|---|---|
| TR-01 | [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0|P001]] frontmatter `locked` v1.0.2, banner says `DRAFT`; Decision names Bedrock Claude Mumbai and permanent LiteLLM on Fly Mumbai for all application model calls. | [[academy-tutor-architecture-v1.2|Tutor Architecture]] §2 identifies production LiteLLM tension with later local-only direction. [[academy-persona-foundation-architecture-v1.0|Persona Foundation]] §6 requires independently assessed persona/task models; AWS-first does not select a production model or gateway. | Check the historical decision trail and exact current authority. Prepare a clause-specific controlled proposal if a change is needed; keep production gateway/model open and retain traceable portability and approval protections. No live provider assessment has occurred. |
| TR-02 | P001 Decision names self-hosted nomic-embed-text v1.5; its Architecture depicts full prompt and answer in Langfuse, while also stating no prompt logging at the backend. | The [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus Boundary]] and Persona Foundation require permitted content and minimised purpose-scoped traces, not routine full-chat logging. P001's separate diagram and backend statements cannot be assumed to establish present provider terms or data handling. | Reconcile embedding/model and logging clauses separately. Preserve independently approved task-specific model selection, India processing target and minimised traces; inspect actual terms and locations only with separately authorised evidence. Do not silently remove or approve logging obligations. |
| TR-03 | [[Academy-Platform-ADR-P002-Vector-Store-v1.0|P002]] frontmatter `locked` v1.0.1 but body calls it draft; Decision names Supabase Postgres/pgvector India, tenant RLS and a corpus including an assessment bank. | AWS-first/PostgreSQL-centred direction does not select Supabase production; protected assessment material and answer keys require independent purpose and access controls. P002's corpus listing is not itself permission to expose assessment items to a Tutor. | Verify provenance and applicable corpus sources, classify intended material and access before any ingest. Propose a narrowly scoped store/corpus correction only after authority and impact are established; preserve independent isolation. No Supabase access or corpus inspection occurred. |
| TR-04 | P002 Architecture/Interfaces depicts a reranker; [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0|P003]] D-B3 and Supersession note expressly state no Phase-1 reranker and identify the older depiction as superseded on that point. | This is an **existing explicit narrow reconciliation**, not evidence that all P002 is superseded or a new approval to pick a stack. | Carry the P003 no-reranking Phase-1 clause until an authorised change; reconcile remaining P002 scope separately. |
| TR-05 | P003 D-A1/A2: section-anchored heading-aware chunking with listed metadata; target 512 tokens, 15% overlap, maximum 768. D-B1/B2: top-k 8 per path, similarity floor 0.70, minimum 2 chunks, RRF k=60 and equal weights. | P003 body and frontmatter say accepted; current A11 and later general testing directions do not themselves change these parameters. Historical tenant and corpus assumptions still need comparison with current actors, content and access restrictions. | Treat as inherited constraints pending specific resolution; document dependencies and approved content/security filters. Any incompatible tuning or replacement needs a controlled proposal, not an inferred waiver. No deployment or evaluation result exists. |
| TR-06 | P003 D-C1/C2 requires, before each build deployment, RAGAS faithfulness ≥0.90, answer relevancy ≥0.85, context precision ≥0.80 and context recall ≥0.80, with golden questions covering curriculum modules and abstention. | Current risk-focused test directions do not automatically supersede these explicit gates. Scores do not independently demonstrate permission, protected assessment, cross-organisation isolation or safety. | Carry the thresholds and every-build gate into the evaluation backlog. Define metric version, representative synthetic fixtures, calculation, human review and evidence before using them. Propose any change separately; none of these tests has run. |
| TR-07 | [[Academy-Platform-Data-Model-and-RLS-v1.0|Legacy Data/RLS]] frontmatter v1.2.1 vs body §1 accepted v1.0; §§2/4 and G1 derive identity/tenant from `auth.uid()` and rule scoped-JWT retrieval; it describes initial single-tenant operations. | [[academy-authorization-architecture-v1.2|Authorization]] requires separate direct and each organisation account, distinct persona/service actors and independently scoped operations. [[academy-postgresql-enforcement-policy-design-v1.1|Enforcement v1.1]] requires actual DB policy enforcement plus independent other boundaries. The historical JWT decision cannot simply be adopted or silently discarded. | Recover G1/version authority and map trusted identity/context, pooled connection reuse and bypass paths against current account/persona rules. Propose a specific amendment if inconsistent; do not pick Cognito, JWT or RLS implementation now. |
| TR-08 | Legacy Data/RLS §4 allows tenant-wide admin in STUDENT-SELF, assignment-scoped assessors and a service/insert-only ledger; G2 specifies audit write before response with separate committed transaction and an error log/Founder alert; G5 defines a Quintuple-only cross-tenant read-only aggregated-view lane above RLS. | Current rules reject blanket sensitive access, require scoped independent checks, traceable correction and lawful disposal, and stop affected interactions on required trace failure. The legacy write-before-respond and G5 safeguards cannot be assumed equivalent to newer multi-persona, purpose/organisation-scoped controls or an approved current exception. | Preserve deny-by-default, assigned-assessor, trace integrity and fail-closed protections while mapping each legacy admin, G2 and G5 clause. Resolve human authority, lawful retention/correction, privileged bypass and independently enforced data/action boundaries through specific review before any contradictory choice. Do not treat an aggregation view as blanket permission. |

## 3. Decision history and open evidence

P001/P002 status banners conflict with their frontmatter; Data/RLS version labels differ. Their linked delivery-routing note, inherited umbrella and relevant decision history need examination before determining which exact claims apply. This review did not inspect every referenced engineering/canonical document or verify past conversations, live infrastructure or provider terms. P003's explicit reranker supersession is limited to that issue; P003's other numbers are not automatically superseded.

The [[academy-architecture-reconciliation-register-v0.1|reconciliation register]] and [[academy-authoring-completeness-and-readiness-register-v0.1|readiness register]] remain open. Do not conclude all other inherited ADRs, voice/assessment sources, access policies or programme content are reconciled based on these eight entries.

## 4. Recommended next batch

1. Investigate provenance and the specific inherited dependencies for P001, P002 and Data/RLS G1/G2/G5; prepare exact-clause impact records and a controlled amendment proposal for each genuinely conflicting authority. Do not amend a locked source based only on this draft.
2. Carry P003 evaluation and retrieval values as inherited constraints into an evidence plan; if a later design would change one, present the exact affected clause and independently justified alternative for approval. No replacement threshold is chosen here.
3. Define synthetic scenarios for identity/context reuse, privileged bypass, unauthorised corpus retrieval, trace failure and scoped review, with expected/actual evidence and human review when testing is separately authorised. Distinguish safety tests from retrieval-quality scores.

No database, provider, learner record or external system was accessed. No tests, migration, development, deployment or release are authorised by this review.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Compared selected inherited P001/P002/P003 and data/RLS clauses with current boundaries; documented eight scoped reconciliation items without amending sources. |
| v1.0 | 2026-11-23 | Founder approved the selected review (D-430); no inherited sources amended, tests executed or technology chosen. |
