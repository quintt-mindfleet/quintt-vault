---
title: "Academy — Account and email verification notices"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-communications-specification-batch]]", "[[academy-communications-delivery-contract]]", "[[academy-payments-communications-detailed-specification]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/Communications/academy-communications-account-verification.md"
tags: [academy, communications, functional-specification, draft]
---

# Account and email verification notices

> **Draft functional requirements for Founder review.** Source requirements prevail. Message IDs, wording, timing beyond explicitly approved rules, channel/provider and delivery mechanisms are proposals—not authorised live communications. Checks are unexecuted; no real person or system was contacted.

**Sources:** [[academy-identity-account-access-detailed-specification]] IA-04–10; [[academy-payments-communications-detailed-specification]] PC-08–09. Apply [[academy-communications-delivery-contract|common contract]].

| ID / trigger | Recipient, content and source requirement | Open / safe failure |
|---|---|---|
| CM-A01 Initial email verification | Claimed account/address receives only a verification-purpose message; do not grant Academy information or free lessons before actual verification. | Proof method, lifetime, retry and external account-existence wording remain open. Sending is not verification. |
| CM-A02 Add secondary B | Verify active A first; only then initiate B and send B's own verification. B2B approval applies where required. | Never disclose whether a submitted address belongs elsewhere; no more than two associated addresses. |
| CM-A03 Secondary nearing expiry | Source requires an in-app reminder five days before secondary verification expiry, retained until re-verification. | Verify eligibility at display; timezone and exact expiry boundary remain open. |
| CM-A04 Secondary expired | At expiry display notice and email current active address A; eligible B can receive direct renewal verification within approved 15-day post-expiry period. | After that period verify via A first; expired B cannot recover until reverified. Exact window boundary remains open. |
| CM-A05 Recovery / withdrawal | Explain the factual recovery/withdrawal state only to independently authorised account/recipient; notify B2B learner of authorised secondary withdrawal. | If A inaccessible and no eligible verified B, route to email provider/organisation; no support bypass. Active/only-address withdrawal remains unresolved. |

**Unexecuted checks:** A unverified cannot initiate B; reminder exists five days before expiry; expired B is not recovery proof; stale queued email re-resolves active recipient; no cross-account enumeration.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-linked message requirements and candidate checks; no send or testing. |
