---
title: "Academy Quality Requirements — Availability, interruption and safe degradation"
version: "0.1"
status: draft
---

# Availability, interruption and safe degradation

**Cross-cutting build-design requirements draft.** Sources: [[academy-exception-handling-batch-v0.1]]; [[academy-persona-interaction-pause-recovery-v0.1]]; [[academy-persona-interaction-batch-approval-v1.0|D-579]] approves persona briefs at discussion scope. Existing controlled requirements prevail.

| Concern | Candidate requirement or boundary | Future verification evidence |
|---|---|---|
| Dependency outage | An unavailable required identity, policy, source or trace check must not become permission for a protected action. | Later simulate failure at each applicable boundary and verify truthful unavailable versus actual denial handling. |
| Partial capability | A persona or provider outage must not be presented as a total outage if an independently authorised structured route genuinely remains available. | Later verify applicable read/support alternatives and access controls without assuming a fallback provider is approved. |
| Pause and restart | A scoped pause must distinguish safely stopped, completed and unconfirmed remote work; Founder approval is required for restart. | Later rehearse authorised pause, review, recheck and restart using synthetic effects; no automatic replay of withdrawn or denied requests. |
| Operational communications | Affected users and authorised operators need truthful relevant status, not an invented restoration time or a claim of completed recovery. | Later verify state updates, permitted recipients and exception handoff when notification delivery itself is uncertain. |

**Open decisions:** Actual availability objectives, incident roles, operating hours, fallback services and escalation timing require explicit decision. No live availability guarantee is established.

**Status:** All verification is future candidate work, not a passed test, selected tool, quantitative target or release finding. Formalise applicable measurement, owner, evidence location and gate in the [[academy-tech-pmo-authoring-and-delivery-register-v0.1|Tech PMO]] before seeking Founder approval of the completed plan. No implementation or deployment is authorised.
