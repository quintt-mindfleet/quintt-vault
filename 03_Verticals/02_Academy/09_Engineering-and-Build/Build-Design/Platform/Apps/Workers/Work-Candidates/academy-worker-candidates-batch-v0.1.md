---
title: "Academy — Background Work Candidate Batch"
version: "0.1"
status: draft
---

# Background work candidates — eight connected drafts

Following [[academy-application-operations-batch-approval-v1.0|D-582]], these candidates, approved at working scope under [[academy-worker-candidates-batch-approval-v1.0|D-583]], describe eight selected post-request work flows, their minimum current checks, factual outcomes and failure handling. They complement the [[academy-build-workers-dispatch-recovery-v0.1|earlier worker boundary design]] and [[academy-transaction-boundaries-batch-v0.1|logical transaction designs]]; they do not replace domain authority or establish an exhaustive job inventory.

| Candidate | Functional owners |
|---|---|
| [[academy-worker-candidate-invitation-expiry-v0.1|Invitation expiry and reservation review]] | Organisations / Entitlements |
| [[academy-worker-candidate-payment-reconciliation-v0.1|Payment observation and reconciliation]] | Payments / authorised finance |
| [[academy-worker-candidate-programme-evidence-v0.1|Programme evidence and clock reconciliation]] | Entitlements / Assessment / Learning |
| [[academy-worker-candidate-credit-review-v0.1|Removal-credit evidence and exception review]] | Learning / Organisations / Entitlements |
| [[academy-worker-candidate-content-propagation-v0.1|Content publication and withdrawal propagation]] | Curriculum / Learning / Persona |
| [[academy-worker-candidate-denial-review-v0.1|Persona denial review routing]] | Persona / Nex / Founder |
| [[academy-worker-candidate-assessment-followup-v0.1|Assessment evidence and human review handoff]] | Assessment / Qualifications |
| [[academy-worker-candidate-dispatch-v0.1|Approved communications dispatch and reconciliation]] | Communications / event-owning domains |

A queued work item is not proof of an external effect, human decision or message delivery. No job schedule, queue, provider, physical schema or technology is selected; all examples remain unexecuted. [[academy-tech-pmo-authoring-and-delivery-register-v0.1|Tech PMO]] remains provisional and requires Founder approval before development.

**Further execution detail:** [[academy-worker-execution-contracts-batch-v0.1|25 background work contracts]] are approved at working scope (D-622) and specify trigger, current guard, effect, recovery and unexecuted probes. No actual queue, schedule, provider or human operator is selected.
