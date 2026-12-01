---
title: "Academy Logical Record Model — Programme eligibility and independent clocks"
version: "0.1"
status: draft
---

# Programme eligibility and independent clocks

**Logical owner(s):** Entitlements / Assessment / Learning. Sources: [[academy-build-data-programme-clocks-integrity-v0.1]]; [[academy-handoff-completion-eligibility-v0.1]]; [[academy-quality-requirements-batch-approval-v1.0|D-580]] approves quality requirements at working scope. This expands earlier working record/integrity packs; existing controlled decisions prevail.

| Conceptual record | Minimum facts / relationships to resolve | Ownership and transition condition | Important invariant / limit |
|---|---|---|---|
| Programme entitlement | Account/learner, programme and route, relevant purchase or sponsorship and status source. | Entitlements evaluates applicable scope; verified payment is separate evidence. | Separate AG, bundled FDE and FQP rather than using one bundle-wide clock. |
| Eligibility evidence | Programme, relevant prerequisite fact, source authority/version and verified, pending or unavailable state. | Assessment/qualification source and Entitlements check current applicable conditions. | FDE bundle needs verified full AG completion; pending certificate alone does not negate verified completion. |
| Start event | Programme, learner, applicable anchor source/time, actor and verified eligibility where needed. | Direct AG starts purchase; sponsored prepaid AG at valid acceptance; bundled FDE and paid FQP at deliberate eligible initiation. | Do not infer complimentary FQP start or start FDE from bundle payment alone; duplicate events must not restart the year. |
| Expiry and exception | Start reference, one-year anniversary, authorised extension decision and new expiry if applicable. | Founder or Platform Super Admin may approve case-by-case access extension; record decision and scope. | Same time on anniversary, Feb 29 maps to Feb 28; extension must not silently change unrelated programmes. |

**Open design:** Source event verification, correction effects, trusted time, complimentary FQP timing and exact representation are open.

**Boundary:** These are logical fact groupings, not a table list, wire contract, physical keys, column types, mandatory nullability, SQL or permission grant. Record/event histories and current views may later be represented differently. Field minimisation, actual schema, authority, retention and independent DB/file/tool enforcement require approval. Candidate tests are unexecuted; no development or data processing authorised.
