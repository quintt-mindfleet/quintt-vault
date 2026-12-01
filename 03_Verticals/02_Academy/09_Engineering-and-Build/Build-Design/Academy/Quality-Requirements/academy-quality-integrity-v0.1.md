---
title: "Academy Quality Requirements — Correctness, evidence and controlled correction"
version: "0.1"
status: draft
---

# Correctness, evidence and controlled correction

**Cross-cutting build-design requirements draft.** Sources: [[academy-transaction-boundaries-batch-v0.1]]; [[academy-cross-domain-handoff-details-batch-v0.1]]; [[academy-persona-interaction-batch-approval-v1.0|D-579]] approves persona briefs at discussion scope. Existing controlled requirements prevail.

| Concern | Candidate requirement or boundary | Future verification evidence |
|---|---|---|
| Authoritative facts | Use owned, versioned evidence for payment, invitation, completion, progress and programme clocks; distinguish claimed and verified facts. | Later test duplicate, forged, stale and conflicting synthetic source events; verify actor, source and status. |
| Concurrent changes | Seat allocation, starts, formal removal and eligible credit consumption must not create duplicate or contradictory effects. | Later exercise accept/expire, last seat, duplicate start and concurrent credit consumption with actual reproducible evidence. |
| External uncertainty | A local intent, remote acceptance and actual delivery/payment are separate; no distributed atomicity is presumed. | Later inject loss before and after remote calls, reconcile unknown outcomes and check unsafe retries are blocked. |
| Correction and lineage | Authorised correction must preserve appropriate evidence of source, previous decision, attribution and affected downstream facts. | Later exercise content withdrawal, changed completion source and administrative correction; final correction authority remains to be agreed. |

**Open decisions:** Physical schema, isolation, trusted time, idempotency keys and correction procedures are not selected. These are logical requirements, not evidence of integrity in a running system.

**Status:** All verification is future candidate work, not a passed test, selected tool, quantitative target or release finding. Formalise applicable measurement, owner, evidence location and gate in the [[academy-tech-pmo-authoring-and-delivery-register-v0.1|Tech PMO]] before seeking Founder approval of the completed plan. No implementation or deployment is authorised.
