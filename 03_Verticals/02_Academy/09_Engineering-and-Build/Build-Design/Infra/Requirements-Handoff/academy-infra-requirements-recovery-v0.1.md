---
title: "Academy Infrastructure Requirements Handoff — Backup, restore and continuity"
version: "0.1"
status: draft
---

# Backup, restore and continuity

**Early requirements input for BD-I04.** Sources: [[academy-quality-recovery-v0.1]]; [[academy-worker-candidate-payment-reconciliation-v0.1]]; [[academy-platform-ownership-batch-approval-v1.0|D-588]] approves Platform maps at working scope only. This is not a detailed infrastructure design or service selection.

| Concern | Build-derived requirement or question | Guardrail / undecided detail |
|---|---|---|
| Protect sources | Define what approved database content, file assets, configuration and permission/policy evidence need recovery. | Source data, secrets and logs may have different protection and retention requirements; legal rules remain open. |
| Restore verification | Plan an authorised isolated restore and verify integrity, identities, data policies and object references against approved expectations. | Creation of a backup is not evidence a restore works; no restore has run. |
| External-effect recovery | Reconcile possible payment, invitation, message or tool effects across a restart before a risky retry. | Restoring local state cannot undo a remote charge or reset the invitation issue/queue clock. |
| Open design evidence | Choose accountable owner, RPO/RTO targets, retention, recovery steps, cost and test environments after risk review. | No backup service, retention, failover design, production deployment or recovery target is selected. |

**Handoff boundary:** Link a later actual requirement to its source, owner, decision, environment and verification evidence. Complete build design before detailed infrastructure selection. No cloud account/resource, data use, repository, configuration or test is authorised or claimed here. Existing legal duties and independent human assessment remain.
