---
title: "Academy Level 2 — Persona model selection and fallback boundary"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-persona-model-selection-and-fallback-boundary-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-persona-foundation-architecture-v1.0]]", "[[academy-corpus-and-persona-knowledge-boundary-v1.1]]", "[[academy-operating-architecture-v1.1]]", "[[academy-l2-data-service-and-operational-boundaries-v1.0]]", "[[academy-l2-persona-authority-and-handoff-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-11_Infrastructure-and-Operations/academy-l2-persona-model-selection-and-fallback-boundary-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Persona model selection and fallback boundary

> **Founder-approved at stated scope (D-478).** Adds source-derived logical responsibilities within existing components without amending locked sources or selecting operational services. Candidate checks are not test results.

## Source and identified detail

[[academy-persona-foundation-architecture-v1.0|Persona Foundation]] §6 and [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus Boundary]] §§1–2 require separate assessment of each model and fallback per persona and task. The approved [[academy-l2-data-service-and-operational-boundaries-v1.0|data/service boundary]] captures the main restrictions but does not specify how model eligibility, request data and fallback decisions relate. This draft describes that logical path in existing CMP-11/12 and CMP-24/25. It selects no production model, provider, region, infrastructure or contract.

## Eligibility and authorised request

| Stage | Required logical handling | Constraint |
|---|---|---|
| Persona/task and identity | CMP-11/12 identifies the actual persona, requesting user, human reviewer, vertical, organisation and purpose; CMP-03 checks the requested operation. | A model is not a persona, tenant, user, reviewer or service credential. Shared models and shared infrastructure do not share permissions. A nickname is the same persona, not an extra authority. |
| Model assessment | Before use, an authorised human evaluates the proposed model for that persona and task, including suitability, quality, privacy, processing location, permitted data, access controls, provider terms, cost and applicable governance. | Model availability or an approval for a different task is not approval here. Production selection, approval authority/delegation, exact region and evidence remain open. LiteLLM is an option for separately authorised local testing, not a production selection. |
| Data preparation | CMP-24 sends only task-needed authorised information through independently controlled interfaces; distinguish approved programme material, learner input and illustrative/general model knowledge. | The vault is not unrestricted model context; protected answer keys, private assessor material and unrelated organisation records are not ordinary Tutor knowledge. A source label or prompt does not enforce permission. |
| Geographic and training limits | Verify actual provider/service data handling and processing against the India learner-data storage and AI-processing direction before authorising use. | No provider training on learner data without explicit approval. A limited US/EU fictional-educational-project processing exception does not automatically include learner records or review conversations. Assess actual data classification and processing independently; do not infer a general transfer exception. |
| Return and attribution | CMP-12/20 associate the participant, purpose, permission decision and outcome; CMP-13 or the relevant persona returns only an authorised response, acknowledges uncertainty and identifies AI. | Trace is minimised; recording full conversation content requires separate justified authority. Fluent output, retrieval or citation alone does not prove correctness. Human assessment and reserved decisions remain human. |

## Fallback, outage and recovery

A fallback is a **separately assessed and approved model for the same persona, task, data and applicable context**, not an automatic downgrade. Recheck current access, consent, data location and trace before any protected use. If no suitable approved fallback is available, honestly explain the affected capability and route appropriate support; do not send learner data to an unassessed provider or weaken required controls to restore service. When Lumi is unavailable, authorised written reading should continue where technically possible; an Orbi outage should be explained with an appropriate human-support route where available. Required permission or trace failures block the affected interaction absent a separately approved safe process.

The Founder may pause a capability, persona or all personas; separately authorised others may pause but none are appointed here. Safely stop stoppable work, flag completed or unstoppable actions and communicate limitations; after kill-switch pause, review and recheck controls and obtain Founder approval before restart. No running fallback or recovery service is claimed.

## Verification and open decisions

Candidate checks, **not executed**: a model approved for one persona cannot automatically serve another; a fallback with unverified processing location is blocked; the fictional-project exception does not transfer learner records; unapproved training is disallowed; protected assessment data is excluded; trace outage blocks affected use; permitted reading survives Tutor outage where technically possible; pause and Founder-controlled restart. Actual provider terms, review frequency, quality thresholds, location evidence, cost limits, retention, human capacity and operational routing remain open. No model call, cloud access, training or product development follows from this draft.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived Level 2 boundaries; open decisions and unexecuted checks remain. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-478); open decisions and unexecuted checks remain. |
