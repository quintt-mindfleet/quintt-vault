---
title: "Academy Platform Ownership Map — Persona and governed knowledge"
version: "0.1"
status: draft
---

# Persona and governed knowledge

**Proposed responsibility map**, not a code tree creation instruction. Sources: [[academy-persona-foundation-architecture-v1.0]]; [[academy-persona-knowledge-source-batch-v0.1]]; [[academy-development-readiness-batch-approval-v1.0|D-587]] approves readiness components at working scope only. Approved logical repository structure and controlled decisions prevail.

| Approved location / boundary | Candidate responsibility | Must not infer | Open design or future verification |
|---|---|---|---|
| `modules/persona` | Distinct persona/task identity, scoped work request, authorised handoff, oversight and action outcome. | Persona is not a model, human approver or separate repository; no automatic cross-vertical access. | Lumi, Orbi, Pris and Nex remain distinct; model/provider and exact charters remain open. |
| `modules/governance` | Applicable governance, protected trace, human review/pause and Founder decision interfaces. | Do not let Nex self-approve a denial or bypass consent, organisation policy or current authority. | Every actual persona denial remains blocked and routes via Nex to Founder; preserve each retry event. |
| Source-owning modules | Expose only approved versioned content or permitted current operational facts for a task. | The vault or all-scope source family is not automatically a runtime corpus, embedding or permission. | Check source/version, actor, purpose, file/tool boundaries and inherited ADRs before any ingestion. |
| `apps/workers` / `packages/contracts` | Carry bounded routing or delayed work with independently checked recipient identity and minimal context. | A handoff never transfers the sender’s privileges; queued work is not completed review or execution. | Review queue capacity, retention, fallback and provider are unselected. |

## Boundary

Locations are logical placements in the proposed Platform repository, not claims that code, services or folders currently exist. A folder is not a security boundary, separate deployment or standalone repository. Exact internal files, contracts, schema, versions, policies and test cases need approval; no development, test execution or data use is authorised.
