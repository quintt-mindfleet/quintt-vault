---
title: "Academy Data Lifecycle — Identity, addresses and role assignment"
version: "0.1"
status: draft
---

# Identity, addresses and role assignment

**Logical owners:** Auth / Organisations. Sources: [[academy-build-data-identity-assignment-integrity-v0.1]]; [[academy-handoff-context-policy-v0.1]]; [[academy-communications-event-detail-batch-approval-v1.0|D-576]] approves communications details at working scope. Existing controlled data/privacy decisions prevail.

| Lifecycle concern | Candidate design facts | Guardrail / unresolved boundary |
|---|---|---|
| Authoritative facts | Verified identity and addresses, current account context, organisational relationships, authorised role-template assignment and version. | Do not confuse claimed address, verified address, membership, role template and an individual policy decision. |
| Change / correction | Record authorised assignment, revocation and correction with source, effective time and responsible actor. | Queued work must recheck current authority; a reporting line does not grant private-data access. |
| Use / sharing | Resolve minimum needed context for the specific actor, resource, task and organisation. | A persona recommendation is not a role assignment; clients cannot assert their own trusted permissions. |
| Retention / disposal | Classify identity records, recovery evidence, policy decisions and operational logs separately for later lawful retention decisions. | Do not invent retention periods or erase required evidence solely on an account change; withdrawal and legal hold rules remain open. |

**Decision work:** Email verification and secondary-address recovery have approved special conditions; exact identity provider, proofing, recovery and deletion procedures remain open.

**Synthetic review (unexecuted):** Trace one permitted and one denied request through its authoritative source, current scope, correction and disposal/hold decision; verify database, objects and tools independently where applicable. Record actual legal authority, accountable owner, retention, legal hold, data-subject rights and permitted processors before approving implementation. This draft grants no access, defines no physical schema or retention period, and is not proof of legal compliance.
