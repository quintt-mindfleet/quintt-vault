---
title: "Academy — Inherited Technical Provenance and Resolution Batch"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-inherited-technical-provenance-and-resolution-batch-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-inherited-technical-clause-reconciliation-review-v1.0]]", "[[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]", "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]", "[[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]]", "[[Academy-Platform-Data-Model-and-RLS-v1.0]]", "[[academy-postgresql-enforcement-policy-design-v1.1]]", "[[academy-pmo-master-index-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/03_Architecture-Reviews/academy-inherited-technical-provenance-and-resolution-batch-v1.0.md"
tags: [academy, inherited, provenance, reconciliation, proposal, locked]
---

# Academy — Inherited Technical Provenance and Resolution Batch

> **Founder-approved bounded review and recommended direction (D-431), not an amendment or operational authorisation.** This is the next bounded batch following the approved [[academy-inherited-technical-clause-reconciliation-review-v1.0|TR-01–08 review]] (D-430). It investigates selected available written evidence, proposes clause-level dispositions and gives an unexecuted evaluation backlog. It does not establish complete history, replace source documents, choose production services, access a database, run tests or authorise development, migration or release.

## 1. Plain-English recommendation

The records show **several decisions from different phases**, not one consistent, verified picture of today's system. We recommend retaining the safety and retrieval-quality safeguards, while putting the old provider, hosting and identity choices through explicit clause-by-clause resolution. Do not treat a later hosting plan as proof a migration occurred, or infer that a new local-first build automatically cancels a prior accepted requirement.

**Trade-off:** reusing old vendor and identity specifics could save design work but risks privacy, access and operational mismatch; declaring them all obsolete would remove potentially binding safety gates without evidence. A narrow controlled resolution preserves safeguards and keeps genuinely unresolved technology choices open. The next step is to resolve required authority/provenance and prepare exact replacement text for each affected source, not to edit everything at once.

## 2. Evidence and limits

| ID | Written evidence examined | What it supports / does not establish |
|---|---|---|
| PV-01 | [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0|P001]] frontmatter locked v1.0.2, body banner draft awaiting Mano co-review and Founder approval; its Decision names Bedrock/Claude Mumbai, permanent LiteLLM on Fly Mumbai and nomic embedding. [[Platform-Architecture-ADR-v1.0|Platform umbrella]] §4.3 describes Mano co-authoring and Founder approval for sub-ADRs. | P001 has inconsistent status indicators and explicit proposed choices; the umbrella describes a process but does not prove it happened for this ADR. A full approval trail remains to be found. No independent Mano co-review is claimed. |
| PV-02 | [[Vertical-Core-Docs-Linkage-Registry-v1.0|Linkage Registry]] §§Decision and document map reports the older programme target as AWS and says P001's LiteLLM host moves to EC2 as configuration while retaining its seam. [[ADR-ENG-002-AWS-Demo-Hosting-v1.0|ENG-002]] Decision and changelog v1.5 document an older lift-and-shift and later recorded RDS migration re-approval; body §Alternatives still describes RDS as rejected. | This is evidence of evolving **historical programme decisions**, including internal body/changelog tension, not proof of current resources, completed migration, or authorisation for the fresh build. Registry host treatment does not settle the later local-only gateway direction or P001's status. Migration, RDS/Aurora and production choice remain open in the present Academy baseline. |
| PV-03 | [[Academy-Platform-ADR-P002-Vector-Store-v1.0|P002]] frontmatter locked v1.0.1; body banner and v1.0.1 changelog say draft. Decision names Supabase pgvector and a corpus including an 810-question assessment bank; its scope excludes Qdrant persona memory. | Explicitly recorded but ambiguous authority; no conclusion that every vector corpus is covered, that protected answers may be indexed for Tutor use, or that a current Supabase project or data exists. |
| PV-04 | [[Academy-Platform-Data-Model-and-RLS-v1.0|Historical Data/RLS]] frontmatter v1.2.1, §1 accepted v1.0 and §§8–10 expressly record Founder choices G1/G2/G5. §4 assigns policy classes, including tenant-wide admin and assignment-scoped assessors. | Specific choices are documented as accepted; the version-label mismatch does not itself erase them. The authority and applicability of each to a new build need reconciliation against later boundaries and any intervening approved changes. |
| PV-05 | [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0|P003]] Status and D-A1–D-C2 explicitly state accepted values; its Supersession note names only P002's Phase-1 reranker depiction. | P003 provides direct documentary evidence for accepted retrieval and evaluation constraints and a narrow supersession. No wider P002 or P003 cancellation follows. Numbers below are inherited gates, not measured results. |

**Coverage limit:** These named records were inspected, not every referenced decision, original approval conversation, engineering plan, legal agreement or deployed system. Their historical claims are not independent current-state verification. Where authority remains ambiguous, preserve the evidence and surface it for a properly authorised decision.

## 3. Recommended clause-level resolutions — direction approved, application separate

These recommendations were approved as a direction (D-431) for future controlled instruments. They do **not** change the sources. Before application, identify every affected provision and the correct approval/co-authoring route; preserve the originals and assess downstream impact.

| ID / exact historical provision | Proposed disposition and retained control | Alternatives / trade-off and downstream impact |
|---|---|---|
| PR-01 — P001 Decision: Bedrock Claude, permanent Fly LiteLLM for all calls | Recommend a specific replacement of mandatory provider/model/host/gateway selection with **production selection open**, independent model/task, privacy, residency and fallback assessments and human-controlled change. LiteLLM is a local testing direction, not automatically a production choice. Preserve portability, approved India processing boundaries and swap evaluation/Founder approval where applicable. | Keep old mandatory stack: simpler continuity but conflicts with later direction and assumes unverified terms; blanket removal loses portability safeguards. Check P003 D-B3's gateway/residency reference, Tutor/infra architecture, ENG-002 and existing contracts before any formal change. |
| PR-02 — P001 Decision embedding `nomic-embed-text v1.5`; Architecture depicts prompt/answer in Langfuse | Separate the embedding choice from observability: propose no mandatory new embedding model/provider pending assessment, with approved content, location and quality controls. Propose trace participants, purpose, permission and outcome; record content only when separately justified and authorised. | Keeping full-turn logging by default creates privacy/exposure risk; removing required trace would weaken accountability. P003 D-A2 refers to nomic's ceiling and any embedding change needs explicit compatibility/evaluation review, not automatic adjustment of P003 values. |
| PR-03 — P002 Decision vector store and corpus, including assessment bank | Propose store/provider remain open while preserving PostgreSQL enforcement where applicable, separately enforced other boundaries and scoped authorised retrieval. Explicitly exclude protected assessment content/answers from ordinary Tutor retrieval unless a separately authorised purpose and controls permit it. Review corpus item by item; this does not classify the entire bank. | Retain unconditional historical corpus listing: simpler but risks disclosure; exclude all assessment material without classification could remove authorised learning material. Impact corpus boundary, P003, ingest and assessment contracts; preserve Qdrant separation as an unverified historical constraint pending separate review. |
| PR-04 — Data/RLS §§2, 4 and G1 `auth.uid()`, scoped JWT and tenant model | Propose replacement of mandatory identity/context mechanism **only after** confirming authority and design compatibility; require independently verified actor, account/organisation, purpose and operation, DB-enforced isolation plus independent other boundaries, deny on missing/conflicting context and no pooled-context leakage. | Keep G1: concrete and historically ruled but assumes a particular identity path; switch now: premature and risks losing its no-bypass safeguard. Map pooled connections, service credentials, personas and authorisation per operation; Cognito/JWT/provider remain open. |
| PR-05 — Data/RLS §4 STUDENT-SELF tenant admin, ASSESSOR and ledger classes | Propose purpose- and assignment-scoped human/service access, no blanket sponsor/admin raw answers or chat access; independently authorised corrections and lawful disposal with traceable governance. Retain assignment restrictions, integrity and deny-by-default. | Tenant-wide admin simplifies operations but exceeds current default; strict immutable-without-exception conflicts with lawful disposal/correction. Any exception and enforcement mechanism require independent authority, retention/legal review and affected-design updates. |
| PR-06 — Data/RLS G2 committed audit write before response and separate error/alert path | Preserve the historical write-before-respond safeguard while mapping its exact operation scope against current stop-on-required-trace-failure rules. Recommend no weaker substitute or outage bypass without an explicit controlled decision, transactional failure/recovery analysis and independent controls. | Exact legacy transaction may be unsuitable for every future action, but dropping it before a replacement is specified risks unrecorded actions. Determine separate error-path failure, completed/unstoppable actions, recovery and Founder alerts before any clause amendment. |
| PR-07 — Data/RLS G5 cross-tenant `quintuple_command_ro`, view-only, self-audited, separate credentials | Treat G5 as a specific historically ruled privileged design, **not** a general permission or a current deployment choice. Preserve no Tutor use, view-only least privilege, separated credentials and read audit while proposing explicit individual purpose, organisation/legal scope, privacy minimisation and independent approval for any future cross-tenant access. | Blind reuse risks broad sensitive access; deleting the lane without reviewing dependent reporting may lose a controlled operational path. Check G5, P004 and C6 dependencies before authoring a change; no privileged lane is granted here. |

If a proposal changes a currently accepted source, prepare a controlled amendment identifying exact original text, replacement text, all impacted files, authority and rollback/archive treatment. P001/P002 ambiguity requires provenance resolution; P003 and Data/RLS explicit Founder rulings must not be silently overwritten. Founder approval covers this **review and recommended direction only**, not source changes beyond any separately approved proposal.

## 4. Inherited P003 evaluation backlog — no execution

| ID | Inherited baseline | Evidence to design before separately authorised execution |
|---|---|---|
| EV-01 | D-A1/A2 section/heading anchored; 512 target, 15% overlap, 768 hard maximum; required source/tenant/agent metadata. | Trace synthetic chunks to authorised source sections; expected split/overlap, omissions and metadata versus actual, dataset and reviewer. No re-embedding or ingestion is authorised. |
| EV-02 | D-B1/B2 top 8 per path, similarity floor 0.70, minimum 2, RRF k=60 equal weights; D-B3 no Phase-1 reranker. | Design retrieval and abstention cases, including fewer-than-two eligible chunks and out-of-scope queries. Define compatible scoring and deterministic expected outcomes before testing; record actual and review later. |
| EV-03 | D-C1 every-build pre-deploy RAGAS faithfulness ≥0.90, answer relevancy ≥0.85, precision ≥0.80, recall ≥0.80; D-C2 golden set covers all curriculum modules, out-of-scope and apparatus-seeking abstentions. | Specify metric/library versions, dataset provenance and permitted synthetic examples, scoring/aggregation, evaluator, results and human sign-off. Correct abstentions must be evaluated appropriately; no invented metric computation or substitute thresholds. No build, test suite or result is asserted. |
| EV-04 | Retrieval quality does not prove authorisation. | Separately design synthetic allow/deny, cross-organisation and direct-account isolation, protected assessment, pooled context reuse and privileged bypass cases, required trace failure, kill switch/recovery and purpose-scoped review. Record expected/actual, run conditions and independent human review; failures block affected capability under approved rules. |

Any requested change to P003's numerical values, no-reranker ruling or every-build gate needs exact-clause impact and authorised controlled amendment; no waiver or replacement is proposed here. Full deployment gates and broader A11 source trace remain open.

## 5. Next steps

1. Request CTO co-authoring or other independent expert/legal review as required by the actual amendment path, not as a claim already fulfilled.
2. Assemble a source-by-source amendment package with exact replacement text and dependency checks, starting with the highest-risk identity/access and protected-corpus clauses. Resolve P001/P002 status and engineering history evidence before asserting supersession.
3. Convert EV-01–04 to a separately authorised test plan only when a build and execution are permitted. Record no test as passed until evidence and required human review exist.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Recorded selected written provenance, seven bounded proposed dispositions and an unexecuted P003/safety evaluation backlog. |
| v1.0 | 2026-11-23 | Founder approved the stated scope under D-431; source application remains conditional, and no tests or operational work are authorised. |
