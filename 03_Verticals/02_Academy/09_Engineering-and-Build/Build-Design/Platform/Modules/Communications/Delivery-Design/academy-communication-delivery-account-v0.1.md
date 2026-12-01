---
title: "Academy Communications Delivery — Account verification"
version: "0.1"
status: draft
---

# Account verification

**Status and authority:** candidate design linked to [[academy-communications-event-detail-batch-v0.1|49 event details]] and [[academy-communication-delivery-contract-v0.1|delivery contract]]. Controlled decisions prevail over copied historical wording. A recipient class below is a *candidate*, not an access grant or an approved legal basis, channel, message template or timing. Authoritative domain records decide facts; communication cannot create them. Probe cases are design examples, not executed tests.

**Source:** [[academy-communications-event-detail-account-verification-v0.1|Account verification event detail]]. This table specifies proposed handoffs, not new business events. Recipient relationships and factual status are rechecked under the shared contract.

| Event and owning fact | Candidate recipient and minimum fact | Current-state and disclosure boundary | Synthetic probe — unexecuted |
|---|---|---|---|
| CM-A01: Identity: initial verification issued, with challenge version and expiry | Claimed address receives only its verification challenge; no account facts | Superseded/expired challenge: suppress or issue only under current recovery rules. | Old challenge arrives after replacement: cannot verify or reveal account existence. |
| CM-A02: Identity: authorised request to add B after A verification | Proposed B receives B-specific challenge only; B2B approval where required | A verification or required approval absent: hold; challenge cannot activate B by delivery. | Attacker supplies another person’s address: no account-existence disclosure. |
| CM-A03: Identity: B verification expiry approaching | Authenticated account holder: in-app reminder five days before expiry, retained until re-verification | Recheck current B verification and expiry at each display; no stale reminder after re-verification. | B reverified while reminder is pending: display no obsolete expiry notice. |
| CM-A04: Identity: B has expired | Current active A receives notice; account holder sees in-app notice; B receives renewal challenge only if eligible | Use approved 15-day post-expiry route; exact endpoint open. Outside it verify through A first. | Renewal requested at an unresolved boundary: hold for policy determination, not permissive recovery. |
| CM-A05: Identity/organisation: authorised recovery or secondary withdrawal | Independently authenticated account holder; notify affected B2B learner of authorised secondary withdrawal | Never use the withdrawal notice to establish recovery authority; unavailable A and no eligible B routes to provider/organisation. | Support asks to bypass proof when A and B inaccessible: no recovery grant. |

**Dependencies and unresolved work:** event producer/owner, exact payload and permitted recipient policy must be agreed with the owning domain; legal basis, audience conditions, approved copy, provider/channel, failure response and operating capacity remain open. Define and execute tests only during authorised development.
