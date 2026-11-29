---
title: "Academy — Operation contracts — Persona, support, trace and safety"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-operation-contracts-persona-safety-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-persona-workforce-coordination-detailed-specification-v1.1]]", "[[academy-support-governance-trace-safety-detailed-specification-v1.8]]", "[[academy-cross-system-service-contracts-v1.2]]", "[[academy-component-specification-authoring-plan-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/08_Contracts/academy-operation-contracts-persona-safety-v1.0.md"
tags: [academy, developer-requirements, operation-contracts, locked]
---

# Operation contracts — Persona, support, trace and safety

> **Founder-approved selected requirements authoring (D-461), not permission to build or use systems.** Existing approved sources take precedence; this document records approved bounded details, not amendments to other locked sources. Candidate checks are unexecuted. Component/record names are logical, not mandated services or tables. The completed programme and tutor-script files remain locked inputs, not subject to routine re-review.

## Shared contract rules

The sender and recipient below are logical responsibilities, not prescribed network topology. For each operation independently verify actual actor, purpose, resource, current scope and applicable privacy/consent/entitlement; return only minimum authorised facts. `confirmed`, `pending`, `denied`, `needs-context`, `unavailable` and `uncertain` describe meanings, not approved protocol codes. Record appropriate minimal trace; a correlation reference does not grant permission. Each actual denied persona request stays denied and routes via Nex to Founder.

## Operations

| Operation | Sender → recipient; trusted inputs | Required output / independently authorised effect | Failure, retry and source |
|---|---|---|---|
| Request handoff / action | Persona or human → recipient/tool; actual actor, requester, task/purpose, relevant organisation, minimum separately permitted context. | Disclose AI/handoff; each recipient independently authorises its own read, advice, request or action; no credential or privilege inheritance. | Unauthorised persona request remains denied and routes via Nex to Founder; no automatic full chat transfer. SC-09/T10. |
| Review actual denial | SYS-09/08 → Nex → Founder; individual denial event, minimum permitted evidence and relevant scope. | Retain each event; group related retries only, keep unrelated requests separate; Founder approves specific request, rejects or requests more info. | No pending approval grants access. Withdrawal stops underlying work but not review; separately authorised execution rechecks privacy/consent/context. SC-10/19/T11/T20. |
| Transfer support request | Learner/Orbi → authorised human support; issue, independently permitted necessary context, notice and learner approval where required. | Learner may directly request human support; return honest status, not full chats by default. | If human or Orbi unavailable, explain and provide appropriate available route; no promise of immediate response or bypass. SC-11/T12; SG-38–40. |
| Trace and pause/recover | SYS-02/08/09 → independently authorised trace/safety actor; participants, purpose, permission, outcome and affected scope. | Minimal linked events; Founder or separately authorised human pauses, Founder approves restart; safely stop/flag in-flight effects and recheck. | Failed required trace/check blocks affected work absent approved alternative; no automatic replay of denied/withdrawn actions. SC-12/20/T13/T21. |
| Reconcile uncertain tool action | Persona/tool → separately authorised execution process; scoped request and factual outcome evidence. | Confirm success only on reliable confirmation; preserve attempts and prevent duplicate effects. | Unknown completion is uncertain, not success/failure; reconcile before retry. TC-01–07; D-348/350. |

## Design and candidate checks

**Failure/authority rule:** every actual persona denial retains Founder-review obligation even if withdrawn or queue unavailable; an outage is not itself an actual denial. No selected queue, delivery guarantee, exact status schema, retention period or other operator is approved.

**Candidate checks (unexecuted):** unrelated denials never merge (SC-T11); withdrawal after failed queue blocks action while review remains (SC-T20); paused persona cannot restart without Founder approval/current checks (SC-T13); uncertain tool effect is not automatically repeated (TC-T10).

## Remaining decisions and authority

Open technical, privacy, retention, operating and provider choices cannot be settled by these logical descriptions. Obtain the relevant decisions and qualified review before operational use. No real records, provider, environment, model, database, tests or learner activity were accessed or run. The earlier [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG assessment amendment]] remains separately pending.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded developer-facing requirements; no operational activity. |
| v1.0 | 2026-11-23 | Founder approved this selected authoring artifact (D-461); open technical choices and later operational authority remain separate. |
