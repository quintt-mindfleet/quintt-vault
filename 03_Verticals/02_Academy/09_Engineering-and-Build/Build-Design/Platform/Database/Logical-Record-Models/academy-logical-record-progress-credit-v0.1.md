---
title: "Academy Logical Record Model — Learning progress, removal and credit"
version: "0.1"
status: draft
---

# Learning progress, removal and credit

> **Decision update:** [[academy-programme-calendar-boundary-decision-v1.0|D-603]], [[academy-prestart-sponsored-credit-decision-v1.0|D-604]], [[academy-credit-redemption-boundary-decision-v1.0|D-605]] and [[academy-api-platform-repository-decision-v1.0|D-606]] supersede any earlier open statements below only within their stated scopes. Other unresolved cases and implementation details remain open.

**Logical owner(s):** Learning / Organisations / Entitlements. Sources: [[academy-build-data-credit-fractions-integrity-v0.1]]; [[academy-transaction-removal-credit-v0.1]]; [[academy-quality-requirements-batch-approval-v1.0|D-580]] approves quality requirements at working scope. This expands earlier working record/integrity packs; existing controlled decisions prevail.

| Conceptual record | Minimum facts / relationships to resolve | Ownership and transition condition | Important invariant / limit |
|---|---|---|---|
| Progress evidence | Learner/account, programme version, completed unit and authoritative event/time. | Learning supplies current applicable progress under approved programme structure. | Progress is not a formal assessment result; source version and cut-off must be trustworthy. |
| Formal removal | Authorised actor, learner/organisation context, programme and removal event and time. | Organisation and Entitlements check authority and distinguish suspension. | Suspension alone is not removal and does not create a credit. |
| Originating credit | Removal reference, exact weighted fraction result, original same-programme expiry and applicable FQP pathway. | Apply ≤20% full, >20–50% half, >50% none; standard eligible credit is automatic. | Retain each origin/expiry, use exact weights and preserve same FQP and role pathway. |
| Combination / consumption | Eligible unspent source fractions, requested programme/pathway, consumption evidence and current validity. | Entitlements determines eligibility and commits valid consumption with an approved concurrency design. | Two same-programme halves combine only while both valid; later half survives earlier unused expiry. |

**Open design:** Credit valuation, pre-start FQP expiry, exact cutoff/race and correction rules remain unresolved.

**Boundary:** These are logical fact groupings, not a table list, wire contract, physical keys, column types, mandatory nullability, SQL or permission grant. Record/event histories and current views may later be represented differently. Field minimisation, actual schema, authority, retention and independent DB/file/tool enforcement require approval. Candidate tests are unexecuted; no development or data processing authorised.
