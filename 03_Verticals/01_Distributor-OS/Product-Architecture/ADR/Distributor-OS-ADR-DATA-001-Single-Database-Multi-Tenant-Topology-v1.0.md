---
title: Single Database Multi-Tenant Topology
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-DATA-001-Single-Database-Multi-Tenant-Topology-v1.0.md
tags: [distributor-os, adr, migrated-from-notion]
---
# Single Database Multi-Tenant Topology

ADR ID: ADR-DATA-001
AI summary: Choose single shared PostgreSQL with tenant_id + RLS for strong, governed tenant isolation—simpler operations and migrations than per-tenant DB/schema, with indexing discipline and rigorous RLS testing to avoid cross-tenant leakage.
Components: Event Journal (Append-only), Internal Admin Control Center, API Gateway & Plan Enforcement
Consequences: Positive: simpler operational management; consistent schema migrations; lower infra cost; predictable architecture; easier platform evolution.

Negative: strict tenant-boundary enforcement is mandatory; indexing discipline required; RLS mistakes can impact multiple tenants; future sharding may require migration planning.
Context: MindFleet is a governance-first operational system serving many distributors with strict tenant isolation. Operational modules (dispatch, inventory, invoices, payments, AI usage, staff execution) must preserve transactional integrity while scaling to hundreds/thousands of tenants.

The architecture blueprint specifies a single shared PostgreSQL database with tenant isolation enforced via tenant_id columns and PostgreSQL Row-Level Security (RLS). This supports simpler operations, shared infrastructure efficiency, and consistent schema governance.

A formal ADR is required to freeze the topology choice before scaling, since database-per-tenant or schema-per-tenant options introduce different cost, operational complexity, and scaling trade-offs. Without an explicit decision, the platform risks architectural drift or costly migration if teams assume different tenant boundaries.
Created time: March 7, 2026 5:12 PM
Date: March 7, 2026
Decision Detail: Adopt a single-database, multi-tenant topology on PostgreSQL with row-level tenant isolation. All tenant-scoped tables must include a non-null tenant_id. The API/service layer derives tenant identity from authentication and never accepts authoritative tenant_id from clients. PostgreSQL RLS is the final enforcement layer for reads/writes. Cross-tenant visibility is prohibited (tenant-safe not-found semantics). Performance is protected with composite indexes including tenant_id. Scaling uses horizontal read capacity (e.g., replicas) before introducing tenant sharding; tenant provisioning remains a logical operation (no per-tenant DB/schema creation).
Last edited by: Quintuple Technology
Last edited time: March 7, 2026 5:34 PM
Related Specs: Tenant Authentication & Authorization Model, Event Journal Architecture, API Gateway & Plan Enforcement, Internal Admin Control Center
Status: Accepted

<aside>
🗄️

**ADR-DATA-001 — Single Database Multi-Tenant Topology**

- Goal: scale to **hundreds/thousands of tenants** with strict isolation + transactional integrity
- Principle: **one shared Postgres** with `tenant_id` + **Row-Level Security (RLS)**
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

Use a **single PostgreSQL database**; enforce isolation with **`tenant_id` + RLS** (clients never set tenant_id).

</aside>

### Isolation model (service + DB)

```mermaid
graph LR
	Req["Request"] --> Auth["AuthN/AuthZ"]
	Auth --> Ctx["Tenant context\n(derived from identity)"]
	Ctx --> API["Service layer\n(validations + tenant-safe semantics)"]
	API --> DB["PostgreSQL\nRLS policies"]
	DB --> Tbl["All tenant tables\ninclude tenant_id"]
```

### Data access guardrail

```mermaid
sequenceDiagram
	participant C as Client
	participant S as Service
	participant P as Postgres (RLS)
	C->>S: Write request (no tenant_id)
	S->>S: Derive tenant_id from identity
	S->>P: SET app.tenant_id = ...
	S->>P: INSERT/UPDATE/SELECT
	P-->>S: Allowed rows only (RLS)
	S-->>C: Tenant-safe response
```

### Topology trade-offs (at-a-glance)

| Option | Operational complexity | Isolation | Migrations |
| --- | --- | --- | --- |
| Single DB + RLS | Low | High (policy-dependent) | Simple/consistent |
| Schema-per-tenant | Medium/High | High | Complex at scale |
| DB-per-tenant | High | Very high | Very complex at scale |

## Context

MindFleet is designed as a governance-first operational system serving many distributors with strict tenant isolation. Operational modules—dispatch, inventory, invoices, payments, AI usage, and staff execution—must maintain consistent transactional integrity while scaling to hundreds or thousands of tenants.

The architecture blueprint specifies that the system operates on a **single shared database** with tenant isolation enforced through `tenant_id` columns and PostgreSQL Row-Level Security (RLS). This approach supports simpler operational management, shared infrastructure efficiency, and consistent schema governance. 
Economic architecture

However, a formal ADR is required to freeze the topology choice before scaling the tenant base, because alternative architectures (database-per-tenant or schema-per-tenant) introduce different trade-offs in cost, operational complexity, and scaling behavior.

Without an explicit decision, the platform risks architectural drift or costly migration later if different teams introduce conflicting assumptions about tenant data boundaries.

## Decision

MindFleet will operate on a **single PostgreSQL database using row-level tenant isolation**.

### Decision Details

1. **All tenant-scoped tables must contain `tenant_id`**
    - `tenant_id` is required and non-null for operational tables.
    - This column forms the primary isolation boundary.
2. **Row-Level Security (RLS) is the final enforcement layer**
    - Policies ensure each request can only read/write rows belonging to its active tenant.
    - Tenant context is derived from authenticated identity and membership mapping.
3. **Service-level enforcement precedes database enforcement**
    - API layer derives tenant identity from authentication tokens.
    - Clients never supply authoritative `tenant_id` values for writes.
4. **Cross-tenant data visibility is prohibited**
    - Queries cannot aggregate or inspect another tenant’s operational state.
    - Cross-tenant access attempts return tenant-safe “not found” semantics.
5. **Indexes must include `tenant_id` where query patterns require**
    - Composite indexes (`tenant_id`, entity_key) maintain query performance at scale.
6. **Infrastructure scaling uses horizontal read capacity rather than tenant sharding initially**
    - Read replicas support scale before architectural sharding becomes necessary.
7. **Tenant provisioning is a logical operation**
    - New tenants are created through controlled provisioning flows.
    - No schema creation or database creation occurs per tenant.

## Alternatives Considered

### 1. Database-per-tenant

Rejected.

While offering strong isolation, it significantly increases operational complexity, deployment overhead, and cross-tenant analytics difficulty. It also complicates schema migrations across hundreds of tenants.

### 2. Schema-per-tenant

Rejected.

This provides logical separation but introduces migration complexity and resource fragmentation, particularly for connection pools and metadata management.

### 3. Hybrid model with large tenants isolated to separate databases

Rejected for Phase 1.

While potentially useful in later scaling stages, introducing it prematurely complicates operational consistency and migration processes.

## Consequences

### Positive

- Simpler operational management
- Consistent schema migrations
- Lower infrastructure cost
- Easier cross-tenant platform evolution
- Predictable application architecture

### Negative

- Strict enforcement of tenant boundaries is mandatory
- Query performance must be protected through proper indexing
- Operational mistakes in RLS policies could affect multiple tenants
- Future sharding strategy may require migration planning

### Follow-on Requirements

- Mandatory `tenant_id` column policy for tenant-scoped tables
- RLS policy validation tests
- Tenant provisioning and lifecycle management spec
- Query performance monitoring with tenant-indexed workloads
- Runbooks for RLS misconfiguration or tenant isolation incidents