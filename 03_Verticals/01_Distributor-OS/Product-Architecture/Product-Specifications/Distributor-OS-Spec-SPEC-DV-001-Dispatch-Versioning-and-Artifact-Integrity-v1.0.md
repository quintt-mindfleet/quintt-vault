---
title: Dispatch Versioning & Artifact Integrity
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-DV-001-Dispatch-Versioning-and-Artifact-Integrity-v1.0.md
tags: [distributor-os, spec, migrated-from-notion]
---
# Dispatch Versioning & Artifact Integrity

AI summary: The specification outlines a dispatch versioning model ensuring that dispatch artifacts remain immutable once approved, with new versions created for any overrides. It details the lifecycle of dispatch runs, version creation, and the architecture of dispatch artifacts. Key features include auditability through event recording, security measures for tenant isolation, and performance goals for version creation. The document also addresses potential failure modes and suggests observability metrics and alerts for monitoring dispatch versioning processes.
Changelog: Version 1.0
Initial specification for Dispatch Versioning and Artifact Integrity.
Component: Event Journal (Append-only) (../../Architecture/System%20Components/Event%20Journal%20(Append-only)%2031976485bdd68079b989fab1605464aa.md), Routing Gateway & Worker Pool (../../Architecture/System%20Components/Routing%20Gateway%20&%20Worker%20Pool%2031976485bdd680a8b99ee9e7e62c7c2e.md), Dispatch Planning Engine (../../Architecture/System%20Components/Dispatch%20Planning%20Engine%2031976485bdd6809c950fda798cb2ffa1.md), Staff Execution Mobile (../../Architecture/System%20Components/Staff%20Execution%20Mobile%2031c76485bdd68041a778c81198c30c42.md)
Created time: March 5, 2026 6:18 AM
Doc ID: SPEC-DV-001
Last edited time: March 7, 2026 6:44 PM
Owner: Quintuple Technology
Reviewers: Quintuple Technology
Status: Approved
Type: Product Specification
Version: 1.0

<aside>
🔒

**Purpose:** Make dispatch execution deterministic by pinning every delivery artifact (routes, stops, allocations, routing cache) to an immutable, approved dispatch version.

**Core rule:** after **Approved**, artifacts are *append-only via new versions* — never mutate in-place.

</aside>

# 1. Intent 🎯

Define the **dispatch versioning model** that guarantees dispatch artifacts remain immutable once approved.

The system must ensure:

- dispatch plans cannot be modified after approval
- overrides create new versions instead of modifying existing data
- routing artifacts remain stable during delivery
- historical dispatch states remain reconstructable

This ensures **deterministic logistics execution and auditability**.

---

# 2. Scope ✅

This specification governs dispatch artifact lifecycle and version integrity.

Covered entities include:

| Artifact | Description |
| --- | --- |
| dispatch_run | dispatch execution instance |
| dispatch_routes | vehicle routes |
| dispatch_stops | ordered shop stops |
| dispatch_allocations | SKU allocations |
| dispatch_route_cache | routing results |

---

### Dispatch Lifecycle

Dispatch runs transition through the following states:

```mermaid
stateDiagram-v2
	[*] --> Planned
	Planned --> Approved: approve()
	Approved --> In_Progress: dispatch_start()
	In_Progress --> Completed: dispatch_complete()

	Approved --> Approved: override() / create new version
	In_Progress --> In_Progress: exception() / create new version (if policy allows)

	note right of Approved
	Immutability boundary:
	no updates to vN artifacts
	only vN+1 creation
	end note
```

Versioning rules apply when dispatch enters the **Approved state**.

---

### Version Creation

A dispatch is assigned a version number when generated.

Example:

```
dispatch_run_id = DR-1023
dispatch_version = 1
```

If an override occurs:

```
dispatch_version = 2
```

The original version remains immutable.

---

# 3. Non Goals 🚫

This specification does not define:

- routing algorithm logic
- inventory allocation rules
- dispatch clustering algorithms

Those are governed by the **Dispatch Planning Engine specification**.

---

# 4. Architecture 🏗️

### Dispatch Artifact Model

Each dispatch run maintains versioned artifacts.

```mermaid
erDiagram
	DISPATCH_RUN {
		uuid dispatch_run_id
		uuid tenant_id
		string status
		int active_version
	}

	DISPATCH_VERSION {
		uuid dispatch_run_id
		int dispatch_version
		string state
		timestamp created_at
		string created_reason
	}

	DISPATCH_ROUTE {
		uuid dispatch_run_id
		int dispatch_version
		uuid route_id
	}

	DISPATCH_STOP {
		uuid dispatch_run_id
		int dispatch_version
		uuid stop_id
		int stop_seq
	}

	DISPATCH_ALLOCATION {
		uuid dispatch_run_id
		int dispatch_version
		uuid allocation_id
	}

	ROUTE_CACHE {
		uuid dispatch_run_id
		int dispatch_version
		uuid cache_key
	}

	DISPATCH_RUN ||--o{ DISPATCH_VERSION : has
	DISPATCH_VERSION ||--o{ DISPATCH_ROUTE : materializes
	DISPATCH_VERSION ||--o{ DISPATCH_STOP : materializes
	DISPATCH_VERSION ||--o{ DISPATCH_ALLOCATION : materializes
	DISPATCH_VERSION ||--o{ ROUTE_CACHE : pins
```

Each artifact references the dispatch version.

---

### Version Pinning 📌

<aside>
🧷

**Invariant:** any artifact read during execution must include `(dispatch_run_id, dispatch_version)`.

This prevents “route drift” when caches or recomputation happen later.

</aside>

All routing artifacts must be bound to the dispatch version.

Example fields:

```
dispatch_run_id
dispatch_version
route_id
```

This prevents route instability during execution.

---

### Override Workflow

Overrides must not modify existing records.

Instead:

```
existing_version = immutable
new_version = generated
```

Override workflow:

```mermaid
sequenceDiagram
	autonumber
	participant OPS as Ops/User
	participant DPE as Dispatch Planning Engine
	participant DV as Dispatch Versioning
	participant RG as Routing Gateway
	participant EJ as Event Journal

	OPS->>DPE: request override (reason)
	DPE->>DV: createVersion(dispatch_run_id, reason)
	DV->>EJ: DispatchVersionCreated (vN+1)
	DPE->>RG: recompute routes for vN+1
	RG-->>DPE: routing artifacts (pinned to vN+1)
	DPE->>EJ: DispatchOverrideApplied
```

---

### Event Recording 🧾

<aside>
📓

**Auditability:** every version create/approve/override must emit an append-only event so historical state is reconstructable.

</aside>

Each version change must produce an event journal entry.

Example event:

```
DispatchVersionCreated
DispatchOverrideApplied
```

Events allow reconstruction of dispatch history.

---

# 5. Interfaces

### Create Dispatch Version

Internal service call:

```
POST /dispatch/version/create
```

Payload:

```
{
  "dispatch_run_id":"uuid",
  "reason":"manual_override"
}
```

---

### Retrieve Dispatch Version

```
GET /dispatch/{dispatch_run_id}/versions
```

Returns all versions of a dispatch.

---

### Retrieve Active Version

```
GET /dispatch/{dispatch_run_id}
```

Returns the latest approved version.

---

# 6. Failure Modes 🧯

### Version Collision

Condition:

Concurrent overrides create conflicting versions.

Mitigation:

Version creation must be transactionally serialized.

---

### Partial Version Generation

Condition:

New dispatch version generated but artifacts incomplete.

Mitigation:

Rollback version creation transaction.

---

### Artifact Mutation

Condition:

Attempt to modify an immutable artifact.

Mitigation:

Reject write operation.

---

# 7. Performance Budget ⚡

<aside>
📊

**Goal:** version creation is metadata + references; heavy work (routing/optimization) is handled asynchronously in routing infrastructure.

</aside>

Dispatch version creation must remain lightweight.

| Operation | Target |
| --- | --- |
| Version creation | < 100 ms |
| Artifact cloning | < 200 ms |
| Version lookup | < 50 ms |

Dispatch versioning must support:

```
10+ versions per dispatch
```

without performance degradation.

---

# 8. Security / RLS 🔐

<aside>
🧿

**Tenant isolation:** RLS must enforce `tenant_id` on all artifacts and version rows.

</aside>

Dispatch artifacts must include tenant context.

Required fields:

```
tenant_id
dispatch_run_id
dispatch_version
```

Row Level Security ensures tenants access only their dispatch records.

Admin users may access cross-tenant dispatch data for diagnostics.

---

# 9. Observability 🔭

<aside>
📈

**Dashboards (suggested):**

- Versions created/day + override rate
- Version creation failures
- Route recompute latency by version
- “Immutable write rejected” counts
</aside>

<aside>
🚨

**Alerts (suggested):**

- version creation failure spike
- collision/serialization failures
- unexpected mutation attempts
- override frequency anomaly
</aside>

### Metrics

Expose dispatch version metrics:

```
dispatch_versions_created
dispatch_override_events
dispatch_version_lookup_latency
```

---

### Logs

Dispatch version logs must include:

```
dispatch_run_id
dispatch_version
tenant_id
override_reason
timestamp
```

---

### Alerts

Alert triggers:

```
dispatch_override_frequency_spike
dispatch_version_creation_failure
```

---

# 10. Changelog

Version 1.0

Initial specification for Dispatch Versioning and Artifact Integrity.