---
title: "Academy — Observability privacy and evidence requirements"
type: vertical-kb
status: locked
version: v1.1
supersedes: "[[academy-observability-privacy-and-evidence-v1.0]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-observability-operations-batch-v1.1]]", "[[academy-observability-telemetry-requirements-v1.1]]", "[[academy-governance-ethics-privacy-security-requirements-v0.3]]", "[[academy-component-spec-support-safety-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/10_Operations-and-Release/Observability/academy-observability-privacy-and-evidence-v1.1.md"
tags: [academy, observability, operations, authoring, locked]
---

# Observability privacy and evidence requirements

> **Founder-approved Academy requirements at stated scope (D-467).** No monitoring, alert, infrastructure, test, service, provider or production access is established or authorised by this file. Existing approved requirements take precedence. Values and operational choices marked open need separate decisions; examples and checks are unexecuted.

## Data separation

| Data | Purpose / proposed handling | Prohibited inference |
|---|---|---|
| Aggregate metrics | Service health, safety and cost, bounded operational labels; no personal or content identifiers. | A measurement alone is not permission, proof of completion or evidence that each action was traced. |
| Operational events and incident records | Minimal scoped facts, timestamps, action and outcome to investigate a defined issue; correlation reference only in a separately protected store. | No blanket lesson or chat surveillance. |
| Mandatory persona trace | Participants, purpose, permission, handoff and factual outcome; content only separately justified and authorised. | Persona cannot edit/delete own events; correction and lawful disposal remain traceable. |
| Assessment and financial evidence | Separate purpose-specific protected sources; access only to appropriately authorised humans/services. | Sponsor, support or model has no default right to raw answers, chats, faculty notes or financial detail. |

## Collection and access requirements

Define purpose and classification before collection; avoid free-text labels, URLs with query strings, prompts, generated responses, emails, names, full IPs, secrets, raw provider payloads and assessment answers in metrics and notifications. Use restricted references, encryption/access control and independent checks for event stores. Limit extraction, exports and review to approved scope. India is the learner-data storage and AI-processing target; US/EU exception is only for fictional educational projects, not a general monitoring export exception. Assess provider training and fallback independently; no learner-data provider training without explicit approval.

Retention, legal basis, minimisation thresholds, small-group suppression, access review, cross-border transfer and disposal remain open for qualified review; no indefinite retention or arbitrary duration is selected. Specify event correction lineage and lawful holds separately. Alert aggregation must not hide mandatory denial review or delete source events. Operational evidence should record what happened, expected/actual, who reviewed and limitations without full transcripts. Test redaction, export, cross-organisation access, retention/disposal and tampering with synthetic data when authorised; no check is claimed passed.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted Academy-specific operational authoring; no implementation or verification. |
| v1.0 | 2026-11-23 | Founder approved this selected authoring at stated scope (D-467); open choices and unexecuted checks remain. |
| v1.1 | 2026-11-23 | Applied Founder-approved metadata-only lineage correction (D-469); v1.0 preserved; substantive requirements and open choices unchanged. |
