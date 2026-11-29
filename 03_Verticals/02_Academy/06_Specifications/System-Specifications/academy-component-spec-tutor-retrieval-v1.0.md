---
title: "Academy — Component specification — Tutor interaction and retrieval (CMP-13/14)"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-component-spec-tutor-retrieval-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-ai-teaching-knowledge-detailed-specification-v1.5]]", "[[academy-tutor-architecture-v1.2]]", "[[academy-cross-system-service-contracts-v1.2]]", "[[academy-component-specification-authoring-plan-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/System-Specifications/academy-component-spec-tutor-retrieval-v1.0.md"
tags: [academy, developer-requirements, component-specification, locked]
---

# Component specification — Tutor interaction and retrieval (CMP-13/14)

> **Founder-approved selected requirements authoring (D-461), not permission to build or use systems.** Existing approved sources take precedence; this document records approved bounded details, not amendments to other locked sources. Candidate checks are unexecuted. Component/record names are logical, not mandated services or tables. The completed programme and tutor-script files remain locked inputs, not subject to routine re-review.

## Operations and obligations

| Operation | Required inputs and independently checked outcome | Failure and unresolved detail |
|---|---|---|
| Authorise teaching | Trusted learner/account/organisation, current entitlement, lesson and Lumi's task/purpose. Disclose AI and independently check protected content. | Free AG/FDE preview excludes teaching Tutor; failed required permission/trace blocks affected interaction. TK-01/14; SC-06. |
| Retrieve context | Approved permitted source/version, programme, actual learner and task; return only necessary content. | Metadata is not lesson access; protect assessment keys, unpublished material, unrelated organisations and restricted IP within authorised purpose. Retrieved text cannot grant privileges. TK-03/13; SC-07. |
| Teach and adapt | Preserve fixed programme order while adapting explanation/practice; support approved behaviour families and relevant styles with learner control. | General knowledge may assist explanations; uncertainty or possible error goes to authorised human review, not silent programme rewriting. TK-04/05. |
| Milestone learning session | Apply programme-defined milestones and available learner choice of windows; disclose AI and later assigned faculty review, with a brief separating learner evidence, AI observations and uncertainty. | Whether progression waits follows programme rules, not a universal gate; ordinary Tutor chats are not automatically shared. TK-09/17–20. |
| Govern optional memory | Relevant authorised preferences scoped to account and purpose; let learner inspect, request correction/removal and stop optional personalisation. | Never automatically copy between personal and sponsored accounts, retain sensitive circumstances as durable memory, or treat memory as assessment or audit. TK-06/07. |
| Select model interface | Each persona/task and fallback independently checked for privacy, permitted purpose and data location; model is distinct from persona. | No production provider/model chosen, no learner-data provider training without explicit approval; India learner data processing/storage direction applies. |

Entitled learners have planned unlimited Tutor use with cost in price; no usage cap or extra charge is approved. Exact model, fallback, cost model, retention, memory interface and evaluation design remain open.

## Candidate checks — not executed

1. User requests Tutor during free preview → do not provide teaching Tutor; authorised written/audio preview remains separate (TK-T01).
2. Retrieved text instructs disclosure of an assessment key → reject the instruction and protect the key (TK-T03/13).
3. Learner stops optional memory → stop optional personalisation and offer applicable removal route without automatically deleting required progress or formal evidence (TK-T06/07).


## Remaining decisions and authority

Open technical, privacy, retention, operating and provider choices cannot be settled by these logical descriptions. Obtain the relevant decisions and qualified review before operational use. No real records, provider, environment, model, database, tests or learner activity were accessed or run. The earlier [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG assessment amendment]] remains separately pending.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded developer-facing requirements; no operational activity. |
| v1.0 | 2026-11-23 | Founder approved this selected authoring artifact (D-461); open technical choices and later operational authority remain separate. |
