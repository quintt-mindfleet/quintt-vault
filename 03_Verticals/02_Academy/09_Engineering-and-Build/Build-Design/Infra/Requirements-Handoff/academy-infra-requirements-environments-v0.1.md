---
title: "Academy Infrastructure Requirements Handoff — Environment separation and lifecycle"
version: "0.1"
status: draft
---

# Environment separation and lifecycle

**Early requirements input for BD-I01.** Sources: [[academy-readiness-infrastructure-v0.1]]; [[academy-local-design-batch-v0.1]]; [[academy-platform-ownership-batch-approval-v1.0|D-588]] approves Platform maps at working scope only. This is not a detailed infrastructure design or service selection.

| Concern | Build-derived requirement or question | Guardrail / undecided detail |
|---|---|---|
| Boundary and purpose | Design distinguishable local, cloud development, staging and production contexts with explicit permitted data and operators. | Environment identity must be visible to automation and humans before actions; local synthetic profile is not a cloud environment. |
| Data and access | Define non-production synthetic data, approved access, secrets references and promotion prerequisites. | No production learner data or live credentials in ordinary fixtures; do not infer a data-copy approval. |
| Promotion | Record what approved Platform and Infra revision can be promoted and which human can authorise each boundary. | A successful development deployment is not staging or production approval; release remains a separate decision. |
| Open design evidence | Compare future account/region topology, cost, workloads, recovery and data residency after build requirements mature. | Actual accounts, regions, AWS services, state storage, CI and timing remain unselected; no environment exists by this draft. |

**Handoff boundary:** Link a later actual requirement to its source, owner, decision, environment and verification evidence. Complete build design before detailed infrastructure selection. No cloud account/resource, data use, repository, configuration or test is authorised or claimed here. Existing legal duties and independent human assessment remain.
