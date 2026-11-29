---
title: "Academy — Communication delivery and recipient contract"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-communications-specification-batch-v0.1]]", "[[academy-payments-communications-detailed-specification-v1.1]]", "[[academy-contract-design-organisation-payment-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/Communications/academy-communications-delivery-contract-v0.1.md"
tags: [academy, communications, functional-specification, draft]
---

# Communication delivery and recipient contract

> **Draft functional requirements for Founder review.** Source requirements prevail. Message IDs, wording, timing beyond explicitly approved rules, channel/provider and delivery mechanisms are proposals—not authorised live communications. Checks are unexecuted; no real person or system was contacted.

**Sources:** [[academy-payments-communications-detailed-specification-v1.1]] PC-08–12; [[academy-contract-design-organisation-payment-v1.1]]; [[academy-observability-privacy-and-evidence-v1.1]].

## Logical message and state requirements

| Element | Required meaning / data boundary |
|---|---|
| Source event | Record purpose, event/version, relevant account and permitted recipient reference, event time and source evidence. IDs are opaque references, not grants or email labels. |
| Classification | Distinguish source-required/essential from optional engagement. Apply preferences only where permitted; do not suppress a required notice by labelling it optional. Exact category taxonomy remains open. |
| Recipient resolution | Before in-app visibility or sending, independently check actual recipient, account, current role, relationship and purpose. Ordinary email targets the current active address; secondary B only under the specific approved exception and current prerequisites. |
| Content | Select an approved template/version and minimum permitted factual placeholders. For external email avoid raw chats/answers, private notes, secrets, full provider payloads and another account's details. Link access is independently checked; a link is not authority. |
| Lifecycle | Model intent, eligible/blocked, queued, provider accepted, independently verified delivery when available, failed and unknown as distinct facts. Provider acceptance or queuing is not receipt. Exact delivery protocol and persistence are open. |
| Repeat / correction | Bind a retry to the underlying event/intent and relevant template/recipient; prevent duplicate material effect while retaining attempts. Changed payload under the same key must not silently become a new authoritative event. Correct facts through an authorised traceable process. |

## Decision and failure paths

1. If permission, recipient context or delivery address cannot be established, do not send protected content; report a privacy-safe pending/unavailable state to an authorised operator. Missing data is not an explicit persona denial.
2. If a required notice cannot be sent, retain its obligation and support investigation according to an approved durable process; neither queue durability nor delivery is assumed. If mandatory persona interaction trace or permission fails, block that interaction absent an approved safe alternative.
3. A timeout after send is unknown until verified; don't automatically claim failure or duplicate send. Define safe retry, current authorisation recheck, rate limits, suppression, retention and reconciliation before implementation.
4. Timezone, start/end inclusivity, provider, sender identity, in-app persistence, legal basis, consent, accessibility and support staffing remain open unless a source explicitly decides a point. Email delivery is an external action, distinct from an in-app factual notice.

**Candidate checks (unexecuted):** active address changes while queued; same event retry; changed payload for key; provider accepts but no delivery evidence; missing current role; optional preference off and essential notice remains available; no private content appears in an email.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-linked message requirements and candidate checks; no send or testing. |
