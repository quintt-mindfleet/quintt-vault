---
title: "Academy Quality Requirements — Maintainability, versioning and development handoff"
version: "0.1"
status: draft
---

# Maintainability, versioning and development handoff

> **Current decision update:** [[academy-api-platform-repository-decision-v1.0|D-606]] decides the API remains inside Platform initially. Earlier open-status language below is historical; later extraction needs a separate decision.

**Cross-cutting build-design requirements draft.** Sources: [[academy-tech-pmo-task-packs-index-v0.1]]; [[academy-technical-options-supply-chain-v0.1]]; [[academy-persona-interaction-batch-approval-v1.0|D-579]] approves persona briefs at discussion scope. Existing controlled requirements prevail.

| Concern | Candidate requirement or boundary | Future verification evidence |
|---|---|---|
| Module ownership | Use the approved modular Platform boundaries and separate Infra repository; do not assume separate services or a persona repository. | Later check permitted dependencies, module-owned records, reusable contracts and restricted cross-module access. |
| Versioned handoffs | Keep contracts, schema changes, content and dependencies traceable to approved versions and affected consumers. | Later verify compatible Platform/Infra revisions and controlled migration/evidence; physical tooling remains open. |
| Future development workflow | After Founder approves the completed Tech PMO, the Founder relays task instructions to OpenCode/Codify in a new chat and returns reports for assistant validation. | Later handoffs must include source decisions, prerequisites, actual revisions, synthetic results, failure and reviewer; no code is authorised here. |
| Controlled change | Material changes to approved requirements or the eventually approved sequence use the agreed controlled ADR/amendment process. | Later distinguish material change from routine fixes and retest affected controls; ADR authority and exact procedure remain open. |

**Open decisions:** Runtime, package manifest, CI, code conventions, review ownership, exact sequence and ADR authority still require approval. The API separate-repository question remains unanswered.

**Status:** All verification is future candidate work, not a passed test, selected tool, quantitative target or release finding. Formalise applicable measurement, owner, evidence location and gate in the [[academy-tech-pmo-authoring-and-delivery-register-v0.1|Tech PMO]] before seeking Founder approval of the completed plan. No implementation or deployment is authorised.
