---
title: "Academy Quality Requirements — Responsive and understandable performance"
version: "0.1"
status: draft
---

# Responsive and understandable performance

**Cross-cutting build-design requirements draft.** Sources: [[academy-tech-choice-platform-api-v0.1]]; [[academy-persona-interaction-batch-v0.1]]; [[academy-persona-interaction-batch-approval-v1.0|D-579]] approves persona briefs at discussion scope. Existing controlled requirements prevail.

| Concern | Candidate requirement or boundary | Future verification evidence |
|---|---|---|
| User-facing delay | For journeys requiring loading, describe pending work and provide a truthful state rather than an unresponsive or false-success interaction. | Later measure representative account, learning and persona journeys separately, including slow or interrupted networks. |
| Persona and remote effects | Distinguish a generated explanation, a background task and a provider action; do not promise an external effect while awaiting confirmation. | Later measure time to useful response and time to confirmed outcome separately; exercise provider timeout and user cancellation. |
| Concurrency correctness | Increased load must not create duplicate seat allocation, credit consumption or programme starts. | Later run approved concurrent synthetic cases with actual results and evidence, not just a latency benchmark. |
| Practical local footprint | The future synthetic-data local profile must be assessed against the reported Intel Mac, memory and OrbStack environment. | Later record real measured startup/resource use and compatibility on the Founder’s machine; do not infer from the sandbox. |

**Open decisions:** Select workload, percentile, devices, observation window and actual performance budgets after journeys and architecture are approved. No SLA, capacity figure or benchmark result is implied.

**Status:** All verification is future candidate work, not a passed test, selected tool, quantitative target or release finding. Formalise applicable measurement, owner, evidence location and gate in the [[academy-tech-pmo-authoring-and-delivery-register-v0.1|Tech PMO]] before seeking Founder approval of the completed plan. No implementation or deployment is authorised.
