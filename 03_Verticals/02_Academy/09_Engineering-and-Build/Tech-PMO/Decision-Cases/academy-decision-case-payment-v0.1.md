---
title: "Academy Decision Case — Purchase evidence, correction and uncertain payment"
version: "0.1"
status: draft
---

# Purchase evidence, correction and uncertain payment

**Decision-preparation draft, not a decision or implementation authority.** The stated recommendation is for review, not an approved default. Controlled sources and later amendments prevail. Examples are synthetic and unexecuted; dates, amounts and actors are illustrative. Business choices need the authorised decision-maker, and privacy/legal matters require appropriate qualified input. No package, provider, development, product test or release is authorised.

## Decision needed
[[academy-calculation-ag-start-v0.1|Approved direct AG clock]] is actual purchase time supported by trustworthy payment evidence, not the browser message, provider callback arrival or local activation. [[academy-decision-readiness-payment-reconciliation-v0.1|Payment readiness]] keeps payment, access and communication separate. Exact acceptable evidence, correction authority and operating ownership remain open.

**Recommended evidence hierarchy for review:** provider-authenticated successful transaction record matched to the order, amount/currency and buyer, with a supported actual transaction time; or an independently documented finance verification where the provider record cannot establish it. Evidence sources and final authority require approval; a timestamp in an unauthenticated browser request is not sufficient. If evidence is missing or conflicting, show pending/unknown and open an authorised reconciliation case rather than inventing an anchor, asking for repeat payment solely because access is delayed, or falsely declaring payment failed.

| Case | Proposed handling | Decision/evidence still required |
|---|---|---|
| Payment confirmed at provider with a trusted event time, callback delayed | Record verified transaction and, once authorised, use actual event time as approved purchase anchor. | Provider authentication, time semantics, order matching and correction authority. |
| Browser says success but provider timeout | Unknown; reconcile with provider/finance before any unsafe repeat. | Provider lookup and evidence, retry/idempotency contract, operating owner. |
| Two authenticated events disagree about outcome/time | Hold disputed facts and preserve evidence; authorised human determines correction, not arrival order alone. | Dispute process, audit, permitted communications and terms. |
| Organisation invoice receipt uploaded | Default remains manual receipt verification before invitation approval. | Finance staffing, acceptable evidence, turnaround and failure route. |
| Refund/dispute requested | Confirm request only; human review and applicable policy govern any financial effect. | Actual refund/price/tax policy and legal advice; no invented right or deadline. |

**Decision owner/dependencies:** Founder/finance on offer and acceptable evidence, technical/security on provider authenticity, qualified legal where appropriate. Affects DT-06, direct AG and invitations; all cases unexecuted.
