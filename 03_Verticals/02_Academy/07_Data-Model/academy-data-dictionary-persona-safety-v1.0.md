---
title: "Academy — Data dictionary — Persona, support, trace and safety"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-data-dictionary-persona-safety-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-persona-workforce-coordination-detailed-specification-v1.1]]", "[[academy-support-governance-trace-safety-detailed-specification-v1.8]]", "[[academy-logical-data-lifecycle-specification-v1.2]]", "[[academy-component-specification-authoring-plan-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Data-Model/academy-data-dictionary-persona-safety-v1.0.md"
tags: [academy, developer-requirements, data-dictionary, locked]
---

# Data dictionary — Persona, support, trace and safety

> **Founder-approved selected requirements authoring (D-461), not permission to build or use systems.** Existing approved sources take precedence; this document records approved bounded details, not amendments to other locked sources. Candidate checks are unexecuted. Component/record names are logical, not mandated services or tables. The completed programme and tutor-script files remain locked inputs, not subject to routine re-review.

## Logical record dictionary

R means a logically necessary fact for the named record or transition; C means conditional when applicable. These are functional needs, not physical column choices, a legal basis, or permission to collect data.

| Logical record and relationships | Facts and conditionality | Invariants, lifecycle and access |
|---|---|---|
| Persona / charter | R: persona identity, approved charter/version, task scope/status, human review relationship; C: separately authorised tool/model/credential references. | Persona, human, model and credentials distinct; no self-grant or self-edit. PW-01–05. |
| Task / handoff | R: participants, purpose, task, relevant scope and outcome; C: independently authorised minimal context and recipient. | Each recipient and action independently checked; disclose handoff, no automatic full-chat sharing. LD-11/18. |
| Actual denial event | R: actor, requested action/resource, purpose, actual denial and review correlation; C: related retry-group reference. | Retain each event; route every actual persona denial through Nex to Founder, group related only. Check outage is not automatically denial. PW-07; LD-12. |
| Founder review / execution | R: request-specific review status; C: attributed Founder decision, changed context or withdrawal when present, separately authorised execution outcome if attempted. | Approval not standing authority; recheck privacy, consent, org/context/action. Withdrawal stops work, not review. PW-08/09; SG-29–32. |
| Support request / handoff | R: requester, purpose and factual status; C: minimum authorised issue, recipient and learner approval. | Direct human request route; no automatic chat export or unsupported response time. SG-01–04. |
| Trace, incident and pause | R: actor, purpose, permission/outcome and correlation; C: affected scope, in-flight effects and authorised pause/restart decisions. | No persona edit/delete of own events; lawful corrections/disposal traceable. Founder approves restart; no auto-replay of denied/withdrawn work. LD-12/14/18; SC-12. |

## Relationships, lifecycle and safeguards

One review item may group related denial events, but each event remains and unrelated requests are separate. Trace is not blanket chat monitoring. Required check/trace failure blocks affected work absent separately approved safe process. Queue durability, event identity, human capacity, notice and lawful retention/disposal are not selected.

**Unexecuted scenarios:** two related and one unrelated denial preserve individual events (LD-T12); withdrawn request stays stopped but reviewed (LD-T18); failed trace blocks protected interaction (SC-T13).

## Remaining decisions and authority

Open technical, privacy, retention, operating and provider choices cannot be settled by these logical descriptions. Obtain the relevant decisions and qualified review before operational use. No real records, provider, environment, model, database, tests or learner activity were accessed or run. The earlier [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG assessment amendment]] remains separately pending.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded developer-facing requirements; no operational activity. |
| v1.0 | 2026-11-23 | Founder approved this selected authoring artifact (D-461); open technical choices and later operational authority remain separate. |
