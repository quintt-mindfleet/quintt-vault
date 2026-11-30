---
title: "Academy Build Design — Transactions, remote effects and recovery ledger"
version: "0.1"
status: draft
---

# Transactions, remote effects and recovery ledger

> Connected working draft following [[academy-operation-level-platform-design-batch-approval-v1.0|D-559]]. Approved requirements prevail; unresolved choices, candidate records and unexecuted tests are not implementation, operational or release authority.

## Design principle

Only local facts protected by the same local transaction can be made atomic together. A provider payment, message, model/tool call or S3 object is independently controlled; recording an intent, receiving a timeout or generating a correlation identifier does not prove an external effect or exactly-once execution. No queue implementation or provider has been selected.

| Flow | Local transaction candidate | External boundary / uncertainty | Recovery and required guard |
|---|---|---|---|
| Issue invitation | Verify scope/capacity, reserve seat, record issue time, record dispatch intent together | Email send/delivery may be delayed, duplicated or unknown | Anchor to the evidenced Academy issue/queue event, not mere preparation or provider delivery; preserve that 168h clock. If issue/queue evidence is unknown, hold for verification; do not invent an anchor. Reconcile delivery and issue a new invitation only under approved rules. |
| Accept/expire invitation | Guard pending state and seat allocation/release once | Worker may race with a learner request | Conditional transition and concurrency test; accepted reservation is not released by stale worker. |
| Verify payment | Store verified local evidence and intended entitlement reconciliation | Provider event can be forged, replayed or time out after remote charge | Authenticate provenance and reconcile separately; no second payment just for access delay. |
| Remove and credit | Snapshot permitted progress/weight and record entitlement change plus eligible credit event | Notification is separate and may fail | Prevent duplicate credit; exact expiry/consumption race remains open. |
| Persona action | Record authorised task and minimal trace before/with permissible local state | A tool/model/file effect can complete despite timeout | Recheck actor, purpose and permission at each boundary; unknown outcome → reconcile before repeat; deny path follows Founder review. |
| Publish content and index | Record authorised reviewed version and publication evidence | Index/embedding provider may fail or retain stale representation | Do not serve wrong or unauthorised version; selected fallback, provider and indexing policy remain open. |
| Pause/restart | Record scoped authorised pause and attribution | In-flight remote work may be unstoppable | Safely stop what can stop; report uncertain/completed effects; Founder approves restart and authority is rechecked. |

## Retry and evidence contract

Recommend per-operation idempotency key bound to actual actor, action, relevant scope and payload fingerprint. A changed payload under the same key conflicts. Verify current authority before returning previous results. Correlation links events but does not make an operation idempotent; grouping related denial retries must preserve each individual denial. Define attempt limits, leases, dead-letter handling, human reconciliation, visibility and data retention during detailed design; no defaults are approved. Candidate fault tests are documented in [[academy-build-cross-domain-verification-cases-v0.1|cross-domain verification cases]] and unexecuted.
