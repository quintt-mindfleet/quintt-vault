---
title: Internal Admin Control Center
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-P1-IAC-001-Internal-Admin-Control-Center-v1.0.md
tags: [distributor-os, component, migrated-from-notion]
---
# Internal Admin Control Center

AI summary: The Internal Admin Control Center is an operational cockpit for managing tenant lifecycle, governance actions, and incident support within the MindFleet platform. It provides visibility and control over tenant onboarding, operational readiness, and usage monitoring, while enforcing strict RBAC and maintaining audit trails. Key responsibilities include managing tenant states and inspecting usage counters, with a focus on security and compliance through detailed logging and governance checks.
Component ID: P1-IAC-001
Created time: March 5, 2026 2:09 AM
Criticality: Tier 2 — Platform
Last edited time: March 7, 2026 6:03 PM
Layer: Backend
Owner: Quintuple Technology
Risk Category: Governance, Operational Risk, Security
Runbooks: Payment Reconciliation Error, Tenant Isolation Incident Response, Cross-Repository Deployment Coordination
SLO: 99.9% admin operation availability; p95 < 200ms for tenant queries
Spec Registry: Override Governance System, Internal Admin Control Center, Event Journal Architecture, Repository Governance & Delivery Model

<aside>
🛠️

**Role:** Internal-only operational cockpit for MindFleet. Enables **tenant lifecycle control, governance actions, and incident support** with strict RBAC and full audit trails.

</aside>

## 🎯 Intent

This component provides **internal operational visibility and control** over the MindFleet platform during pilot and production operations.

It exists to:

- 👀 Monitor tenant onboarding and operational readiness
- 🧾 Manage plan states and trial lifecycle
- 🛑 Enforce governance actions (suspend, reactivate, reset counters)
- 📈 Inspect usage counters and operational anomalies
- 🧯 Support incident response and tenant support investigations

**Access:** restricted to internal administrative users only. It operates outside tenant-facing interfaces.

---

## 📦 Scope

### ✅ Responsibilities

- 🧑‍⚖️ Tenant lifecycle management (activate, suspend, reactivate)
- 🧭 View onboarding progress and readiness state
- 📊 Inspect tenant usage counters (shops, staff, vehicles, dispatch runs, AI tokens)
- 🚚 View dispatch lifecycle state and operational telemetry
- 📜 Inspect Event Journal for tenant audit trails
- 🧵 Monitor routing worker health and queue backlog
- 🧰 Perform manual administrative interventions when necessary
- 🧾 Record every administrative action into audit logs

### 🚫 Out of Scope

- ✍️ Direct editing of tenant business data (shops, inventory, dispatch stops)
- 🗺️ Routing computation or dispatch planning
- 🤖 AI inference or command center interactions
- 💳 Billing provider integrations (handled by billing subsystem)

---

## 🏗️ Architecture

The Admin Control Center is implemented as an **internal-only service and UI**, isolated from tenant-facing applications.

All admin operations are executed via **privileged backend APIs** with strict authorization.

### 🔁 Admin Action Flow (Diagram)

```mermaid
sequenceDiagram
	autonumber
	participant A as Admin
	participant UI as Admin UI
	participant S as Admin API Service
	participant Auth as Internal IdP
	participant DB as Core DB
	participant EJ as Event Journal
	participant AL as Admin Audit Log

	A->>UI: Select tenant + action
	UI->>Auth: Authenticate / get token
	Auth-->>UI: Admin token
	UI->>S: Request (tenant_id, action)
	S->>S: RBAC + scope validation
	S->>DB: Execute controlled operation
	S->>AL: Append admin_audit_log
	S->>EJ: Append event_journal (if state changed)
	S-->>UI: Result + request_id
	UI-->>A: Render outcome
```

### 🧠 Core Logic

**Administrative workflow:**

1. Admin authenticates via internal identity provider
2. Admin requests tenant view or operational action
3. System validates admin role and scope
4. Operation executed via controlled service layer
5. Action logged to `admin_audit_log`
6. Event written to Event Journal (if operational state changed)

<aside>
🧷

**Safety principles**

- Read-only by default
- Writes require elevated privileges and explicit confirmation
- No direct DB mutations outside service APIs
</aside>

---

## 🗃️ Data Dependencies

Core tables:

- `tenants`
- `tenant_plan_state`
- `onboarding_progress`
- `usage_counters`
- `dispatch_runs`
- `event_journal`
- `admin_audit_log`

Telemetry sources:

- `routing_jobs`
- `dispatch_route_cache`

---

## ⬆️ Upstream Inputs

- Internal admin users
- Platform monitoring alerts
- Operational support requests

## ⬇️ Downstream Outputs

- Administrative actions applied to system services
- Event Journal entries for governance traceability
- Admin audit log records for compliance

---

## 🔌 Interfaces

### 🧩 Internal APIs

- `GET /admin/tenants`
- `GET /admin/tenants/:tenant_id`
- `GET /admin/tenants/:tenant_id/events`
- `GET /admin/tenants/:tenant_id/usage`
- `POST /admin/tenants/:tenant_id/suspend`
- `POST /admin/tenants/:tenant_id/reactivate`
- `GET /admin/system/routing/queue`
- `GET /admin/system/dispatch/metrics`

All endpoints require privileged admin authentication.

### 📣 Events Emitted

- `AdminTenantSuspended`
- `AdminTenantReactivated`
- `AdminUsageReset`
- `AdminAccessGranted`

---

## 🚨 Failure Modes

- 🔒 Unauthorized admin access attempt
- ⚠️ Accidental suspension of an active tenant
- 🧾 Audit log write failure during admin action
- 📉 System metrics unavailable due to telemetry failure
- 🧩 Inconsistent tenant state due to partial admin operation

### 🧯 Mitigations

- strict RBAC and scoped permissions
- confirmation prompts for destructive actions
- transactional updates for tenant state changes
- mandatory audit logging for all admin actions

---

## 📈 Observability

### 📊 Metrics

- `admin_operations_total`
- `tenant_suspensions_count`
- `admin_failed_authorizations`
- `admin_audit_log_write_latency`
- `admin_tenant_lookup_latency`

### 🧾 Logs

- `AdminAccessGranted`
- `AdminTenantSuspended`
- `AdminTenantReactivated`
- `AdminAuditLogged`

Each log includes:

- `admin_user_id`
- `tenant_id` (if applicable)
- `action_type`
- `request_id`
- `timestamp`

### 📉 Ops Snapshot (Template)

| Signal | Target | Observed | Notes |
| --- | --- | --- | --- |
| Tenant query p95 | < 200ms | <fill> | <fill> |
| Admin op availability | 99.9% | <fill> | <fill> |
| Failed authorizations / day | <fill> | <fill> | <fill> |

---

## 🔐 Security & Governance

- internal-only authentication via privileged admin identity
- strict RBAC roles for administrative functions
- admin actions recorded in `admin_audit_log`
- sensitive tenant data masked in admin dashboards
- admin actions produce corresponding Event Journal entries

### ✅ Governance Checklist

- [ ]  RBAC is enforced for every endpoint
- [ ]  Destructive actions require explicit confirmation
- [ ]  Every action is logged to `admin_audit_log`
- [ ]  State-changing actions append to Event Journal
- [ ]  Sensitive fields are masked by default

---

## ⚙️ Scalability Considerations

- admin services run at significantly lower traffic than tenant APIs
- queries indexed by `tenant_id` for fast lookup
- event journal queries paginated to avoid heavy scans
- dashboards read from aggregated metrics rather than raw tables

---

## 🔗 Related Specifications

(Relation → Spec Registry)

---

## 🧰 Operational Runbooks

(Relation → Runbooks)

---

## 📝 Change History

- v1.0 Initial admin visibility and tenant control features
- v1.1 Added event journal inspection capabilities
- v1.2 Added system telemetry monitoring dashboards