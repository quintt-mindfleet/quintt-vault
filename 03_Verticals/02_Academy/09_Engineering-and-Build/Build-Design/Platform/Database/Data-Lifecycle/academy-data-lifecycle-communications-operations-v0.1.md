---
title: "Academy Data Lifecycle — Communications and operational evidence"
version: "0.1"
status: draft
---

# Communications and operational evidence

**Logical owners:** Communications / authorised Operations. Sources: [[academy-communications-event-detail-batch-v0.1]]; [[academy-handoff-event-dispatch-v0.1]]; [[academy-communications-event-detail-batch-approval-v1.0|D-576]] approves communications details at working scope. Existing controlled data/privacy decisions prevail.

| Lifecycle concern | Candidate design facts | Guardrail / unresolved boundary |
|---|---|---|
| Authoritative facts | Business event, permitted recipient, communication intent, provider attempt/response, delivery evidence and separate incident/recovery facts. | A queued intent or provider acceptance is not proof of final delivery; unknown remote outcome remains unknown. |
| Change / correction | Attribute event corrections, retries, reconciliation, operational decisions and actual observed outcomes. | No notification attempt silently resets an invitation clock or proves a protected action completed. |
| Use / sharing | Limit disclosure by actor, event purpose and current recipient scope; redact sensitive operational evidence. | Do not include credentials, unnecessary provider payload, private chats or assessment answers in routine notices or logs. |
| Retention / disposal | Consider business evidence, provider logs, operational telemetry and delivery outcomes separately. | Retention/legal basis and incident obligations need explicit review; use synthetic data for ordinary development/test planning. |

**Decision work:** Provider, templates, channels, runbooks, ownership, incident notifications and actual evidence storage remain unselected.

**Synthetic review (unexecuted):** Trace one permitted and one denied request through its authoritative source, current scope, correction and disposal/hold decision; verify database, objects and tools independently where applicable. Record actual legal authority, accountable owner, retention, legal hold, data-subject rights and permitted processors before approving implementation. This draft grants no access, defines no physical schema or retention period, and is not proof of legal compliance.
