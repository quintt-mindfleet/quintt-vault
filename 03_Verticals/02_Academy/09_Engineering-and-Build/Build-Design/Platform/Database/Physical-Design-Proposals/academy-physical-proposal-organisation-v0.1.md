---
title: "Academy PostgreSQL Physical Design Proposal — Organisation, seats and invitations"
version: "0.1"
status: draft
---

# Organisation, seats and invitations

**Working design proposal, not approved SQL or authority to build.** Derived from [[academy-record-contract-organisation-v0.1]] and its controlled sources. Names and groupings are illustrative candidates, not approved schema or independent services.

## Candidate entities and constraints

| Candidate entity | Key facts (types and nullability open) | Required semantic invariant |
|---|---|---|
| `organisation` / `verification_decision` | identifiers, status, review evidence, decision actor/time | Pending review never becomes verified merely due to time. |
| `seat_pool` | organisation, programme/offer scope, authorised capacity, revision | Capacity derives from approved facts; structure and adjustments need policy. |
| `seat_claim` | pool, invitation, state, learner account when allocated | A capacity unit cannot be reserved/allocated twice; one seat can cover multiple programme entitlements. |
| `invitation` | organisation, recipient reference, selected scope, claim, `issued_at`, `expires_at`, state | Unique invitation identity; expiry exactly 168 elapsed hours after Academy issue/queue. |
| `invitation_transition` | invitation, old/new state, actor, decision time and operation ID | At most one terminal outcome for a pending invitation; corrections retain provenance. |

## Transactions and enforcement

**Issue transaction:** after trusted authorisation, verification and payment checks, lock or conditionally update applicable pool capacity, create claim, invitation and durable notification intent, using one trusted issue/queue instant. Commit them together; actual mail send is external. Use an operation key scoped to actor and organisation; a changed payload is not the same retry. A SQL transaction alone cannot make provider or mail effects atomic.

**Accept/expire race:** lock/conditionally transition the same pending invitation and claim, reading authoritative time. Acceptance is valid strictly before expiry with all independent conditions satisfied. At or after expiry it must not accept; cancellation/expiry releases an unaccepted claim once. If one racer wins, the other observes committed state rather than creating a second allocation. A failed delivery doesn't reset the clock. New issue means new invitation and fresh checks. Unexecuted: last seat with two issuers, accept vs expiry/cancel, exact 168h, lost mail and replay. Open: early reissue, capacity adjustments and timestamp precision.
