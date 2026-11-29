---
title: "Academy Level 2 — Persona denial, decision and recheck"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-persona-denial-decision-and-recheck-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, chropod, ethicspod, pmopod]
related: ["[[academy-persona-foundation-architecture-v1.0]]", "[[academy-authorization-architecture-v1.2]]", "[[academy-l2-persona-authority-and-handoff-v1.0]]", "[[academy-l2-support-disclosure-and-human-review-v1.0]]", "[[academy-l2-trace-pause-and-recovery-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-08_Support-and-Governance/academy-l2-persona-denial-decision-and-recheck-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Persona denial, decision and recheck

> **Founder-approved at stated scope (D-475).** Adds logical detail to existing components without amending locked sources, selecting unresolved policies or authorising implementation. Candidate checks have not been executed.

## Purpose and source

[[academy-persona-foundation-architecture-v1.0|Persona Foundation]] §5 and [[academy-authorization-architecture-v1.2|Authorization]] §6 require every actually denied persona request to remain denied and reach Founder through Nex. The approved [[academy-l2-persona-authority-and-handoff-v1.0|persona handoff]] and [[academy-l2-support-disclosure-and-human-review-v1.0|support and review]] architectures state the boundary; this draft develops its decision, withdrawal and recheck lifecycle across CMP-12, CMP-19 and CMP-20. It proposes logical handling for review, not an implemented queue, new role or new permission.

## Lifecycle and logical responsibility

| Event | Logical handling | Required boundary |
|---|---|---|
| Request received | CMP-12 identifies actual persona, user, purpose, requested action/resource and necessary organisation/programme context. CMP-03 independently checks the specific request before data access or action. | A handoff or user instruction does not transfer authority. Reading, advice, requesting and acting are distinct; an authorised read is not permission to execute. |
| Decision unavailable or context incomplete | Stop the affected protected act; distinguish an unavailable decision or missing context from a decision that actually denied. Tell the user an honest status and request only necessary clarification or offer support. | A technical error cannot be used to conceal or omit an actual denied request. No outage bypass exists without separately approved safe process. Do not claim a queue has accepted work when its status is unknown. |
| Actual denial | Preserve the denied decision, request identity, reason suitable for review and minimal relevant context through CMP-20. CMP-19 routes it via Nex/Masterpod for Founder decision while keeping the original act blocked. | Every denied persona request is routed, including a denial that arises after a previous permission check. Don't expose unnecessary private content or sensitive security details in notices. |
| Related retry or separate request | Relate retries of the same underlying request for review efficiency, keeping a distinct event and outcome for every denial. Keep unrelated requests distinct. | Grouping does not erase events or imply new permission. What constitutes a retry, matching criteria and queue mechanics remain open. |
| Urgent need or withdrawal | Prioritise urgency in review and, where independently authorised and actually available, offer human support for the underlying need without performing the denied act. On user withdrawal stop work dependent on the request, but preserve required denial review and trace. | No human response SLA, substitute approval authority or entitlement override is assumed. Privacy and access to supporting evidence remain scoped. |
| Founder review | Nex prepares only necessary information; Founder may approve the specific request, reject it or request more information. Record the decision and communicate appropriate status. | A reviewer assigned to a persona does not replace Founder approval of its denial. Approval is not a standing grant, cannot waive privacy, consent or organisation rules, and does not itself execute the action. |
| Proposed execution after approval | A separately authorised actor re-establishes current user, organisation, context, purpose, consent, relevant grant and execution permission at each actual boundary. Execute only if all checks allow, then report confirmed outcome. | Revoked entitlement, changed scope or failed checks block the affected act; a fresh denial follows the same Founder route. Do not report completion if result is pending or uncertain. |
| Delivery / review interruption | Retain known evidence and a truthful unresolved status where possible; route recovery to authorised humans. Re-establish controls and context before resuming. | Queue durability, deduplication, urgency levels, ownership, communication and retention still require decisions. Do not assert guaranteed delivery, indefinite retention or a live service. |

## Dependency and candidate cases

SYS-01 provides independent decisions; SYS-02 attributes the task and handoff; SYS-08 coordinates review/support; SYS-09 protects minimised correlated evidence and pause/recovery. Candidate tests, **not executed**: actual denial and distinct retries; unrelated denials; missing context versus control outage; review unavailable; user withdraws; urgent support without granting access; Founder approval followed by revoked consent; separately authorised execution; new denial after recheck; trace failure. Expected/actual results and human review must be recorded when separately authorised testing occurs.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived Level 2 lifecycle and handoff responsibilities; decisions and checks remain open. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-475); open decisions and unexecuted checks remain. |
