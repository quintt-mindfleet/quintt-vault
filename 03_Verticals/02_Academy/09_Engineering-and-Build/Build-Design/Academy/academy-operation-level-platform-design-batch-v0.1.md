---
title: "Academy — Operation-Level Platform Design Batch"
version: "0.1"
status: draft
---

# Operation-level Platform design — batch 1

Eight connected **working detailed designs** translate previously approved requirements and the role-template direction into candidate records, operations, checks and failure handling. These are not final DDL, executable API specifications, approved dependencies, exhaustive coverage, passed tests or development authorisation. Read the later [[academy-role-template-reporting-and-persona-recommendation-decision-v1.0|D-558 role decision]] and [[academy-authorization-architecture-v1.6|Authorization v1.6]] with the original controlled sources.

| Group | Detailed design | Related modules |
|---|---|---|
| 1 | [[academy-build-identity-role-assignment-detail-v0.1|Identity and role assignment]] | Auth, Organisations, Persona |
| 2 | [[academy-build-organisation-invitation-transitions-v0.1|Organisation, seats and invitations]] | Organisations, Entitlements, Communications |
| 3 | [[academy-build-entitlement-clocks-credit-detail-v0.1|Entitlement clocks and credits]] | Entitlements, Learning, Organisations, Payments |
| 4 | [[academy-build-order-payment-external-events-detail-v0.1|Orders, payment and communications]] | Payments, Communications, Entitlements |
| 5 | [[academy-build-content-version-retrieval-detail-v0.1|Content publishing, retrieval and learning]] | Curriculum, Learning, Persona |
| 6 | [[academy-build-persona-task-policy-review-detail-v0.1|Persona task, handoff and denial]] | Persona, Auth, Governance |
| 7 | [[academy-build-human-assessment-qualification-detail-v0.1|Human assessment and qualification]] | Assessment, Qualifications, Learning |
| 8 | [[academy-build-support-oversight-recovery-detail-v0.1|Support, oversight and recovery]] | Governance, Support, Persona |

## Connected invariants

- Every protected operation uses a trusted, current human/persona/service identity and relevant account, relationship, organisation, purpose and scope; role names and a reporting manager's authority are not transferable credentials.
- Local DB transactions, file access, provider payments, email and model/tool actions are separate boundaries. Failure or uncertainty about an external effect is not success; safe retries require idempotency and reconciliation, and every data/action boundary needs independent enforcement.
- Invitation validity, programme clocks, FQP starts, credit bands and individual credit expiry follow the latest controlled Founder decisions. Formal assessment and qualifications remain independent human decisions; practice or persona response is not a pass.
- Exact pre-start FQP credit expiry, business terms, module-to-physical-data mapping, default provider/model/package versions, some retention and operational practices are **not decided**. Where the inputs are unknown, retain an explicit review/dependency instead of inventing a value.

The [[academy-tech-pmo-authoring-and-delivery-register-v0.1|Tech PMO register]] holds detailed status and provisional sequencing; [[academy-tech-pmo-executive-dashboard-v0.1|the dashboard]] summarises the same status. Frontend design remains a separate Founder-participatory activity. Infrastructure selection follows build requirements; development starts only after completed Tech PMO approval.
