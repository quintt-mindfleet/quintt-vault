---
title: "Academy Infrastructure Requirements Handoff — Network and external connectivity"
version: "0.1"
status: draft
---

# Network and external connectivity

**Early requirements input for BD-I03.** Sources: [[academy-quality-security-v0.1]]; [[academy-technical-options-background-delivery-v0.1]]; [[academy-platform-ownership-batch-approval-v1.0|D-588]] approves Platform maps at working scope only. This is not a detailed infrastructure design or service selection.

| Concern | Build-derived requirement or question | Guardrail / undecided detail |
|---|---|---|
| Entry and egress | Document which frontend, API, worker and approved external provider paths are needed for each environment. | A planned connection is not permission to transmit personal data to an unapproved provider or region. |
| Isolation | Restrict database, file and administrative access to authorised actors and paths. | Network filtering complements, but cannot replace, database/object/tool policy and current identity checks. |
| External uncertainty | Keep provider calls and local data changes independently observable, with safe timeout/reconciliation behaviour. | No network mechanism creates atomicity across payments, email, model provider and PostgreSQL. |
| Open design evidence | Compare allowed routes, ingress/egress policy, DNS, encryption, private access and fault handling once runtime/deployment needs are decided. | No VPC, load balancer, domain routing, ports, network topology or cloud product selected. |

**Handoff boundary:** Link a later actual requirement to its source, owner, decision, environment and verification evidence. Complete build design before detailed infrastructure selection. No cloud account/resource, data use, repository, configuration or test is authorised or claimed here. Existing legal duties and independent human assessment remain.
