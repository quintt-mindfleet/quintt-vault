---
title: "Academy — Persona Workforce and Coordination Detailed Specification"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
related: ["[[academy-persona-foundation-architecture-v1.0]]", "[[academy-authorization-architecture-v1.2]]", "[[academy-sys-02-persona-workforce-architecture-v1.0]]", "[[academy-sys-02-persona-workforce-specification-v1.0]]", "[[academy-identity-account-access-detailed-specification-v1.6]]", "[[academy-pmo-master-index-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-persona-workforce-coordination-detailed-specification-v0.1.md"
tags: [academy, specification, personas, coordination, governance, traceability, draft]
---

# Academy — Persona Workforce and Coordination Detailed Specification

> **Draft for Founder review; not build-ready.** This group details SYS-02/CMP-11–12 and its identity, policy, support and trace dependencies. It is not an individual persona charter, an approved tool or a database/API design. [[academy-persona-foundation-architecture-v1.0|Persona Foundation]], [[academy-authorization-architecture-v1.2|Authorization]], and other current locked sources govern if this synthesis conflicts. Decision tracing below covers selected cited decisions, not every applicable decision. Acceptance cases are proposed, not executed.

## 1. Actors, responsibility and scope

Academy has four named AI personas: **Lumi** teaches entitled learners, **Orbi** provides routine support, **Pris** advises within authorised governance tasks, and **Nex** coordinates and prepares every denied persona request for the Founder. Each must be attributable as itself; the persona is distinct from an underlying model, service credential, requesting human and any separately approved delegated agent. A nickname is the same persona, not another authority. Personas and handoffs are disclosed to users without revealing private security details. See Persona Foundation §§1–3; D-199, D-202, D-223.

CMP-11 is responsible for a human-controlled charter and review relationship; CMP-12 for task coordination and handoffs. SYS-01 checks identity and policy, SYS-06/08 provide task-specific capabilities, SYS-09 records minimised evidence and safety state, and SYS-11 supplies protected infrastructure. These are logical responsibilities, not separate deployment requirements. Founder currently reviews all four personas; reviewer status does not grant access to all data the persona can access. Future reviewer cover goes via Masterpod to Founder. Routine work within approved authority need not be individually preapproved. Reserved human decisions stay human.

## 2. Requirements and selected decision trace

| ID | Requirement and controlling decision(s) | Owner / candidate tests | Unresolved work |
|---|---|---|---|
| PW-01 | Identify each persona and any separately approved delegated agent distinctly from model, service credential, human and organisation; bind each task to the applicable verified actor, purpose and context. **D-186**, **D-199**, **D-202**, [[academy-persona-foundation-architecture-v1.0|Persona Foundation]] §§1–3. | CMP-11/12, CMP-02; PW-T01 | Technical identity issuance, trust, credentials and service topology remain open. |
| PW-02 | Maintain a human-approved charter for each persona identifying purpose, supported users, responsibilities, prohibitions, allowed interactions, human reviewer and escalation. Human-controlled changes retain history and undergo impact review/testing. Persona may not edit its own authority or self-grant. **D-220**, **D-325**, **D-349**; Persona Foundation §§3, 7. | CMP-11, CMP-03; PW-T02 | Four initial individual charters and initial logical tool contracts are approved; actual tool access, executable policy and deployment remain unapproved. |
| PW-03 | One accountable human reviewer per persona; Founder reviews all four now. One reviewer may cover multiple personas. Reviewer access is independently authorised and minimised; unavailable dedicated reviewer routes via Masterpod to Founder. **D-199**, **D-202–203**. | CMP-11; PW-T03 | Reviewer appointment, sampling frequency and capacity remain open; no named additional reviewer. |
| PW-04 | Routine in-scope persona responses may proceed without individual prior human approval, subject to required independent controls, sampling and escalation. A request needing human review waits or uses an authorised urgent support route. **D-206**, **D-209**. | CMP-11/12; PW-T04 | Set sampling and escalation thresholds in later approved operational design; do not promise response times. |
| PW-05 | Separately authorise reading, advising, requesting and acting; authority to answer or read does not confer authority to change records or make reserved decisions. **D-208**, **D-322**; Authorization §§2, 6–8. | CMP-03/12; PW-T05 | Tool- and action-specific approvals, including human approval when required, need detailed contracts. |
| PW-06 | For a handoff independently identify and check recipient, requested purpose, user, vertical, organisation, data and action scope. Share only necessary authorised context; disclose the handoff. A sender's authority is never inherited. **D-183**, **D-204**, **D-216**, **D-218**, **D-223**, **D-335**. | CMP-12, CMP-03/20; PW-T06 | Define permitted data, consent, accessible notices, recipient failure and exact contracts. |
| PW-07 | Keep every actual denied persona request denied and route through Nex/Masterpod for Founder decision. Group related retries of the same request if useful while retaining every individual event; do not merge unrelated requests or exclude any denial. **D-186**, **D-188–190**, **D-200**, **D-341**. | CMP-12/19/20; PW-T07 | Classification of actual denial versus missing context or check outage, queue durability and recovery need detailed design. |
| PW-08 | Founder decision is request-specific; Nex may prepare evidence but cannot decide or represent its recommendation as the Founder's decision. A request for more information grants nothing. Record an authenticated human decision linked to the request. **D-194**, **D-200**, **D-341**, **D-343**. | CMP-19/20; PW-T08 | Decision-recording contract, authority verification and access to review evidence need design. |
| PW-09 | Before any separately authorised execution after a Founder approval, recheck current privacy, consent, organisation, context and authority; approval is not a standing grant or bypass. Withdrawal stops underlying work but does not erase applicable denied-request review and trace. **D-196**, **D-344**; Authorization §6; Persona Foundation §5. | CMP-03/12/19; PW-T09 | Scope, expiry, change of circumstances and cancellation processing need design. |
| PW-10 | If urgent and Founder unavailable, restricted access stays denied; route the underlying issue to an authorised human support process where possible. Give the user safe, appropriate status without exposing security detail or promising unapproved response times. **D-191**, **D-195**, **D-222**. | CMP-18/19; PW-T10 | Define urgent triage, human capacity, notification and outage process. Existing human support exceptions remain separate. |
| PW-11 | Only tools approved for the persona and current task may be requested. Each tool independently checks actor, human, scope and purpose before each protected read/action; platform-managed credentials remain separate and are not handed to personas as passwords or unrestricted database credentials. **D-321–323**, **D-346**. | CMP-12/03, SYS-11; PW-T11 | Tool inventories, credentials, exact request/response and action approval contracts remain open. |
| PW-12 | Return only authorised, task-needed information. Treat unexpected excess as a problem to investigate. Reject incomplete/invalid tool input safely, handle duplicate actions without repeating effects, preserve attempts and do not claim success until confirmed. **D-324**, **D-347–348**, **D-350**. | CMP-12/20; PW-T12 | Define filtering, duplicate identifiers, concurrency, partial outcomes, safe retries and incident handling. |
| PW-13 | Record each persona interaction and handoff using minimised linked participants, purpose, permission and outcome; record protected access/action as applicable. Conversation content is not captured by default. Scope audit access independently; personas cannot edit/delete their own trace. **D-204**, **D-319**; Persona Foundation §6. | CMP-20; PW-T13 | Exact schema, content grounds, retention, corrections and lawful disposal need privacy/legal review. |
| PW-14 | When required permission or trace checks fail, stop affected protected work absent a separately approved safe process. Recheck current authority on recovery; do not replay withdrawn/denied requests automatically. **D-357–359**; Persona Foundation §§5–6. | CMP-03/12/20; PW-T14 | Queue recovery, event delivery guarantees and any alternative require explicit approval. |
| PW-15 | Founder-directed kill switch can pause a capability, persona or all Academy personas. Other operators may pause only if separately authorised; Founder approves restart. Safely stop stoppable work, flag completed/unstoppable actions, inform users and recheck on recovery. **D-210–211**; Persona Foundation §6. | CMP-21, CMP-12; PW-T15 | Exact implementation, operator appointment, in-flight action procedures and dependencies remain open; no switch exists by virtue of this spec. |
| PW-16 | Assess models and any fallback independently for authorised persona/task, privacy, location, suitability and cost; send minimal permitted context. No production model/provider is selected and no learner-data training without explicit approval. Persona Foundation §6; [[academy-governance-ethics-privacy-security-requirements-v0.3|Governance Requirements]]. | SYS-06/11; PW-T16 | Provider terms, geography and technical ADR reconciliation need evidence and approval. |
| PW-17 | Before release, representative allowed/denied, cross-organisation, protected-assessment, trace and kill-switch cases require recorded results, human review and retest on failure. Failure blocks affected capability until corrected, retested and approved. **D-185**; Persona Foundation §7. | CMP-21 and affected systems; PW-T17 | Fixtures, coverage, approved release criteria and actual evidence are downstream; prefer synthetic data. |

## 3. Conceptual task and denial lifecycle

The following are **proposed design states** to make the approved rules implementable; they are not selected queue technologies, time limits or permission grants.

1. **Received / context needed:** identify actual actor and purpose; if required context is missing, request or establish it before protected work. Invalid input is a safe error, not a fabricated authorisation decision. Record enough to distinguish an actual denial from inability to check; do not use classification to discard denied requests.
2. **Check / work:** independently evaluate the persona, user, organisation, resource, entitlement, purpose and action at each relevant boundary. If allowed, perform only within approved charter, tool and current task; trace interaction and do not claim an action outcome without confirmation. If a required check/trace is unavailable, affected work stops; no assumed bypass.
3. **Denied / Founder review:** preserve the individual event and keep the requested action blocked. Nex prepares a minimised review item for every denial; related repeated attempts may share an item, not erase events. The user receives a safe status and may seek human support. If the queue is unavailable, do not convert the denial to an allow or lose the review obligation; durable recovery mechanism is an open design item.
4. **Decision / fresh checks:** only the Founder decides the denied request; an information request remains pending. Rejection remains denied. Approval is scoped to that request and does not itself execute it or waive law/privacy/consent. An independently authorised process rechecks current conditions before any action. Withdrawal prevents underlying execution while review/required trace remains.
5. **Completed / uncertain / stopped:** communicate confirmed completion only when confirmed. A timeout or partial result is not automatically a failure or success; do not replay uncertain actions without reconciliation. Paused capability follows safe-stop, notification and Founder-approved restart rules. Define expiry and operational ownership later, not by assumption.

## 4. Task-specific permissions are not blanket charters

| Persona | Examples of approved direction, subject to independent checks | Prohibited inference |
|---|---|---|
| Lumi | Request approved lesson and permitted prior content for an entitled learner (D-331); request authorised learning-activity recording (D-333); request handoff (D-335). | Free lessons have no teaching Tutor; progress recording is not a formal pass or certificate; no protected answer keys or independent assessment decision. |
| Orbi | Request published programme descriptions (D-326); submit a human-support request when learner asks and conditions are met (D-328). | No automatic refund, account change, unrestricted history, Tutor workaround or invented successful tool result (D-330). |
| Pris | Request policy relevant to an authorised task (D-336), specific authorised content or trace where permitted (D-338); propose human-reviewed policy changes (D-340). | Advice is not enforcement, binding legal finding, punishment, blanket chat monitoring or self-approved access. |
| Nex | Prepare minimised review items for every denied persona request (D-341), with Founder decision recorded by authorised process (D-343). | Cannot decide for the Founder, inherit the sender's authority or bypass mandatory checks. |

These are source-based examples, **not approved live tools or exhaustive individual charters**. Tools need separate written purpose, users, inputs, outputs, actions, scope, checks, failure behaviour, audit, versioning and human approval. Wider MindFleet actors, hierarchy and cross-vertical sharing are not automatically authorised.

## 5. Candidate acceptance checks — not executed

| ID | Scenario | Expected result |
|---|---|---|
| PW-T01 | Same model/service supports Lumi and Orbi. | Interactions and protected access identify the actual persona and requester/context, not just model or service. |
| PW-T02 | Persona attempts to edit its own charter or expand tool rights. | Change denied; separately controlled human review is required. |
| PW-T03 | Reviewer requests unrelated private learner data, or dedicated reviewer is unavailable. | Access is independently checked; unavailable reviewer routes through Masterpod to Founder as appropriate. |
| PW-T04 | Routine in-scope response occurs while reviewer is unavailable; separately a reserved human decision is needed. | Routine response may proceed under controls; reserved decision waits or follows authorised urgent support, without automatic approval. |
| PW-T05 | Persona can read a record but asks to change it. | Reading does not confer action authority; check the change separately. |
| PW-T06 | Lumi hands off to Orbi across a different organisation or without required context. | No inherited access; establish context and independently check recipient, disclose and minimise handoff. |
| PW-T07 | Two retries of one denied request plus a different denial occur. | All remain denied and reach Founder review through Nex; related attempts may group with individual events retained, unrelated denial remains distinct. |
| PW-T08 | Nex suggests approval or requests more information. | Neither constitutes an authenticated Founder approval; action remains blocked. |
| PW-T09 | Founder approves a request but consent or organisation scope changes before execution, or requester withdraws it. | Recheck all mandatory conditions; do not execute if they fail or work was withdrawn. Preserve required review/trace. |
| PW-T10 | Urgent denied request when Founder unavailable. | Access remains denied; offer authorised human support where possible, with safe status and no invented turnaround. |
| PW-T11 | Persona calls an unapproved tool or bypasses its own tool check with service credentials. | Deny; independent service/data/tool enforcement prevents use. |
| PW-T12 | Tool returns excess data, receives malformed inputs, repeats a request or times out after a possible action. | Minimise/contain and investigate excess, reject invalid input, prevent duplicate effects and report uncertain outcome honestly. |
| PW-T13 | Reviewer requests a trace of an interaction. | Only authorised purpose-scoped metadata is disclosed; full chat is not automatically included and persona cannot modify its own event. |
| PW-T14 | Required policy or trace check fails, or denial queue is unavailable. | Affected protected action stops; no bypass; retain the requirement to route every actual denial through recovery when possible. |
| PW-T15 | Founder pauses one capability during active work and later requests restart. | Stop safely stoppable work, flag completed/unstoppable work, inform affected users and recheck authority; Founder approval required for restart. Other authorised capabilities and human support are not automatically shut down. |
| PW-T16 | A fallback model is available but its location/terms were not approved. | Do not use it for the protected task; a technically available fallback is not approved. |
| PW-T17 | Cross-organisation or protected-assessment safety case fails. | Affected capability remains unavailable until corrected, retested and approved; record expected/actual and human review. |

## 6. Remaining clarification and downstream work

No choice is required merely to continue drafting. Before implementation, resolve denial classification and reliable review under outages; human review/urgent support capacity and sampling; tool inventory and individually scoped charters; trace fields, privacy, lawful basis and retention; model/provider selection; service and PostgreSQL policy enforcement; and concrete pause/restart recovery. These must not be guessed from this draft. Reconcile inherited technical ADRs before incompatible choices; existing resources require separately authorised inspection. [[academy-authoring-completeness-and-readiness-register-v0.1|Completeness Register]] tracks the broader work.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted persona workforce/coordination requirements with selected decision trace, conceptual lifecycle, bounded persona examples and proposed acceptance checks. |
| v0.1 | 2026-11-23 | Updated charter and logical contract status; this coordination specification remains draft. |
