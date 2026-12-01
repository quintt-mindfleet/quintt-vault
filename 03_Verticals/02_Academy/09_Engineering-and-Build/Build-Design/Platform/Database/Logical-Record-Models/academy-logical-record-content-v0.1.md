---
title: "Academy Logical Record Model — Publication, learning assets and retrieval"
version: "0.1"
status: draft
---

# Publication, learning assets and retrieval

**Logical owner(s):** Curriculum / Learning / Persona. Sources: [[academy-build-data-content-learning-integrity-v0.1]]; [[academy-transaction-content-publication-v0.1]]; [[academy-quality-requirements-batch-approval-v1.0|D-580]] approves quality requirements at working scope. This expands earlier working record/integrity packs; existing controlled decisions prevail.

| Conceptual record | Minimum facts / relationships to resolve | Ownership and transition condition | Important invariant / limit |
|---|---|---|---|
| Authored content version | Source, programme, version, author/reviewer references and draft state. | Curriculum controls the source and applicable human review. | A draft or vault file is not automatically published production or persona knowledge. |
| Publication / withdrawal | Version, authorised review, effective publication or withdrawal and attributable change evidence. | Authorised human approves material content corrections. | Keep version lineage; stale index or file reference cannot make withdrawn content current. |
| Asset and representation | Published source/version, protected object or approved representation reference, intended purpose and update/withdrawal status. | Resource owner enforces object and retrieval access independently. | An embedding hit or asset URL is not permission; provider/model/representation is not selected. |
| Learning activity | Learner/account, programme/version, authorised activity and progress-source evidence. | Learning tracks applicable progress separately from assessment. | Free first-two AG/FDE lesson preview requires email verification and excludes a teaching Tutor; version continuity remains open. |

**Open design:** Publication fields, conversion, asset storage, index invalidation and retention require later decisions.

**Boundary:** These are logical fact groupings, not a table list, wire contract, physical keys, column types, mandatory nullability, SQL or permission grant. Record/event histories and current views may later be represented differently. Field minimisation, actual schema, authority, retention and independent DB/file/tool enforcement require approval. Candidate tests are unexecuted; no development or data processing authorised.
