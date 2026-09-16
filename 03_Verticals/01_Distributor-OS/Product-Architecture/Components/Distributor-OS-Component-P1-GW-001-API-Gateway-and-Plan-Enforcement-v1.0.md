---
title: API Gateway & Plan Enforcement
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-P1-GW-001-API-Gateway-and-Plan-Enforcement-v1.0.md
tags: [distributor-os, component, migrated-from-notion]
---
# API Gateway & Plan Enforcement

AI summary: The MindFleet edge gateway serves as the primary entry point for API requests, enforcing authentication, authorization, tenant scoping, plan limits, and rate limiting before any compute workload is triggered. It operates with a high availability target of 99.9% and ensures system stability while recording usage for billing. Key responsibilities include validating requests, applying governance policies, and handling failure modes with deterministic error responses. Scalability is achieved through stateless instances and caching mechanisms.
Component ID: P1-GW-001
Created time: March 4, 2026 10:00 PM
Criticality: Tier 1 — Core Engine
Last edited time: March 7, 2026 5:56 PM
Layer: API
Owner: Quintuple Technology
Risk Category: Availability, Cost Control, Security
Runbooks: API Connectivity Failure Recovery, Tenant Isolation Incident Response, Cross-Repository Deployment Coordination
SLO: 99.9% request availability with p95 latency < 120ms for policy checks
Spec Registry: API Gateway & Plan Enforcement, Tenant Authentication & Authorization Model, API Rate Limiting & Quota Enforcement, Conversation History Store, AI Budgeting & Token Metering, AI Orchestration Control Plane, Financial Documents & Payment Recording Model, AI Orchestration Control Plane

<aside>
🚪

**Role:** The MindFleet edge gateway for **AuthN/AuthZ + tenant scoping + plan enforcement + rate limiting + metering**, before any downstream compute.

</aside>

## 🎯 Intent

This component is the **primary entry point for all MindFleet API requests** and enforces the **pricing moat** before any compute or system workload is triggered.

It ensures:

- 🔐 All requests are authenticated, authorized, and tenant-scoped
- 🧾 Plan limits are enforced deterministically **before** compute
- 🛡️ Rate limits and abuse controls protect system stability
- 📈 Usage is metered **before** downstream services are invoked

---

## 📦 Scope

### ✅ Responsibilities

- 🔐 Authenticate and authorize incoming requests
- 🧭 Resolve tenant context and attach it to downstream calls
- 🧾 Enforce tenant plan limits (shops, staff, vehicles, dispatch/day, tokens)
- 🛡️ Apply rate limiting and abuse prevention policies
- ✅ Validate request structure and required fields
- 📈 Record usage counters for billing and governance
- ⛔ Block compute workloads when limits are exceeded

### 🚫 Out of Scope

- 🧠 Business logic execution (handled by domain services)
- 🗺️ Routing computation and dispatch planning
- 🤖 LLM inference or token generation
- 🗄️ Database mutations unrelated to usage metering

---

## 🏗️ Architecture

The gateway is implemented as a **TypeScript Fastify service** acting as a centralized request orchestrator. Every request must pass policy validation before it can reach internal services.

### 🧠 Core Logic (Request Flow)

1. Receive incoming request
2. Authenticate user/service identity
3. Resolve tenant context
4. Fetch tenant plan and current usage counters
5. Validate request against plan limits
6. Apply rate limiting policy (per tenant, per user, per route)
7. Attach governance metadata (`tenant_id`, `request_id`, policy outcome)
8. Forward validated request to downstream service

If limits are exceeded:

- return a deterministic error immediately
- record a rejection event and meter attempt (as applicable)
- do **not** invoke downstream services

### 🔁 End-to-end Flow (Diagram)

```mermaid
flowchart LR
	A["Client / UI / Integration"] --> B["API Gateway & Plan Enforcement"]
	B --> C["AuthN/AuthZ"]
	C --> D["Tenant Context"]
	D --> E["Plan Limits Check"]
	E --> F["Rate Limit + Abuse Controls"]
	F --> G{Allowed?}
	G -- "No" --> H["Reject + Audit + Meter"]
	G -- "Yes" --> I["Attach tenant_id + request_id"]
	I --> J["Downstream Services"]
	J --> K["Emit Events + Update Usage"]
```

### 🗃️ Data Dependencies

- `tenants`
- `plans`
- `tenant_plan_state`
- `usage_counters`
- `memberships`
- `admin_audit_log`

### ⬆️ Upstream Inputs

- Frontend Web Application
- Command Center Interface
- Internal Admin Control Center
- External API clients (future integrations)

### ⬇️ Downstream Outputs

- Tenant Onboarding Service
- Dispatch Planning Engine
- Routing Gateway & Worker Pool
- Conversation Command Center
- Billing and Usage Metering

---

## 🔌 Interfaces

### 🧩 Internal APIs (Examples)

- `POST /signup`
- `POST /tenant/select-plan`
- `POST /tenant/start-trial`
- `GET /usage/summary`
- `POST /dispatch/generate`
- `POST /dispatch/:id/approve`
- `POST /dispatch/:id/override`
- `GET /conversations`
- `POST /conversations/:id/messages`

### 📣 Events Emitted

- `TenantCreated`
- `TrialStarted`
- `PlanActivated`
- `PlanLimitExceeded`
- `DispatchRequestBlocked`
- `UsageRecorded`

---

## 🚨 Failure Modes

- 🐢 Plan limits not loaded due to DB latency
- 🧊 Rate limit state unavailable (Redis degradation)
- 🔁 Usage counters out of sync
- 🔑 Authentication failure / invalid credentials
- 🧱 Malformed request payload

**Handling principles:**

- deterministic error codes
- reject early
- always audit sensitive failures

---

## 📈 Observability

### 📊 Metrics

- `gateway_request_count`
- `gateway_rejected_requests`
- `plan_limit_exceeded_count`
- `gateway_latency_ms`
- `tenant_request_rate`

### 🧾 Logs

- `GatewayRequestReceived`
- `TenantContextResolved`
- `PlanLimitExceeded`
- `RequestRejected`

All logs include:

- `tenant_id`
- `request_id`
- `endpoint`
- `timestamp`

### 📉 Reliability Snapshot (Template)

| SLI | Definition | Target (SLO) | Alerting |
| --- | --- | --- | --- |
| Availability | successful policy decisions / total requests | 99.9% over 30 days | page at 99.7% |
| Latency | p95 gateway decision latency | p95 < 120ms | page at p95 > 250ms |
| Correctness | policy mismatches (detected) / total requests | < 0.1% | ticket at > 0.2% |

---

## 🔐 Security & Governance

- 🧷 Tenant isolation via `tenant_id`
- 🧱 Policy enforcement before compute workloads
- 🕵️ Audit logging for blocked operations and admin overrides
- 🛡️ Rate limits per tenant, per user, and per route

### ✅ Governance Checklist

- [ ]  AuthN/AuthZ policy documented per endpoint
- [ ]  Tenant isolation is enforced and tested (incl. negative tests)
- [ ]  Audit events exist for sensitive actions and rejects
- [ ]  Metering semantics documented (what counts, when it counts)

---

## ⚙️ Scalability Considerations

- 🧩 Stateless gateway instances behind a load balancer
- 🧠 Cached plan limits for low-latency checks
- 🧊 Redis-backed rate limiting (short-lived state)
- 🧾 Idempotent request tracking via deterministic `request_id`

---

## 🔗 Related Specifications

(Relation → Spec Registry)

---

## 🧰 Operational Runbooks

(Relation → Runbooks)

---

## 📝 Change History

- v1.0 Initial implementation
- v1.1 Added tenant usage metering
- v1.2 Added Redis-backed rate limiting