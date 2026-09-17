---
title: Event Journal Lag
type: vertical-kb
status: living
version: v1.0
canon_version: v1.0
last_updated: 2026-09-17
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod]
related:
  - "[[Distributor-OS-Master-KB-v1.0]]"
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-EJ-LAG-001-Event-Journal-Lag-v1.0.md
tags: [distributor-os, runbook, migrated-from-notion]
---
# Event Journal Lag

Component: Event Journal (Append-only) (../../Architecture/System%20Components/Event%20Journal%20(Append-only)%2031976485bdd68079b989fab1605464aa.md)
Created time: March 6, 2026 12:59 AM
Detection: Signals: event_journal_insert_latency > threshold; missing events after dispatch approval/delivery updates; writer queue backlog rising; increased DB insert latency; gaps in journal sequence; EventWriter errors/timeouts in logs.
Escalation: L1 Backend On-Call
L2 Platform Architect
Last Updated: March 6, 2026
Owner: Quintuple Technology
Runbook ID: RB-EJ-LAG-001
Severity: SEV1
Steps: 1) Confirm symptom: check event_journal_insert_latency, missing event counts, and writer queue depth.
2) Identify scope: which tenants/ref_types affected; timeframe.
3) Check event writer worker health (restarts, crash loops, CPU/memory).
4) Inspect journal insertion service logs for DB timeouts, serialization failures, or payload size issues.
5) Verify DB insert latency and connection pool saturation.
6) Restart event writer worker (staggered) and ensure it resumes consumption.
7) Reprocess failed events from queue / DLQ (idempotent insert; avoid duplicates).
8) Validate event consistency: compare expected operational events vs journal entries for a sample dispatch_run.
9) Verify journal sequence has no new gaps; confirm inserts are near-real-time.
10) Record incident + root cause; add alerting thresholds and backpressure safeguards.
Trigger: Metric alert

## 🚨 Trigger

Operational events are not recorded or are delayed in the event journal.

## 🔍 Detection

Indicators:

```
event_journal_insert_latency > threshold
```

Missing events after dispatch approval or delivery updates.

## 🛠️ Resolution Steps

```mermaid
flowchart TD
	A["Operation occurs"] --> B["Event writer enqueues"]
	B --> C["DB insert into event_journal"]
	C -->|Fast| D["Journal up-to-date"]
	C -->|Slow / failed| E["Lag + missing events"]
	E --> F["Queue backlog / DLQ"]
	G["Mitigation"] --> H["Restart writer"]
	G --> I["Fix DB latency"]
	G --> J["Reprocess DLQ (idempotent)"]
	J --> K["Consistency restored"]
```

<aside>
📌

Fastest verification: pick a known dispatch approval, then confirm the matching `DispatchApproved` event exists and appears immediately after reprocessing.

</aside>

1. Inspect journal insertion service.
2. Verify DB insert latency.
3. Restart event writer worker.
4. Reprocess failed events from queue.
5. Validate event consistency.

## 📣 Escalation

Level 1 — Backend On-Call

Level 2 — Platform Architect

## ✅ Recovery Verification

<aside>
✅

Success criteria: new operations appear in the journal immediately, insert latency normalizes, and no gaps appear in the event sequence.

</aside>

1. Events appear immediately after operations.
2. Event journal insertion latency returns to normal.
3. No gaps detected in journal sequence.

**Component:** Event Journal

**Severity:** SEV1