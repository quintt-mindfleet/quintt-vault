---
title: "Academy Logical Record Model — Organisation, seats and invitation"
version: "0.1"
status: draft
---

# Organisation, seats and invitation

**Logical owner(s):** Organisations / Entitlements. Sources: [[academy-build-data-organisation-invitation-integrity-v0.1]]; [[academy-transaction-invitation-seat-v0.1]]; [[academy-quality-requirements-batch-approval-v1.0|D-580]] approves quality requirements at working scope. This expands earlier working record/integrity packs; existing controlled decisions prevail.

| Conceptual record | Minimum facts / relationships to resolve | Ownership and transition condition | Important invariant / limit |
|---|---|---|---|
| Verification review | Organisation, authorised requester, review evidence reference, decision/reviewer and relevant time where established. | Organisation verification owner makes the actual decision; pending is not verified. | 24 working hours is a direction from required-information submission, not automatic approval; calendar remains open. |
| Seat and reservation | Organisation, seat identity, eligible programme selection, reservation/allocation relationship and current state. | Organisation/entitlement owners check authority, verified organisation, applicable payment and available capacity. | One seat cannot be assigned twice; a seat may contain multiple entitlements and individual programmes remain separate. |
| Invitation | Invitation, intended recipient, organisation, seat/entitlement selection, Academy issue/queue event and attributable state. | Authorised representative issues only after relevant checks; delivery is owned separately. | 168 elapsed hours starts at evidenced Academy issue/queue; at or after expiry acceptance fails; no silent reset. |
| Acceptance / reissue evidence | Invitation and learner references, trusted acceptance time/outcome or new invitation and fresh issue evidence. | Eligible learner accepts; applicable sponsored prepaid AG clock records valid acceptance. | A reissue is a new invitation with fresh checks; competing accept/expire/cancel outcomes require coherent resolution. |

**Open design:** Exact fields, replacement rules, capacity concurrency, event source and retention remain unselected.

**Boundary:** These are logical fact groupings, not a table list, wire contract, physical keys, column types, mandatory nullability, SQL or permission grant. Record/event histories and current views may later be represented differently. Field minimisation, actual schema, authority, retention and independent DB/file/tool enforcement require approval. Candidate tests are unexecuted; no development or data processing authorised.
