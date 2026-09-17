---
title: Tenant Feature Flag Framework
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-FLAG-001-Tenant-Feature-Flag-Framework-v1.0.md
tags: [distributor-os, spec, migrated-from-notion]
---
# Tenant Feature Flag Framework

AI summary: The feature flag framework enables controlled feature rollouts, tenant-specific feature enablement, experimentation, and rapid disablement across the MindFleet platform. It includes various flag types such as global, tenant, plan, and rollout flags, with a deterministic evaluation process. The framework emphasizes operational safety, with capabilities for immediate feature disablement and strict administrative controls, while ensuring performance and security through caching and audit logging.
Changelog: Version 1.0
• Initial specification for the tenant feature flag framework for Phase-1 architecture.
Component: Tenant Onboarding Service (../../Architecture/System%20Components/Tenant%20Onboarding%20Service%2031976485bdd680f591b1e35d1235b570.md)
Created time: March 5, 2026 4:37 AM
Doc ID: SPEC-FLAG-001
Last edited time: March 6, 2026 1:17 AM
Owner: Quintuple Technology
Reviewers: Quintuple Technology
Status: Approved
Type: Product Specification
Version: 1.0

<aside>
🚩

**Feature Flag Framework (MindFleet)**

Controls feature availability across tenants and plans, supports safe rollouts, experiments, and instant kill switches with deterministic, low-latency evaluation.

</aside>

# 🎯 1. Intent

Define the **Feature Flag Framework** that controls feature availability across the MindFleet platform.

The system must support:

- 🚀 controlled feature rollout
- 🏢 tenant-specific feature enablement
- 🧪 experimentation
- 🧯 rapid feature disablement (kill switch)
- 📦 plan-based feature gating

Feature flags allow the platform to **decouple deployment from feature release**, reducing operational risk and enabling controlled experimentation.

The framework must ensure that feature evaluation is **deterministic, low-latency, and centrally governed**.

---

# 🧭 2. Scope

This specification defines the infrastructure used to manage feature availability across:

- 🏢 tenants
- 📦 subscription plans
- 🎚️ platform rollout stages

---

### 🧩 Feature flag types

The system must support the following flag types:

| Type | Purpose | Example |
| --- | --- | --- |
| Global flag | Platform-wide enable/disable | `analytics_pro` |
| Tenant flag | Tenant-specific override | `ai_dispatch_v2` for tenant X |
| Plan flag | Feature availability by plan tier | `routing_v3_experiment` for Enterprise |
| Rollout flag | Gradual rollout by % | `predictive_demand_v1` at 10% |

---

### 🧪 Feature flag use cases

Examples:

| Feature | Flag |
| --- | --- |
| AI dispatch planner | `ai_dispatch_v2` |
| Predictive demand forecasting | `demand_prediction_v1` |
| Advanced analytics dashboard | `analytics_pro` |
| Experimental routing algorithm | `routing_v3_experiment` |

---

### ⚙️ Runtime evaluation

Flags must be evaluated during request processing.

Deterministic evaluation order:

```
Check tenant override
→ Check plan eligibility
→ Check global flag
→ Check rollout percentage
→ Feature enabled / disabled
```

```mermaid
flowchart TB
	A["🏢 Tenant override?"] -->|yes| OUT1["✅ Use tenant decision"]
	A -->|no| B["📦 Plan eligible?"]
	B -->|no| OUT2["⛔ Disabled (not in plan)"]
	B -->|yes| C["🌍 Global flag on?"]
	C -->|no| OUT3["⛔ Disabled (global off)"]
	C -->|yes| D["🎚️ Rollout % allows user/tenant?"]
	D -->|yes| OUT4["✅ Enabled"]
	D -->|no| OUT5["⛔ Disabled (not in rollout)"]
```

<aside>
🎯

**Determinism requirement:** rollout checks must use a stable hash (e.g., `hash(tenant_id, flag_key)`) so the same tenant gets the same result every time.

</aside>

---

### 🧯 Kill switch capability

Critical features must support immediate disablement.

Example:

```
disable_feature("ai_dispatch_v2")
```

This must deactivate the feature for all tenants instantly.

```mermaid
sequenceDiagram
	autonumber
	participant Admin as 🧑‍💻 Admin
	participant Flags as 🚩 Flag Service
	participant Cache as ⚡ Cache
	participant Svc as 🧱 Backend Service

	Admin->>Flags: Toggle kill switch (global OFF)
	Flags->>Cache: Invalidate / push update
	Svc->>Cache: Read flags (hot path)
	Cache-->>Svc: global OFF
	Svc-->>Svc: Feature disabled immediately
```

---

# 🚫 3. Non Goals

This specification does not include:

- A/B experimentation analytics
- feature usage analytics
- marketing experiments
- UI personalization

The system focuses strictly on **engineering feature control and operational safety**.

---

# 🏗️ 4. Architecture

### 🧩 Where evaluation happens

Feature flags are evaluated within the **backend service layer** (and may be cached at the gateway if required for plan enforcement).

Evaluation sequence:

```
Client request
→ API gateway
→ Backend service
→ Feature flag evaluation
→ Feature enabled / disabled
```

---

### 🗄️ Flag storage model

Feature flags are stored in the database.

Example tables:

- `feature_flags` (global + rollout)
- `tenant_feature_flags` (tenant overrides)
- `plan_features` (plan eligibility)

Key fields:

| Table | Key fields | Notes |
| --- | --- | --- |
| `feature_flags` | `flag_key`, `enabled`, `rollout_percentage`, `updated_at` | Global switch + rollout |
| `tenant_feature_flags` | `tenant_id`, `flag_key`, `enabled` | Overrides global/plan |
| `plan_features` | `plan_id`, `flag_key`, `enabled` | Gates by plan |

---

### 🧠 Evaluation order (priority)

Feature evaluation must follow deterministic priority:

```
Tenant override
→ Plan feature
→ Global flag
→ Rollout percentage
```

This guarantees consistent behavior across requests.

---

### ⚡ Caching strategy

Feature flags must be cached in memory to minimize database lookups.

Cache duration:

```
30 seconds
```

Cache invalidation occurs when flags are updated.

---

# 🔌 5. Interfaces

### 📥 Retrieve tenant feature flags

Endpoint:

```
GET /feature-flags
```

Response:

```
{
  "tenant_id":"uuid",
  "flags": {
    "ai_dispatch_v2": true,
    "demand_prediction_v1": false,
    "analytics_pro": true
  }
}
```

---

### 🛠️ Update feature flag (admin)

Administrative endpoint:

```
POST /feature-flags/update
```

Request:

```
{
  "flag_key":"ai_dispatch_v2",
  "enabled": true
}
```

---

### 🏢 Tenant override

Endpoint:

```
POST /feature-flags/tenant
```

Request:

```
{
  "tenant_id":"uuid",
  "flag_key":"ai_dispatch_v2",
  "enabled": true
}
```

---

# 🧨 6. Failure Modes

### 🚫 Flag evaluation failure

Condition:

Feature flag service unavailable.

Fallback behavior:

```
default → feature disabled
```

Fail-safe ensures experimental features do not accidentally activate.

---

### 🧊 Cache staleness

Condition:

Cached flag state outdated.

Mitigation:

Short cache TTL (30 seconds).

---

### ⚔️ Conflicting flag states

Condition:

Tenant override conflicts with plan configuration.

Resolution:

Tenant override takes priority.

---

### 🎚️ Rollout misconfiguration

Condition:

Rollout percentage incorrectly set.

Mitigation:

Rollout values validated within range:

```
0–100
```

---

# ⚡ 7. Performance Budget

Feature flag evaluation must be extremely lightweight.

| Operation | Target |
| --- | --- |
| Flag lookup | < 1 ms |
| Evaluation logic | < 2 ms |
| Total overhead | < 3 ms |

<aside>
📊

If evaluation ever becomes slow, it becomes a platform-wide tax. Treat this path as **hot**.

</aside>

---

# 🔒 8. Security / RLS

### 🧱 Tenant isolation

Tenant override records must include:

```
tenant_id
```

Access to tenant flag records must be protected by **Row Level Security (RLS)**.

---

### 🛡️ Administrative control

Only internal administrators may modify:

- global flags
- plan feature availability

Tenant admins may modify only tenant overrides if permitted.

---

### 🧾 Audit logging

All flag changes must generate audit events.

Example events:

```
FeatureFlagUpdated
TenantFeatureOverrideSet
FeatureDisabledByKillSwitch
```

Audit events stored in the event journal.

---

# 📡 9. Observability

### 📈 Metrics

Expose metrics related to flag usage:

```
feature_flag_evaluations
feature_flag_cache_hits
feature_flag_cache_misses
```

Metrics should include:

```
flag_key
tenant_id
```

---

### 🧾 Logs

Log feature flag changes:

```
flag_key
tenant_id
previous_value
new_value
actor
timestamp
```

These logs enable traceability of feature changes.

---

### 🚨 Alerts

Alert triggers:

```
rapid flag toggling
flag service failure
unexpected feature activation
```

Alerts must integrate with the observability system.

---

# 🗒️ 10. Changelog

**Version 1.0**

- Initial specification for the tenant feature flag framework for Phase-1 architecture.