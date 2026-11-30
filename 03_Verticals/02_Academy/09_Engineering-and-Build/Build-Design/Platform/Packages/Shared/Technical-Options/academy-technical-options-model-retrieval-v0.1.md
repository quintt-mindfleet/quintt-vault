---
title: "Academy Technical Options — Models, knowledge retrieval and providers"
version: "0.1"
status: draft
---

# Models, knowledge retrieval and providers

**Decision-preparation draft** for DT-09, DT-12; expands [[academy-transaction-boundaries-batch-approval-v1.0|D-572]] and [[academy-tech-dependency-candidate-register-v0.1|candidate dependency register]]. Comparisons are logical trade-offs, not verified vendor claims or selected products. Existing approved decisions and locked ADRs prevail.

| Option | Potential benefit | Cost or risk to evaluate |
|---|---|---|
| Authorised structured lookups with curated source excerpts | Current operational facts can be obtained from their owner; clear provenance for selected materials. | Source-specific integration and bounded context selection require design. |
| Semantic retrieval over separately approved representations | May improve discovery across suitable authorised material. | Embedding leakage, stale versions, filtering, access rechecks, cost and inherited ADR reconciliation require evidence. |
| Hybrid structured and semantic approach | Can combine exact live facts with discovery from suitable sources. | More integration complexity; semantic similarity never authorises access or establishes current state. |

**Provisional evaluation direction:** design for full-scope source families and select retrieval method per purpose and approved source; avoid assuming all content should be embedded. Preserve locked corpus v1.2 and inherited ADR controls pending controlled reconciliation. Models are capabilities, not personas or human decision-makers; Founder review/denial routing remains.

**Evidence before choosing:** approved source/version admission and withdrawal, cross-tenant/object/tool negative cases, hallucination and injection evaluation, quality/latency/cost, permitted India learner-data processing/location and provider terms, fallback privacy and human review capacity. No model, vector store or provider selected or tested.

**Dependencies / hold:** admission, classification, consent/notice and tool-policy decisions precede any data use. Existing learner-data training and access restrictions are not waived.

## Approval boundary

Before selection, record the actual option versions, supported environments, evidence/date, trade-offs, costs, security/privacy, deciding authority, affected sources and controlled ADR or amendment as applicable. This brief authorises no installation, data use, development, testing, infrastructure or release.
