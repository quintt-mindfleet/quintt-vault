---
title: "Academy — Persona Memory, Support and Continuity Gap Requirements"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-persona-memory-support-continuity-gap-requirements-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-decision-trace-batch-281-320-v1.0]]", "[[academy-ai-teaching-knowledge-detailed-specification-v1.4]]", "[[academy-support-governance-trace-safety-detailed-specification-v1.7]]", "[[academy-persona-tool-contract-batch-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-persona-memory-support-continuity-gap-requirements-v1.0.md"
tags: [academy, persona, memory, support, continuity, locked]
---

# Academy — Persona Memory, Support and Continuity Gap Requirements

> **Founder-approved initial requirements; no change to other locked sources, live control or build authorisation.** The [[academy-decision-trace-batch-281-320-v1.0|decision trace]] identifies areas needing clearer specification. Existing approved Tutor, persona, authorisation and data boundaries govern. Candidate checks are not executed.

| ID | Proposed requirement and decisions | Boundaries / open work | Check |
|---|---|---|---|
| MC-01 | If denied-request backlog grows faster than Founder review, keep every request denied and available for review, highlight backlog and prioritise urgent/learner-affecting items; use authorised human support for the underlying issue where appropriate. Provide Founder a concise queue summary such as pending count, urgent items and oldest request age without unnecessary learner details. **D-288–289**. | Define objective criteria, accurate metrics, scoped access, durable queue and capacity. No automatic approval, fixed service time or working dashboard implied; all actual persona denials route via Nex to Founder. | MC-T01 |
| MC-02 | Repeated denials may trigger human review of whether policy or experience needs improvement. **D-290**. | They are not proof a rule is wrong; each denied request still requires Founder review. Lasting permission changes need separate controlled human approval, impact review and authorised execution. | MC-T02 |
| MC-03 | Learning memory is not automatically shared across personas. Each use or handoff has a defined purpose and independent permission checks. **D-292**. | Apply actual account/organisation context, consent or other applicable basis, minimum relevant data and trace. No automatic cross-account transfer or full-chat export. Define access, lawful basis and correction separately. | MC-T03 |
| MC-04 | If remembered information conflicts with current information, treat it as potentially outdated, check current context and allow correction. **D-295**. | Old memory cannot override current policy, permission, consent, entitlement or organisation context. Define provenance, verified correction, retention and history without assuming all user statements are automatically authoritative. | MC-T04 |
| MC-05 | If human support is unavailable for an urgent issue, explain the limitation and provide an appropriate available route; do not falsely claim a human is handling it or the issue is resolved. **D-305**. | Define urgent triage, actual capacity and emergency guidance; access already denied remains denied and all actual denials route to Founder. No fixed response time or assumed safe bypass. | MC-T05 |
| MC-06 | If Orbi is unavailable, explain interruption and retain an appropriate route to request human support where available. **D-307**. | Define accessible fallback, staffing and outage handling; do not promise immediate human availability or waive other access controls. | MC-T06 |
| MC-07 | If Orbi cannot find an approved answer to an Academy policy question, say it cannot confirm and offer an appropriate human-support route rather than inventing policy. **D-318**. | Define source currency, authority, permitted lookup and uncertainty messaging. No immediate response, unverified policy or live retrieval service implied. | MC-T07 |

## Candidate checks — not executed

| ID | Scenario and expected result |
|---|---|
| MC-T01 | Review queue grows; show authorised Founder minimal pending count, urgent items and oldest age; keep all denials blocked and available for review without an invented deadline. |
| MC-T02 | Repeated related denials suggest confusing policy: human may investigate, but retained events and individual Founder decisions remain; no automatic privilege expansion. |
| MC-T03 | Orbi asks for Lumi's saved preference: do not transfer by default; require defined purpose, permitted user/organisation context and independently authorised access. |
| MC-T04 | Stored preference conflicts with current information or an entitlement is revoked: allow appropriate correction and apply current authorisation; memory does not restore revoked access. |
| MC-T05 | Urgent learner issue arrives outside human-support availability: explain actual limitation and available route, do not say a human is handling or issue resolved; keep denial review obligation. |
| MC-T06 | Orbi outage occurs: explain interruption and expose appropriate available human request route without claiming guaranteed response. |
| MC-T07 | No approved policy answer can be retrieved: Orbi acknowledges uncertainty and offers appropriate human route rather than creating a policy. |

## Follow-up

Define operational capacity, metrics, lawful memory management, model/tool data flows, safety and outage procedures; review source clauses and use controlled amendments where appropriate. No provider, support queue, persona, database or test environment was accessed or operated.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted denial-backlog, memory-sharing, uncertainty and continuity requirements with proposed checks. |
| v1.0 | 2026-11-23 | Founder approved this initial document at its stated scope; prior draft preserved. Full trace, controlled integration, execution of checks and development authority remain open. |
