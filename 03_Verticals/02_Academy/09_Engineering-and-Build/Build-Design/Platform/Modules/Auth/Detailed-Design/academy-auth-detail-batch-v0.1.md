---
title: "Academy — Auth Focused Detailed Design Batch"
version: "0.1"
status: draft
---

# Auth focused detailed design — eight connected components

Following [[academy-non-frontend-authoring-workflow-decision-v1.0|D-589]], this batch concentrates on **BD-M01 Auth** rather than adding another broad preliminary overview. Seven components specify logical sequences and safeguards, and an eighth identifies the actual decisions and evidence still needed to submit Auth for detailed review. It is not a final approved design, complete requirements audit or development authorisation.

| Component | Focus |
|---|---|
| [[academy-auth-detail-accounts-v0.1|Separate accounts and identity ownership]] | Auth design / specific unresolved decisions |
| [[academy-auth-detail-address-lifecycle-v0.1|Secondary address verification and expiry]] | Auth design / specific unresolved decisions |
| [[academy-auth-detail-recovery-v0.1|Account recovery and address withdrawal]] | Auth design / specific unresolved decisions |
| [[academy-auth-detail-roles-delegation-v0.1|Role templates, assignments and reporting]] | Auth design / specific unresolved decisions |
| [[academy-auth-detail-policy-evaluation-v0.1|Trusted request context and policy outcome]] | Auth design / specific unresolved decisions |
| [[academy-auth-detail-data-enforcement-v0.1|Independent resource and database enforcement]] | Auth design / specific unresolved decisions |
| [[academy-auth-detail-persona-audit-v0.1|Persona identity, denial routing and evidence]] | Auth design / specific unresolved decisions |
| [[academy-auth-detail-review-package-v0.1|Auth module review package and blocking decisions]] | Auth design / specific unresolved decisions |

The earlier [[academy-infra-requirements-batch-v0.1|infrastructure requirements]] are approved at preliminary input scope only; this batch does not select technology or resolve an open business exception. Frontend discussion remains separate. Candidate checks are unexecuted and the [[academy-tech-pmo-authoring-and-delivery-register-v0.1|Tech PMO register]] continues to report BD-M01 in progress.

**Further operation detail:** [[academy-identity-operation-contracts-batch-v0.1|25 identity, address, recovery and role-context operation contracts]] are approved at working scope (D-621). They select no identity provider or physical enforcement and do not execute tests or authorise development.
