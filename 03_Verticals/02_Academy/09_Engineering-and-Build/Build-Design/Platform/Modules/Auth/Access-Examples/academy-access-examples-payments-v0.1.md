---
title: "Academy Access Examples — Organisation finance and credit"
version: "0.1"
status: draft
---

# Organisation finance and credit

**Synthetic policy-design examples, not grants or executed tests.** Sources: [[academy-data-lifecycle-payment-v0.1]]; [[academy-data-lifecycle-entitlement-credit-v0.1]]; [[academy-data-lifecycle-batch-approval-v1.0|D-577]] approves data lifecycle designs at working scope. The locked authority matrix and later controlled decisions prevail.

| Request | Relevant context / facts | Expected boundary | Evidence or unresolved detail |
|---|---|---|---|
| Buyer checks own verified payment | Trusted buyer or other independently authorised actor, order scope and verified evidence. | Show only factual payment status authorised for the recipient; entitlement activation is a separate state. | Verified payment/source and allowed fields; do not disclose raw provider payload. |
| Representative uses another organisation’s credit | No current authority over the other organisation’s credit is established. | Do not show or consume another organisation’s credit. | Check relationship and credit owner independently, including database/transaction boundary. |
| Organisation consumes two eligible half credits | Same programme, both valid, unspent and otherwise eligible at the approved decision point. | Conditionally permit a combined credit only if both are valid; each retains its original expiry. | Reference each originating credit; exact expiry race and valuation remain open. |
| Actor tries to use FQP credit on another pathway | Credit and requested FQP or faculty/assessor/combined pathway differ. | Do not apply the credit outside the same FQP and original role pathway. | Record permitted scope and result without implying cash refund or unapproved valuation. |

**Design boundary:** “Conditionally permit” is not a blanket role grant: all applicable current identity, relationship, purpose, policy, resource, consent and restrictions must be satisfied. An unavailable check is not automatically an actual persona denial; any actual denial follows existing review rules. These examples do not select a policy engine, schema, UI, legal basis or implementation, and do not establish exhaustive coverage.
