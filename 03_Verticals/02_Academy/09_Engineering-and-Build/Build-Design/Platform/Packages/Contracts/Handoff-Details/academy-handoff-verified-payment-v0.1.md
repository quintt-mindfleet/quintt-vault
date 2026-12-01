---
title: "Academy Handoff Detail — Payment verification to entitlement"
version: "0.1"
status: draft
---

# Payment verification to entitlement

**Logical owner handoff:** Payments → Entitlements / Organisations. Sources: [[academy-build-contract-payment-dispatch-v0.1]]; [[academy-transaction-payment-reconcile-v0.1]]; [[academy-technical-options-batch-approval-v1.0|D-573]] approves technical comparison at preparation scope only. The previous [[academy-cross-domain-contract-packs-batch-v0.1|cross-domain contract packs]] and controlled requirements remain authoritative; this draft adds detail without changing their status.

**Purpose and initiating event:** a payment provider reports a result or an authorised reconciliation establishes the status of a particular order.

**Required logical facts:** order and programme/seat scope, currency/amount and payer relationship as applicable, provider transaction reference, authenticated event or reconciliation evidence, observed time and verified versus uncertain status. Reference identity and freshness, not raw secrets, must permit later audit.

**Owner obligations:** Payments verifies source, association and status; Entitlements independently checks programme, purchaser/organisation and applicable business conditions before a local effect. A payment event cannot by itself assign a learner seat or prove notification delivery. Approved commercial terms/provider remain open.

**Outcome and failure:** verified, unverified, conflicting or remote outcome unknown must remain distinct. The recipient must not create an entitlement from a forged or duplicate event. Local fulfilment and evidence follow the approved local consistency model; provider payment is not atomic with the database.

**Candidate review:** timeout after possible charge; duplicate or out-of-order provider events; verified amount does not match order. Reconcile before a non-idempotent retry; record the human/automated resolution without silently rewriting history. Provider identity and financial correction flow remain open.

## Delivery boundary

Facts are logical information needs, not a physical schema, wire protocol, blanket data-access grant or permission to execute. Versioning, error representation, exact decision points and evidence storage remain to be designed. Examples are unexecuted; the [[academy-tech-pmo-authoring-and-delivery-register-v0.1|Tech PMO]] and separate release gates remain in force.
