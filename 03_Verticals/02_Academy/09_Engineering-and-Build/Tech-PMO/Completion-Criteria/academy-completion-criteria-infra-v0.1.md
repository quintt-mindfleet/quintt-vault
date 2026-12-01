---
title: "Academy Completion Criteria — Infrastructure and operational controls"
version: "0.1"
status: draft
---

# Infrastructure and operational controls

**Register items covered:** BD-I01, BD-I02, BD-I03, BD-I04, BD-I05. These are proposed authoring/design-review completion criteria, not an assertion that the items are complete, approved or implemented. Sources: [[academy-quality-recovery-v0.1]]; [[academy-tech-task-pack-baselines-local-infra-v0.1]]. [[academy-synthetic-acceptance-batch-approval-v1.0|D-584]] approves synthetic specifications at working scope only.

## Proposed evidence needed for detailed design review

1. After build requirements are sufficiently defined, derive non-production and production environment needs, access separation, data classification and availability/recovery expectations; keep proposed environments distinct.
2. Compare identity-access, networking, database, application and appropriate file services against approved AWS direction, actual India processing/location obligations, cost and security; select nothing from a diagram alone.
3. Specify observability, incident ownership, backup, isolated restore, secrets, deployment/recovery and verified evidence; do not treat backup creation as restore proof.
4. Define policies, infrastructure tests, repo ownership, permission boundaries, change controls and separate release gates; record actual selected tools and approvals only when decided.

## Current limits / remaining decisions

All five Infra items have preliminary [[academy-infra-requirements-batch-v0.1|requirements inputs]] in draft, while detailed infrastructure design and service selection remain open; S3 is a direction for suitable files, not a deployed service or selected cloud stack.

## Counting rule

These criteria are not separate counted PMO items. The [[academy-tech-pmo-authoring-and-delivery-register-v0.1|34-item register]] remains the status source. A working-batch approval does not close a detailed-design item; development and test execution have separate statuses. This draft does not establish a percentage or authorise development.

**Current update:** The preliminary infrastructure requirements inputs were approved at preliminary input scope under D-589; detailed design and service selection remain open.
