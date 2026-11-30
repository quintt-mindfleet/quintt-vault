---
title: "Academy Technical Options — Background work and external effects"
version: "0.1"
status: draft
---

# Background work and external effects

**Decision-preparation draft** for DT-06, DT-08, DT-12, DT-16; expands [[academy-transaction-boundaries-batch-approval-v1.0|D-572]] and [[academy-tech-dependency-candidate-register-v0.1|candidate dependency register]]. Comparisons are logical trade-offs, not verified vendor claims or selected products. Existing approved decisions and locked ADRs prevail.

| Option | Potential benefit | Cost or risk to evaluate |
|---|---|---|
| Database-backed work/outbox candidate | Local intent can be recorded consistently with a local business change. | Polling, contention, retention, lease expiry and operations must be designed; not exactly-once remote delivery. |
| Managed queue with a local durable intent | Operational scaling and managed delivery capabilities may help. | Cross-system consistency and costs remain; queue delivery does not prove provider effect. |
| In-process background tasks only | Low initial component count. | Process restarts, lost work and deployment concurrency may make it unsuitable for durable business effects. |

**Provisional evaluation direction:** require durable, observable intent and reconciliation for business-critical effects; compare mechanisms after workload and recovery needs are known. A transactional outbox is a candidate, not a selected technology or guarantee of exactly-once delivery.

**Evidence before choosing:** crash before/after remote call, replay and duplicate handling, authorised actor context at execution, delayed work and recovery, provider-supported idempotency, ordering, retention, operational burden and Intel compatibility. Unknown payment or notification outcomes remain unknown until reconciled.

**Dependencies / hold:** approved event contracts, business atomic boundaries, provider terms and current-recipient permission precede execution. Invitation issue/queue—not provider delivery—anchors the approved expiry. All failure checks remain unexecuted.

## Approval boundary

Before selection, record the actual option versions, supported environments, evidence/date, trade-offs, costs, security/privacy, deciding authority, affected sources and controlled ADR or amendment as applicable. This brief authorises no installation, data use, development, testing, infrastructure or release.
