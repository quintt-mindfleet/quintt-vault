---
title: "Academy Data Lifecycle — Organisation, membership and invitation"
version: "0.1"
status: draft
---

# Organisation, membership and invitation

**Logical owners:** Organisations / Entitlements. Sources: [[academy-build-data-organisation-invitation-integrity-v0.1]]; [[academy-handoff-invitation-accept-v0.1]]; [[academy-communications-event-detail-batch-approval-v1.0|D-576]] approves communications details at working scope. Existing controlled data/privacy decisions prevail.

| Lifecycle concern | Candidate design facts | Guardrail / unresolved boundary |
|---|---|---|
| Authoritative facts | Organisation verification, representative authority, relationship, seat, invitation issue/queue and acceptance/cancellation. | A submitted verification request is not verified; a queued invitation is not accepted or delivered. |
| Change / correction | Record each invitation and distinct reissue with its actor, target, scope and issue/queue evidence. | Validity expires at or after 168 elapsed hours; delivery failure does not reset the anchor. |
| Use / sharing | Expose only applicable organisation and invitation status to permitted representative and intended learner. | A sponsor status view does not expose private personal history, chats, answers or other organisations. |
| Retention / disposal | Determine separate retention for verification evidence, reservation, membership history and communications records. | Account departure or deletion request must be evaluated against applicable lawful obligations and rights; no period or automatic disposition is selected. |

**Decision work:** Exact evidence fields, acceptance/expiry concurrency and responsible human reviewer remain open.

**Synthetic review (unexecuted):** Trace one permitted and one denied request through its authoritative source, current scope, correction and disposal/hold decision; verify database, objects and tools independently where applicable. Record actual legal authority, accountable owner, retention, legal hold, data-subject rights and permitted processors before approving implementation. This draft grants no access, defines no physical schema or retention period, and is not proof of legal compliance.
