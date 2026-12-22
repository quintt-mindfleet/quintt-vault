---
title: "Academy — Logical Record Model Batch"
version: "0.1"
status: draft
---

# Logical record models — eight connected drafts

Following [[academy-quality-requirements-batch-approval-v1.0|D-580]], these eight models, approved at working scope under [[academy-logical-record-models-batch-approval-v1.0|D-581]], expand 32 selected conceptual record groupings with minimum facts, owner/transition conditions and invariants. They build on the prior [[academy-record-integrity-design-packs-batch|record-integrity packs]], not replace them. They are not a complete data inventory or physical database schema.

| Model | Logical owner(s) |
|---|---|
| [[academy-logical-record-identity|Identity and contextual authority]] | Auth / Organisations |
| [[academy-logical-record-organisation|Organisation, seats and invitation]] | Organisations / Entitlements |
| [[academy-logical-record-payment|Order and payment reconciliation]] | Payments / authorised finance |
| [[academy-logical-record-programme|Programme eligibility and independent clocks]] | Entitlements / Assessment / Learning |
| [[academy-logical-record-progress-credit|Learning progress, removal and credit]] | Learning / Organisations / Entitlements |
| [[academy-logical-record-content|Publication, learning assets and retrieval]] | Curriculum / Learning / Persona |
| [[academy-logical-record-persona|Persona task, denial and review]] | Persona / Governance / authorised Support |
| [[academy-logical-record-assessment-support|Assessment, support and communication evidence]] | Assessment / Qualifications / Support / Communications |

Candidate groupings do not prescribe tables, column types, storage topology or new policy grants. Actual lawful basis, retention, physical schema, independent resource enforcement and test plans remain open. The [[academy-tech-pmo-authoring-and-delivery-register|Tech PMO]] remains the single provisional sequence; no data processing, implementation or release is authorised.
