---
title: "Academy — Tutor interaction and learner memory"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-experience-tutor-memory-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-experience-interaction-batch-v1.0]]", "[[academy-user-experience-and-journeys-v0.3]]", "[[academy-component-spec-tutor-retrieval-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/02_Product-and-Experience/Interaction-Specifications/academy-experience-tutor-memory-v1.0.md"
tags: [academy, product-experience, interaction-specification, locked]
---

# Tutor interaction and learner memory

> **Founder-approved interaction requirements at stated scope (D-468).** Source documents prevail. These are not approved UI, visual designs, exact fields, technical stack, implemented screens, tests or permission to build. Outstanding decisions are not silently selected.

**User:** learner with relevant teaching Tutor entitlement; Orbi support is separate. **Sources:** [[academy-lumi-persona-charter-v1.0]]; [[academy-component-spec-tutor-retrieval-v1.0]]; [[academy-user-experience-and-journeys-v0.3]] §5.

| State | Required interaction | Boundary / exception |
|---|---|---|
| Available / opened | Identify Lumi as AI; use authorised curriculum and allowed general knowledge; show applicable uncertainty and provide a way to ask for another explanation. | Tutor does not impersonate a human or independently assess/certify. Do not silently change locked teaching. |
| No entitlement or free preview | Explain Tutor is not included and show permitted support/learning options. | Orbi can provide routine support but cannot provide teaching as a bypass. |
| Request requires disallowed access | Explain inability in a privacy-safe way, preserve denial and review route. | Each actual persona denial routes via Nex/Masterpod to Founder, grouped only when related while retaining events. Missing checks are not automatically denials. |
| Optional personalised memory | Offer inspection, correction/removal and a way to stop optional personalisation under applicable policy. | Relevant authorised preferences only; no automatic full profile or sharing, and progress/assessment/audit records are separate. |
| Permission/required trace fails | Explain affected interaction cannot continue; offer independently authorised support or reading where feasible. | No unsafe bypass, full-chat monitoring or invented completion. |
| Tutor unavailable or paused | State limitation and available alternatives. | Founder approves restart; safe-stop and flags apply; no automatic replay of withdrawn or denied requests. |

**Candidate checks:** free learner cannot access Lumi teaching; memory removal does not erase formal evidence; a denied request stays denied even after a handoff; trace outage blocks affected interaction. Unexecuted. **Open:** memory UI, model/provider, retention, teaching style selection and outage implementation.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded interaction states and unexecuted acceptance examples. |
| v1.0 | 2026-11-23 | Founder approved this selected interaction authoring at stated scope (D-468); open choices and checks remain. |
