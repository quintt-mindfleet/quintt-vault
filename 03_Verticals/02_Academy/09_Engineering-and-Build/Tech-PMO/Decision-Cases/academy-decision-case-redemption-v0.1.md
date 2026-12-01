---
title: "Academy Decision Case — Credit fractions, boundaries and redemption races"
version: "0.1"
status: draft
---

# Credit fractions, boundaries and redemption races

> **Current decision update:** D-605 selects strict validity before expiry at committed redemption; reservation and valuation remain open. [[academy-credit-redemption-boundary-decision-v1.0|Decision]].

**Decision-preparation draft, not a decision or implementation authority.** The stated recommendation is for review, not an approved default. Controlled sources and later amendments prevail. Examples are synthetic and unexecuted; dates, amounts and actors are illustrative. Business choices need the authorised decision-maker, and privacy/legal matters require appropriate qualified input. No package, provider, development, product test or release is authorised.

## Existing rules and open choice
[[academy-calculation-halves-v0.1|Half-credit specification]] preserves same-programme combination only while both halves are valid, each with original expiry; the later half remains if the earlier expires unused. FQP must match the same FQP and faculty/assessor/combined pathway. The exact credit validity boundary, reservation policy and financial valuation are not yet decided.

**Recommendations for review:** (1) consider credit valid only strictly before its own expiry; (2) require both halves valid at the actual atomic consumption decision, not just when a request is initiated; (3) do not reserve fractions while a payment/provider result is unknown unless a separately approved reservation policy defines its term, release and dispute treatment; (4) keep monetary value and application to prices open for finance and Founder decision. None is an approved rule.

| Case | Proposed treatment if recommendations are approved | Alternative requiring decision |
|---|---|---|
| One half expires during a slow request | If not consumed before expiry, it cannot combine; the still-valid other half remains unchanged. | A bounded reservation could protect the request but risks holding credit and requires an expiry and release rule. |
| Two simultaneous requests share one half | One atomic winner at most; other reports conflict or review, no double-use. | A queue could order requests, but cannot grant both. |
| Result lost after consumption | Reconcile the operation identity and committed ledger before retry; no additional debit. | Manual review if effect is unknown; never fabricate an unused balance. |
| Credit used against an invoice | Keep originating fractions and approved expiry evidence; exact valuation/discount/tax remains undecided. | Alternative pricing or cash/refund treatment must be separately authorised. |
| Faculty and assessor halves | Do not combine across FQP pathways, even if both are valid. | A policy change would require an explicit controlled amendment, not an exception inferred from a request. |

**Dependencies:** [[academy-calculation-weights-v0.1|exact weight arithmetic]], removal/expiry cases, approved offer, terms, concurrency mechanism and finance reconciliation. Founder decides commercial boundary and reservation; finance/legal advise. Scenarios unexecuted.
