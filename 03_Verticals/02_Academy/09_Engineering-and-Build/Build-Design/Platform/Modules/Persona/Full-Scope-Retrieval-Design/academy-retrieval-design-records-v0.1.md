---
title: "Academy Full-Scope Retrieval — Logical records and provenance"
version: "0.1"
status: draft
---

# Logical records and provenance

**Working design, not implementation authority.** [[academy-corpus-and-persona-knowledge-boundary-v1.2|Locked corpus v1.2]], [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0|L2 admission and retrieval]], [[academy-authorization-architecture-v1.6|authorisation architecture]] and later controlled amendments prevail. Source families below are candidates for individually approved purposes, not blanket ingestion or new permission. Unknown approval, classification, policy or access fails closed. No provider, embedding model, index, package, deployment or development is selected. Scenarios are unexecuted.

## Logical information model
These are information needs, not a final schema, protocol or permission to store sensitive content in logs.

| Logical object | Minimum facts and constraints | Authority |
|---|---|---|
| Source and source version | Opaque source/version ID, owner, classification, provenance/rights reference, state and effective version. Separate current authoring and released versions. | Source owner; unknown state denies use. |
| Admission decision | Exact source/version, permitted task/purpose, scope and reviewer/decision evidence reference; status and validity. | Authorised human; decision is not a grant to a caller. |
| Derived representation | Source/version and admission references, transformation/version, destination and classification, lifecycle state, derivation time and integrity evidence. | Derivation owner; inherits at least applicable protection; a copy is never more authoritative than its source. |
| Fragment | Representation ID, stable bounded fragment ID/offset or equivalent, version and context sufficient for provenance. | Source classification and permissions apply to fragments and embeddings as well as full text. |
| Query evaluation | Request correlation, initiating user, persona/service, task/purpose, scope, policy version/decision reference and status; minimise or avoid raw queries. | Auth and source owner independently determine access; diagnostic access itself is restricted. |
| Propagation and deletion | Requested lifecycle action, affected derived destinations, status, acknowledged result, failures, legal hold and restore controls. | Source and data lifecycle owners; preserve appropriate evidence without claiming physical erasure prematurely. |

Candidate lifecycle: proposed → reviewed/admitted → representation prepared → active; source change/withdrawal → suspended for affected use → propagation/reconciliation → retired or separately re-admitted. Exact transitions, atomicity, legal hold, retention and error codes require selection. A failed update cannot activate an incomplete representation. Version references must not be replaced with latest silently where a learner is entitled to a specific approved version.

**Unexecuted probes:** version 2 is admitted while version 1 is withdrawn; a derived chunk points to the wrong version; the policy record is missing. No unverified material is released merely because a fragment matches.

**Open:** identifiers, data model and storage, partitioning, evidence retention, lineage audit and migration mechanics.
