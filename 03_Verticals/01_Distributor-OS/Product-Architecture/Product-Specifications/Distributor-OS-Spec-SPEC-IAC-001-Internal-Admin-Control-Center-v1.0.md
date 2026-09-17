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
  - "[[Distributor-OS-Master-KB-v1.0]]"
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-IAC-001-Internal-Admin-Control-Center-v1.0.md
tags: [distributor-os, spec, migrated-from-notion]
---
# Internal Admin Control Center

AI summary: The Internal Admin Control Center is a privileged interface for platform administrators to monitor and intervene in the MindFleet system, ensuring system integrity and operational continuity. It provides tenant-level diagnostics, operational inspection tools, and controlled intervention mechanisms while maintaining strict isolation from tenant interfaces. Key functionalities include tenant management, dispatch diagnostics, inventory diagnostics, AI usage monitoring, and operational overrides, all governed by strict access controls and audit logging to ensure security and accountability.
Changelog: Version 1.0
• Initial specification for the Internal Admin Control Center.
Component: Internal Admin Control Center (../../Architecture/System%20Components/Internal%20Admin%20Control%20Center%2031976485bdd6806e8030ca70b8dc90a0.md)
Created time: March 5, 2026 5:22 AM
Doc ID: SPEC-IAC-001
Last edited time: March 6, 2026 1:18 AM
Owner: Quintuple Technology
Reviewers: Quintuple Technology
Status: Approved
Type: Product Specification
Version: 1.0

<aside>
🧰

**Internal Admin Control Center (IAC)**

- **Who uses it:** platform administrators only
- **Why it exists:** system-wide visibility + controlled interventions across tenants
- **Non-negotiables:** strict isolation from tenant UI, least privilege, immutable audit trail
</aside>

| Doc ID | Version | Status | Component |
| --- | --- | --- | --- |
| SPEC-IAC-001 | 1.0 | Draft | P1-IAC-001 |

---

# 1. Intent 🎯

Define the **Internal Admin Control Center**, a privileged operational interface used by the platform operator to monitor, inspect, and intervene in the MindFleet system.

The control center provides:

- 🏢 tenant-level diagnostics
- 🔎 operational inspection tools
- 🌐 system-wide visibility
- 🛡️ controlled intervention mechanisms

The objective is to enable the platform operator to maintain **system integrity, operational continuity, and incident response capability** across all tenants.

This interface must remain **strictly isolated from tenant-facing interfaces** and accessible only to authorized platform administrators.

---

# 2. Scope 🧭

The Internal Admin Control Center provides operational capabilities across several domains.

```mermaid
mindmap
	root(("🧰 Internal Admin Control Center"))
		"🏢 Tenant Management"
		"🚚 Dispatch Diagnostics"
		"📦 Inventory Diagnostics"
		"🧠 AI Usage Monitoring"
		"🛡️ Operational Overrides"
		"📈 Observability"
```

---

### Tenant Management 🏢

View and manage tenant-level metadata.

Supported capabilities:

| Capability | Description | Risk Level |
| --- | --- | --- |
| 🔍 View tenants | List tenant accounts | Low |
| ⚙️ Inspect tenant configuration | Review tenant settings | Low |
| ⛔ Suspend tenant | Temporarily disable tenant access | High |
| ✅ Activate tenant | Restore tenant access | High |

---

### Dispatch Diagnostics 🚚

Inspect dispatch runs for troubleshooting.

Capabilities include:

- 🗺️ view dispatch plans
- 🔀 inspect route sequences
- 📦 inspect inventory allocations
- 🧾 inspect override history

---

### Inventory Diagnostics 📦

Inspect inventory state.

Capabilities:

- 🧺 view inventory batches
- 🚫 detect inventory shortages
- 🧾 review allocation events

---

### AI Usage Monitoring 🧠

Inspect AI usage across tenants.

Metrics include:

- 🔢 token usage
- 🧾 AI request counts
- 📊 model usage patterns

---

### Operational Overrides 🛡️

Enable platform administrators to perform limited operational interventions.

Examples:

| Operation | Purpose | Notes |
| --- | --- | --- |
| ♻️ reset dispatch run | Recover from planning failure | Must be audited |
| 🧯 disable AI service | Emergency shutdown | Requires elevated approval |
| 🚩 enable feature flag | Controlled rollout | Tenant-scoped where possible |

---

# 3. Non Goals 🚫

The Internal Admin Control Center is not intended for:

- tenant daily operations
- dispatch planning
- shop management
- inventory updates
- delivery operations

The interface exists strictly for **platform administration and operational governance**.

---

# 4. Architecture 🏗️

### Access Model 🔐

The control center is accessible only to **platform administrators**.

```mermaid
flowchart TD
	A["👤 Admin Login"] --> B["🔑 Admin Authentication"]
	B --> C["🛡️ Access Control Validation"]
	C --> D["🧰 Control Center Dashboard"]
```

Authentication must use the same identity service used by platform users, but access requires **admin privileges**.

---

### Isolation Layer 🧱

The control center must be logically separated from tenant interfaces.

```mermaid
flowchart LR
	UI["🧰 Admin UI"] --> API["🛡️ Admin API Layer"] --> SVC["⚙️ Backend Services"]
	API -->|"strict AuthZ"| SVC
```

Admin APIs must enforce strict authorization checks.

---

### Data Access Model 🧾

Admin tools may query system-wide data.

However, tenant data must always include:

```
tenant_id
```

This maintains traceability of data context.

---

### Read vs Write Operations 👓✍️

Admin operations categorized as:

| Type | Description | Examples |
| --- | --- | --- |
| 👓 Read | Diagnostics and monitoring | Inspect dispatch, view inventory, usage reports |
| ✍️ Write | Controlled intervention | Suspend tenant, disable AI service, reset dispatch |

Write operations must be carefully audited.

---

### Event Journal Integration 🧾

Administrative interventions must produce audit events.

Example events:

```
TenantSuspended
TenantActivated
DispatchReset
AIServiceDisabled
```

```mermaid
sequenceDiagram
	participant Admin as Platform Admin
	participant IAC as Admin Control Center
	participant Svc as Backend Service
	participant EJ as Event Journal

	Admin->>IAC: Perform admin action
	IAC->>Svc: Execute operation (AuthZ enforced)
	Svc->>EJ: Append audit event (immutable)
	EJ-->>Svc: Ack
	Svc-->>IAC: Result
	IAC-->>Admin: Confirmation + trace IDs
```

Events must be recorded in the **Event Journal**.

---

# 5. Interfaces 🔌

### Retrieve Tenant List 🏢

Endpoint:

```
GET /admin/tenants
```

Response example:

```
{
  "tenants": [
    {
      "tenant_id":"uuid",
      "organization_name":"ABC Distribution",
      "status":"active"
    }
  ]
}
```

---

### Suspend Tenant ⛔

Endpoint:

```
POST /admin/tenants/{tenant_id}/suspend
```

Response:

```
{
  "tenant_id":"uuid",
  "status":"suspended"
}
```

---

### Inspect Dispatch Run 🚚

Endpoint:

```
GET /admin/dispatch_runs/{dispatch_run_id}
```

Returns detailed dispatch plan data.

---

### AI Usage Report 🧠

Endpoint:

```
GET /admin/ai/usage
```

Returns aggregated AI usage metrics.

---

# 6. Failure Modes ⚠️

### Unauthorized Access 🚫

Condition:

Non-admin user attempts to access control center.

Response:

```
403 ADMIN_ACCESS_REQUIRED
```

---

### Tenant State Conflict 🔁

Condition:

Tenant already suspended.

Mitigation:

Return status without repeating operation.

---

### Intervention Failure ❌

Condition:

Admin intervention operation fails.

Example:

Dispatch reset fails due to active deliveries.

Mitigation:

Operation rejected and error logged.

---

### Event Logging Failure 🧾

Condition:

Admin action cannot be recorded in event journal.

Mitigation:

Operation rolled back.

Administrative actions must always be auditable.

---

# 7. Performance Budget ⚡

Administrative operations must remain responsive.

| Operation | Target |
| --- | --- |
| 🏢 Tenant list retrieval | < 300 ms |
| 🚚 Dispatch inspection | < 500 ms |
| 🧠 AI usage reporting | < 1 second |

---

# 8. Security / RLS 🔐

### Access Control

Access restricted to platform administrators.

Admin roles:

| Role | Permissions |
| --- | --- |
| 🛡️ Platform Admin | full control |
| 🧑‍🔧 Support Engineer | read-only diagnostics |

---

### Tenant Data Protection 🧾

Even though administrators can access multiple tenants, all data queries must maintain:

```
tenant_id visibility
```

This ensures traceability of data context.

---

### Sensitive Operations 🧯

Critical interventions must require elevated permissions.

Examples:

- disabling AI systems
- resetting dispatch runs
- suspending tenants

These actions may require **confirmation workflow**.

---

### Audit Logging 🧾

All administrative actions must generate event records.

Audit fields include:

```
admin_user_id
action_type
target_tenant
timestamp
result
```

These records must be immutable.

---

# 9. Observability 📈

### Metrics

Expose administrative operation metrics:

```
admin_operations_total
admin_failures
tenant_suspensions
dispatch_resets
```

Metrics labels:

```
admin_role
operation_type
```

---

### Logs 🪵

Administrative logs must capture:

```
admin_user_id
operation
target_resource
tenant_id
timestamp
result
```

---

### Alerts 🚨

Alert triggers:

```
high admin intervention rate
frequent tenant suspensions
admin operation failures
```

---

# 10. Changelog 🗓️

**Version 1.0**

- Initial specification for the Internal Admin Control Center.