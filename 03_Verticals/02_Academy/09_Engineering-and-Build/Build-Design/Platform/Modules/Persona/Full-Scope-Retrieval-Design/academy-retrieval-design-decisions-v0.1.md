---
title: "Academy Full-Scope Retrieval — Decision preparation and completion gaps"
version: "0.1"
status: draft
---

# Decision preparation and completion gaps

**Working design, not implementation authority.** [[academy-corpus-and-persona-knowledge-boundary-v1.2|Locked corpus v1.2]], [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0|L2 admission and retrieval]], [[academy-authorization-architecture-v1.6|authorisation architecture]] and later controlled amendments prevail. Source families below are candidates for individually approved purposes, not blanket ingestion or new permission. Unknown approval, classification, policy or access fails closed. No provider, embedding model, index, package, deployment or development is selected. Scenarios are unexecuted.

## Proposed comparison framework — no selection
| Choice | Candidate directions | Evidence needed before decision | Approval/dependency |
|---|---|---|---|
| Source access | Owner-checked live lookup for current transactional facts; approved bounded indexed corpus for suitable source material; hybrid per task. | Real source inventory, purpose, latency/accuracy and protected-boundary evidence; no evidence yet justifies embedding every family. | Source owner, Auth, privacy and technical authority; controlled locked-canon review. |
| Index and embedding | No semantic index for some use cases; PostgreSQL extension such as pgvector; external vector service. | Local Intel compatibility, AWS operation/location, isolation/filter guarantees, deletion, operational complexity, licence/version, cost and synthetic evaluations. | No product selected. Reconcile [[Academy-Platform-ADR-P002-Vector-Store-v1.0|P002]] and [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0|P003]] through their controlled process before selection. |
| Inference and processing | Separately evaluated local or regional provider per task/classification; no unauthorised fallback. | India learner-data direction, actual processing/routing and subprocessors, contracts, no unauthorised training, quality, cost and failure behaviour. | Review [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0|P001]] and applicable approvals; do not infer a provider approval. |
| Revocation and consistency | Owner check at read/send/output and a suitably enforceable coordinated policy; bounded links only where residual risk is acceptable and authorised. | Measure propagation and race windows, provider cancellation/retention, realistic access tests and unavailable-policy behaviour. | Security/privacy/operational authority and affected business owners; no invented guarantee. |
| Retention and deletion | Scoped lifecycle per source and derived destination, restricted holds and quarantine-on-restore. | Applicable law, location, deletion capability, backup and incident processes; qualified advice where required. | Privacy/legal and source-owner decisions; no invented duration or compliance claim. |

## Remaining detailed-review gates
Catalogue actual sources and purpose-specific admission; resolve locked ADR/canon conflicts explicitly rather than silently amending; define source/identity contracts and physical boundaries; confirm reviewer and operator capacity; specify consent or other lawful basis; quantify quality, risk, cost and recovery; create and approve test designs and acceptance criteria. Map these to the [[academy-tech-pmo-authoring-and-delivery-register-v0.1|Tech PMO]] and [[academy-completion-criteria-foundations-v0.1|foundation completion criteria]]. None of these checks has been run and this batch is not a completed detailed design. Founder-led frontend/onboarding and explicit approval of completed Tech PMO precede development in a separate chat; release is a separate decision.
