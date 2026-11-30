---
title: "Academy Contract Pack — 02 — Organisation, seat and invitation contract pack"
version: "0.1"
status: draft
---

# 02 — Organisation, seat and invitation contract pack

> **Working contract pack, not a final protocol or permission to build.** Applies [[academy-operation-record-policy-evidence-batch-approval-v1.0|D-561]] at its stated scope. Fields are logical references, not a selected schema; candidate checks are unexecuted. Approved source requirements and later controlled decisions govern.

**Source anchors:** [[academy-build-org-invitation-operation-record-policy-trace-v0.1]], [[academy-contract-design-organisation-payment-v1.6]], [[academy-founder-clock-credit-and-exception-decisions-v1.0]].

| Candidate operation | Request facts (untrusted until checked) | Trusted facts and owner checks | Proposed factual result | Guard / atomicity |
|---|---|---|---|---|
| Issue invitation | organisation_ref, invited-address reference, selected programme_refs, idempotency key | verified organisation and representative, applicable verified payment, available seat, existing role/delegation | invitation_ref, reservation_ref, issue_queue_at and expires_at only after evidenced issue/queue | candidate local atomic effect: capacity claim + invitation/reservation and dispatch intent; 168 elapsed hours from Academy issue/queue, not delivery or preparation |
| Accept invitation | invitation_ref, eligible sponsored account, idempotency key | invited identity, current pending state, trusted now, separate account and applicable requirements | accepted status and allocation; sponsored AG start evidence at acceptance | strictly before expiry; conditional state transition prevents accept/expire/cancel from all winning |
| Expire or cancel | invitation_ref; authorised cancellation or trusted expiry event | pending state, reservation, current authority/time | expired/cancelled and single reservation release, or conflict if already accepted | expiry invalid at or after 168 hours; stale expiry worker cannot release accepted allocation |
| Issue a new invitation | new issue request referencing applicable organisation and selected programmes | fresh actor, verification, payment, seat and recipient checks | new invitation and fresh issue/queue evidence if permitted | no silent reset after failed email delivery; early replacement details remain open |

## Cross-boundary and verification notes

Outbound email is an independent effect: dispatched intent is not delivery, and an unverified issue/queue event cannot be invented. Candidate cases: last seat concurrent requests, exact 168-hour boundary, expired acceptance, duplicate cancellation and delayed mail. Early replacement rules and service delivery mechanics remain open.

The contract is transport-neutral; authentication context is constructed server-side and each downstream data, file, tool and action boundary is separately enforced. Local transactions cannot guarantee external effects. Trace correlation does not provide idempotency. No package, physical schema, provider, developer sequence, test result or release is selected here.
