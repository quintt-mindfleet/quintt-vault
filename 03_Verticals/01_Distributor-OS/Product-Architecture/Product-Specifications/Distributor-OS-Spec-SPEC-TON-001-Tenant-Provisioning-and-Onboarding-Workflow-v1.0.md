---
title: Tenant Provisioning & Onboarding Workflow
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-TON-001-Tenant-Provisioning-and-Onboarding-Workflow-v1.0.md
tags: [distributor-os, spec, migrated-from-notion]
---
# Tenant Provisioning & Onboarding Workflow

AI summary: The tenant provisioning and onboarding workflow outlines the process for creating and initializing a new tenant environment within the MindFleet platform. Key steps include provisioning a tenant record, creating an admin user, initializing default configurations, assigning feature flags, and seeding operational data. The workflow emphasizes automation, repeatability, and idempotency to ensure consistent tenant initialization. It also details the lifecycle states of a tenant, performance targets for provisioning operations, and security measures for tenant isolation and admin account security.
Changelog: Version 1.0
• Initial tenant provisioning and onboarding specification for Phase-1 architecture.
Component: Tenant Onboarding Service (../../Architecture/System%20Components/Tenant%20Onboarding%20Service%2031976485bdd680f591b1e35d1235b570.md)
Created time: March 5, 2026 4:32 AM
Doc ID: SPEC-TON-001
Last edited time: March 6, 2026 1:17 AM
Owner: Quintuple Technology
Reviewers: Quintuple Technology
Status: Approved
Type: Product Specification
Version: 1.0

<aside>
🏢

**Tenant Onboarding Service (TON)**

Creates a new tenant and bootstraps a deterministic, idempotent baseline environment: admin user, default config, seed data, feature flags, and plan limits.

</aside>

# 🎯 1. Intent

Define the **tenant provisioning and onboarding workflow** responsible for creating and initializing a new tenant environment within the MindFleet platform.

The system must:

- 🏢 provision a tenant record
- 👤 create the initial administrator account
- ⚙️ initialize default configuration
- 🌱 seed baseline operational data
- 🧪 enable feature flags and 📦 subscription plan limits

The objective is to ensure **consistent and deterministic tenant initialization** so that every new tenant starts with a correctly configured environment.

Provisioning must be **automated, repeatable, and idempotent**, ensuring that partial failures can be safely retried.

---

# 🧭 2. Scope

This specification covers the entire lifecycle of **tenant creation and initial onboarding**.

Included:

### 🏢 Tenant Creation

Creation of a tenant entity representing an organization using MindFleet.

Tenant attributes include:

- tenant_id
- organization_name
- subscription_plan
- status
- creation_timestamp

---

### 👤 Admin User Creation

Provision the initial administrator account for the tenant.

The admin user receives:

- 🛡️ full administrative privileges
- ⚙️ tenant configuration permissions
- 👥 user management permissions

---

### ⚙️ Default Configuration Initialization

Seed default configuration values required for operation.

Examples:

- dispatch configuration
- inventory policies
- routing parameters
- AI usage limits
- operational thresholds

---

### 🧪 Feature Flag Assignment

Enable or disable platform features based on:

- subscription plan
- rollout configuration
- experimental features

---

### 🌱 Operational Data Seeding

Initialize baseline data required for the platform to operate.

Examples:

- default user roles
- default dispatch templates
- audit logging configuration

---

### ✅ Tenant Activation

Tenant must transition through lifecycle states:

| State | Description | Exit criteria |
| --- | --- | --- |
| Pending | Tenant record created | Tenant row committed |
| Provisioning | System initializing environment | All onboarding steps successful |
| Active | Tenant ready for use | Health checks + admin can login |
| Suspended | Access temporarily disabled | Manual or policy action |

---

# 🚫 3. Non Goals

This specification does not include:

- billing system integration
- payment processing
- contract management
- enterprise SSO configuration
- tenant data migration

These capabilities may be implemented in later phases.

Tenant provisioning focuses strictly on **initial platform environment creation**.

---

# 🏗️ 4. Architecture

### 🧩 High-level components

```mermaid
flowchart LR
	REQ["📝 Create tenant request"] --> API["🌐 Public API\nPOST /tenants"]
	API --> TON["🏢 Tenant Onboarding Service\n(workflow orchestrator)"]

	TON --> DB[("🗄️ Core DB\ntenants, users, config")]
	TON --> FF["🧪 Feature Flag Service"]
	TON --> LIM["📦 Plan Limits Service"]
	TON --> SEED["🌱 Seeders\nroles + templates + audit"]

	TON --- OBS["📡 Observability\nmetrics + logs + traces"]
```

### 🔁 Tenant provisioning flow

Tenant creation request:

```
POST /tenants
```

```mermaid
sequenceDiagram
	autonumber
	participant Client as 🧑‍💼 Onboarding Client
	participant API as 🌐 API
	participant TON as 🏢 Tenant Onboarding Service
	participant DB as 🗄️ Core DB
	participant FF as 🧪 Feature Flags
	participant LIM as 📦 Plan Limits
	participant SEED as 🌱 Seeders

	Client->>API: POST /tenants (org, admin, plan)
	API->>TON: CreateTenantRequested

	TON->>DB: Create tenant record
	DB-->>TON: tenant_id

	TON->>DB: Create admin user + role binding
	TON->>DB: Seed default config
	TON->>FF: Assign feature flags
	TON->>LIM: Apply plan limits
	TON->>SEED: Seed baseline operational data

	TON->>DB: Mark tenant status = Active
	TON-->>API: Provisioning result
	API-->>Client: 202 Accepted (status=provisioning)
```

<aside>
🧠

**Rule of thumb:** onboarding steps should be *deterministic* and *re-runnable*. Every step must be safe to retry.

</aside>

---

### ♻️ Idempotent provisioning model

Provisioning steps must support retries.

Each step must check whether the operation was already completed.

Example:

```
if tenant_config_exists:
    skip
else:
    create_config
```

This prevents duplicate initialization.

---

### 🗃️ Data model overview

Key entities involved:

| Entity | Purpose | Notes |
| --- | --- | --- |
| tenants | Organization record | Source of truth for status + plan |
| users | Tenant users | Admin user created first |
| tenant_config | Operational configuration | Defaults + overrides |
| feature_flags | Feature enablement | Plan + rollout driven |
| audit_log | Provisioning events | Immutable event journal |

---

### 🧾 Provisioning transaction model

Provisioning operations should execute within **controlled transactional boundaries**.

Critical operations must be atomic:

- tenant creation
- admin user creation
- role assignment

Non-critical operations may execute asynchronously.

---

### 🆔 Tenant identifier

Every tenant receives a globally unique identifier:

```
tenant_id (UUID)
```

This identifier must be attached to all tenant data.

---

# 🔌 5. Interfaces

### 📝 Create tenant

Endpoint:

```
POST /tenants
```

Request example:

```
{
  "organization_name":"ABC Dairy Distribution",
  "admin_email":"admin@abc.com",
  "admin_password":"secure_password",
  "plan":"starter"
}
```

Response:

```
{
  "tenant_id":"uuid",
  "status":"provisioning"
}
```

---

### 📡 Provisioning status

Endpoint:

```
GET /tenants/{tenant_id}/status
```

Response:

```
{
  "tenant_id":"uuid",
  "status":"active"
}
```

---

### 🔐 Admin login

Once provisioning is complete, the admin user can authenticate via the authentication service.

---

# 🧨 6. Failure Modes

### 🗄️ Tenant creation failure

Condition:

Database error during tenant creation.

Response:

```
500 TENANT_CREATION_FAILED
```

System must rollback partially created records.

---

### 👤 Admin user creation failure

Condition:

User creation fails after tenant record exists.

Mitigation:

Provisioning workflow retries user creation.

Tenant remains in **provisioning** state.

---

### ⚙️ Configuration seeding failure

Condition:

Default configuration cannot be written.

Mitigation:

Retry configuration step.

Tenant cannot transition to **active** state until configuration is complete.

---

### 🧾 Duplicate tenant creation

Condition:

Multiple requests attempt to create the same tenant.

Mitigation:

Use a unique constraint (or a deterministic idempotency key) on:

```
organization_name
```

---

### 🧩 Partial provisioning

Condition:

System crash during provisioning.

Mitigation:

Provisioning job resumes and completes missing steps.

---

# ⚡ 7. Performance Budget

Provisioning should complete within the following performance targets:

| Operation | Target |
| --- | --- |
| Tenant record creation | < 100 ms |
| Admin user creation | < 200 ms |
| Configuration seeding | < 500 ms |
| Total provisioning workflow | < 3 seconds |

Provisioning operations are **infrequent**, therefore throughput requirements are low.

---

# 🔒 8. Security / RLS

### 🧱 Tenant isolation

Tenant ID must be attached to every created entity:

```
tenant_id
```

All tables must enforce:

- tenant_id NOT NULL
- Row Level Security (RLS)

---

### 🛡️ Admin account security

Admin passwords must be stored using:

```
bcrypt
```

Minimum cost factor:

```
12
```

---

### 🔐 Provisioning permissions

Tenant creation endpoint must be restricted to:

- internal admin users
- controlled onboarding processes

External users cannot create tenants directly.

---

### 🧾 Audit logging

All provisioning events must be recorded in the event journal.

Example events:

```
TenantCreated
AdminUserCreated
TenantActivated
```

---

# 📡 9. Observability

### 📈 Metrics

Expose provisioning metrics:

```
tenant_provision_success
tenant_provision_failure
tenant_provision_duration
```

Metrics must include:

```
plan_type
status
```

---

### 🧾 Logs

Provisioning logs must capture:

```
tenant_id
provisioning_step
status
timestamp
error_message
```

Logs assist in diagnosing provisioning failures.

---

### 🚨 Alerts

Alert triggers:

```
provisioning_failure_rate > threshold
provisioning_duration_spike
```

Alerts must integrate with the platform observability stack.

---

# 🗒️ 10. Changelog

**Version 1.0**

- Initial tenant provisioning and onboarding specification for Phase-1 architecture.