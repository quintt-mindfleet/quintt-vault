---
title: "Academy Application Operation Candidates — Payment and reconciliation operations"
version: "0.1"
status: draft
---

# Payment and reconciliation operations

**Logical owner(s):** Payments / Entitlements. Sources: [[academy-logical-record-payment-v0.1]]; [[academy-handoff-verified-payment-v0.1]]; [[academy-logical-record-models-batch-approval-v1.0|D-581]] approves record models at working scope. Controlled source decisions and prior contract packs prevail.

| Candidate operation | Request facts (not a wire schema) | Trusted owner checks | Factual outcome / evidence | Important boundary |
|---|---|---|---|---|
| Create order intent | Buyer context, approved programme/seat choice and approved commercial terms when selected. | Buyer authority and applicability of order/offer; actual provider and prices remain open. | Record intended order and factual pending status; no claim of successful charge. | A client-supplied success is not verified payment or a qualification. |
| Process provider observation | Provider event/reference and payload through a separately secured boundary. | Authenticate source, associate with correct order and validate event/transaction under selected provider rules. | Record verified, unverified, conflicting or unknown evidence; only verified facts may support eligible fulfilment. | Duplicate or replayed events must not double fulfil; no provider is selected. |
| Reconcile uncertain payment | Authorised case reference and available order/attempt/provider evidence. | Appropriate finance/support authority and provider confirmation, subject to approved terms. | Record a verified resolution or continued unknown status; explain independently from entitlement activation. | Do not charge again merely because the remote outcome or local activation is uncertain. |
| Get permitted payment state | Buyer or separately authorised organisation actor requests a scoped order. | Current actor relationship and permitted status fields. | Return factual payment and local access states separately or a safe unavailable/denied result. | Do not expose raw provider payload, another organisation’s order or an invented refund right. |

**Design boundary:** This is a logical application operation catalogue, not approved endpoint paths, HTTP verbs, field types, database schema or an access grant. Actor, resource, purpose and current policy must be independently enforced. Exact protocol, errors, operation ownership, idempotency, retention and evidence are open. Examples are unexecuted; no development, real data access or release is authorised.
