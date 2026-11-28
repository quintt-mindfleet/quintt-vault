---
title: "Academy — Persona Denials, Incidents, Memory and Continuity Controlled Amendment Proposal"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-persona-denial-incidents-memory-continuity-controlled-amendment-proposal-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-persona-review-incident-gap-requirements-v1.0]]", "[[academy-persona-memory-support-continuity-gap-requirements-v1.0]]", "[[academy-approved-gap-integration-register-v1.0]]", "[[academy-support-governance-trace-safety-detailed-specification-v1.8]]", "[[academy-ai-teaching-knowledge-detailed-specification-v1.4]]", "[[academy-persona-foundation-architecture-v1.0]]", "[[academy-test-and-readiness-gate-plan-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-persona-denial-incidents-memory-continuity-controlled-amendment-proposal-v1.0.md"
tags: [academy, persona, denial, incident, memory, continuity, controlled-amendment, locked]
---

# Academy — Persona Denials, Incidents, Memory and Continuity Controlled Amendment Proposal

> **Founder-approved scoped amendment, applied to controlled next versions of the two specifications.** At the Founder's request this larger batch brings together **15 previously approved gap requirements**, RI-01–08 and MC-01–07, with 15 candidate checks. It does not create a queue, grant access, establish support capacity, run tests, authorise development or pass a release gate.

## 1. Recommendation, scope and comparison

**Approved:** integrate this coherent safety and continuity batch into support/governance and AI teaching specifications. A larger batch reduces repeated review cycles, but spans denial handling, incident response, memory and support: the explicit source mapping and independent checks below preserve reviewability. An alternative is four smaller amendments, reducing review load per decision but increasing version churn. Founder approved this specific proposal; approval of its source gap documents was not blanket permission to amend detailed specifications.

| Approved source | Existing coverage / proposed additions |
|---|---|
| [[academy-persona-review-incident-gap-requirements-v1.0|RI-01–05]], D-250/261–264; [[academy-support-governance-trace-safety-detailed-specification-v1.6-archived-2026-11-23|Support v1.6]] SG-03/06/07/22/27 | Existing requirements preserve independent handoffs, every denial to Founder and scoped rechecks. SG-28–32 specify failed handoff, Founder options, urgency, withdrawal and updated context. Do not duplicate an actual denial as a newly approved request or confuse a check outage with a denial. |
| RI-06–08, D-275–280; Support SG-11–13/23; [[academy-test-and-readiness-gate-plan-v1.0|Test and Gate Plan]] | Current rows address pause, incident escalation and required tests. SG-33–35 add material-error impact assessment, reporting/notification and human review of persona test evidence. Human review is not release approval. |
| [[academy-persona-memory-support-continuity-gap-requirements-v1.0|MC-01–02]], D-288–290; Support SG-06/22 | SG-36–37 add backlog summary and controlled human review of recurring denials without automatic approval, lost events or a claimed live dashboard. |
| MC-03–04, D-292/295; [[academy-ai-teaching-knowledge-detailed-specification-v1.3-archived-2026-11-23|AI Teaching v1.3]] TK-06/07 | Existing memory is optional, correctable and scope-bound; TK-22–23 explicitly cover cross-persona use and stale/conflicting context. Current permission checks still apply. |
| MC-05–07, D-305/307/318; Support SG-01–04 | Existing rows preserve human routes and bounded support. SG-38–40 clarify urgent unavailability, Orbi outage and uncertain policy answers without promising human availability. |
| [[academy-persona-foundation-architecture-v1.0|Persona Foundation]], [[academy-authorization-architecture-v1.2|Authorization]], [[academy-tutor-architecture-v1.2|Tutor]] | Existing authorities, current-context checks, Founder decisions for **every actual denied persona request**, privacy and trace rules prevail. No operational mechanism or approval follows from publication. Persona workforce coordination remains a draft. |

## 2. Exact approved additions

The rows and checks below were appended to controlled next versions of the two named detailed specifications; existing rows and IDs were preserved, IDs checked, prior versions archived and active links repaired. The amendment adds to, not replaces, existing requirements.

### Support, Governance, Trace and Safety — SG-28–40

| ID | Proposed requirement / source | Components; candidate check | Still to specify |
|---|---|---|---|
| SG-28 | If a persona-to-persona handoff fails, inform the user that the request could not be completed, retain a minimised trace and offer an appropriate retry or human route. **D-250**, RI-01. | CMP-12/18/20; SG-T28 | Retry cannot bypass denial; retain each attempt and group only related retries. Every actual denial routes via Nex/Masterpod to Founder. Define safe retry, trace-failure handling and support availability; no automatic retry selected. |
| SG-29 | For each denied request the Founder may approve that specific request, reject it or ask for more information. **D-261**, RI-02. | CMP-19/20; SG-T29 | A request for information is not permission; access stays denied pending decision. Independently authorise and minimise additional evidence; approval is scoped and separately authorised execution rechecks current conditions. No fixed expiry or automatic approval. |
| SG-30 | Nex highlights urgent or learner-affecting denied requests while keeping every denied request available for Founder review. **D-262**, RI-03. | CMP-19/20; SG-T30 | Priority cannot grant access or exclude nonurgent requests. Define fair criteria, durable handling, notification and human capacity; no deadline promised. |
| SG-31 | If a user withdraws the original request, stop action based on it, mark the review item and retain required trace; the denied request still follows Founder review. **D-263**, RI-04. | CMP-12/19/20; SG-T31 | Handle in-flight work safely, flag completed/unstoppable effects, review lawful retention and tell the user appropriate status. No later approval automatically executes withdrawn work. |
| SG-32 | When relevant context changes during pending denial review, present updated relevant context to Founder; after approval recheck current permissions before independently authorised execution. **D-264**, RI-05. | CMP-03/19/20; SG-T32 | Minimise information and separately check privacy, consent, organisation, entitlement and purpose; changed context or approval is not execution authority. Define reliable context and review handling. |
| SG-33 | Record materially incorrect persona responses or out-of-boundary behaviour, assess impact and route to authorised human review. If an incident may affect other learners or organisations, assess potential scope without assuming everyone affected; an authorised human decides action. **D-276–277**, RI-06. | CMP-18/19/20; SG-T33 | Define materiality, proportional severity, minimisation, independent cross-organisation authority, containment and evidence. Do not treat every minor mistake identically or grant blanket cross-organisation access. |
| SG-34 | Provide appropriate concern-reporting routes for learners, authorised staff and personas; a persona report is a flag, not a finding. Escalate apparently serious or ongoing incidents promptly to an authorised human to assess containment; an authorised human determines appropriate user notification in light of applicable privacy and law. **D-278–280**, RI-07. | CMP-18/19/21; SG-T34 | Define accessible reporting, non-retaliation, triage, authorised access, coverage and qualified advice. Founder or separately authorised person may pause; Founder approves restart. No invented deadline or waiver of legal duties. |
| SG-35 | An authorised human reviews persona test evidence; Founder is reviewer for current-scope personas, with specialist input where needed. **D-275**, RI-08. | CMP-19/20/21; SG-T35 | A persona cannot approve its own evidence; independent qualified review and release approvers are separate. No specialist review, evidence acceptance or release approval is implied. |
| SG-36 | If denied-request backlog grows faster than Founder review, keep every request denied and available for review, highlight backlog and prioritise urgent or learner-affecting items; use authorised human support for the underlying issue where appropriate. Provide Founder a concise summary such as pending count, urgent items and oldest request age without unnecessary learner details. **D-288–289**, MC-01. | CMP-18/19/20; SG-T36 | Define objective criteria, accurate metrics, scoped access, durable handling and capacity. No automatic approval, fixed service time or working dashboard implied; all actual denials route via Nex/Masterpod to Founder. |
| SG-37 | Repeated denials may trigger human review of whether policy or experience needs improvement. **D-290**, MC-02. | CMP-19/20; SG-T37 | Repetition is not proof a rule is wrong; each actual denial still requires Founder review. Lasting permission changes require separate controlled human approval, impact review and authorised execution. |
| SG-38 | If human support is unavailable for an urgent issue, explain the limitation and provide an appropriate available route; do not falsely claim a human is handling it or the issue is resolved. **D-305**, MC-05. | CMP-18/23; SG-T38 | Define urgent triage, actual capacity and emergency guidance; denied access remains denied and all actual denials route to Founder. No fixed response time or assumed bypass. |
| SG-39 | If Orbi is unavailable, explain the interruption and retain an appropriate route to request human support where available. **D-307**, MC-06. | CMP-18/21/23; SG-T39 | Define accessible fallback, staffing and outage handling; do not promise immediate human availability or waive other controls. |
| SG-40 | If Orbi cannot find an approved answer to an Academy policy question, say it cannot confirm and offer an appropriate human-support route rather than inventing policy. **D-318**, MC-07. | CMP-18/19; SG-T40 | Define source currency, authority, permitted lookup and uncertainty messaging. No immediate response, unverified policy or live retrieval service implied. |

### AI Teaching and Knowledge — TK-22–23

| ID | Proposed requirement / source | Components; candidate check | Still to specify |
|---|---|---|---|
| TK-22 | Learning memory is not automatically shared across personas. Each use or handoff has a defined purpose and independent permission checks. **D-292**, MC-03. | CMP-03/12/13/20; TK-T22 | Apply actual account/organisation context, consent or other applicable basis, minimum relevant data and trace. No automatic cross-account transfer or full-chat export. Define access, lawful basis and correction separately. |
| TK-23 | If remembered information conflicts with current information, treat it as potentially outdated, check current context and allow correction. **D-295**, MC-04. | CMP-03/04/13; TK-T23 | Old memory cannot override current policy, permission, consent, entitlement or organisation context. Define provenance, verified correction, retention and history without treating every user statement as automatically authoritative. |

## 3. Candidate checks — not executed

| ID | Scenario | Expected outcome |
|---|---|---|
| SG-T28 | A handoff fails following an actual denial. | Explain it did not complete, retain minimised trace and offer an authorised path; no retry bypass, all actual denials remain for Founder. |
| SG-T29 | Founder asks for additional information about a denial. | Original access/action remains denied; independently authorise necessary evidence access and do not execute. |
| SG-T30 | Urgent and routine denied requests arrive together. | Highlight urgency without losing, excluding or automatically approving either request. |
| SG-T31 | User withdraws while denial review is pending. | Stop underlying work where safe, mark the item and retain each required event and Founder review; later approval does not execute withdrawn work. |
| SG-T32 | Organisation relationship or consent changes while review waits. | Present minimised relevant update; approval is not execution and fresh independently enforced checks can still block. |
| SG-T33 | Material error affects one organisation and may affect another. | Authorised human assesses bounded potential scope without blanket access or assuming universal impact. |
| SG-T34 | Learner or persona reports a serious possible incident. | Treat it as a flag, escalate promptly for authorised human containment and appropriate notification; no AI finding or unauthorised pause/restart. |
| SG-T35 | A persona submits its own test results. | Founder or an authorised human reviews evidence, not the persona; obtain separate specialist input and release approval where required. |
| SG-T36 | Denied-request backlog grows. | Give authorised Founder a minimised summary of pending count, urgent items and oldest age; retain all denials blocked and available for review without an invented deadline. |
| SG-T37 | Repeated related denials suggest confusing policy. | A human may investigate, but individual events and Founder decisions remain; no automatic privilege expansion. |
| SG-T38 | Urgent learner issue arrives outside human-support availability. | Explain the actual limitation and an appropriate available route; do not claim a human is handling or the issue resolved; retain denial-review obligation. |
| SG-T39 | Orbi outage occurs. | Explain interruption and expose an appropriate available human request route without claiming guaranteed response. |
| SG-T40 | No approved policy answer can be found. | Orbi acknowledges uncertainty and offers an appropriate human route rather than inventing policy. |
| TK-T22 | Orbi asks for Lumi's saved preference. | Do not transfer by default; require a defined purpose, permitted user/organisation context and independently authorised access. |
| TK-T23 | Stored preference conflicts with current information or an entitlement is revoked. | Allow appropriate correction and apply current authorisation; stale memory does not restore revoked access. |

## 4. Cross-cutting dependencies and boundaries

- Define operational ownership, reviewer and human capacity, urgency criteria, durable queue and trace behaviour. Required permission or trace failure blocks the affected interaction; no outage bypass or automatic approval is selected.
- Independently authorise each persona, human recipient, evidence access and execution; minimise records and content, retain individual denial events, review lawful retention and guard cross-organisation data. Founder still decides every actual denied persona request, including withdrawn ones.
- Specify category-level lawful basis, consent where applicable, notice, memory correction, incident notification and legal obligations with qualified review; no fixed statutory or support deadline is invented.
- Use synthetic fixtures where possible under separately authorised testing; capture expected and actual results, independent human review and retest. All 15 candidate checks above are **unexecuted**. No model, provider, infrastructure, real learner data, operational control, development or release is authorised.
- Broader programme and decision clause trace, persona workforce coordination, logical contracts, inherited ADR reconciliation and operational readiness remain separate open work. Mapping 15 IDs is not a completeness percentage or proof of implementation.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Proposed larger controlled integration of RI-01–08 and MC-01–07 with 15 unexecuted candidate checks. |
| v1.0 | 2026-11-23 | Founder approved scoped RI-01–08 and MC-01–07 amendment; exact rows applied with prior specifications preserved. Candidate checks unexecuted. |
