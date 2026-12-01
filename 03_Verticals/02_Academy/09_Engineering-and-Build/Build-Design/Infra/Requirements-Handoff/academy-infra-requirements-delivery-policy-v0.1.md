---
title: "Academy Infrastructure Requirements Handoff — Infrastructure policies, testing and release"
version: "0.1"
status: draft
---

# Infrastructure policies, testing and release

**Early requirements input for BD-I05.** Sources: [[academy-readiness-verification-v0.1]]; [[academy-readiness-sequence-v0.1]]; [[academy-platform-ownership-batch-approval-v1.0|D-588]] approves Platform maps at working scope only. This is not a detailed infrastructure design or service selection.

| Concern | Build-derived requirement or question | Guardrail / undecided detail |
|---|---|---|
| Change boundary | Separate proposed Infra repository revisions, environment parameters and permitted identities from Platform code. | Neither a proposed repo tree nor a successful non-production deployment authorises production. |
| Policy and verification | Define reviewable controls for access, data location, secrets, network, resource ownership and recovery with future negative tests. | Infrastructure policy alone cannot replace app, DB, file and tool enforcement or human assessment. |
| Promotion and evidence | Link actual approved change, configuration, environment, review and validation before a separately authorised promotion. | Candidate checks are unexecuted; required failed checks block affected release, subject to applicable human review. |
| Open design evidence | Choose infrastructure tooling, CI, state ownership, reviewers, rollback/forward-repair and evidence storage after build needs. | No repository, credentials, pipeline, scripts, service or production release is authorised now. |

**Handoff boundary:** Link a later actual requirement to its source, owner, decision, environment and verification evidence. Complete build design before detailed infrastructure selection. No cloud account/resource, data use, repository, configuration or test is authorised or claimed here. Existing legal duties and independent human assessment remain.
