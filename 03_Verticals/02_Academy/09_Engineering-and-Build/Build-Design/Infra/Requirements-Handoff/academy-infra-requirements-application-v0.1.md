---
title: "Academy Infrastructure Requirements Handoff — Application and background execution"
version: "0.1"
status: draft
---

# Application and background execution

> **Current decision update:** [[academy-api-platform-repository-decision-v1.0|D-606]] decides the API remains inside Platform initially. Earlier open-status language below is historical; later extraction needs a separate decision.

**Early requirements input for BD-I03.** Sources: [[academy-platform-ownership-batch-v0.1]]; [[academy-worker-candidates-batch-v0.1]]; [[academy-platform-ownership-batch-approval-v1.0|D-588]] approves Platform maps at working scope only. This is not a detailed infrastructure design or service selection.

| Concern | Build-derived requirement or question | Guardrail / undecided detail |
|---|---|---|
| Platform workload | Support the approved modular Platform apps, domain modules and shared packages; identify actual runtime resource and release needs later. | Folder boundaries do not imply independent services, distributed deployment or a separate persona repository. |
| Work execution | Allow authorised worker work, independent execution identity, controlled retries and observability once a mechanism is approved. | A queue item is not proof of an external action, delivery or human decision; do not promise exactly once remote effects. |
| Browser and API boundary | Identify the permitted frontend/API integration, TLS and origin requirements for the eventual deployed product. | Frontend role claims do not supply trusted authority; the API separate-repository question remains open. |
| Open design evidence | Measure supported runtime/images, Intel local compatibility, workloads, scaling, deployment/rollback and failure handling. | No container orchestrator, service, queue, runtime, framework or capacity target is selected. |

**Handoff boundary:** Link a later actual requirement to its source, owner, decision, environment and verification evidence. Complete build design before detailed infrastructure selection. No cloud account/resource, data use, repository, configuration or test is authorised or claimed here. Existing legal duties and independent human assessment remain.
