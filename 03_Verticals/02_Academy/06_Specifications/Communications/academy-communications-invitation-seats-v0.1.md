---
title: "Academy — Invitation, seat and credit notices"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-communications-specification-batch-v0.1]]", "[[academy-communications-delivery-contract-v0.1]]", "[[academy-payments-communications-detailed-specification-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/Communications/academy-communications-invitation-seats-v0.1.md"
tags: [academy, communications, functional-specification, draft]
---

# Invitation, seat and credit notices

> **Draft functional requirements for Founder review.** Source requirements prevail. Message IDs, wording, timing beyond explicitly approved rules, channel/provider and delivery mechanisms are proposals—not authorised live communications. Checks are unexecuted; no real person or system was contacted.

**Sources:** [[academy-component-spec-invitations-seats-v1.0]]; [[academy-experience-organisation-seats-invitations-v1.0]]; [[academy-organisation-seat-invitation-lifecycle-v1.0]].

| ID / trigger | Recipient and safe message | Boundary / open detail |
|---|---|---|
| CM-I01 Invitation created | Intended invited address receives the sponsoring organisation, selected pathway and appropriate acceptance route when issuance is actually confirmed. | One invitation reserves one learner seat, possibly multiple entitlements; seven-day expiry. Invitation is not acceptance or permission to study. |
| CM-I02 Invitation expired/cancelled | Authorised organisation representative sees factual state and reservation release when confirmed; expired learner is directed to representative. | Resend is a new invitation and reservation with fresh checks. Notification scheduling and exact time boundary are open. |
| CM-I03 Acceptance confirmed | Authorised representative and sponsored learner see their permitted status. | Do not disclose direct learner history or private personal information; acceptance does not start programme access by itself. |
| CM-I04 Suspension/removal | Affected authorised users see scope and factual action/status, including approved impact. | Suspension is not removal and alone does not create credit or pause validity. No unauthorised sponsor access to private notes. |
| CM-I05 Programme credit | For authorised organisation actor show programme and eligible full/half/none outcome when verified using approved programme-weighted paid-content progress. | ≤20% full; >20–50% half; >50% none. Values, rounding, expiry and calculation weights remain open; don't promise financial amounts. |

**Candidate checks:** expired link never accepts; cancelled reservation released once; AG/FDE on one invitation is one seat; threshold boundaries; no hidden learner detail in sponsor notice. Unexecuted.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-linked message requirements and candidate checks; no send or testing. |
