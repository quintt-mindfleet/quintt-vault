---
title: Inventory Allocation Concurrency & Row Locking Model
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
  - "[[Distributor-OS-ADR-Governance-v1.0]]"
  - "[[Distributor-OS-Master-KB-v1.0]]"
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-INV-CONC-001-Inventory-Allocation-Concurrency-and-Row-Locking-Model-v1.0.md
tags: [distributor-os, adr, migrated-from-notion]
---
# Inventory Allocation Concurrency & Row Locking Model

ADR ID: ADR-INV-CONC-001
AI summary: Use transactional FIFO with row locks (SELECT … FOR UPDATE) for dispatch-linked allocation: lock batches in FIFO order, enforce non-negative stock at the DB layer, and commit or rollback allocation, ledger writes, and artifacts atomically to avoid race conditions.
Components: Dispatch Planning Engine, Event Journal (Append-only)
Consequences: Positive: prevents double allocation; makes FIFO trustworthy under concurrency; improves reconciliation/replay; reduces race-condition blast radius with multi-worker retries.

Negative: contention on hot SKUs/batches; careful transaction scoping required; potential lock-wait issues; extra observability needed for lock waits, deadlocks, and shortage failures.
Context: The current ADR set already prevents negative inventory and requires event journaling for inventory mutations. Phase-1 architecture additionally requires FIFO allocation correctness under concurrent workloads and calls for transactional locking to prevent race conditions.

The main risk is concurrent correctness: duplicate allocation from the same batch, negative available quantities from racing workers, partial dispatch state when allocation fails mid-transaction, and mismatch between inventory ledger and dispatch artifacts.

Architecture mandates SELECT ... FOR UPDATE row locking for inventory allocation sections and requires either full commit or full rollback for dispatch planning transactions.
Created time: March 7, 2026 3:36 PM
Date: March 7, 2026
Decision Detail: Adopt a row-locked, transactional FIFO allocation model for all dispatch-linked stock allocation. Execute batch selection, deduction, movement journal writes, and dispatch artifact persistence within a single DB transaction. Lock eligible inventory batch rows in FIFO order (e.g., SELECT ... FOR UPDATE) to prevent double-consumption. Enforce non-negative quantities at the storage layer. Allocation is atomic: commit everything or rollback everything. Use Read Committed by default with targeted row locks on contention paths; avoid global Serializable. Treat insufficient stock as a deterministic failure/branch, not partial success; ledger and dispatch artifacts must remain reconcilable.
Last edited by: Quintuple Technology
Last edited time: March 7, 2026 5:26 PM
Related Specs: Inventory Allocation & FIFO Ledger, Dispatch Planning Engine`, Event Journal Architecture
Status: Accepted

<aside>
🔒

**ADR-INV-CONC-001 — Inventory Allocation Concurrency & Row Locking Model**

- Goal: FIFO allocation that remains **correct under concurrency**
- Principle: **transactional, row-locked allocation** (no partial commits)
</aside>

<aside>
🏷️

**Metadata**

- **Status:** Proposed
- **Date:** March 7, 2026 → March 7, 2026
</aside>

<aside>
🎯

**Decision (1-liner)**

Allocate inventory using **FIFO within a DB transaction**, locking batch rows with `SELECT … FOR UPDATE`.

</aside>

### Concurrency risk map

```mermaid
graph TD
	Conc["Concurrent allocators"] --> Double["Duplicate allocation\n(same batch)"]
	Conc --> Neg["Negative available qty\n(racing deductions)"]
	Conc --> Partial["Partial dispatch artifacts\n(on mid-transaction failure)"]
	Conc --> Mismatch["Ledger ≠ Dispatch artifacts"]
```

### Row-locked FIFO allocation (conceptual)

```mermaid
sequenceDiagram
	participant W1 as Worker A
	participant W2 as Worker B
	participant DB as DB
	W1->>DB: BEGIN
	W1->>DB: SELECT eligible batches\nORDER BY received_at\nFOR UPDATE
	W2->>DB: BEGIN
	W2->>DB: SELECT eligible batches... FOR UPDATE
	Note over W2,DB: W2 waits on locks
	W1->>DB: Deduct quantities (no negatives)
	W1->>DB: Insert ledger/journal events
	W1->>DB: Persist dispatch artifacts
	W1->>DB: COMMIT
	W2->>DB: Locks released → continue
	W2->>DB: Re-read remaining availability
	W2->>DB: Commit or rollback
```

### Transaction boundary (all-or-nothing)

```mermaid
graph LR
	TX["Single DB transaction"] --> S["Batch selection"]
	TX --> D["Quantity deduction"]
	TX --> L["Ledger / journal writes"]
	TX --> A["Dispatch artifacts"]
	A -->|"commit"| OK["All visible"]
	A -->|"rollback"| NO["Nothing persisted"]
```

## Context

The current ADR set already prevents negative inventory and requires event journaling for inventory mutations. However, Phase-1 architecture also requires FIFO allocation correctness under concurrent workloads and explicitly calls for transactional locking to prevent race conditions. The technical design states that concurrent allocation must not cause race conditions and requires transactional locking for FIFO correctness. 
MindFleet Distributor OS

The risk is not conceptual inventory correctness; it is **concurrent correctness**:

- duplicate allocation from the same batch
- negative available quantities from racing workers
- partial dispatch state when allocation fails mid-transaction
- mismatch between inventory ledger and dispatch artifacts

The broader architecture also specifies `SELECT ... FOR UPDATE` row locking for inventory allocation sections and requires either full commit or full rollback for dispatch planning transactions. 
MindFleet Distributor OS

## Decision

MindFleet will adopt a **row-locked, transactional FIFO inventory allocation model** for all dispatch-linked stock allocation.

### Decision Details

1. **FIFO allocation must execute inside a database transaction**
    - batch selection
    - quantity deduction
    - movement journal writes
    - dispatch artifact persistence
        
        must be transactionally consistent
        
2. **Inventory batches used during allocation must be row-locked**
    - lock oldest eligible batches in FIFO order
    - use row-level locking semantics during deduction
    - prevent concurrent allocators from consuming the same available stock
3. **No negative quantity is allowed at the storage layer**
    - business rule remains disallow-negative
    - concurrency model must enforce this physically, not only logically
4. **Dispatch allocation is atomic**
    - either dispatch artifacts and inventory movements commit together
    - or the entire allocation rolls back
5. **Read Committed is the default transaction posture**
    - no system-wide Serializable default
    - targeted locking is used where contention risk exists
6. **Insufficient stock is a governed failure, not a partial success**
    - shortage must surface deterministically
    - system may mark shortage/risk and fail or branch according to the governing workflow
    - silent partial deduction is prohibited
7. **Ledger and inventory state must remain reconcilable**
    - every successful deduction produces corresponding ledger/event entries
    - every failed allocation leaves no partial stock mutation

## Alternatives Considered

### 1. Optimistic stock deduction without row locking

Rejected.

Too risky under concurrent worker execution and retry conditions.

### 2. Eventual reconciliation after over-allocation

Rejected.

This may simplify writes but breaks deterministic inventory integrity and complicates finance/dispatch reconciliation.

### 3. Global Serializable isolation level

Rejected.

This is too expensive and broad for the workload. Targeted row locking provides better predictability.

## Consequences

### Positive

- Prevents double allocation under concurrency
- Keeps FIFO behavior trustworthy
- Improves replay/reconciliation reliability
- Reduces race-condition blast radius in multi-worker environments

### Negative

- Higher contention on hot SKUs/batches
- Requires careful transaction scoping
- Potential lock-wait performance issues under poor batching strategy
- More observability needed around lock waits and allocation failures

### Follow-on Requirements

- inventory lock-wait metrics
- shortage handling contract
- dispatch allocation idempotency
- runbook for stock contention / allocation deadlock
- indexes supporting FIFO selection paths