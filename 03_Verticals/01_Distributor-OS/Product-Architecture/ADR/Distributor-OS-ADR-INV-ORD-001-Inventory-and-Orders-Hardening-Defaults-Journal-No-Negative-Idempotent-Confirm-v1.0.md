---
title: Inventory & Orders Hardening Defaults (Journal + No-Negative + Idempotent Confirm)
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-INV-ORD-001-Inventory-and-Orders-Hardening-Defaults-Journal-No-Negative-Idempotent-Confirm-v1.0.md
tags: [distributor-os, adr, migrated-from-notion]
---
# Inventory & Orders Hardening Defaults (Journal + No-Negative + Idempotent Confirm)

ADR ID: ADR-INV-ORD-001
AI summary: Defaults for inventory and order processes must ensure stock correctness, auditability, and UI reliability. Key decisions include emitting event journal records for inventory mutations, disallowing negative inventory, making order confirmations idempotent, and implementing tenant-safe 404 responses for entity references. Positive outcomes include deterministic audits and safer retries, while trade-offs involve higher write volumes and the need for strict transaction boundaries.
Consequences: Positive: deterministic audit + replay; safer retries; fewer UI double-submit issues; stronger tenant isolation.
Trade-offs: higher write volume/storage for events; requires strict transaction boundaries (domain write + event append atomic).
Context: Before drafting Dispatch, we must lock defaults that preserve stock correctness, auditability, replay/reconciliation, and UI reliability—otherwise we risk negative stock, untraceable adjustments, and duplicate confirmations.
Created time: March 5, 2026 8:02 AM
Date: March 5, 2026
Decision Detail: 1) Inventory mutations (POST /inventory/batches, POST /inventory/movements) MUST emit Event Journal records and return event_id.
2) Default policy: disallow negative inventory; fail with 409 CONFLICT + STOCK_NEGATIVE_DISALLOWED including per-SKU deficits.
3) Order confirm is idempotent; repeat confirms return 200 with stable confirmed state (no duplicate events).
4) Tenant-safe 404 for entity references (shop_id, sku_id, etc.) to prevent enumeration/leakage.
Last edited by: Quintuple Technology
Last edited time: March 6, 2026 1:33 AM
Related Specs: Inventory Allocation & FIFO Ledger
Status: Accepted

<aside>
🧱

**ADR:** Inventory & Orders Hardening Defaults

Lock mutation safety + audit + replay + UI retry behavior before drafting Dispatch.

</aside>

---

## 🌍 Context

You’ve now drafted API contracts 6–11 (Inventory + Orders). Before we draft Dispatch, we need to lock a few **behavioral defaults** that directly affect:

- 🧮 **Transaction safety** (stock correctness)
- 🧾 **Auditability** (who changed what, when)
- 🔁 **Replay / reconciliation** (event-sourcing compatibility)
- 📶 **UI reliability** (double-submit, flaky networks)

If we don’t decide this now, you’ll accumulate irreversible data debt (negative stock, untraceable adjustments, duplicate confirmations).

---

## ✅ Decision

### 1) 🧾 Inventory mutations MUST emit Event Journal records

Applies to:

- `POST /inventory/batches`
- `POST /inventory/movements`

Rule:

- Every successful mutation returns `event_id`.
- The event payload includes: `tenant_id`, `actor_user_id`, `action`, `entity`, `entity_id`, `delta`, and `request_id` (if provided).

Why:

- Enables deterministic audit and replay.
- Allows reconciliation if stock mismatches appear later.

```mermaid
flowchart LR
	CMD["🧑‍💻 Mutation request"] --> TX["🧱 DB transaction"]
	TX --> W1["🗄️ Write domain rows"]
	TX --> W2["🧾 Append event_journal"]
	TX --> COMMIT["✅ Commit"]
	COMMIT --> OUT["↩️ 201/200 + event_id"]
```

---

### 2) ⛔ Default policy: Disallow negative inventory

Rule:

- Any batch/movement that would make `available_qty < 0` fails with:
    - `409 CONFLICT`
    - `error_code: STOCK_NEGATIVE_DISALLOWED`
    - include per-SKU deficit in error details.

Why:

- Negative inventory is a silent corruption amplifier: dispatch plans and invoices become inconsistent, and fixing becomes manual.

Exception (future, explicit):

- If you later decide to allow backorders/negative stock, it must be a **tenant-level config** with explicit UI warnings + reporting.

```mermaid
flowchart TB
	A["Compute new available_qty"] --> B{"available_qty < 0?"}
	B -- "Yes" --> OUT409["❌ 409 STOCK_NEGATIVE_DISALLOWED\n(per-SKU deficit)"]
	B -- "No" --> OK["✅ proceed + event_id"]
```

---

### 3) ✅ Order confirm is idempotent

Applies to:

- `POST /orders/:id/confirm`

Rule:

- If order is already `confirmed`, return `200 OK` with current confirmed state (same response shape).
- Confirmation emits an event exactly once; repeated calls return the original `event_id` (or a stable `confirmed_at`).

Why:

- Prevents duplicate state transitions on retry/double-click.
- Keeps UI safe under bad networks.

```mermaid
sequenceDiagram
	autonumber
	participant UI as 🧑‍💻 UI
	participant API as 🧾 Orders API
	participant DB as 🗄️ DB
	participant EJ as 🧾 Event Journal

	UI->>API: POST /orders/:id/confirm
	API->>DB: confirm if draft
	API->>EJ: append event (once)
	API-->>UI: 200 confirmed + event_id
	UI->>API: retry (timeout/double-click)
	API-->>UI: 200 confirmed (idempotent) + same event_id
```

---

### 4) 🛡️ Tenant-safe 404 on entity references

Applies to:

- `POST /orders` (shop_id)
- any inventory mutation that references `sku_id`

Rule:

- Cross-tenant or nonexistent references return:
    - `404 NOT_FOUND`
    - no indication whether resource exists in another tenant.

Why:

- Prevents cross-tenant enumeration and RLS leakage.

---

## 🔍 Alternatives considered

1. **No event journaling (audit via DB updated_at only)**
    - Rejected: insufficient for replay, debugging, compliance, rollback.
2. **Allow negative stock by default**
    - Rejected: creates operational chaos and reconciliation work.
3. **Confirm returns 409 if already confirmed**
    - Rejected: brittle UX; forces client complexity.

---

## 📈 Consequences

### ✅ Positive

- Deterministic mutation trail for Inventory/Orders.
- Safer retries and lower UI/ops friction.
- Clear failure semantics for client and support.

### ⚖️ Negative / trade-offs

- Slightly higher write volume (events table) and storage.
- Need a strict transaction boundary: domain write + event insert must commit atomically.

### 🧰 Implementation notes

- Use a single DB transaction for:
    - inventory update (ledger/aggregate)
    - event insert
- Consider optional `Idempotency-Key` later for mutation endpoints.

---

## 📊 Impact (illustrative)

```mermaid
pie title Classes of data debt avoided
	"duplicate confirmations" : 25
	"untraceable adjustments" : 35
	"negative stock" : 40
```

---

## 🧭 Next action

- [ ]  Add this ADR page to the ADR registry: `ADR-INV-ORD-001`.
- [ ]  Ensure the API contract pages include:
    - “Event journal: returns event_id”
    - “Negative stock: 409 STOCK_NEGATIVE_DISALLOWED”
    - “Confirm idempotent: 200 if already confirmed"