---
title: Event Journal (Append-only)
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
  - "[[Distributor-OS-System-Architecture-v1.0]]"
  - "[[Distributor-OS-Master-KB-v1.0]]"
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-P1-EJ-001-Event-Journal-Append-only-v1.0.md
tags: [distributor-os, component, migrated-from-notion]
---
# Event Journal (Append-only)

AI summary: An append-only event journal ensures auditability and compliance by recording all critical system actions with immutable entries. It supports governance workflows, deterministic replay, and incident forensics while enforcing strict data integrity and security measures. Key features include standardized event schemas, correlation of actions, and observability metrics, with a focus on preventing silent mutations and ensuring traceability throughout the tenant lifecycle.
Component ID: P1-EJ-001
Created time: March 5, 2026 2:08 AM
Criticality: Tier 1 — Core Engine
Last edited time: March 7, 2026 6:01 PM
Layer: Database
Owner: Quintuple Technology
Risk Category: Compliance, Data Integrity, Observability, Security
Runbooks: Event Journal Lag, Payment Reconciliation Error
SLO: 99.99% event write success; p95 < 50ms per event append
Spec Registry: Inventory Allocation & FIFO Ledger, Override Governance System, Event Journal Architecture, AI Budgeting & Token Metering, AI Orchestration Control Plane, Dispatch Versioning & Artifact Integrity, Financial Documents & Payment Recording Model, Operational Journal UX Specification, AI Orchestration Control Plane

<aside>
📜

**Role:** Tenant-scoped, append-only **event journal** that provides auditability, deterministic replay, and compliance-ready exports for all critical actions.

</aside>

## 🎯 Intent

This component provides an **immutable, append-only audit and governance record** of all critical system actions across the tenant lifecycle.

It exists to:

- 🧭 Guarantee traceability for governance-first workflows
- 🔁 Provide deterministic replay and debugging capability
- 🧾 Support compliance-ready audit exports
- 🚫 Prevent silent mutations (every change produces a journal entry)
- 🕵️ Enable incident forensics and rollback reasoning

**This is part of MindFleet’s technical moat: verified outcomes via journaled operations.**

---

## 📦 Scope

### ✅ Responsibilities

- 🧾 Append-only storage of operational events (tenant-scoped)
- 🧬 Standardized event schema (`type`, `actor`, `entity`, `version`, `diff metadata`)
- 🧷 Correlate actions using `request_id` + causation chain (`causation_id` / `parent_event_id`)
- 🔎 Support audit export queries by tenant, date range, and entity
- 📈 Support event-driven observability (counts, anomalies, trend signals)
- 🔒 Enforce invariants: no update-in-place for event rows

### 🚫 Out of Scope

- 📣 Real-time pub/sub or streaming delivery (Kafka deferred)
- 🗄️ Business state storage (state remains in domain tables)
- 🤖 AI reasoning or embedding storage
- 🌍 Cross-tenant analytics (explicitly excluded Phase 1)

---

## 🏗️ Architecture

Events are written as part of the **same DB transaction as the domain mutation** whenever possible.

### 🔁 Write Path (Diagram)

```mermaid
sequenceDiagram
	autonumber
	participant C as Caller Service
	participant S as Domain Service
	participant DB as Postgres
	participant EJ as Event Journal Table

	C->>S: Command / mutation
	S->>DB: BEGIN
	S->>DB: Write domain rows
	S->>EJ: INSERT event_journal (append-only)
	S->>DB: COMMIT
	S-->>C: Response (request_id)
```

### 🧠 Core Logic (Write Rules)

1. Every mutation endpoint must append an event row, including:
    - tenant onboarding transitions
    - plan and trial changes
    - dispatch planned, approved, started, completed
    - overrides
    - delivery status changes
    - inventory movements
    - admin interventions
2. Event schema must carry:
    - `tenant_id`
    - `request_id`
    - `actor_user_id` (and role)
    - `entity_type` + `entity_id`
    - `event_type`
    - `dispatch_version` (when applicable)
    - `created_at`
    - `metadata` (JSONB, bounded and validated)
3. Immutability:
    - events are never updated or deleted
    - exception: rare legal purge flows are separate and explicit

### 🔗 Correlation Guarantees

- `request_id` is generated at gateway and propagated everywhere
- `causation_id` / `parent_event_id` link multi-step workflows (recommended)

---

## 🗃️ Data Model

### 🧾 Primary Table

- `event_journal` (primary)

Related:

- `admin_audit_log` (internal-only audit; can share schema patterns)

### 🧱 Indexing Strategy (Phase 1)

Recommended indexes for audit + forensics:

- `(tenant_id, created_at)`
- `(entity_type, entity_id, created_at)`
- `(event_type, created_at)`
- `(dispatch_run_id, dispatch_version)` (if present)

### 🧬 Suggested Event Shape (Reference)

```json
{
  "tenant_id": "...",
  "request_id": "...",
  "parent_event_id": "...",
  "actor_user_id": "...",
  "actor_role": "OWNER|ADMIN|STAFF|SYSTEM",
  "entity_type": "dispatch_run|tenant|inventory_batch|...",
  "entity_id": "...",
  "event_type": "DispatchPlanned|TenantReady|...",
  "version": 1,
  "diff": {"fields": ["..."]},
  "metadata": {"bounded": true},
  "created_at": "..."
}
```

---

## 🔌 Interfaces

Events are typically written via a shared library, not a public endpoint.

### 🧩 Optional Internal API (Admin-only)

- `GET /admin/tenants/:tenant_id/events?from=&to=&type=&entity=`

### 🧾 Examples of Stored Events

- `TenantRegistered`
- `PlanSelected`
- `TrialStarted`
- `TenantReady`
- `DispatchPlanned`
- `DispatchApproved`
- `DispatchOverridden`
- `RouteCacheGenerated`
- `DeliveryArrived`
- `DeliveryDelivered`
- `InventoryDebited`
- `InventoryCredited`
- `AdminSuspendedTenant`
- `AdminReactivatedTenant`

---

## 🚨 Failure Modes

- ❌ Event append fails during transaction (should fail the whole request)
- 🧱 Unbounded metadata JSON causing bloat
- 🔥 Hot partitions due to high write volume
- 🐢 Slow queries for audit export
- 🧷 RLS misconfiguration leaking tenant data
- 🕰️ Clock skew affecting perceived ordering

### 🧯 Mitigations

- schema-level metadata size limits + app validation
- strict indexing strategy (watch write amplification)
- partitioning by time if volume grows (later)
- RLS enforced and tested with a regression suite
- gateway-provided server time in responses for ordering consistency

---

## 📈 Observability

### 📊 Metrics

- `event_write_latency_ms`
- `event_write_failures`
- `events_per_tenant_per_day`
- `admin_actions_count`
- `override_count`
- `version_conflict_count`

### 🧾 Logs

- `EventAppended`
- `EventAppendFailed`
- `EventValidationFailed`

Each log includes:

- `tenant_id`
- `request_id`
- `actor_user_id`
- `event_type`
- `entity_type/entity_id`

### 📉 Audit Volume Snapshot (Template)

| Tenant | Events / day | Top event types | Anomalies |
| --- | --- | --- | --- |
| <tenant> | <fill> | <fill> | <fill> |

---

## 🔐 Security & Governance

### 🔒 Controls

- tenant isolation via `tenant_id` + RLS
- admin-only access to cross-tenant views (internal identity)
- append-only enforcement (no UPDATE/DELETE permissions for app role)
- all overrides and critical transitions must be journaled
- dispatch immutability and versioning validated using journal events

### ✅ Governance Checklist

- [ ]  App role has INSERT-only permission on `event_journal`
- [ ]  UPDATE/DELETE are blocked at DB level
- [ ]  RLS policies are tested with negative cases
- [ ]  `request_id` is propagated end-to-end
- [ ]  Events include version and diff metadata where relevant

---

## ⚙️ Scalability Considerations

- append-only writes are fast and predictable
- index carefully to avoid write amplification
- add time-based partitioning when sustained volume requires it
- keep metadata JSON bounded to prevent storage creep
- derive metrics from event streams rather than heavy joins in hot paths

---

## 🔗 Related Specifications

(Relation → Spec Registry)

---

## 🧰 Operational Runbooks

(Relation → Runbooks)

---

## 📝 Change History

- v1.0 Initial event schema + append-only rules
- v1.1 Added entity linking + dispatch_version correlation
- v1.2 Added admin audit parity + export optimizations