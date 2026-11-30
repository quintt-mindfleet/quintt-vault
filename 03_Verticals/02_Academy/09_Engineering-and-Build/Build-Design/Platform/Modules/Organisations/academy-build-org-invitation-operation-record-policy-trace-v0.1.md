---
title: "Academy Build Design — Organisation, seat and invitation operations trace"
version: "0.1"
status: draft
---

# Organisation, seat and invitation operations: operation, record, policy and verification trace

> **Working design — not runnable or complete.** The [[academy-contract-integrity-verification-batch-approval-v1.0|D-560 cohort]] is approved at its stated scope. These new operation traces are proposals; data names are logical, not DDL, and all checks below are unexecuted. Approved requirements and controlled amendments govern.

**Sources:** [[academy-build-organisation-invitation-transitions-v0.1]], [[academy-contract-design-organisation-payment-v1.6]], [[academy-founder-clock-credit-and-exception-decisions-v1.0]].

| Operation | Trusted inputs / context | Candidate records read/written | Required guard and atomicity | Factual output | Candidate verification |
|---|---|---|---|---|---|
| Submit verification | authorised registrant, organisation and evidence reference | organisation verification status and current evidence | record pending; required 24-working-hour timeline does not automatically verify; calendar remains open | pending review or needs context; no invitation entitlement from submission alone | O-01 missing required evidence; O-02 timeout does not verify |
| Issue or queue invitation | verified organisation and representative, eligible address, selected programmes, payment approval, seat | membership, eligible seat, invitation, reservation and dispatch intent | owner/admin or specifically delegated coordinator; atomic local reservation and issuance; anchor on evidenced Academy issue/queue, not provider delivery or preparation alone | invitation id + actual issue/queue instant + expiry 168 elapsed hours later | O-03 concurrent last-seat issue; O-04 email failure does not reset clock |
| Accept invitation | invited learner, separate sponsored account, invitation and current instant | pending invitation/reservation and account relationship | accept strictly before exact expiry, only if still pending and independently eligible; atomic state transition | acceptance + allocation and sponsored AG start evidence | O-05 at 168h denied; O-06 accept-versus-expire gives one winner |
| Expire or cancel pending invitation | authorised cancellation or trustworthy expiry instant | pending invitation and reservation | state guard prevents already accepted reservation being released; release unaccepted reservation once | expired/cancelled state and attributable release | O-07 duplicate expiry; O-08 stale worker after acceptance |
| Issue new invitation | authorised actor and fresh verification/payment/seat checks | old event history and new invitation/reservation | new identity and issue clock; no silent reset of previous invitation | new valid invitation or safe denial | O-09 changed entitlement or seat prevents new issuance |

## Open dependencies and implementation boundary

Early replacement before expiry, actual queue timestamp proof, message channel and calendar are open. External email and provider payment are not part of the local atomic transaction.

Resolve exact field types, per-resource policy, error and transaction interfaces, test fixtures, approved packages and environment before authorising development. Do not infer execution, provider integrations, passed tests or release from this document.
