---
title: Staff Execution Correctness (Version-Pinned Writes, Self-Access, Artifact Integrity)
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-EXEC-001-Staff-Execution-Correctness-Version-Pinned-Writes-Self-Access-Artifact-Integrity-v1.0.md
tags: [distributor-os, adr, migrated-from-notion]
---
# Staff Execution Correctness (Version-Pinned Writes, Self-Access, Artifact Integrity)

ADR ID: ADR-EXEC-001
AI summary: Version-pinned writes ensure deterministic execution and prevent route jumping, with staff restricted to their assigned routes. Artifact integrity is maintained through hashing, enabling fast debugging. The system enforces strict status updates and idempotent writes, while cross-tenant access is limited to prevent privacy issues. Positive outcomes include reduced support burden and fewer reconciliations, though there are trade-offs in client complexity and additional storage needs.
Components: Dispatch Planning Engine
Consequences: Positive: deterministic execution under overrides; fast debugging via event_id + artifact_hash; lower support burden and reconciliations.
Trade-offs: client must include version in writes; extra compute/storage for hashing + events.
Hard requirements: atomic status update + event insert; tenant-scoped PoD object keys; prefer signed URLs.
Context: Staff Route Execution is where failures show up first: staff starts executing, planner overrides/recomputes, and updates accidentally apply to the wrong version—causing route jumping, mismatched delivery states, and reconciliation chaos at 50–100 tenants.
Created time: March 5, 2026 8:57 AM
Date: March 5, 2026
Decision Detail: 1) Version-pinned execution writes for status + proof: requests must include dispatch_run_id and version; server validates tuple (dispatch_run_id, version, dispatch_stop_id) belongs to caller assignment; else 409 VERSION_MISMATCH.
2) Staff self-access only: staff_id must match principal identity; updates restricted to assigned stops for that (dispatch_run_id, version). Manager/admin can read any staff route in tenant but should not write stop statuses.
3) Artifact integrity markers: route response includes artifact_hash + generated_at; client caches by (dispatch_run_id, version, artifact_hash).
4) Stop status governed state machine + idempotency: validate transitions; repeated identical writes return 200; each distinct transition emits event_id.
5) Tenant-safe 404 everywhere: cross-tenant/nonexistent ids return 404; never 403 for cross-tenant existence.
Last edited by: Quintuple Technology
Last edited time: March 6, 2026 1:33 AM
Related Specs: Dispatch Planning Engine`
Status: Accepted

<aside>
🧑‍🔧

**ADR:** Staff Execution Correctness

Version-pinned writes + self-access + artifact integrity to prevent route jumping and reconciliation chaos.

</aside>

---

## 🌍 Context

We’ve drafted Staff Route Execution contracts 18–20. This layer is where real-world failures show up first:

- 👷 staff sees a route, starts executing
- 🧑‍💼 planner overrides or system recomputes
- 🧨 staff updates apply to the wrong plan/version
- 🔁 “route jumping back” + mismatched delivery states + reconciliation chaos

At 50–100 tenants, this becomes a **daily** support load if we don’t harden now.

---

## ✅ Decision

### 1) 📌 All execution writes are version-pinned

Applies to:

- `POST /deliveries/:dispatch_stop_id/status`
- `POST /deliveries/:dispatch_stop_id/proof`

Rules:

- Request must include: `dispatch_run_id`, `version`
- Server verifies tuple `(dispatch_run_id, version, dispatch_stop_id)` is valid and belongs to caller’s assignment.
- If stop is not part of that version → `409 VERSION_MISMATCH`.

Why:

- Eliminates “write to latest” ambiguity.
- Prevents wrong-stop mutation when dispatch is overridden.

```mermaid
flowchart LR
	REQ["📱 Staff write"] --> PIN["📌 run_id + version"]
	PIN --> V{"tuple valid?"}
	V -- "no" --> OUT409["❌ 409 VERSION_MISMATCH"]
	V -- "yes" --> OK["✅ apply update + event"]
```

---

### 2) 🔐 Staff can read/write only their own assignment

Applies to:

- `GET /dispatch_runs/:id/staff/:staff_id/route`
- status/proof writes

Rules:

- For `role=staff`:
    - `staff_id` must match the principal’s mapped staff identity.
    - Status/proof updates restricted to stops assigned to that staff for that `(dispatch_run_id, version)`.
- For `role=manager|admin`:
    - can read any staff route in tenant
    - should not typically write stop statuses; operational changes should go through override/versioning.

Why:

- Prevents accidental cross-assignment mutations.
- Supports least privilege.

```mermaid
flowchart TB
	STAFF["👷 staff"] -->|"self only"| OK1["✅ allowed"]
	STAFF -->|"other staff"| DENY["❌ 403 FORBIDDEN"]
	X["🏴 cross-tenant"] --> NF["❌ 404 NOT_FOUND"]
```

---

### 3) #️⃣ Route artifacts have integrity markers (hash)

Applies to:

- `GET /dispatch_runs/:id/staff/:staff_id/route`

Rules:

- Response includes: `artifact_hash`, `generated_at`
- Client caches by `(dispatch_run_id, version, artifact_hash)`
- Server uses same hash for cache validation + debugging (“which artifact did staff execute?”)

Why:

- Detects silent recomputation bugs.
- Enables deterministic debugging + audit correlation.

```mermaid
flowchart LR
	ART["🧬 route artifact"] --> H["sha256 artifact_hash"]
	H --> CACHE["📦 client cache key"]
	H --> AUD["🔍 audit/debug"]
```

---

### 4) 🔁 Stop status is a governed state machine + idempotent writes

Applies to:

- `POST /deliveries/:dispatch_stop_id/status`

Rules:

- Valid transitions (example):
    - `pending -> in_progress -> delivered`
    - `pending -> skipped | failed`
    - `in_progress -> delivered | partial | failed`
    - terminal: `delivered | partial | skipped | failed`
- Writes are idempotent:
    - same `(dispatch_stop_id, version, status, delivered_at, reason)` returns 200
- Every successful transition emits an Event Journal entry (`event_id`), ideally once per distinct transition.

Why:

- Eliminates duplicates from retries/double taps.
- Keeps metrics consistent.

```mermaid
stateDiagram-v2
	[*] --> pending
	pending --> in_progress
	pending --> skipped
	pending --> failed
	in_progress --> delivered
	in_progress --> partial
	in_progress --> failed
	delivered --> [*]
	partial --> [*]
	skipped --> [*]
	failed --> [*]
```

---

### 5) 🛡️ Tenant-safe 404 is mandatory

Applies to all three endpoints.

Rules:

- Cross-tenant or nonexistent IDs return `404 NOT_FOUND`.
- Do not return `403` for cross-tenant existence differences.

Why:

- Prevents RLS leakage and enumeration.

---

## 🔍 Alternatives considered

1. Implicit “latest version” writes
    - Rejected: guarantees wrong-version writes under overrides.
2. Allow staff to fetch any staff route
    - Rejected: privilege escalation and privacy leakage.
3. No artifact hash
    - Rejected: cannot prove which route was executed; debugging becomes guesswork.

---

## 📈 Consequences

### ✅ Positive

- Deterministic execution even with frequent overrides.
- Debugging is fast: trace `event_id` + `artifact_hash` to a specific run/version.
- Lower support burden and fewer reconciliations.

### ⚖️ Negative / trade-offs

- Slight client complexity: staff app must include version in every write.
- Slight extra compute/storage: hashing + events.

### 🧰 Implementation notes (hard requirements)

- Status update and event insert must be atomic (single DB transaction).
- Proof upload must store tenant-scoped object keys:
    - `tenant_id/dispatch_run_id/version/dispatch_stop_id/proof_id`
- Prefer signed URLs for proof access.

---

## 📊 Failure classes prevented (illustrative)

```mermaid
pie title Execution failures prevented
	"wrong-version writes" : 40
	"cross-assignment updates" : 25
	"retry duplicates" : 20
	"silent recompute bugs" : 15
```

---

## 🧭 Recommendation

Approve as **ADR-EXEC-001**. Minimum bar for multi-tenant correctness in the execution loop.

## 🧱 Stronger alternative (optional)

Add `Idempotency-Key` header enforcement for staff writes, stored per `(tenant_id, principal_id)` for a retention window.

---

## ✅ Next actions

- [ ]  Set ADR ID = `ADR-EXEC-001`.
- [ ]  Ensure API contract pages 18–20 explicitly include:
    - version required on writes
    - staff self-access enforced
    - state transition rules for statuses