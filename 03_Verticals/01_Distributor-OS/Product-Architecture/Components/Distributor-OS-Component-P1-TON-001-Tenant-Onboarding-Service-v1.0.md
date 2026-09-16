---
title: Tenant Onboarding Service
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-P1-TON-001-Tenant-Onboarding-Service-v1.0.md
tags: [distributor-os, component, migrated-from-notion]
---
# Tenant Onboarding Service

AI summary: The service facilitates self-signup onboarding for new tenants, establishing isolation boundaries and enforcing trial rules. It includes responsibilities such as plan selection, operational setup, and readiness gating, with a deterministic state machine for transitions. Key features include strict schema validation, observability metrics, and security controls to prevent abuse and ensure data integrity. Scalability is achieved through a stateless design and readiness gating to optimize resource usage.
Component ID: P1-TON-001
Created time: March 5, 2026 2:08 AM
Criticality: Tier 1 — Core Engine
Last edited time: March 7, 2026 5:57 PM
Layer: Backend
Owner: Quintuple Technology
Risk Category: Availability, Cost Control, Data Integrity, Security
Runbooks: Tenant Context Leakage Investigation, Tenant Isolation Incident Response, Database Connection Saturation
SLO: 99.9% onboarding flow availability; p95 < 300ms for state transitions
Spec Registry: Tenant Provisioning & Onboarding Workflow, Tenant Feature Flag Framework, MindFleet Onboarding Experience

<aside>
🧭

**Role:** Self-signup onboarding orchestrator that creates a tenant and deterministically gates capabilities until the tenant is **Ready**.

</aside>

## 🎯 Intent

This component creates and configures a **new tenant environment** through a self-signup onboarding flow.

It exists to:

- 🧷 Establish tenant isolation boundaries (`tenant_id` + membership)
- 🏁 Collect the minimum operational configuration to make MindFleet usable
- 🧾 Enforce trial rules and plan selection deterministically
- 🛡️ Prevent abuse during self-signup by gating capabilities until setup is complete

**This is the system’s entry gate for revenue and governance.**

---

## 📦 Scope

### ✅ Responsibilities

- 🧾 Self-signup flow (tenant + initial owner user)
- 🗓️ Plan selection and **7-day** trial activation
- 🔁 Onboarding state machine enforcement
- 🏢 Company profile capture (legal and trade identity)
- 🚚 Operational setup capture (warehouse and vehicle baseline)
- 👥 Team setup (admin, manager, staff creation)
- 🚦 Readiness gating (block dispatch until prerequisites met)
- 🧾 Write onboarding events to journal and audit logs
- 📈 Initialize usage counters for the tenant

### 🚫 Out of Scope

- 🧠 Dispatch computation
- 🗺️ Routing or OSRM integration
- 🏪 Shop import logic (handled by Shops Registry or Importer)
- 💳 Billing provider integration beyond “trial vs active vs suspended” state tracking
- 🧬 Cross-tenant dedupe or shared shop registry

---

## 🏗️ Architecture

Implemented as a TypeScript service (Fastify-compatible) with strict schema validation and deterministic state transitions.

### 🔁 Onboarding State Machine

```mermaid
stateDiagram-v2
	[*] --> REGISTERED
	REGISTERED --> PLAN_SELECTED
	PLAN_SELECTED --> TRIAL_ACTIVE
	TRIAL_ACTIVE --> COMPANY_CONFIGURED
	COMPANY_CONFIGURED --> OPS_CONFIGURED
	OPS_CONFIGURED --> TEAM_CONFIGURED
	TEAM_CONFIGURED --> READY

	TRIAL_ACTIVE --> SUSPENDED: TrialExpired
	READY --> SUSPENDED: NonPayment / AdminSuspend
	SUSPENDED --> READY: AdminReactivate / PaymentConfirmed
```

### 🧠 Core Logic (Deterministic Transitions)

1. **REGISTERED**
    - tenant created
    - owner user created
    - membership created
2. **PLAN_SELECTED**
    - tier selected
    - limits attached from plan tables
3. **TRIAL_ACTIVE**
    - 7-day trial starts
    - trial caps enforced via Gateway (hard limits)
4. **COMPANY_CONFIGURED**
    - company identity captured
5. **OPS_CONFIGURED**
    - at least 1 warehouse + 1 vehicle created
6. **TEAM_CONFIGURED**
    - at least 1 staff created (if required by plan)
7. **READY**
    - tenant can import shops and generate dispatch

**Hard rule:** no direct jumps between states. Every transition is validated, journaled, and auditable.

### 🚦 Readiness Gate (Minimum)

- ✅ ≥ 1 warehouse with geo verified
- ✅ ≥ 1 vehicle with capacity template
- ✅ ≥ 1 staff member
- ✅ ≥ 10 shops with geo *(enforced by downstream modules before dispatch)*

### 🧨 Trial Expiry

- TRIAL_ACTIVE expires at day 7
- if not activated → state becomes **SUSPENDED (trial expired)**
- tenant becomes **view-only** (no dispatch generation)

---

## 🗃️ Data Dependencies

- `tenants`
- `users`
- `memberships`
- `plans`
- `tenant_plan_state`
- `onboarding_progress`
- `warehouses`
- `vehicles`
- `staff`
- `usage_counters`
- `admin_audit_log`

---

## 🔌 Interfaces

### 🧩 Internal APIs (Examples)

- `POST /signup`
- `POST /tenant/select-plan`
- `POST /tenant/start-trial`
- `POST /tenant/company-profile`
- `POST /tenant/ops/warehouse`
- `POST /tenant/ops/vehicle`
- `POST /tenant/team/staff`
- `GET /tenant/onboarding/status`
- `POST /tenant/activate` (post-payment)
- `POST /tenant/suspend` (internal admin)

### 📣 Events Emitted

- `TenantRegistered`
- `PlanSelected`
- `TrialStarted`
- `CompanyConfigured`
- `WarehouseAdded`
- `VehicleAdded`
- `TeamConfigured`
- `TenantReady`
- `TrialExpired`
- `TenantSuspended`
- `TenantActivated`

### 🔁 Typical Signup Flow (Diagram)

```mermaid
sequenceDiagram
	autonumber
	participant U as User (Signup UI)
	participant G as API Gateway
	participant O as Tenant Onboarding Service
	participant DB as Database
	participant E as Event Bus / Journal

	U->>G: POST /signup
	G->>O: Forward request (tenant-scoped)
	O->>DB: Create tenant + owner + membership
	O->>E: Emit TenantRegistered
	O-->>G: 201 + tenant_id
	G-->>U: Signup success

	U->>G: POST /tenant/select-plan
	G->>O: Forward
	O->>DB: Persist plan selection + limits
	O->>E: Emit PlanSelected
	O-->>G: OK
	G-->>U: Plan selected
```

---

## 🚨 Failure Modes

- 🧬 Duplicate tenant creation attempts (race)
- 🧩 Incomplete onboarding leading to unusable tenant
- 🧭 Invalid warehouse geo or low precision coordinates
- 🛡️ Abuse: mass signup with high request rates
- 🧾 Plan limits mismatch with selected tier
- ⏳ Trial expiry handling bugs causing improper access

### 🧯 Mitigations

- idempotency keys for signup and step endpoints
- strict state machine validation
- readiness gating enforced in Gateway + downstream services
- rate limiting at Gateway for signup endpoints

---

## 📈 Observability

### 📊 Metrics

- `onboarding_signup_count`
- `onboarding_step_completion_rate`
- `onboarding_time_to_ready_minutes`
- `trial_active_tenants`
- `trial_expired_count`
- `tenant_suspended_count`
- `step_transition_failures`

### 🧾 Logs

- `TenantRegistered`
- `PlanSelected`
- `TrialStarted`
- `TenantReady`
- `TrialExpired`
- `TenantSuspended`

All logs include:

- `tenant_id`
- `user_id`
- `request_id`
- `step_name`

### 📉 Funnel Snapshot (Template)

| Stage | Definition | Primary Metric | Target |
| --- | --- | --- | --- |
| Registered | Tenant + owner created | % sessions reaching REGISTERED | <fill> |
| Trial Active | Trial started | % REGISTERED → TRIAL_ACTIVE | <fill> |
| Ready | Prereqs complete | Median time-to-ready | <fill> |

---

## 🔐 Security & Governance

Controls enforced:

- 🧷 Tenant isolation via `tenant_id` at creation
- 👤 Only OWNER or ADMIN can complete onboarding steps
- 🧾 Onboarding mutations are append-only journaled (events)
- 🧱 Plan selection is recorded and immutable without admin action
- 🚦 Trial and activation state gates enforced before dispatch

Admin interventions:

- any manual change requires internal admin identity
- all admin actions written to `admin_audit_log`

### ✅ Governance Checklist

- [ ]  Every state transition emits an event
- [ ]  Every mutation is tenant-scoped and permission-checked
- [ ]  Trial expiry enforcement is tested (time travel tests)
- [ ]  READY gating is enforced in both service and gateway

---

## ⚙️ Scalability Considerations

- stateless service, horizontally scalable
- onboarding reads cached plan limits for low latency
- write paths use short DB transactions (avoid locks)
- signup abuse controlled via gateway rate limits (captcha optional later)
- readiness gating prevents wasteful compute before tenant maturity

---

## 🔗 Related Specifications

(Relation → Spec Registry)

---

## 🧰 Operational Runbooks

(Relation → Runbooks)

---

## 📝 Change History

- v1.0 Initial implementation
- v1.1 Added readiness gating and trial expiry enforcement
- v1.2 Added internal admin override actions + audit logging