---
title: "Academy Contract Pack — 03 — Payment and communications contract pack"
version: "0.1"
status: draft
---

# 03 — Payment and communications contract pack

> **Working contract pack, not a final protocol or permission to build.** Applies [[academy-operation-record-policy-evidence-batch-approval-v1.0|D-561]] at its stated scope. Fields are logical references, not a selected schema; candidate checks are unexecuted. Approved source requirements and later controlled decisions govern.

**Source anchors:** [[academy-build-payment-notice-operation-record-policy-trace-v0.1]], [[academy-payment-entitlement-reconciliation-lifecycle-v1.2]], [[academy-communications-business-event-review-bulk-v1.0]].

| Candidate operation | Request facts (untrusted until checked) | Trusted facts and owner checks | Proposed factual result | Guard / atomicity |
|---|---|---|---|---|
| Create purchase intent | buyer account, selected offer reference, idempotency key | authenticated buyer and actual eligibility/approved commercial terms | order_ref and pending purchase state | intent cannot itself grant programme access or establish payment proof |
| Verify payment evidence | order_ref, provider event/evidence reference | trusted provider provenance or authorised manual verification, applicable amount/offer and current order | verified evidence ref with actual evidenced purchase time, or pending/review/uncertain | reject forged evidence; retain attempts without duplicate financial effects; exact provider protocol open |
| Reconcile entitlement | verified evidence reference, order and programme scope | reconciled payment, independently authorised entitlement and current programme context | confirmed access effect or pending/review with reason safe to disclose | no double purchase merely because activation is delayed; direct AG start uses verified actual purchase time |
| Dispatch business notice | approved business-event reference, permitted recipient and payload reference | event policy, recipient scope, authorised template/channel once selected, current privacy rules | intent_ref and evidenced delivery status; timeout may be uncertain | 49 event requirements do not approve templates/providers; local commit cannot guarantee external send |

## Cross-boundary and verification notes

Bind applicable idempotency to actor, operation, scope and fingerprint; correlation is separate. Candidate cases: duplicate callback, unauthenticated success, uncertain charge, revoked recipient and remote timeout after send. Razorpay direction, fees, provider, message templates, timing and retry policies remain open.

The contract is transport-neutral; authentication context is constructed server-side and each downstream data, file, tool and action boundary is separately enforced. Local transactions cannot guarantee external effects. Trace correlation does not provide idempotency. No package, physical schema, provider, developer sequence, test result or release is selected here.
