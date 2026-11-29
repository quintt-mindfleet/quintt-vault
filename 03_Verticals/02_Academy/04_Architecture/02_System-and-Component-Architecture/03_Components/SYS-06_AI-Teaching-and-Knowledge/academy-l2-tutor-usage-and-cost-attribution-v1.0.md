---
title: "Academy Level 2 — Tutor usage and cost attribution boundary"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-tutor-usage-and-cost-attribution-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-operating-architecture-v1.1]]", "[[academy-tutor-architecture-v1.2]]", "[[academy-ai-teaching-knowledge-detailed-specification-v1.5]]", "[[academy-l2-data-service-and-operational-boundaries-v1.0]]", "[[academy-l2-tutor-teaching-and-context-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-06_AI-Teaching-and-Knowledge/academy-l2-tutor-usage-and-cost-attribution-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Tutor usage and cost attribution boundary

> **Founder-approved at stated scope (D-488).** Source-derived logical handoffs only; no implementation, processing, operational action or release is authorised.

## Source and identified Level 2 handoff

[[academy-operating-architecture-v1.1|Operating Foundation]] §§4, 7 separates paid Tutor entitlement from undecided cost/service terms; [[academy-tutor-architecture-v1.2|Tutor Foundation]] §§3 and 12 requires governed data, processing and evaluation. The approved [[academy-ai-teaching-knowledge-detailed-specification-v1.5|AI teaching specification]] TK-11 and TK-21 records Founder direction to aggregate Tutor usage and model costs by programme and relevant entitlement without collecting full chats solely for costing. [[academy-l2-data-service-and-operational-boundaries-v1.0|Data/service architecture]] notes aggregate cost; [[academy-l2-tutor-teaching-and-context-v1.0|Tutor architecture]] governs teaching, but the purpose-limited cost handoff between them is not explicit. This is logical architecture, not a selected metric, budget or charging model.

## Logical boundary

| Stage | Responsibility | Constraint |
|---|---|---|
| Allow teaching | CMP-03/06 independently check the actual learner, account, programme and Tutor entitlement before CMP-13 provides permitted teaching. | First two free lessons have no teaching Tutor. Planned unlimited Tutor applies to entitled learners subject to approved service/safety decisions; no cap, extra charge or uptime guarantee is selected. |
| Attribute a permitted use | CMP-13/24 may relate a permitted Tutor usage event to the relevant programme, entitlement and appropriate provider/task context for later aggregate cost analysis. | Usage attribution is not an additional authority to read lesson, assessment or private conversation; separate B2C/B2B accounts and programmes remain distinct. Metrics and attribution granularity, availability and accuracy require design and privacy review. |
| Reconcile and aggregate | CMP-25 may aggregate separately authorised minimal usage and cost information by applicable programme/entitlement for an authorised commercial decision; CMP-20 maintains independently governed minimised trace of protected events. | Provider estimates and missing or delayed usage are not actual verified cost. Do not log full conversations merely for cost tracking, infer mastery or disclose individual private content to sponsors. Exact accounting, permissions, retention and small-group privacy remain open. |
| Human decision and service issue | An authorised human may review cost, capacity and privacy evidence for later commercial decisions. If permitted use is unavailable, provide truthful service status and appropriate support; preserve authorised reading where possible. | No automatic fee, usage limit, learner penalty, provider switch or price change follows from a cost alert. A provider/fallback must meet its separately approved task, location and privacy checks. |
| Control failure | Recheck current permission and required trace before a protected use or disclosure; where required controls are unavailable, block the affected interaction absent an approved alternative. | Do not invent consumption or charge, claim that a missing event was recorded, or retain content to compensate for missing cost data. Actual operations and incident paths remain separately governed. |

## Candidate checks

Not executed: paid versus free preview; attribution to correct programme/account; aggregate result without chat capture; delayed provider cost honestly marked uncertain; no sponsor access to individual conversation; cost alert does not impose cap; trace outage blocks affected action. Model/provider, prices, metrics, retention, qualified privacy review and release remain open.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived Level 2 boundary for Founder review; candidate checks remain unexecuted. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-488); open decisions and unexecuted checks remain. |
