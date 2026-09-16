---
title: Dispatch Lifecycle Governance (Versioning, Lock Gate, Optimistic Concurrency)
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-DISPATCH-001-Dispatch-Lifecycle-Governance-Versioning-Lock-Gate-Optimistic-Concurrency-v1.0.md
tags: [distributor-os, adr, migrated-from-notion]
---
# Dispatch Lifecycle Governance (Versioning, Lock Gate, Optimistic Concurrency)

ADR ID: ADR-DISPATCH-001
AI summary: Dispatch governance is established through versioning, a lock gate, and optimistic concurrency to ensure deterministic execution and a clear audit trail. Key rules include treating dispatch runs as versioned artifacts, enforcing immutability after locking, and requiring optimistic concurrency for state transitions. The implementation will involve storing canonical artifact hashes and emitting event journal entries for each transition. Positive outcomes include reduced support costs and improved execution clarity, while trade-offs involve increased storage needs and client complexity.
Components: Dispatch Planning Engine
Consequences: Positive: deterministic staff execution; clear audit trail; lower support cost (can always answer which plan executed). Trade-offs: more storage for versioned artifacts; clients must pin versions.
Implementation notes: store canonical artifact hash per (dispatch_run_id, version); emit event journal events for created/locked/overridden; archive only after retention window.
Context: Dispatch is the highest blast-radius surface bridging planning → execution and mutable ops → immutable audit. Prior routing failures (‘route jumping back’) indicate missing version pinning and immutable artifacts; governance must be codified before staff execution endpoints.
Created time: March 5, 2026 8:36 AM
Date: March 5, 2026
Decision Detail: 1) Dispatch run is a versioned artifact: dispatch_run_id, status (draft|locked|archived), version (starts at 1). Staff-visible artifacts are addressed as (dispatch_run_id, version).
2) Lock is a hard governance gate: POST /dispatch_runs/:id/approve transitions draft(version N) → locked(version N). After lock, assignments + stop ordering for version N are immutable; changes only via override → version N+1. Approve is idempotent.
3) Override always creates new version; never mutates locked versions. New version starts draft.
4) Optimistic concurrency mandatory: approve requires expected_version; override requires base_version; mismatch → 409 VERSION_MISMATCH.
5) Tenant-safe 404 everywhere; never 403 for cross-tenant ids.
Last edited by: Quintuple Technology
Last edited time: March 6, 2026 1:34 AM
Related Specs: Dispatch Planning Engine`
Status: Accepted

<aside>
🚦

**ADR:** Dispatch Lifecycle Governance

Versioning + lock gate + optimistic concurrency to prevent route drift and ensure auditability.

</aside>

---

## 🌍 Context

Dispatch is the **system’s single highest blast-radius surface** because it bridges:

- 🧭 planning → execution (staff routes)
- 🧾 mutable ops decisions → immutable audit requirements
- ✅ route correctness → customer trust

Earlier routing failures (“route jumping back”) are a symptom of missing **version pinning + immutable artifacts**. We must codify dispatch governance before staff execution endpoints.

---

## ✅ Decision

### 1) 🧬 Dispatch is a versioned artifact

Rules:

- A dispatch run has:
    - `dispatch_run_id`
    - `status` (`draft | locked | archived`)
    - `version` (int, starts at `1`)
- Every staff-visible artifact must be addressed as `(dispatch_run_id, version)`.

Why:

- Prevents “staff route changed mid-run”.
- Allows overrides without breaking active execution.

```mermaid
flowchart LR
	P["🧠 Planning (mutable)"] --> A["🧬 Artifact (run_id, version)"]
	A --> X["🚚 Execution (pinned)"]
```

---

### 2) 🔒 Lock is a hard governance gate (immutability boundary)

Rules:

- `POST /dispatch_runs/:id/approve` transitions:
    - `draft(version N)` → `locked(version N)`
- After lock:
    - assignments + stop ordering for version N are **immutable**
    - any changes must be via override → version `N+1`

Idempotency:

- Approve is idempotent:
    - if already locked at version N → return `200` with existing lock state.

Why:

- Determinism and auditability; avoids race conditions between planners and staff clients.

```mermaid
stateDiagram-v2
	[*] --> draft
	draft --> locked: approve(expected_version)
	locked --> draft: override(base_version)\n(new_version)
	locked --> archived: archive
```

---

### 3) 🧷 Override always creates a new version; never mutates locked versions

Rules:

- `POST /dispatch_runs/:id/override`:
    - requires `base_version`
    - creates `new_version = base_version + 1`
    - new version starts as `draft` (then can be approved/locked)
- Old versions remain readable forever (until archival policy).

Why:

- Guarantees historical integrity and supports post-mortems and reconciliation.

---

### 4) 🧠 Optimistic concurrency is mandatory for state transitions

Rules:

- `/approve` requires `expected_version`
- `/override` requires `base_version`
- Mismatches return `409 VERSION_MISMATCH`

Why:

- Eliminates “last writer wins” corruption when multiple managers act simultaneously.

```mermaid
flowchart TB
	REQ["Client request"] --> V{"version matches?"}
	V -- "no" --> OUT409["❌ 409 VERSION_MISMATCH"]
	V -- "yes" --> OK["✅ apply transition"]
```

---

### 5) 🛡️ Tenant-safe not-found and no leakage

Rules:

- All dispatch endpoints must return `404 NOT_FOUND` if resource not in tenant.
- Never return `403` for cross-tenant IDs.

Why:

- Prevents tenant enumeration and aligns with RLS hardening.

---

## 🔍 Alternatives considered

1. Single mutable dispatch (no versioning)
    - Rejected: causes route jumping and audit ambiguity.
2. Allow editing locked dispatch
    - Rejected: breaks determinism + compliance boundary.
3. Pessimistic locking instead of optimistic concurrency
    - Rejected: deadlock/perf risk; harder at scale.

---

## 📈 Consequences

### ✅ Positive

- Deterministic execution for staff.
- Clear audit trail for overrides.
- Lower support cost: always answer “which plan did staff execute?”

### ⚖️ Negative / trade-offs

- More storage (versioned assignments).
- More client complexity (must pass version pin).

### 🧰 Implementation notes (non-negotiable)

- Store a canonical dispatch artifact hash per `(dispatch_run_id, version)` (e.g., sha256 over normalized assignments + stops).
- All transitions emit events: `dispatch.created`, `dispatch.locked`, `dispatch.overridden`.
- Archive only after retention window; never delete without export.

```mermaid
flowchart LR
	ART["🧬 (run_id, version) artifact"] --> H["#️⃣ artifact_hash"]
	ART --> EJ["🧾 event_journal"]
	H --> AUD["🔍 audit + reconciliation"]
	EJ --> AUD
```

---

## 📊 Risk reduced (illustrative)

```mermaid
pie title Dispatch failure modes prevented
	"route jumping / drift" : 45
	"race conditions" : 30
	"audit ambiguity" : 25
```

---

## 🧭 Recommendation

Approve this ADR as **ADR-DISPATCH-001** before drafting staff execution endpoints.

## 🧱 Stronger alternative (optional)

Two-step gate:

- `POST /dispatch_runs/:id/approve` → manager approval record
- `POST /dispatch_runs/:id/publish` → actual lock/immutable publish

Cleaner separation, more workflow complexity.

---

## ✅ Next actions

- [ ]  Set ADR ID = `ADR-DISPATCH-001`.
- [ ]  Update Dispatch contract pages (12–17) to include:
    - `version` semantics
    - optimistic concurrency fields
    - lock/override idempotency rules