---
title: "Academy Platform Ownership Map — Payments and entitlements"
version: "0.1"
status: draft
---

# Payments and entitlements

**Proposed responsibility map**, not a code tree creation instruction. Sources: [[academy-transaction-payment-reconcile-v0.1]]; [[academy-transaction-removal-credit-v0.1]]; [[academy-development-readiness-batch-approval-v1.0|D-587]] approves readiness components at working scope only. Approved logical repository structure and controlled decisions prevail.

| Approved location / boundary | Candidate responsibility | Must not infer | Open design or future verification |
|---|---|---|---|
| `modules/payments` | Order, verified payment evidence, uncertainty and reconciliation with an approved provider. | Client success or provider timeout is not verified payment; no duplicate charge for delayed activation. | Provider, commercial terms and verification/idempotency contract remain open. |
| `modules/entitlements` | Route-specific programme clocks, eligibility, formal-removal credit and eligible consumption. | Do not start FDE/FQP prematurely, double-consume credit or invent pre-start FQP expiry/valuation. | Each eligible half has original same-programme expiry; FQP remains same FQP and role pathway. |
| `modules/organisations` / `modules/learning` | Supply scoped membership/seat or authoritative progress/version to domain operations. | Do not let a caller infer entitlement or credit purely from unverified organisation/progress claims. | Define local atomic boundary and source freshness; remote payments cannot share one DB transaction. |
| `modules/communications` | Receive authorised business-event intent and send minimum permitted status only after separate decisions. | Local intent is not provider acceptance or actual delivery; do not silently reset invitation expiry. | Templates, channels, event deduplication and retry ownership remain open. |

## Boundary

Locations are logical placements in the proposed Platform repository, not claims that code, services or folders currently exist. A folder is not a security boundary, separate deployment or standalone repository. Exact internal files, contracts, schema, versions, policies and test cases need approval; no development, test execution or data use is authorised.
