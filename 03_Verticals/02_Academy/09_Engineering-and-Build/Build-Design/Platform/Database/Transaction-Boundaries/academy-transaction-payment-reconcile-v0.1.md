---
title: "Academy Logical Transaction Boundary — Payment evidence and reconciliation"
version: "0.1"
status: draft
---

# Payment evidence and reconciliation

**Scope:** selected logical design for DT-06, DT-07, DT-16; sources [[academy-walkthrough-uncertain-action-release-v0.1]]; [[academy-build-data-payment-reconciliation-integrity-v0.1]] and [[academy-cross-domain-walkthrough-batch-approval-v1.0|D-571]]. Controlled requirements prevail. This is not a physical schema, approved isolation strategy or executable instruction.

**Operation and authority:** an authorised purchaser initiates a payment; a verified provider response or independently authenticated event supports payment evidence. Finance or other specifically authorised humans resolve disputes according to later-approved procedures.

**Logical invariant:** a provider event is not trusted merely because it names an order. The same verified transaction must not create duplicate local fulfilment; unknown remote outcome is not success, failure or permission to charge again. A local database transaction cannot atomically commit a remote payment.

**Proposed local commit boundary:** record verification result, transaction/order association, the appropriate local payment state and an attributable evidence/event intent as one coherent change where applicable. Conditional fulfilment is a separate authorised transition driven by verified evidence, not an unauthenticated event. Remote calls happen outside that local boundary; exact event identity, uniqueness scope and idempotency contract remain open.

**Race/recovery:** duplicate, out-of-order and replayed provider notifications are compared with trusted transaction identity and current status. If response is lost after the provider may have acted, preserve uncertainty and reconcile against the provider before any non-idempotent retry. Contradictory evidence or an unverified webhook goes to a controlled exception rather than silent success or a new charge.

**Candidate checks / open:** verify forged, duplicated, delayed and reversed events; local commit failure after a provider success; reconciliation permissions and evidence; provider-dependent idempotency, refunds and dispute handling. All unexecuted; no provider selected.

## Common design boundary

No cross-repository, provider or file system effect is presumed atomic with PostgreSQL. Exact ownership, approved authority, schema, isolation/ordering, recovery, test criteria and ADR decisions must be finalised in the [[academy-tech-pmo-authoring-and-delivery-register-v0.1|Tech PMO]]. Candidate checks have not run. No development, services or release is authorised.
