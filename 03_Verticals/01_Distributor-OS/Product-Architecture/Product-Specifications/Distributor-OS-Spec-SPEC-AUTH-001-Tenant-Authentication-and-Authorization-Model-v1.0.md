---
title: Tenant Authentication & Authorization Model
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-AUTH-001-Tenant-Authentication-and-Authorization-Model-v1.0.md
tags: [distributor-os, spec, migrated-from-notion]
---
# Tenant Authentication & Authorization Model

AI summary: The specification outlines the authentication and authorization framework for the MindFleet platform, detailing identity verification, tenant membership resolution, role-based authorization, and secure session management. It emphasizes strict tenant isolation, secure identity verification, and compatibility with Row Level Security (RLS). Key components include email/password login, token-based access control, and context injection for internal requests. The document also specifies performance targets, security measures for password and token management, and observability metrics for monitoring authentication processes.
Changelog: Version 1.0
• Initial authentication and authorization specification for Phase-1 architecture.
Component: API Gateway & Plan Enforcement (../../Architecture/System%20Components/API%20Gateway%20&%20Plan%20Enforcement%2031976485bdd681f98374fb9a79face3e.md)
Created time: March 5, 2026 4:14 AM
Doc ID: SPEC-AUTH-001
Last edited time: March 6, 2026 1:17 AM
Owner: Quintuple Technology
Reviewers: Quintuple Technology
Status: Approved
Type: Product Specification
Version: 1.0

<aside>
🪪

**AuthN + AuthZ for MindFleet (multi-tenant)**

This spec defines identity verification, tenant membership resolution, and consistent role enforcement with RLS compatibility.

</aside>

# 🎯 1. Intent

Define the **authentication and authorization framework** that governs access to the MindFleet platform.

This specification establishes:

- 🪪 identity verification
- 🏢 tenant membership resolution
- 🧑‍⚖️ role-based authorization
- 🔁 secure session management
- 🧩 propagation of tenant context to downstream services

The model must guarantee:

- 🧱 strict tenant isolation
- 🔐 secure identity verification
- ✅ consistent role enforcement
- 🧩 compatibility with database Row Level Security (RLS)

Authentication ensures **who the user is**, while authorization determines **what the user is permitted to do** within the tenant environment.

---

# 📦 2. Scope

This specification covers the entire authentication and authorization lifecycle.

Included:

### 🔐 Identity Authentication

- ✉️ email/password login
- 🎟️ secure token issuance
- ♻️ session lifecycle management

### 🏢 Tenant Membership Resolution

Users may belong to one or more tenants.

System must resolve:

```
user_id → tenant_id
```

before allowing access.

### 🧑‍⚖️ Role-Based Authorization

Supported roles:

| Role | Description | Typical scope |
| --- | --- | --- |
| Admin | Full tenant control | Billing, users, settings, policies |
| Manager | Operational management | Dispatch ops, approvals, reporting |
| Staff | Execution | Assigned tasks only |

Authorization is evaluated using:

```
tenant_id + role + action
```

### 🎟️ Token-Based Access Control

Authenticated sessions must use **JWT tokens** containing:

```
user_id
tenant_id
role
token_expiry
```

### 🧩 Context Injection

All authenticated requests must include the following headers when forwarded internally:

```
x-user-id
x-tenant-id
x-role
x-request-id
```

These values are required for:

- 🧾 audit logs
- 🧱 RLS enforcement
- 🔒 service-level authorization

---

# 🚫 3. Non Goals

This specification does not include:

- OAuth social login
- multi-factor authentication
- SSO integrations
- enterprise identity providers

These features may be introduced in later platform phases.

The initial system supports **native email-based authentication only**.

---

# 🏗️ 4. Architecture

### 🧩 High-level components

```mermaid
flowchart LR
	U["👤 User / Client"] --> GW["🛡️ API Gateway"]
	GW --> AS["🪪 Auth Service"]
	AS --> DB[("🗄️ User + Membership DB")]
	GW --> S["🧱 Backend Services"]

	S --> RLS["🧱 RLS Policies\n(tenant isolation)"]

	GW --- OBS["📡 Observability\nlogs + metrics + traces"]
	AS --- OBS
	S --- OBS
```

### 🔐 Authentication flow (login)

```mermaid
sequenceDiagram
	autonumber
	participant Client as 👤 Client
	participant Auth as 🪪 Auth Service
	participant DB as 🗄️ User/Membership DB

	Client->>Auth: POST /auth/login (email, password)
	Auth->>DB: Lookup user + verify password hash
	DB-->>Auth: user record
	Auth->>DB: Resolve memberships (user_id → tenants)
	DB-->>Auth: tenant list + roles
	Auth-->>Client: access_token + refresh_token + tenant_context
```

### 🧑‍⚖️ Authorization flow (per request)

Authenticated request:

```
Authorization: Bearer <JWT>
```

Gateway steps:

```
Token validation
→ Tenant context extraction
→ Role identification
→ Policy enforcement (coarse)
→ Forward to service (fine-grained checks)
```

<aside>
🧱

**Design principle:** the gateway carries *context*, and services enforce *authorization* using role checks + RLS.

</aside>

### 🧾 Role enforcement model

Authorization rules operate using:

```
(role, resource, action)
```

Example policy matrix:

| Role | Resource | Action | Allowed |
| --- | --- | --- | --- |
| Admin | tenant_settings | update | yes |
| Manager | dispatch_runs | create | yes |
| Staff | dispatch_runs | create | no |
| Staff | delivery_tasks | update | yes |

Role validation occurs in backend services.

### 🎟️ Token structure

JWT payload:

```
{
  "user_id": "uuid",
  "tenant_id": "uuid",
  "role": "admin | manager | staff",
  "issued_at": timestamp,
  "expires_at": timestamp
}
```

Token signing must use:

```
HS256 or RS256
```

depending on deployment architecture.

---

# 🔌 5. Interfaces

### ✉️ Login endpoint

```
POST /auth/login
```

Request:

```
{
  "email": "user@example.com",
  "password": "password"
}
```

Response:

```
{
  "access_token": "...",
  "refresh_token": "...",
  "user": {...},
  "tenant": {...}
}
```

---

### ♻️ Token refresh endpoint

```
POST /auth/refresh
```

Request:

```
refresh_token
```

Response:

```
new access_token
```

---

### 🚪 Logout endpoint

```
POST /auth/logout
```

Invalidates refresh token.

---

### 🔐 Authenticated API requests

Clients must include:

```
Authorization: Bearer <access_token>
```

Gateway validates token before forwarding request.

---

# 🧨 6. Failure Modes

### ❌ Invalid credentials

Condition:

Incorrect email or password.

Response:

```
401 INVALID_CREDENTIALS
```

---

### ⏳ Token expired

Condition:

Access token expired.

Response:

```
401 TOKEN_EXPIRED
```

Client must use refresh token.

---

### 🏢 Tenant membership failure

Condition:

User attempts access to tenant they do not belong to.

Response:

```
403 TENANT_ACCESS_DENIED
```

---

### ⛔ Unauthorized action

Condition:

Role lacks required permission.

Response:

```
403 ACTION_FORBIDDEN
```

---

### 🧪 Token tampering

Condition:

Invalid token signature.

Response:

```
401 INVALID_TOKEN
```

Gateway must log the attempt.

---

# ⚡ 7. Performance Budget

Authentication operations must meet the following performance targets:

| Operation | Target |
| --- | --- |
| Login | < 200 ms |
| Token validation | < 20 ms |
| Authorization check | < 10 ms |

<aside>
📊

To keep the gateway predictable, token validation and context extraction must stay **stateless** and fast.

</aside>

Authentication services must support:

```
10,000+ concurrent active sessions
```

without degradation.

---

# 🔒 8. Security / RLS

### 🔑 Password security

Passwords must be stored using:

```
bcrypt
```

Minimum cost factor:

```
12
```

---

### 🎟️ Token security

Access token lifetime:

```
15 minutes
```

Refresh token lifetime:

```
30 days
```

Refresh tokens must be stored securely and invalidated on logout.

---

### 🧱 Tenant isolation

Tenant ID must be propagated with every request.

Downstream services must enforce tenant isolation using **database RLS policies**.

Authentication service cannot bypass RLS safeguards.

---

### 🛡️ Session protection

Security mechanisms include:

- ⏳ token expiration
- ♻️ refresh token rotation
- 🚥 request rate limiting
- 🧯 login attempt throttling

---

# 📡 9. Observability

### 📈 Metrics

Expose authentication metrics:

```
auth_login_success
auth_login_failure
token_validation_latency
auth_requests_total
```

Metrics must include tags:

```
tenant_id
endpoint
status_code
```

---

### 🧾 Logs

Authentication logs must capture:

```
user_id
tenant_id
event_type
ip_address
timestamp
result
```

Events include:

```
login_success
login_failure
token_refresh
logout
```

---

### 🚨 Alerts

Alert conditions:

```
high login failure rate
token validation errors
authentication service latency spike
```

Alerts must integrate with the observability stack.

---

# 🗒️ 10. Changelog

**Version 1.0**

- Initial authentication and authorization specification for Phase-1 architecture.