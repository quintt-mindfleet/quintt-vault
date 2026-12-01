---
title: "Academy Access Examples — Reporting, delegation and role templates"
version: "0.1"
status: draft
---

# Reporting, delegation and role templates

**Synthetic policy-design examples, not grants or executed tests.** Sources: [[academy-role-template-reporting-and-persona-recommendation-decision-v1.0]]; [[academy-build-policy-resource-boundary-matrix-v0.1]]; [[academy-data-lifecycle-batch-approval-v1.0|D-577]] approves data lifecycle designs at working scope. The locked authority matrix and later controlled decisions prevail.

| Request | Relevant context / facts | Expected boundary | Evidence or unresolved detail |
|---|---|---|---|
| Authorised human assigns approved role template | Current delegator has the permitted assignment authority and appropriate scope. | Standard policies and dependencies follow the authorised template assignment, subject to restrictions. | Record assigning human, approved template/version, scope and decision evidence. |
| Persona recommends a role | Persona proposes a template but no authorised human has assigned it. | Recommendation alone does not assign the role or activate its permissions. | Keep proposal and later human decision distinct; exact interaction remains open. |
| Reportee asks for manager private messages | Reporting relationship exists but no other applicable private-data authority is established. | Do not infer access to the manager’s private data, communications or all permissions. | Enforce resource-level policy independently; avoid disclosing message existence. |
| Delegator attempts assignment outside permitted scope | Requested scope exceeds the delegator’s independently approved authority. | Do not make the assignment; route the request through an authorised human process if appropriate. | Preserve request and decision under approved retention; exact delegation matrix remains open. |

**Design boundary:** “Conditionally permit” is not a blanket role grant: all applicable current identity, relationship, purpose, policy, resource, consent and restrictions must be satisfied. An unavailable check is not automatically an actual persona denial; any actual denial follows existing review rules. These examples do not select a policy engine, schema, UI, legal basis or implementation, and do not establish exhaustive coverage.
