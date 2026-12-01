---
title: "Academy PostgreSQL Physical Design Proposal — Payments and reconciliation"
version: "0.1"
status: draft
---

# Payments and reconciliation

**Working design proposal, not approved SQL or authority to build.** Derived from [[academy-record-contract-payment-v0.1]] and its controlled sources. Names and groupings are illustrative candidates, not approved schema or independent services.

## Candidate entities and constraints

| Candidate entity | Key facts (types and nullability open) | Required semantic invariant |
|---|---|---|
| `order` | buyer/scope, programme or seat selection, terms reference, state | Order intent is not evidence of payment. |
| `payment_attempt` | order, operation ID, provider transaction ref, observed state | Do not equate timeout with failed charge. |
| `payment_observation` | attempt, provider event ID, verification result, evidence ref and observed time | Deduplicate within provider/account/event scope chosen after provider selection; conflicting facts remain visible. |
| `verified_payment` | attempt, authorised evidence reference, actual purchase time if evidenced | Only verified evidence can support fulfilment; callback receipt time is not necessarily purchase time. |
| `fulfilment_link` | verified fact, target scope, entitlement request/outcome | Duplicate events cannot create duplicate grants; entitlement owner independently validates. |

## Transactions and enforcement

**Ingest transaction:** after separately authenticated provider intake, persist the observation and its dedupe identity; validate merchant/order, amount/currency, evidence provenance and status under the actual provider contract. A matching authenticated observation may establish a verified payment, but one missing proof or contradicting prior evidence goes to review. Record verified fact plus fulfilment intent atomically within Payments, not the entitlement mutation itself.

**Reconcile:** if the external request timed out after a possible charge, record unknown and query/resolve by provider reference before another unsafe attempt. Consumer checks authoritative payment facts and current entitlement requirements; link outcome or create a scoped reconciliation case. Retain corrections rather than silently rewrite. No raw card data or secrets in ordinary logs. Unexecuted: forged event, amount mismatch, concurrent duplicate callbacks, provider succeeds then connection fails. Open: provider, financial terms, refunds, evidence standards and retention.
