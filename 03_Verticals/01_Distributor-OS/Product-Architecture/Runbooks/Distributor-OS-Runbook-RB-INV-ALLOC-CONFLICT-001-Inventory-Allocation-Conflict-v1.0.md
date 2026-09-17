---
title: Inventory Allocation Conflict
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-INV-ALLOC-CONFLICT-001-Inventory-Allocation-Conflict-v1.0.md
tags: [distributor-os, runbook, migrated-from-notion]
---
# Inventory Allocation Conflict

Component: Dispatch Planning Engine (../../Architecture/System%20Components/Dispatch%20Planning%20Engine%2031976485bdd6809c950fda798cb2ffa1.md), Event Journal (Append-only) (../../Architecture/System%20Components/Event%20Journal%20(Append-only)%2031976485bdd68079b989fab1605464aa.md)
Created time: March 6, 2026 12:57 AM
Detection: Signals: could not serialize access due to concurrent update; negative qty_available detected; allocation retry attempts increase; deadlock detected; mismatch between inventory_ledger totals and inventory_batches snapshot.
Escalation: L1 Backend On-Call
L2 Database Engineer
Last Updated: March 6, 2026
Owner: Quintuple Technology
Runbook ID: RB-INV-ALLOC-CONFLICT-001
Severity: SEV1
Steps: 1) Confirm impact scope (tenant, SKU, batch).
2) Identify conflicting transactions and lock contention (DB logs / pg_stat_activity).
3) Ensure allocator uses row-level locking: SELECT ... FOR UPDATE on inventory_batches rows.
4) Retry allocation transaction with backoff + bounded retries.
5) If conflicts persist: temporarily disable concurrent allocation worker(s) to reduce contention.
6) Inspect inventory batch integrity (qty_available, qty_reserved, expiry, status).
7) Reconcile inventory_ledger vs inventory_batches (recompute snapshot from ledger if needed).
8) Check for duplicate allocation attempts / idempotency keys.
9) Re-enable workers gradually and monitor negative stock + serialization failures.
10) Record incident + corrective actions; add compensating ledger entries if required.
Trigger: Metric alert

## 🚨 Trigger

Concurrent allocation attempts cause negative stock or transaction deadlock.

## 🔍 Detection

Indicators:

1. Database error:

```
could not serialize access due to concurrent update
```

1. Negative `qty_available` detected.
2. Allocation retry attempts increase.

## 🛠️ Resolution Steps

```mermaid
sequenceDiagram
	autonumber
	participant WorkerA as Allocator worker A
	participant WorkerB as Allocator worker B
	participant DB as Postgres
	WorkerA->>DB: SELECT inventory_batches FOR UPDATE
	WorkerB->>DB: SELECT inventory_batches FOR UPDATE
	alt Lock contention / serialization
		DB-->>WorkerB: could not serialize access
		WorkerB-->>WorkerB: backoff + retry (bounded)
	else Lock acquired
		WorkerA->>DB: UPDATE qty_reserved/qty_available
		WorkerA->>DB: INSERT inventory_ledger entries
		DB-->>WorkerA: COMMIT
	end
```

<aside>
🔒

Non-negotiable: allocation must be single-writer per batch row via `SELECT ... FOR UPDATE`, with bounded retries and idempotency keys.

</aside>

1. Identify conflicting transaction.
2. Verify row locking:

```
SELECT ... FOR UPDATE
```

1. Retry allocation transaction.
2. If persistent conflict:
- Temporarily disable concurrent allocation worker.
1. Inspect inventory batch integrity.
2. Reconcile ledger vs batch quantities.

## 📣 Escalation

Level 1 — Backend On-Call

Level 2 — Database Engineer

## ✅ Recovery Verification

<aside>
✅

Success criteria: allocations succeed without retries spiking, no negative `qty_available`, and `inventory_ledger` totals match `inventory_batches` snapshot.

</aside>

1. Allocation transactions succeed.
2. No negative stock detected.
3. Ledger entries match batch totals.

**Component:** Inventory Allocation & FIFO Ledger

**Severity:** SEV1