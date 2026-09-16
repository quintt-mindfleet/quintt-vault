---
title: Shop Update Semantics & Tenant-Safe Not-Found Behavior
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-API-001-Shop-Update-Semantics-and-Tenant-Safe-Not-Found-Behavior-v1.0.md
tags: [distributor-os, adr, migrated-from-notion]
---
# Shop Update Semantics & Tenant-Safe Not-Found Behavior

ADR ID: ADR-API-001
AI summary: The API design prevents accidental data loss during PATCH requests by enforcing strict partial updates and rejecting null values. It also mitigates tenant existence leakage by returning a 404 NOT_FOUND for cross-tenant access instead of a 403. Server-side tenant assignment is established during shop creation, ignoring client-provided tenant IDs. The implementation includes validation rules and a test plan to ensure these behaviors are upheld.
Components: API Gateway & Plan Enforcement
Consequences: Positive: prevents silent shop corruption; reduces RLS leakage and enumeration risk; stabilizes contracts for test harness/SDK.
Trade-offs: explicit clear semantics required for clearing; cross-tenant indistinguishable from missing (intended).
Context: Prevent accidental data loss via PATCH + prevent tenant existence leakage on /shops/:id at 50–100 tenant scale.
Created time: March 4, 2026 10:00 PM
Date: March 5, 2026
Decision Detail: 1) PATCH /shops/:id is strict partial update (no implicit nulling; reject nulls with 400 VALIDATION_ERROR; optional future clear_fields).
2) Cross-tenant shop id access returns 404 NOT_FOUND with identical envelope (no 403).
3) Server-side tenant assignment on create (POST /shops); ignore tenant_id in client payload.
Last edited by: Quintuple Technology
Last edited time: March 6, 2026 1:33 AM
Related Specs: Tenant Authentication & Authorization Model, Untitled (https://app.notion.com/p/31976485bdd68033bcecf45b8f2403fb?pvs=21)
Status: Accepted

<aside>
🧱

**ADR:** Shop Update Semantics & Tenant-Safe Not-Found Behavior

Hardens Phase-1 API contracts against two high-probability multi-tenant failure classes.

</aside>

---

## 🌍 Context

We’re drafting Phase-1 API Contracts and need to prevent two high-probability failure classes at 50–100 tenant scale:

1. **🧨 Accidental data loss via PATCH**
    
    If the frontend sends partial payloads inconsistently (common during UI iteration), a “replace-like PATCH” or permissive nulling can wipe fields (address/geo/phone) and cause downstream routing/dispatch instability.
    
2. **🕵️ Tenant existence leakage via `GET/PATCH /shops/:id`**
    
    If the API returns `403` for cross-tenant IDs (or returns different timing/shape), clients can probe and infer whether a resource exists in another tenant. This is an RLS leakage pattern.
    

Both are cheap to prevent now; expensive to fix after onboarding.

---

## ✅ Decision

### 1) 🧩 PATCH is strict partial update (no implicit nulling)

- `/shops/:id` only updates fields explicitly present in the request body.
- Fields are not cleared unless the API supports explicit “clear” semantics.
- Default behavior: reject `null` values for mutable scalar fields (`name`, `phone`, `address`, `lat`, `lng`, `status`) with `400 VALIDATION_ERROR`.

**Optional future extension (explicit clear):**

- Introduce a dedicated field: `{"clear_fields": ["phone", "address"]}`
- Or dedicated endpoints (e.g., `DELETE /shops/:id/phone`) if you prefer more explicit UX.

### 2) 🛡️ Cross-tenant access returns 404 NOT_FOUND

For `/shops/:id`:

- If the shop exists but belongs to another tenant, the API returns `404 NOT_FOUND` (not `403`).
- Same error envelope as true not-found.
- Same response time budget as much as practical (avoid timing side-channel).

### 3) 🏷️ Server-side tenant assignment on create

For `POST /shops`:

- `tenant_id` is never accepted from client input.
- `tenant_id` is set from auth token claim only.

---

## 🔍 Alternatives considered

1. **Replace-like PATCH** (treat PATCH as a full update)
    - Rejected: high risk of accidental erasure; frontend will break invariants.
2. **Allow nulling fields as “clear”**
    - Rejected: ambiguous intent; increases accidental wipes.
    - If we want clearing, add explicit clear semantics.
3. **Return 403 for cross-tenant ID**
    - Rejected: leaks resource existence across tenants; encourages probing.

---

## 📈 Consequences

### ✅ Positive

- Prevents silent shop data corruption from UI regression.
- Reduces RLS leakage risk and cross-tenant enumeration.
- Makes contracts predictable for test harness + future SDK generation.

### ⚖️ Negative / trade-offs

- Slightly more work for clients to clear fields (requires explicit mechanism).
- Some debugging becomes less direct because cross-tenant becomes indistinguishable from not-found (intended).

### 🧰 Implementation notes

- Validation rule: PATCH must include ≥ 1 mutable field (else `400 VALIDATION_ERROR`).
- Uniqueness constraints (e.g., phone per tenant) should return `409 CONFLICT`.
- DB layer should enforce RLS; service layer also adds `tenant_id` predicates for belt-and-suspenders.

---

## 🧪 Test plan (contract harness)

```mermaid
flowchart TB
	T1["🧩 PATCH partial update\n(no wiping)"] --> OUT1["✅ stored fields preserved"]
	T2["🛡️ Cross-tenant :id"] --> OUT2["✅ 404 + identical envelope"]
```

```mermaid
pie title Failure classes mitigated (Phase-1)
	"PATCH accidental wipes" : 50
	"cross-tenant existence leak" : 50
```

---

## 🧭 Next actions

- [ ]  Update API contract pages:
    - `PATCH /shops/:id` → add “null rejected / clear_fields optional future”
    - `GET /shops/:id` (when we draft it) → explicitly state “cross-tenant returns 404”
- [ ]  In the contract test harness, add 2 tests:
    - PATCH with missing fields does not wipe stored values
    - Cross-tenant shop id returns 404 with identical error envelope