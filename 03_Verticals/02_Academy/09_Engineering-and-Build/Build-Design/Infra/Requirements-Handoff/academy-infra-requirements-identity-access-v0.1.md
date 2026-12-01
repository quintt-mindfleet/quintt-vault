---
title: "Academy Infrastructure Requirements Handoff — Infrastructure identity and privileged access"
version: "0.1"
status: draft
---

# Infrastructure identity and privileged access

**Early requirements input for BD-I02.** Sources: [[academy-technical-options-identity-policy-v0.1]]; [[academy-quality-security-v0.1]]; [[academy-platform-ownership-batch-approval-v1.0|D-588]] approves Platform maps at working scope only. This is not a detailed infrastructure design or service selection.

| Concern | Build-derived requirement or question | Guardrail / undecided detail |
|---|---|---|
| Operator and workload identities | Separate human operator, application, worker, deployment and emergency identities by intended action and environment. | Founder’s role and application roles are not automatic cloud administrator grants; each identity requires explicit authority. |
| Least privilege | Define resource-scoped permissions, time/context constraints and review for database, object, tool and deployment paths. | Network location, role name, folder location or model prompt is not sufficient authorisation. |
| Secrets and privileged recovery | Use approved secret references and separately controlled privilege elevation and revocation. | No secret values in repository, ordinary fixture, screenshots or chat; break-glass must not become an unreviewed permanent bypass. |
| Open design evidence | Identify accountable humans, provider capabilities, role boundaries, MFA/recovery and actual audit/negative verification. | Identity provider, IAM services, secret tooling, exact roles and recovery process remain undecided. |

**Handoff boundary:** Link a later actual requirement to its source, owner, decision, environment and verification evidence. Complete build design before detailed infrastructure selection. No cloud account/resource, data use, repository, configuration or test is authorised or claimed here. Existing legal duties and independent human assessment remain.
