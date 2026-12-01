---
title: "Academy Platform Ownership Map — Communications, governance and support"
version: "0.1"
status: draft
---

# Communications, governance and support

**Proposed responsibility map**, not a code tree creation instruction. Sources: [[academy-communications-event-detail-batch-v0.1]]; [[academy-exception-persona-support-v0.1]]; [[academy-development-readiness-batch-approval-v1.0|D-587]] approves readiness components at working scope only. Approved logical repository structure and controlled decisions prevail.

| Approved location / boundary | Candidate responsibility | Must not infer | Open design or future verification |
|---|---|---|---|
| `modules/communications` | Resolve permitted recipients, approved business events and factual dispatch state. | Do not infer delivery from local queueing, provider acceptance or an unverified response. | 49 business-event requirements are approved at scope; templates/channels/providers remain open. |
| `modules/governance` | Bounded policy and protected trace, scoped pause, Founder review and authorised change governance. | A persona cannot alter its own audit history, approve its denial or restart without Founder approval. | Actual trace mechanism, authorised pause roles, retention and queue capacity remain open. |
| `modules/support` | Scoped support case, human/persona handoff and sensitive access decisions. | Support role alone does not grant blanket private-chat or learner-data access; human exception is not a persona grant. | Apply learner approval/default and existing limited exceptions; channels, capacity and timing remain open. |
| Cross-module incident response | Coordinate factual pending/unknown external effects and safe support or recovery. | Do not claim remote work has stopped, a payment failed or an incident is resolved without evidence. | Record authorised actions and separately decide release/operations escalation. |

## Boundary

Locations are logical placements in the proposed Platform repository, not claims that code, services or folders currently exist. A folder is not a security boundary, separate deployment or standalone repository. Exact internal files, contracts, schema, versions, policies and test cases need approval; no development, test execution or data use is authorised.
