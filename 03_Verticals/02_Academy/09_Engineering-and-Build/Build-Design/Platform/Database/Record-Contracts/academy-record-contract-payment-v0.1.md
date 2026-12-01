---
title: "Academy Logical Record and Operation Contract — Payment observations and fulfilment facts"
version: "0.1"
status: draft
---

# Payment observations and fulfilment facts

**Items:** BD-M07, BD-F01. Source: [[academy-logical-record-payment-v0.1]], related controlled authorities and later amendments. These are candidate logical data/operation requirements, not physical schema, wire protocol, access grants or development authority. Retention, nullability, field types and exact representations remain open.

## Record families and invariants

| Fact | Minimum logical information | Owner / rule |
|---|---|---|
| Order | order, buyer/organisation scope, selected programme or seats, versioned terms when approved | Payments; intent is not a charge. |
| Attempt | order, attempt/operation identity, provider reference when known, factual attempt status | Payments; unknown after timeout is not failure. |
| Observation | attempt, provider event identity, authenticity/association result, observed time and evidence reference | Payments; retain conflicting observations rather than silently overwriting. |
| Verified payment | order/attempt, verified evidence and actual purchase time when established | Payments; activation relies on verified facts and separate entitlement checks. |
| Fulfilment correlation | verified fact, requested entitlement/scope, outcome and reconciliation reference | Entitlements owns access; provider and local effect are not one transaction. |

## Operations and recovery

**Ingestion.** Verify provider authenticity with the eventual selected provider mechanism, correlate merchant/order, approved amount and currency and record a deduplicated observation. An observation cannot establish payment if source, status or order match is uncertain. Bind a verified-payment fact to reliable purchase-time evidence; leave the clock pending/review if timestamp cannot be established. Provider callback receipt time is not automatically purchase time.

**Fulfilment.** Publish minimal verified evidence through a durable intent; Entitlements evaluates scope, independently applies rules and records its outcome. Duplicate or out-of-order events must not duplicate fulfilment. If an external call times out after possible side effect, reconcile by provider reference before any unsafe retry; activation failure alone is not a reason to charge again. Record correction as attributable new evidence and reconcile consequences rather than silently editing history. Unexecuted: forged event, wrong amount, duplicate notification, charge timeout, late earlier purchase evidence. Open: provider, refund/chargeback policy, financial terms, manual verification and retention.
