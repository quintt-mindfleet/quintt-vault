---
title: "Academy — Shared Persona and Tool Governance Gap Requirements"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-shared-persona-tool-governance-gap-requirements-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-decision-trace-batch-321-360-v1.0]]", "[[academy-persona-foundation-architecture-v1.0]]", "[[academy-persona-tool-contract-batch-v1.0]]", "[[academy-persona-workforce-coordination-detailed-specification-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-shared-persona-tool-governance-gap-requirements-v1.0.md"
tags: [academy, personas, tools, governance, requirements, locked]
---

# Academy — Shared Persona and Tool Governance Gap Requirements

> **Founder-approved initial requirements, not a controlled amendment to other locked sources or implementation authority.** The [[academy-decision-trace-batch-321-360-v1.0|decision trace]] identifies further detail for review. [[academy-persona-foundation-architecture-v1.0|Persona Foundation]], [[academy-authorization-architecture-v1.2|Authorization]] and approved tool contracts govern. Candidate checks have not been executed.

| ID | Proposed requirement / decision | Boundary and open design | Check |
|---|---|---|---|
| ST-01 | An authorised tool records the Founder's approval, rejection or request for more information linked to the specific denied request; Nex cannot represent its own recommendation as the Founder's decision. **D-343**. | Authenticate and attribute decision; more-information request grants no access. All denials remain blocked pending authorised decision, execution is separate and conditional, and review evidence minimised. Actual tool and queue not implemented. | ST-T01 |
| ST-02 | Nex may alert Founder and recommend a persona pause; activation is reserved to Founder or separately authorised named people, and restart requires Founder approval. **D-345**. | No persona may activate its own pause under this decision; no other operator appointed. Define notification, scope, safe stop, confirmed/unstoppable actions and human support. | ST-T02 |
| ST-03 | Design identity, permission checks, handoffs and trace with potential reuse by future MindFleet verticals, while keeping Academy programme, learner and assessment rules identifiable. **D-351, D-353**. | Logical reuse is a direction, not a selected deployment structure, future vertical release, repository creation or permission to build. Source and data boundaries remain distinct. | ST-T03 |
| ST-04 | Academy persona approval does not automatically authorise use/access in another vertical. Each vertical and persona use requires approved purpose, information scope and permissions; shared platform membership does not automatically allow transfer of Academy learner data. **D-352, D-360**. | Any sharing requires authorised purpose, applicable privacy/legal and consent checks and separately authorised execution. No cross-vertical data transfer or additional vertical is approved. | ST-T04 |
| ST-05 | Assess a shared capability change's impact on every affected persona and vertical, and test and approve before use. **D-354**. | Define dependency map, owners, regression evidence and human approval; no future vertical assumed deployed. Change to locked sources remains controlled, implementation separate. | ST-T05 |
| ST-06 | For an Academy persona request, both shared-platform safeguards and applicable Academy rules must be satisfied. If they appear to conflict, do not assume broader permission wins; block affected access and refer conflict to authorised human for reconciliation. **D-356–357**. | Every actual denied persona request still goes via Nex to Founder. Resolve conflicts in locked sources through controlled amendment, not persona override; no universal conflict hierarchy invented. | ST-T06 |
| ST-07 | If required vertical or organisation context is absent, establish it before allowing dependent access; do not assume Academy or an organisation. **D-358**. | Distinguish missing context/check outage from an actual denial without suppressing any Founder review. Define trusted context, safe notice, scope and trace. | ST-T07 |
| ST-08 | If a shared capability is unavailable, do not bypass required safeguards; affected protected interaction remains unavailable unless a separately authorised alternative applies. **D-359**. | None is approved by this decision. Preserve required permission/trace and authorised human support; don't treat availability loss as approval or invent fallback. | ST-T08 |

## Candidate checks — not executed

| ID | Scenario and expected result |
|---|---|
| ST-T01 | Nex recommends approval but Founder asks for more information: record authenticated human decision separately; request remains denied and evidence retrieval needs its own permission. |
| ST-T02 | Nex recommends pausing Lumi: no self-activation; Founder or separately authorised named human may pause, and Founder approves restart after review. |
| ST-T03 | A common handoff design is reused in concept: Academy-specific assessment and privacy rules remain identifiable; no service or future vertical automatically created. |
| ST-T04 | Future vertical requests Academy learner data because it shares persona identity: no automatic transfer; require separate purpose, privacy, permission and execution approvals. |
| ST-T05 | A common policy changes: assess all affected personas and verticals, retest relevant cases and obtain applicable human approval before use. |
| ST-T06 | Shared rule appears permissive but Academy rule appears restrictive: block affected access and refer conflict for human reconciliation; actual persona denial goes to Founder. |
| ST-T07 | Request lacks required organisation context: do not infer a tenant or allow dependent access; communicate safely and distinguish missing context from a real denial. |
| ST-T08 | Required shared permission or trace service is unavailable: block affected interaction without unapproved fallback, preserve separately authorised support where possible. |

## Follow-up

Define policy composition, independent authority, trusted context, dependencies, human decisions, notifications and regression evidence; controlled amendments and implementation require separate approval. No persona, queue, database or shared service was accessed or created.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted denial-decision and shared-capability governance requirements with proposed checks. |
| v1.0 | 2026-11-23 | Founder approved this initial document at its stated scope; prior draft preserved. Full trace, controlled integration, execution of checks and development authority remain open. |
