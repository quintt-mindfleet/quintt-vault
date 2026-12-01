---
title: "Academy Completion Criteria — Frontend, API and worker applications"
version: "0.1"
status: draft
---

# Frontend, API and worker applications

**Register items covered:** BD-APP01, BD-APP02, BD-APP03. These are proposed authoring/design-review completion criteria, not an assertion that the items are complete, approved or implemented. Sources: [[academy-experience-requirements-batch-v0.1]]; [[academy-application-operations-batch-v0.1]]; [[academy-worker-candidates-batch-v0.1]]. [[academy-synthetic-acceptance-batch-approval-v1.0|D-584]] approves synthetic specifications at working scope only.

## Proposed evidence needed for detailed design review

1. **Frontend:** work with Founder to approve detailed journeys, accessible states and visual/interaction design; separately resolve authorisation-tailored onboarding after signup and during payment without inventing fields now.
2. **API:** apply [[academy-api-platform-repository-decision-v1.0|D-606]]: API starts inside Platform at `apps/api`; a later separate repository requires a deliberate approved decision. Specify trusted context, versioned interfaces, errors and cross-module ownership.
3. **Workers:** define bounded work categories, execution identity, current authorisation, durable handoff, retries, reconciliation and human escalation; select a mechanism only after requirements are approved.
4. For each app link detailed design, relevant source and approved future verification/evidence; compatibility and actual test results are separate from authoring approval.

## Current limits / remaining decisions

Working briefs are not final UX or protocol; model/provider, runtime, worker queue and detailed ownership remain open. D-606 resolves initial API placement; later extraction is not automatic.

## Counting rule

These criteria are not separate counted PMO items. The [[academy-tech-pmo-authoring-and-delivery-register-v0.1|34-item register]] remains the status source. A working-batch approval does not close a detailed-design item; development and test execution have separate statuses. This draft does not establish a percentage or authorise development.
