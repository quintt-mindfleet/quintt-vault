---
title: "Academy Dependency Plan — Retrieval and legacy ADR reconciliation preparation"
version: "0.1"
status: draft
---

# Retrieval and legacy ADR reconciliation preparation

**Decision preparation only.** [[academy-technical-options-batch-v0.1|Existing options]], [[academy-tech-dependency-candidate-register-v0.1|candidate metadata]], [[academy-retrieval-design-batch-v0.1|retrieval design]] and controlled requirements apply. Recommendations are comparison baselines, not approved technology, a version pin, a deployment, an installed dependency or authorisation to develop. No product tests or benchmarks have run. Verify compatibility, current support, security, legal terms and actual operating cost before selection.

## Specific differences requiring controlled review
[[academy-corpus-and-persona-knowledge-boundary-v1.2|Corpus v1.2 §3]] expressly requires individual reconciliation of P001–P003 and inherited canon before relevant technology selection. Archive location is not a blanket override. The following is a conflict/worklist, not an amendment or a ruling that a predecessor no longer applies.

| Source | Specific historical clause | Current direction / decision needed |
|---|---|---|
| [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0|P001]] Decision | Names Bedrock/Claude, LiteLLM on Fly and nomic-embed-text, with self-hosted destination and model-swap gate. Frontmatter says locked while the body says draft awaiting co-review; its own provenance/status needs clarification. | Corpus v1.2 names no model/provider/embedding selection and requires reconciliation. Verify authority, actual scope, location/terms, gateway and evaluation conditions; prepare controlled amendment if appropriate. Do not assert any old deployment exists. |
| [[Academy-Platform-ADR-P002-Vector-Store-v1.0|P002]] Decision | Names pgvector in Supabase Postgres for a curriculum-only Tutor corpus and separate Qdrant persona memory; includes other historical infrastructure claims. | Full-scope source-family design evaluates appropriate source-specific methods and does not approve indexing all operational or private information. Reconcile actual use cases, separation and storage technology before selection; do not automatically import pgvector or Supabase. |
| [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0|P003]] Decision A–C | Specifies heading-aware chunks 512/15%/768, top-k 8, similarity floor 0.70, minimum 2, RRF 60, no phase-1 reranker, and four stated RAGAS gates. | These are historical locked values in that source, not adjustable defaults or proven appropriate for all source families. Evaluate validity, scope and metrics under controlled authority; do not silently replace them or claim tests passed. |

## Preferred evaluation direction, conditional
Use owner-controlled structured lookup for current operational facts; evaluate indexed retrieval only for separately admitted source/version/purpose with independent scope enforcement. Compare pgvector, an alternative index and no index per use case after protected-source, location and lifecycle requirements are defined. Keep semantic similarity separate from permission and current truth. Evaluate inference/model choice per task/classification with an adapter only if it can preserve provider-specific controls; verify actual region, routing, retention and no unauthorised learner-data training. These are proposed comparisons, not a new ADR decision.

**Decision packet must contain:** precise clause-by-clause affected sources and inherited dependencies; verified authority and owner; options including retaining existing rules; risks to existing protections; privacy/security and operating evidence; migration and rollback; proposed successor/amendment and explicit approval. No legacy repository, record or deployment is changed here.
