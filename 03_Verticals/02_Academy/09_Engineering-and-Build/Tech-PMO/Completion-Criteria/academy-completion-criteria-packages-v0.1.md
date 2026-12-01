---
title: "Academy Completion Criteria — Contracts and shared packages"
version: "0.1"
status: draft
---

# Contracts and shared packages

**Register items covered:** BD-P01, BD-P02. These are proposed authoring/design-review completion criteria, not an assertion that the items are complete, approved or implemented. Sources: [[academy-cross-domain-handoff-details-batch-v0.1]]; [[academy-technical-options-batch-v0.1]]; [[academy-tech-dependency-candidate-register-v0.1]]. [[academy-synthetic-acceptance-batch-approval-v1.0|D-584]] approves synthetic specifications at working scope only.

## Proposed evidence needed for detailed design review

1. Agree logical owners, trusted inputs, permissible outcomes and minimum disclosure for each relevant cross-domain operation; reconcile the contract drafts with actual approved full-scope requirements.
2. Specify versioning, compatibility, error semantics, idempotency and transaction boundaries without claiming remote actions are locally atomic.
3. Decide shared utilities and dependency boundaries; evaluate current support, licence, security, peer/transitive dependencies and Intel/local/CI compatibility before pinning.
4. Create a reviewed manifest and evidence-backed compatibility plan only after selecting the stack; link future integration and independent resource-boundary verification.

## Current limits / remaining decisions

The npm snapshot is point-in-time candidate metadata, not a selected manifest; no protocol, library, package version or queue is selected.

## Counting rule

These criteria are not separate counted PMO items. The [[academy-tech-pmo-authoring-and-delivery-register-v0.1|34-item register]] remains the status source. A working-batch approval does not close a detailed-design item; development and test execution have separate statuses. This draft does not establish a percentage or authorise development.
