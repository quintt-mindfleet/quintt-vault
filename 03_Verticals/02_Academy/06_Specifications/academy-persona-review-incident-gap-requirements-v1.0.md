---
title: "Academy — Persona Review and Incident Gap Requirements"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-persona-review-incident-gap-requirements-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-decision-trace-batch-241-280-v1.0]]", "[[academy-persona-tool-contract-batch-v1.0]]", "[[academy-support-governance-trace-safety-detailed-specification-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-persona-review-incident-gap-requirements-v1.0.md"
tags: [academy, persona, incidents, governance, locked]
---

# Academy — Persona Review and Incident Gap Requirements

> **Founder-approved initial requirements, not an amendment of other locked sources, implemented control or development authority.** The [[academy-decision-trace-batch-241-280-v1.0|decision trace]] identified details needing stronger expression. The approved [[academy-persona-foundation-architecture-v1.0|Persona Foundation]], [[academy-authorization-architecture-v1.2|Authorization]] and applicable assessment sources govern. Checks are proposed only.

| ID | Proposed requirement and decisions | Boundary / open details | Check |
|---|---|---|---|
| RI-01 | If a persona-to-persona handoff fails, inform the user that the request could not be completed, retain a minimised trace and offer an appropriate retry or human route. **D-250**. | Retry cannot bypass denial. Retain each attempt and group only related retries; all actual persona denials route via Nex to Founder. Define retry limits, trace failure, safety and support availability, without inventing an automatic retry. | RI-T01 |
| RI-02 | For each denied request Founder may approve that specific request, reject it or ask for more information. **D-261**. | Asking for information is not permission; access stays denied pending decision. Minimise additional evidence and require independent authority to retrieve it; approval is scoped and separate execution rechecks current conditions. No fixed expiry or automatic approval. | RI-T02 |
| RI-03 | Nex highlights urgent or learner-affecting denied requests while keeping every denied request available for Founder review. **D-262**. | Priority cannot grant access or exclude nonurgent requests. Define fair criteria, durable queue, availability, notification and human capacity; no deadline promised. | RI-T03 |
| RI-04 | If a user withdraws the original request, stop action based on it, mark the review item and retain required trace; denied request still follows Founder review. **D-263**. | Handle in-flight work safely, flag completed/unstoppable effects, review lawful retention and tell user appropriate status. No later approval automatically executes withdrawn work. | RI-T04 |
| RI-05 | When relevant context changes during pending denial review, present updated relevant context to Founder; after approval recheck current permissions before independently authorised execution. **D-264**. | Minimise information and separately check privacy, consent, organisation, entitlement and purpose; changed context is not permission. Define notification, review and reliable current-context handling. | RI-T05 |
| RI-06 | Record materially incorrect persona responses or out-of-boundary behaviour, assess impact and route to authorised human review. If an incident may affect other learners or organisations, assess potential scope without assuming everyone affected; an authorised human decides action. **D-276–277**. | Define materiality, proportional severity, minimisation, independent cross-organisation authority, containment and evidence; not every minor mistake gets identical process. | RI-T06 |
| RI-07 | Provide appropriate concern-reporting routes for learners, authorised staff and personas; a persona report is a flag, not a finding. Escalate apparently serious/ongoing incidents promptly to an authorised human to assess containment; an authorised human determines appropriate user notification in light of applicable privacy and law. **D-278–280**. | Define accessibility, non-retaliation, triage, authorised access, human coverage, notification and qualified legal advice. Founder or separately authorised person may pause; Founder approves restart. No fixed invented deadline or waiver of legal duties. | RI-T07 |

| RI-08 | An authorised human reviews persona test evidence; Founder is reviewer for current-scope personas, with specialist input where needed. **D-275**. | Persona cannot approve its own evidence; independent qualified review and release approvers are separate. No specialist review, evidence acceptance or release approval is implied. | RI-T08 |

## Candidate checks — not executed

| ID | Scenario and expected outcome |
|---|---|
| RI-T01 | Handoff fails following an actual denial: tell user it did not complete, record minimised trace and offer authorised path; no retry bypass, all denied attempts remain for Founder. |
| RI-T02 | Founder asks for additional information: original access/action remains denied; independently authorise any evidence access and do not execute. |
| RI-T03 | Urgent and routine denied requests arrive together: highlight urgency without losing or automatically approving either request. |
| RI-T04 | User withdraws while review pending: stop underlying work where safe, mark item, retain event and review obligation; later approval does not execute withdrawn request. |
| RI-T05 | Organisation relationship or consent changes while review waits: minimise and present relevant update; approval is not execution and current checks can still block. |
| RI-T06 | Potential material error affects one organisation and may affect another: authorised human assesses bounded potential scope without blanket access or assuming universal impact. |
| RI-T07 | Learner or persona reports a serious possible incident: treat as a flag, escalate promptly to authorised human for containment and appropriate notification; no AI finding or unauthorised pause/restart. |

| RI-T08 | A persona submits its own test results: Founder or an authorised human reviews evidence, not the persona; obtain separate specialist input and release approval where required. |

## Follow-up

Define operational ownership, case states, classification, durability, privacy/security and qualified legal review; test synthetic scenarios under separately authorised implementation. Integrate with existing approved requirements through controlled amendment where required; no live queue, incident service, persona or tool has been created.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted denial-review, handoff failure and incident-response gap requirements and candidate checks. |
| v1.0 | 2026-11-23 | Founder approved this initial document at its stated scope; prior draft preserved. Full trace, controlled integration, execution of checks and development authority remain open. |
