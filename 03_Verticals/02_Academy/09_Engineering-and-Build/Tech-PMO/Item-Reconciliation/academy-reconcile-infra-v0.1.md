---
title: "Academy — Infrastructure requirements and decisions Item Reconciliation"
version: "0.1"
status: draft
---

# Infrastructure requirements and decisions — item reconciliation

This is an evidence-based **gap assessment**, not a completion claim or an exhaustive clause audit. Completion criterion: [[academy-completion-criteria-infra-v0.1]]. Working-batch approvals do not satisfy every criterion. Existing source-to-design links below are starting evidence; each stated gap must be reconciled against controlled sources and authorised where needed before the respective item is submitted for detailed review.

| Existing item | Current design evidence | Specific outstanding completion work |
|---|---|---|
| BD-I01 Environments | [[academy-integration-infra-handoff-v0.1|Working design]] | Derive isolation, region and workload capacity from sufficiently developed application requirements; select and cost actual environment design. |
| BD-I02 Identity and access | [[academy-integration-infra-handoff-v0.1|Working design]] | Define workforce/workload roles, separation, secrets, emergency privilege, access review and corresponding infrastructure enforcement. |
| BD-I03 Networking, data, application | [[academy-integration-infra-handoff-v0.1|Working design]] | Select and connect applicable services and network boundaries; specify private access, egress and data resiliency after workload design. |
| BD-I04 Observability and recovery | [[academy-integration-infra-handoff-v0.1|Working design]] | Agree operational owners, signals, retention, incident response and RPO/RTO; specify and eventually exercise restoration. |
| BD-I05 Policies and deployment | [[academy-integration-infra-handoff-v0.1|Working design]] | Define infrastructure-as-code, policy checks, plan/review/apply authorities and separate release controls; choose tooling with evidence. |

All listed register items remain **in progress**; their links are not approval or proof of verified coverage. Scenario specifications are unexecuted; development and release are not authorised. Current status is governed by [[academy-tech-pmo-authoring-and-delivery-register-v0.1]].
