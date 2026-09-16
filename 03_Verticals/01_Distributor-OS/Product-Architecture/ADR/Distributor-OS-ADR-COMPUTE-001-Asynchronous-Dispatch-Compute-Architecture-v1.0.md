---
title: Asynchronous Dispatch Compute Architecture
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-COMPUTE-001-Asynchronous-Dispatch-Compute-Architecture-v1.0.md
tags: [distributor-os, adr, migrated-from-notion]
---
# Asynchronous Dispatch Compute Architecture

ADR ID: ADR-COMPUTE-001
AI summary: Adopt async dispatch generation: API enqueues and returns immediately; deterministic workers compute and persist results atomically; UI polls for eventual readiness to keep latency predictable and operations safer.
Components: Dispatch Planning Engine, API Gateway & Plan Enforcement, Routing Gateway & Worker Pool
Consequences: Positive: predictable API latency under heavy dispatch workloads; worker capacity scales independently; retries are controlled/observable; clearer failure domains; better backpressure.

Negative: added queue/worker infrastructure; frontend must handle async lifecycle; operational visibility and runbooks become mandatory.
Context: MindFleet must support dispatch generation for up to 1000 shops with 5–15 staff per tenant while maintaining predictable API latency and low operational risk. The deterministic dispatch engine includes cadence filtering, demand selection, clustering, stop ordering, FIFO inventory allocation, confidence scoring, and artifact persistence. This workload is materially heavier than standard CRUD operations and can exceed safe synchronous request budgets if executed directly on the API thread.

The platform architecture and cost model assume dispatch creation must not block the request-response cycle: POST /dispatch_runs → enqueue job → background worker computes → persist result → frontend polls/refreshes.
Created time: March 7, 2026 3:23 PM
Date: March 7, 2026
Decision Detail: Dispatch creation is split into an API acceptance phase and a background worker compute phase. The API performs auth/plan enforcement/validation/idempotency and enqueues work; workers perform deterministic dispatch compute and persist artifacts atomically. The frontend treats dispatch output as eventually available and surfaces queued/computing/failed/ready states.
Last edited by: Quintuple Technology
Last edited time: March 7, 2026 5:21 PM
Related Specs: Dispatch Planning Engine`, Routing Gateway & Worker Pool, API Gateway & Plan Enforcement
Status: Accepted

<aside>
🧭

**ADR-COMPUTE-001 — Asynchronous Dispatch Compute Architecture**

- Goal: **predictable API latency** + **low operational risk** at 1000-tenant scale
- Principle: **dispatch generation must not block request/response**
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

Adopt an **asynchronous dispatch compute** model: API enqueues; workers compute; UI polls.

</aside>

### Architecture overview (queue + workers)

```mermaid
graph LR
	Client["Client / Frontend"] -->|"POST /dispatch_runs"| API["API (validate + idempotency + create run)"]
	API -->|"enqueue job"| Q["Job Queue"]
	Q -->|"dequeue"| W["Dispatch Worker(s)\n(deterministic compute)"]
	W -->|"atomic persist"| DB["DB + Artifacts"]
	Client -->|"poll / refresh"| API
	API -->|"status + result"| Client
```

### Request lifecycle (high level)

```mermaid
sequenceDiagram
	participant C as Client
	participant A as API
	participant Q as Queue
	participant W as Worker
	participant D as DB
	C->>A: POST /dispatch_runs
	A->>D: Create dispatch_run (queued)
	A->>Q: Enqueue job(dispatch_run_id)
	A-->>C: 202 Accepted + identifiers
	W->>Q: Dequeue job
	W->>D: Compute + persist artifacts (atomic)
	W-->>D: Mark terminal state (ready/failed)
	C->>A: GET /dispatch_runs/{id}
	A-->>C: queued/computing/failed/ready (+ result when ready)
```

## Context

MindFleet must support dispatch generation for up to 1000 shops with 5–15 staff per tenant while maintaining predictable API latency and low operational risk. The deterministic dispatch engine includes cadence filtering, demand selection, clustering, stop ordering, FIFO inventory allocation, confidence scoring, and artifact persistence. This workload is materially heavier than standard CRUD operations and can exceed safe synchronous request budgets if executed directly on the API thread. 
MindFleet Distributor OS

The platform architecture and cost model already assume that dispatch creation should not block the request-response cycle. The intended pattern is `POST /dispatch_runs` → enqueue job → background worker computes → persist result → frontend polls or refreshes. This is explicitly called out as a key principle for scalable infrastructure. 
Economic architecture

Without a formal ADR, the system risks:

- API timeouts during dispatch generation
- inconsistent partial state if compute fails mid-request
- request amplification under retries
- coupling of heavy routing/inventory work to user-facing latency
- inability to scale worker capacity independently from API capacity

## Decision

MindFleet will adopt an **asynchronous dispatch compute architecture**.

### Decision Details

1. **Dispatch creation is split into two phases**
    - API phase: validate request, enforce tenant/plan/policy gates, create dispatch job record, return accepted response
    - Worker phase: perform deterministic dispatch compute, persist artifacts, emit journal events, mark job terminal state
2. **`POST /dispatch_runs` must not execute full planning synchronously**
    - The endpoint creates a dispatch run in a pre-compute state and enqueues work
    - The request returns immediately with job/run identifiers
3. **Background workers are the only execution surface for heavy dispatch computation**
    - cadence filtering
    - demand materialization
    - clustering
    - route ordering
    - inventory allocation
    - artifact generation
    - confidence scoring
4. **API and worker concerns remain separated**
    - API layer owns auth, plan enforcement, input validation, idempotency, and request tracing
    - Worker layer owns deterministic compute execution and job retry behavior
5. **Dispatch compute must remain deterministic**
    - Same validated inputs must produce the same dispatch output
    - AI is not permitted inside dispatch compute loops
    - Worker execution is deterministic code only
6. **Artifact persistence must be atomic**
    - Successful compute commits dispatch artifacts and associated event journal records together
    - Failed compute must not leave partial assignments/stops/line-items visible as a completed plan
7. **Frontend must consume dispatch as an eventually available artifact**
    - UI should show queued / computing / failed / ready states
    - No UI assumption that dispatch exists immediately after request acceptance
8. **Retry semantics are job-level, not user-request-level**
    - Safe retries occur inside controlled worker execution
    - External client retries must not create duplicate active dispatches for the same tenant/date beyond defined idempotency rules

## Alternatives Considered

### 1. Fully synchronous API compute

Rejected.

This would simplify the control path initially but violates performance budgets and couples user-facing latency to the heaviest compute path. It also increases timeout risk and makes scale behavior unpredictable.

### 2. Hybrid synchronous for small tenants, async for large tenants

Rejected.

This creates two execution models, increases test surface, complicates incident diagnosis, and introduces inconsistent frontend behavior by tenant scale.

### 3. Client-triggered multi-step compute orchestration

Rejected.

This pushes workflow control to the frontend, weakens determinism, complicates retries, and increases the risk of duplicate or orphaned compute attempts.

### 4. AI-assisted dispatch generation in background workers

Rejected.

This violates deterministic-core governance and creates non-reproducible execution outcomes.

## Consequences

### Positive

- API latency remains stable under heavy dispatch workloads
- Worker capacity can scale independently from request-handling capacity
- Retries are controlled and observable
- Failure domains are clearer
- Deterministic compute remains isolated from user interaction latency
- Better fit for 1000-tenant scale and queue-based backpressure control

### Negative

- Additional infrastructure is required for queueing and worker orchestration
- Frontend must handle asynchronous state transitions
- Operational visibility into job lifecycle becomes mandatory
- More runbooks are required for backlog, stuck jobs, and retry storms

### Follow-on Requirements

- Job queue architecture spec
- Dispatch job status model
- Retry/backoff policy
- Queue observability
- Duplicate-dispatch protection
- Runbooks for worker backlog and compute failure