---
title: "Academy — Background Work Candidate Batch"
version: "0.1"
status: draft
---

# Background work candidates — eight connected drafts

Following [[academy-application-operations-batch-approval-v1.0|D-582]], these candidates, approved at working scope under [[academy-worker-candidates-batch-approval-v1.0|D-583]], describe eight selected post-request work flows, their minimum current checks, factual outcomes and failure handling. They complement the [[academy-build-workers-dispatch-recovery|earlier worker boundary design]] and [[academy-transaction-boundaries-batch|logical transaction designs]]; they do not replace domain authority or establish an exhaustive job inventory.

| Candidate | Functional owners |
|---|---|
| [[academy-worker-candidate-invitation-expiry|Invitation expiry and reservation review]] | Organisations / Entitlements |
| [[academy-worker-candidate-payment-reconciliation|Payment observation and reconciliation]] | Payments / authorised finance |
| [[academy-worker-candidate-programme-evidence|Programme evidence and clock reconciliation]] | Entitlements / Assessment / Learning |
| [[academy-worker-candidate-credit-review|Removal-credit evidence and exception review]] | Learning / Organisations / Entitlements |
| [[academy-worker-candidate-content-propagation|Content publication and withdrawal propagation]] | Curriculum / Learning / Persona |
| [[academy-worker-candidate-denial-review|Persona denial review routing]] | Persona / Nex / Founder |
| [[academy-worker-candidate-assessment-followup|Assessment evidence and human review handoff]] | Assessment / Qualifications |
| [[academy-worker-candidate-dispatch|Approved communications dispatch and reconciliation]] | Communications / event-owning domains |

A queued work item is not proof of an external effect, human decision or message delivery. No job schedule, queue, provider, physical schema or technology is selected; all examples remain unexecuted. [[academy-tech-pmo-authoring-and-delivery-register|Tech PMO]] remains provisional and requires Founder approval before development.

**Further execution detail:** [[academy-worker-execution-contracts-batch|25 background work contracts]] are approved at working scope (D-622) and specify trigger, current guard, effect, recovery and unexecuted probes. No actual queue, schedule, provider or human operator is selected.
