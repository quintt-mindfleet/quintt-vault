---
title: "Academy Level 2 — Persona tool admission and action boundary"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-persona-tool-admission-and-action-boundary-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-persona-foundation-architecture-v1.0]]", "[[academy-authorization-architecture-v1.2]]", "[[academy-l2-persona-authority-and-handoff-v1.0]]", "[[academy-l2-persona-denial-decision-and-recheck-v1.0]]", "[[academy-l2-data-service-and-operational-boundaries-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-02_Persona-Workforce/academy-l2-persona-tool-admission-and-action-boundary-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Persona tool admission and action boundary

> **Founder-approved at stated scope (D-478).** Adds source-derived logical responsibilities within existing components without amending locked sources or selecting operational services. Candidate checks are not test results.

## Source and identified detail

[[academy-persona-foundation-architecture-v1.0|Persona Foundation]] §§3, 5–7 and [[academy-authorization-architecture-v1.2|Authorization]] §6 require independent tool and action authority. The approved [[academy-l2-persona-authority-and-handoff-v1.0|persona handoff]] architecture lists tool governance obligations but does not describe admission, invocation and uncertain action outcomes as a connected boundary. This draft supplies logical detail for existing CMP-11/12 with CMP-03, CMP-20/21 and CMP-24. It is not a tool contract, API, permission grant, implementation or selection of tools.

## Before a tool can be used

1. **Define a proposed tool purpose:** identify the intended personas, users and tasks; actions and separately permitted reads; relevant vertical/organisation/account scope; needed inputs and data classifications; possible side effects; and the human reviewer. State what the tool must not do. A persona's charter or model instruction is not enforcement.
2. **Human-controlled admission and change:** an authorised human reviews the purpose, minimum data/actions, safeguards, separate credential arrangements, change impact and evidence. Record the applicable decision/version under the eventual controlled process. Personas may propose changes but do not alter their own charter, grants, tools or enforcement. Exact approver/delegation and tool inventory remain open.
3. **Assess each access boundary:** document independent identity, permission, privacy/consent, organisation and context checks for the tool, downstream service and requested action; plan trace, failure and duplicate-prevention behaviour. A service credential is not the persona identity or a user's blanket authority. Approval of a tool for one purpose does not automatically approve it for another persona or task.
4. **Test before release:** plan representative allowed and denied actions, cross-organisation access, protected assessment, unavailable required checks/trace, duplicate action handling, kill-switch stop and recovery. Use synthetic information where possible; real data requires separate authorisation. A required failed safety or permission check keeps the affected capability unavailable until corrected, retested and separately approved. These checks are proposed here, not executed.

## Invocation and outcome

| Stage | Logical handoff | Required boundary |
|---|---|---|
| Request | CMP-12 identifies actual persona, requesting user, task, purpose, account/organisation, intended tool and requested action; send only necessary authorised context. | Read, advice, request and execution are separately authorised. A handoff carries no inherited privilege; disclose AI identity and handoff as appropriate. |
| Independent decision | CMP-03 and the relevant tool/service boundary check current actor, charter scope, resource, action, role, relationship, entitlement, consent and applicable conditions before protected access or action. | Missing context or unavailable check blocks the affected work, not an implicit grant. Applicable restrictions and cross-organisation isolation remain in force. |
| Allowed action | Tool receives only independently permitted inputs, performs an independently authorised act, returns the minimal permitted result and uses separately managed service credentials. | Model confidence, a prior read or Founder approval of a different request is not execution authority. Prevent duplicate side effects; exact technical mechanism is open. |
| Denied action | Keep the actual denial blocked, preserve each event and route it through Nex to Founder under [[academy-l2-persona-denial-decision-and-recheck-v1.0|denial, decision and recheck]]. | Group related retries only without losing events; unrelated requests remain distinct. A request-specific Founder decision cannot bypass privacy or current context checks and does not itself execute the action. |
| Pending or uncertain outcome | Correlate the request and returned status with the permitted trace; report confirmed, pending or uncertain status honestly. Investigate excess access or action through an authorised human. | An invocation, timeout or unverified response is not proof of completion; do not automatically repeat a potentially completed side effect. The precise reconciliation and retry mechanism remains to be designed. |
| Pause or control failure | If a required permission or trace control fails, block affected activity unless a separately approved safe process exists. On a Founder kill-switch pause, stop safely stoppable work, flag completed or unstoppable work and inform affected users. | Other people may pause only if separately authorised; none appointed here. Recheck controls and obtain Founder approval before restart after a kill-switch pause. No running tool or recovery capability is claimed. |

## Decisions and dependency boundary

SYS-01 independently enforces authority; SYS-02 identifies the persona and task; SYS-08 routes denied requests; SYS-09 provides minimised linked evidence and pause; SYS-11 provides controlled interfaces. Tool catalogue, approvers, input validation, trace retention, retry/reconciliation, incident notifications and operational capacity remain open. Do not infer a hosted tool, vault access, credentials, infrastructure or repository from this draft.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived Level 2 boundaries; open decisions and unexecuted checks remain. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-478); open decisions and unexecuted checks remain. |
