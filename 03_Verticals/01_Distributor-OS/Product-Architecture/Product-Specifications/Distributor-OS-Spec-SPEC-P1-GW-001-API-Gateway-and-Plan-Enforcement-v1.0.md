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
  - "[[Distributor-OS-Master-KB-v1.0]]"
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-P1-GW-001-API-Gateway-and-Plan-Enforcement-v1.0.md
tags: [distributor-os, spec, migrated-from-notion]
---
# API Gateway & Plan Enforcement

AI summary: The API Gateway serves as a policy enforcement point, ensuring authentication, tenant isolation, subscription plan limits, and feature gating while protecting infrastructure. It handles request processing, plan enforcement, rate limiting, and observability, but does not perform business logic. The architecture includes modules for authentication, plan enforcement, feature flag evaluation, rate limiting, and request routing, with a focus on low-latency performance and security measures against API abuse.
Changelog: Version 1.0
• Initial specification created for Phase-1 architecture.
Component: API Gateway & Plan Enforcement (../../Architecture/System%20Components/API%20Gateway%20&%20Plan%20Enforcement%2031976485bdd681f98374fb9a79face3e.md)
Created time: March 5, 2026 4:09 AM
Doc ID: SPEC-P1-GW-001
Last edited time: March 7, 2026 10:34 PM
Owner: Quintuple Technology
Reviewers: Quintuple Technology
Status: Approved
Type: Product Specification
Version: 1.0

<aside>
🛡️

**Policy Enforcement Point (PEP)**

This spec defines MindFleet’s API Gateway layer that sits between external clients and deterministic core services.

</aside>

# 🧭 1. Intent

Define the **central API gateway layer** responsible for:

- 🔐 authenticating requests
- 🧱 enforcing tenant isolation
- 📦 enforcing subscription plan limits
- 🧪 applying feature gating
- 🧯 protecting platform infrastructure from abuse or runaway cost

The API Gateway acts as the **policy enforcement point** between external clients and internal services.

Its purpose is to ensure:

- 🏢 multi-tenant safety
- 💸 economic protection (plan limits + cost control)
- 🧭 deterministic routing of requests to backend services

This layer is critical because **all client requests must pass through it before reaching the deterministic core services**.

---

# 🎯 2. Scope

This specification defines the design and behavior of the **API Gateway layer**.

Included responsibilities:

### 🧾 Request Processing

- 🔑 API authentication
- 🧩 tenant resolution
- 🧑‍💼 role identification
- ✅ request validation

### 📦 Plan Enforcement

- 🧾 subscription plan lookup
- 🚦 enforcement of operational limits:
    - 🏪 shops
    - 👥 staff users
    - 🚚 vehicles
    - 🗓️ dispatch runs per day
    - 📈 API usage quotas

### 🧪 Feature Flag Evaluation

- 🏢 tenant feature flags
- 📦 plan feature availability
- 🎛️ rollout gating

### 🚥 Rate Limiting

- 🧯 request throttling
- 🛑 abuse prevention
- 📉 API quota enforcement

### 🧭 Request Routing

Forward validated requests to:

- 🧱 backend services
- 🗺️ routing engine
- 🤖 AI orchestration services

### 📡 Observability Injection

Attach context metadata:

- 🏢 tenant_id
- 🆔 request_id (request/job execution identifier)
- 🧵 trace_id (distributed trace identifier)
- 👤 user_id
- ⏱️ request latency

---

# 🚫 3. Non Goals

The API Gateway **does NOT perform business logic**.

Out of scope:

- 🧠 dispatch planning
- 🧭 routing optimization
- 📦 inventory allocation
- 🤖 AI reasoning
- 🗄️ database mutations

These functions belong to downstream services.

The gateway is strictly:

**🔐 authentication + 🧾 policy enforcement + 🧭 request routing.**

---

# 🏗️ 4. Architecture

### 🧩 Logical Architecture

```mermaid
flowchart TB
	C["🌐 Client Applications"] --> G["🛡️ API Gateway\n(Policy Enforcement)"]
	G --> B["🧱 Backend Services"]
	G --> R["🗺️ Routing Gateway"]
	G --> A["🤖 AI Orchestrator"]

	G --- M["📡 Observability\nmetrics + logs + tracing"]
```

### 🔁 Example request flow

```mermaid
sequenceDiagram
	autonumber
	participant Client as 🌐 Client
	participant GW as 🛡️ API Gateway
	participant Auth as 🔐 Auth Module
	participant Plan as 📦 Plan Enforcement
	participant FF as 🧪 Feature Flags
	participant RL as 🚥 Rate Limiter
	participant Svc as 🧱 Downstream Service

	Client->>GW: Request + Authorization
	GW->>Auth: Validate token
	Auth-->>GW: user_id, tenant_id, role
	GW->>Plan: Check plan + limits
	Plan-->>GW: allowed / exceeded
	GW->>FF: Evaluate flags
	FF-->>GW: allowed features
	GW->>RL: Rate limit decision
	RL-->>GW: allow / throttle
	GW->>Svc: Forward request + context headers
	Svc-->>GW: Response
	GW-->>Client: Response
```

### 🧱 Internal Modules

**1. 🔐 Auth Module**

Validates:

- JWT tokens
- session tokens

Outputs:

- user_id
- tenant_id
- role

---

**2. 📦 Plan Enforcement Module**

Fetches tenant plan configuration.

Validates operational limits.

Example checks:

- dispatch/day limit
- staff user limit
- API quota

If limits exceeded:

```
HTTP 429 PLAN_LIMIT_EXCEEDED
```

---

**3. 🧪 Feature Flag Evaluator**

Checks:

- global flags
- tenant overrides
- rollout percentage

Example:

```
ai_dispatch_v2
predictive_demand_v1
```

---

**4. 🚥 Rate Limiter**

Applies throttling rules:

- per tenant
- per user
- per endpoint

Example:

```
100 requests / minute / tenant
```

---

**5. 🧭 Request Router**

Routes requests to internal services:

- Backend API
- Routing Gateway
- AI Orchestrator

---

# 🔌 5. Interfaces

### 🌐 Public API Interface

Example request:

```
POST /dispatch_runs
Authorization: Bearer <JWT>
```

Gateway responsibilities:

1. 🔐 Validate token
2. 🧩 Resolve tenant
3. 📦 Validate plan limits
4. 🚥 Apply rate limiting
5. 🧭 Forward request

---

### 🧭 Internal Service Routing

| Endpoint | Destination |
| --- | --- |
| `/dispatch_runs` | 🧱 Backend |
| `/shops` | 🧱 Backend |
| `/inventory` | 🧱 Backend |
| `/routing/*` | 🗺️ Routing Gateway |
| `/ai/*` | 🤖 AI Orchestrator |

---

### 🏷️ Context Headers Injected

Gateway must inject the following headers to internal services:

```
x-tenant-id
x-user-id
x-request-id
x-plan-tier
```

These headers are required for:

- 🧱 RLS enforcement
- 🧾 audit logging
- 📡 observability tracing

---

# 🧨 6. Failure Modes

### 🔐 Authentication Failure

Condition:

Invalid or expired token.

Response:

```
401 UNAUTHORIZED
```

---

### 🧩 Tenant Resolution Failure

Condition:

User does not belong to tenant.

Response:

```
403 TENANT_ACCESS_DENIED
```

---

### 📦 Plan Limit Exceeded

Condition:

Operational quota exceeded.

Example:

Dispatch/day limit reached.

Response:

```
429 PLAN_LIMIT_EXCEEDED
```

---

### 🚥 Rate Limit Triggered

Condition:

Too many requests in short window.

Response:

```
429 RATE_LIMIT_EXCEEDED
```

---

### 🧱 Downstream Service Failure

Condition:

Backend service unavailable.

Response:

```
503 SERVICE_UNAVAILABLE
```

Gateway must log:

- request_id
- downstream service
- failure reason

---

# ⚡ 7. Performance Budget

Target gateway performance:

| Metric | Target |
| --- | --- |
| p95 request latency | < 120ms |
| Authentication validation | < 20ms |
| Plan enforcement check | < 20ms |
| Rate limit evaluation | < 10ms |

<aside>
📊

**Key idea:** every check must be low-latency and predictable. If anything is slow, it becomes a platform-wide tax.

</aside>

Gateway must remain **stateless**.

Horizontal scaling must be supported.

---

# 🔒 8. Security / RLS

### 🧱 Tenant Isolation

Gateway must attach:

```
tenant_id
```

to every request.

All backend queries must rely on **Row Level Security (RLS)**.

Gateway cannot bypass tenant context.

---

### 🧑‍💼 Role Enforcement

Roles supported:

- Admin
- Manager
- Staff

Gateway resolves role from token and passes it downstream.

Authorization rules enforced downstream.

---

### 🛡️ Threat Protection

Gateway must protect against:

- brute force login attempts
- API abuse
- token replay
- request flooding

Security mechanisms:

- 🚥 rate limiting
- 🌍 IP throttling
- ⏳ token expiration
- 📦 request size limits

---

# 📡 9. Observability

### 📈 Metrics

Expose gateway metrics:

```
api_requests_total
api_request_latency
auth_failures_total
rate_limit_hits
plan_limit_violations
```

Metrics must be tagged with:

```
tenant_id
endpoint
status_code
```

---

### 🧾 Logs

Structured log format:

```
request_id
tenant_id
user_id
endpoint
method
status
latency_ms
```

Logs must be centralized in the observability stack.

---

### 🧵 Tracing

Gateway must initiate a distributed trace.

Trace must propagate across:

- backend services
- routing workers
- AI orchestration

Identifiers:

- request_id = request/job execution identifier
- trace_id = distributed trace identifier

Trace propagation must carry `trace_id` end-to-end; logs must also include `request_id` for per-request / per-job execution correlation.

Trace identifier:

```
trace_id
```

---

# 🗒️ 10. Changelog

**Version 1.0**

- Initial specification created for Phase-1 architecture.