---
title: "Academy Access Examples — Learner and account context"
version: "0.1"
status: draft
---

# Learner and account context

**Synthetic policy-design examples, not grants or executed tests.** Sources: [[academy-data-lifecycle-identity-v0.1]]; [[academy-experience-requirements-learner-context-v0.1]]; [[academy-data-lifecycle-batch-approval-v1.0|D-577]] approves data lifecycle designs at working scope. The locked authority matrix and later controlled decisions prevail.

| Request | Relevant context / facts | Expected boundary | Evidence or unresolved detail |
|---|---|---|---|
| Learner requests own current authorised programme status | Eligible current account and programme relationship; trusted identity and current resource policy. | Conditionally permitted after all relevant checks; show only facts the learner is entitled to see. | Account/context, source status and decision reference; no broad profile disclosure. |
| Learner supplies another person’s account identifier | Identifier is client-supplied; no separate authority or relationship established. | Do not expose the other account merely from the supplied identifier. | Safe non-disclosing denial or appropriate missing-context handling; resource owner checks independently. |
| Same person has direct and sponsored relationships | Correct active context and each relationship must be resolved from trusted sources. | Allow only the action authorised in the selected context; do not mix private personal and sponsor histories. | Record selected scope and current policy/version; exact UX for switching remains open. |
| Identity/session verification unavailable | Required trusted identity cannot be established. | Protected action must not proceed; unavailable is not proof of a valid user or a specific policy denial. | Retain minimised recovery evidence; recovery and proofing mechanism remain open. |

**Design boundary:** “Conditionally permit” is not a blanket role grant: all applicable current identity, relationship, purpose, policy, resource, consent and restrictions must be satisfied. An unavailable check is not automatically an actual persona denial; any actual denial follows existing review rules. These examples do not select a policy engine, schema, UI, legal basis or implementation, and do not establish exhaustive coverage.
