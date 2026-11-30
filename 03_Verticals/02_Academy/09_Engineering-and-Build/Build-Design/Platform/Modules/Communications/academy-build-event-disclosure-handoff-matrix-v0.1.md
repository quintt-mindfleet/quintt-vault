---
title: "Academy Build Design — Event, disclosure and human handoff matrix"
version: "0.1"
status: draft
---

# Event, disclosure and human handoff matrix

> Connected working draft following [[academy-operation-level-platform-design-batch-approval-v1.0|D-559]]. Approved requirements prevail; unresolved choices, candidate records and unexecuted tests are not implementation, operational or release authority.

## Scope

The Founder approved 49 communications **business-event requirements**, not message templates, channels, providers or live delivery. This is a cross-domain handoff map, not a replacement for [[academy-communications-business-event-review-bulk-v1.0|the approved business-event batch]] or the authoritative disclosure/role specifications. For each event determine permitted recipient, actual status, minimum data, purpose, policy and applicable record evidence before dispatch. The exact template, format, timing and operating capacity remain open.

| Event / status | What an authorised recipient needs to know | Sensitive boundary / next owner |
|---|---|---|
| Invitation issued, expired or delivery failed | Known invitation state, valid next step; no false delivery claim | Organisation authority and recipient scope; failure does not reset expiry. |
| Payment received but access pending | Verified/pending/uncertain status and support route | Do not request payment again just because activation is delayed; Payments/Entitlements reconcile. |
| Learning access denied or expired | The available learner-safe reason and permitted next action | No confidential security detail or unauthorised lesson; Entitlements/Learning. |
| Actual persona request denied | A safe, non-accusatory explanation as appropriate and honest pending status | Nex prepares minimised evidence for Founder; Pris involvement only if authorised. |
| Assessment or session | Relevant purpose, AI involvement, review and formal evidence status before designated learning session | Independent human assessment; no unapproved release of private conversations or answer keys. |
| Human reviewer / correction needed | Acknowledge factual state and route to authorised human determination | No invented review deadline or automatic pass. |
| Sensitive support | Explain applicable approval or limited authorised exception and handoff | Minimise data; human support exception does not grant persona access. |
| Pause, error or recovery | Accurate confirmed, pending or uncertain effect and appropriate alternative | No disclosure of protected details; no claim that the system stopped unstoppable work. |

Test recipients, event identity, permission changes after queuing, duplicate dispatch, out-of-order updates and unavailable channel. Tests unexecuted. Actual communications design, content and release approval remain separate.
