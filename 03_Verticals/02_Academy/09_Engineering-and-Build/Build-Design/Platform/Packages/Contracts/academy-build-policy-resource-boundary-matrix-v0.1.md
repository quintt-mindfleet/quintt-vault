---
title: "Academy Build Design — Policy, resources and independent enforcement matrix"
version: "0.1"
status: draft
---

# Policy, resources and independent enforcement matrix

> Connected working draft following [[academy-operation-level-platform-design-batch-approval-v1.0|D-559]]. Approved requirements prevail; unresolved choices, candidate records and unexecuted tests are not implementation, operational or release authority.

## Evaluation model

D-558 applies approved role templates and dependencies only after an authorised human assignment; scope, restrictions and context still govern. Reporting lines do not pass a manager's private data or full permissions to downstream users. A persona recommends, not assigns; verify human delegator's allowed authority. Actor, action, resource, account, relationship, purpose, programme, data classification, required consent/evidence, current template/policy and restrictions are independently assessed where applicable. This is a requirements matrix, not policy SQL or a substitute for the locked role-action matrix.

| Resource / action | Authorised conditions to determine | Independent boundary | Required denial/negative check |
|---|---|---|---|
| Organisation membership / role assignment | Owner/admin/delegated authority per existing matrix, valid org and bounded template/scope | Auth + organisation and database | Manager reportee cannot inherit private owner communications or delegate beyond authority. |
| Invitations and seats | Verified organisation, representative, applicable payment, available seat and programme entitlement | API/domain transaction + database | Cross-org issue, unverified representative and simultaneous last-seat issue blocked. |
| Learner curriculum | Account, verified email, entitlement, programme/version and applicable free/FDE rules | Curriculum/DB and separate file/object checks | Paid/withdrawn material cannot leak via direct link, embedding or persona. |
| Learner progress and sponsor view | Applicable account relationship, authorised reporting categories | Learning/DB + API | No automatic access to raw assessment answers, private AI chats or faculty notes. |
| Persona/tool execution | Human and persona identities, defined task, least necessary tool and current scope | Each tool/service/file/DB boundary | Prompt or persona charter cannot grant itself tool permission; actual denial routes Founder review. |
| Assessment evidence / outcome | Eligible learner and authorised independent human reviewer, correct assignment/purpose | Assessment + file checks + DB | An AI output or unrelated staff cannot read answer keys or grant a formal pass. |
| Payment and credit | Current actor scope, verified payment/progress, approved eligible credit and original expiry | Payment provider checks + Entitlements/DB | Fake event, cross-org credit, expired half and mismatched FQP pathway blocked. |
| Founder review / pause | Named authority, scoped action and current restrictions | Governance and protected execution path | Other Super Admin is not Founder by default; restart requires Founder approval. |
| Support / audit | Sensitive support approval/default and limited existing exceptions; trace authorised per purpose | Support, trace store and file/tool boundaries | Persona does not inherit human-support exception; ordinary role cannot modify audit history. |

This matrix needs explicit field-level rules, trusted context propagation and privileged-path review; a role or organisation match alone is insufficient. Tests unexecuted; retention, legal bases and specific delegation limits remain open.
