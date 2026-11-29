---
title: "Academy — Component specification — support, denial, trace and safety (CMP-18–21)"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-component-spec-support-safety-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-support-governance-trace-safety-detailed-specification-v1.8]]", "[[academy-persona-workforce-coordination-detailed-specification-v1.1]]", "[[academy-cross-system-service-contracts-v1.2]]", "[[academy-component-specification-authoring-plan-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/System-Specifications/academy-component-spec-support-safety-v1.0.md"
tags: [academy, developer-requirements, component-specification, locked]
---

# Component specification — support, denial, trace and safety (CMP-18–21)

> **Founder-approved selected requirements authoring (D-461), not permission to build or use systems.** Existing approved sources take precedence; this document records approved bounded details, not amendments to other locked sources. Candidate checks are unexecuted. Component/record names are logical, not mandated services or tables. The completed programme and tutor-script files remain locked inputs, not subject to routine re-review.

## Operations and obligations

| Operation | Required inputs and independently checked outcome | Failure and unresolved detail |
|---|---|---|
| Support and escalation | Orbi handles authorised routine support; learner may request human help directly without exhausting AI. Handoff only minimum permitted context and seek approval where required. | Free support limit/reset remain undecided; no extra charge selected. If Orbi/human unavailable, explain honestly and offer appropriate available route without promised response. SG-01–04/38–40. |
| Advise and review denial | Pris gives scoped advice, not enforcement. Nex prepares each actual denied persona request for Founder with minimal independently permitted evidence; group only related retries but retain each event. | Pending denial stays denied. More-information request grants nothing; Founder decision is request-specific, execution separately authorised with fresh checks. SG-29–32; PW-07–09. |
| Record and review trace | Correlate minimum actors, purpose, scope, permission and factual outcome; independently restrict reviewer access. | No automatic full-chat collection or persona edit/delete of its own events. Lawful correction and disposal need trace and qualified retention review. SG-08/09. |
| Pause / recover | Founder may pause capability, persona or all; others only if separately authorised. Stop safely, flag completed/unstoppable work, give appropriate status; Founder approves restart. | Failed required trace/check blocks affected work absent separately approved safe process; recheck current context on recovery and do not auto-replay denied/withdrawn work. PW-14/15; SC-12/19/20. |

A withdrawal stops underlying action but does not remove the obligation to route the actual denied request. Queue outage must not silently erase that obligation, but durable recovery design and actual capacity remain open; an outage is not automatically a policy denial.

## Candidate checks — not executed

1. Related retries plus unrelated denial → preserve each event, group only related requests and route all actual denials (SC-T11).
2. Request withdrawn while queue unavailable → stop action, retain review obligation; no later automatic execution (SC-T20).
3. Pause after one completed and one unstoppable action → flag both honestly; Founder restart and current checks required (SC-T13/21).
4. User requests human support after free AI assistance exhaustion → preserve appropriate request route, no invented immediate availability (SG-T02).


## Remaining decisions and authority

Open technical, privacy, retention, operating and provider choices cannot be settled by these logical descriptions. Obtain the relevant decisions and qualified review before operational use. No real records, provider, environment, model, database, tests or learner activity were accessed or run. The earlier [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG assessment amendment]] remains separately pending.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded developer-facing requirements; no operational activity. |
| v1.0 | 2026-11-23 | Founder approved this selected authoring artifact (D-461); open technical choices and later operational authority remain separate. |
