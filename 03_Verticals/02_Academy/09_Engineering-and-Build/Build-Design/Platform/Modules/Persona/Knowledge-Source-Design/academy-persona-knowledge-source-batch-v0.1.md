---
title: "Academy — Persona Knowledge Source Design Batch"
version: "0.1"
status: draft
---

# Persona knowledge source design — eight source families

Following [[academy-experience-requirements-batch-approval-v1.0|D-569]], these eight designs, approved at working scope under [[academy-persona-knowledge-source-batch-approval-v1.0|D-570]], extend full-scope retrieval design beyond curriculum. They identify possible sources, permitted-purpose questions, provenance, independent permission checks and unexecuted negative examples. They do **not** approve admission or assert every source will be embedded, used by every persona, or exposed to any model.

| Source family | Design draft |
|---|---|
| Published curriculum and prepared learning assets | [[academy-persona-source-curriculum-v0.1|Read source design]] |
| Policy, programme rules and internal governance | [[academy-persona-source-policy-governance-v0.1|Read source design]] |
| Identity, membership and organisation facts | [[academy-persona-source-identity-organisation-v0.1|Read source design]] |
| Payments, invitations, entitlement and credit | [[academy-persona-source-commerce-entitlement-v0.1|Read source design]] |
| Learner activity, progress and conversations | [[academy-persona-source-learning-personal-v0.1|Read source design]] |
| Submissions, assessor material and outcomes | [[academy-persona-source-assessment-v0.1|Read source design]] |
| Support, sensitive cases and denial records | [[academy-persona-source-support-safety-v0.1|Read source design]] |
| Operational evidence, incidents and technical material | [[academy-persona-source-operations-v0.1|Read source design]] |

## Cross-cutting boundaries

- [[academy-corpus-and-persona-knowledge-boundary-v1.2|Locked corpus v1.2]] governs admission, routine review, protected assessment, correction and denial routing. Existing `agent_scope`/classification and locked inherited technical ADRs remain applicable pending controlled reconciliation; this batch does not silently amend them.
- Public programme explanations, protected internal sources and current operational facts have different owners and permissions. Structured authoritative queries may be more appropriate than semantic indexing; neither approach is selected here. A model’s general knowledge is not authorised Academy production data.
- Check authorised source/version, current actor/persona/purpose and independent database, file and tool access before use; unknown approval or permission fails safe. India learner-data storage and AI-processing target and limited fictional educational project exception require verification under existing controls; no provider is selected.
- These eight families are a planning partition, not an exhaustive inventory or authority to admit entire categories. Detailed data flows, location, consent/notice, retention, model evaluation, human reviewer capacity and conflicts with inherited ADRs must be resolved. No data ingestion, code, tests or release is authorised.
