---
title: "Academy — Logical Record and Operation Contract Batch"
version: "0.1"
status: draft
---

# Logical record and operation contracts — eight connected domains

Following [[academy-item-reconciliation-approval-v1.0|D-594]], this batch advances previously identified gaps with concrete candidate record families, owner-specific operations, invariants, concurrency and failure cases. It is not a physical database schema, executable API, exhaustive clause trace or final detailed approval. Existing controlled sources prevail.

| Domain | Existing items |
|---|---|
| [[academy-record-contract-identity-v0.1|Identity, address and role facts]] | BD-M01, BD-F01 |
| [[academy-record-contract-organisation-v0.1|Organisation, seat and invitation facts]] | BD-M05, BD-F01 |
| [[academy-record-contract-payment-v0.1|Payment observations and fulfilment facts]] | BD-M07, BD-F01 |
| [[academy-record-contract-entitlement-v0.1|Programme entitlement and clock facts]] | BD-M06, BD-F01 |
| [[academy-record-contract-credit-v0.1|Removal determination and credit facts]] | BD-M06, BD-F01 |
| [[academy-record-contract-content-progress-v0.1|Content versions and learning progress facts]] | BD-M03, BD-M04, BD-F01, BD-F05 |
| [[academy-record-contract-assessment-v0.1|Submission, review and credential facts]] | BD-M08, BD-M09, BD-F01 |
| [[academy-record-contract-persona-support-v0.1|Persona, support and governance facts]] | BD-M02, BD-M11, BD-M12, BD-F01 |

## Common implementation-independent rules

Use opaque scoped identities and attributable evidence, without assuming specific types or storage. Enforce actual permissions at each resource; client context, a foreign-key reference, event, persona or paid status alone is not a grant. Module-local atomic changes and durable intents can be committed together; independent modules, providers and storage do not form one transaction. Correlation does not replace idempotency. Under uncertainty preserve honest state and reconcile; no duplicate unsafe effect. Record minimally and retain/dispose under approved lawful policy.

The linked scenarios are unexecuted. Outstanding decisions and source-to-clause reconciliation remain; no technology, physical database roles, code, test run or development is authorised. Founder-led frontend discussion and completed Tech PMO approval precede development in a separate chat; release remains separate.
