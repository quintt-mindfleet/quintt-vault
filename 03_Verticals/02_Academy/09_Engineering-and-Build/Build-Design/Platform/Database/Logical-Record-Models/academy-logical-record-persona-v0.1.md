---
title: "Academy Logical Record Model — Persona task, denial and review"
version: "0.1"
status: draft
---

# Persona task, denial and review

**Logical owner(s):** Persona / Governance / authorised Support. Sources: [[academy-build-data-persona-safety-integrity-v0.1]]; [[academy-persona-interaction-nex-denial-v0.1]]; [[academy-quality-requirements-batch-approval-v1.0|D-580]] approves quality requirements at working scope. This expands earlier working record/integrity packs; existing controlled decisions prevail.

| Conceptual record | Minimum facts / relationships to resolve | Ownership and transition condition | Important invariant / limit |
|---|---|---|---|
| Scoped work request | Persona, requesting actor, purpose, applicable account/organisation, requested resource/action and context. | Each recipient and tool independently checks current scope. | Persona, model, service credential and human identity remain distinct; handoff does not transfer privileges. |
| Individual actual denial | Request reference, denying boundary, minimised reason, time and distinct event identity. | Keep the action denied; route each actual persona denial through Nex to Founder. | Related retries may be grouped but individual events persist; unavailable or missing context must not suppress an actual denial. |
| Founder review | Denial reference, Founder’s specific decision/request for information and attributable decision scope. | Founder decides the individual request; Nex does not approve in their place. | Consent, privacy, organisation and current permissions still apply; withdrawal stops action but not required denial review. |
| Action / trace outcome | Linked request, applicable decision, separately authorised execution or non-execution and observed outcome. | Resource/tool owner enforces the actual action; trace is protected and minimised. | Human approval is not proof that an external action occurred; unknown remote effects stay unknown. |

**Open design:** Queue design, review capacity, trace retention, independent tool enforcement and provider remain open.

**Boundary:** These are logical fact groupings, not a table list, wire contract, physical keys, column types, mandatory nullability, SQL or permission grant. Record/event histories and current views may later be represented differently. Field minimisation, actual schema, authority, retention and independent DB/file/tool enforcement require approval. Candidate tests are unexecuted; no development or data processing authorised.
