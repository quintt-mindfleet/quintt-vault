---
title: AI Budgeting & Token Metering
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-P1-AIB-001-AI-Budgeting-and-Token-Metering-v1.0.md
tags: [distributor-os, component, migrated-from-notion]
---
# AI Budgeting & Token Metering

AI summary: The component enforces AI cost governance by tracking token consumption per request, applying plan budgets, and journaling usage for audit readiness. It ensures accountability for AI interactions, prevents excessive costs, and maintains visibility for tenants. Key responsibilities include recording token usage, enforcing limits, and providing telemetry, while out-of-scope items include AI inference and retrieval pipelines. The architecture involves a metering interceptor to check budgets before executing AI requests, with strict rules to prevent budget overruns and ensure accurate logging.
Component ID: P1-AIB-001
Created time: March 5, 2026 2:08 AM
Criticality: Tier 1 — Core Engine
Last edited time: March 7, 2026 6:01 PM
Layer: AI Layer
Owner: Quintuple Technology
Risk Category: Cost Control, Governance, Security
Runbooks: AI Budget Exhaustion
SLO: 99.9% token accounting accuracy; p95 < 40ms metering overhead per AI request
Spec Registry: Event Journal Architecture, Conversation History Store, AI Budgeting & Token Metering, AI Orchestration Control Plane, AI Orchestration Control Plane

<aside>
💳

**Role:** Enforces **AI cost governance** by metering tokens per request, applying plan budgets before execution, and journaling usage for audit and billing readiness.

</aside>

## 🎯 Intent

This component enforces **cost governance and usage accountability** for all AI-powered interactions within MindFleet.

It exists to:

- 🧾 Track token consumption for every AI request
- 🚦 Enforce plan-based token budgets at the gateway level
- 🛑 Prevent runaway LLM costs during tenant usage or abuse
- 👀 Provide tenant-level AI usage visibility and billing readiness
- 🧱 Maintain deterministic separation between AI orchestration and deterministic compute

**AI remains a governed utility, not an uncontrolled cost center.**

---

## 📦 Scope

### ✅ Responsibilities

- 🧾 Record token usage for every AI interaction
- 🚦 Enforce per-tenant AI token limits defined by plan
- 🧷 Attach token usage metadata to Event Journal entries
- 🧮 Maintain rolling token counters (daily and monthly)
- ⛔ Block AI execution when plan limits are exceeded
- 📈 Provide usage telemetry to the Internal Admin Control Center
- 💰 Maintain per-request cost estimation (optional Phase 1)

### 🚫 Out of Scope

- 🤖 AI inference or prompt execution itself
- 🔎 Vector search or embeddings storage
- 📚 Retrieval pipelines or RAG indexing
- 🧠 LLM decision logic
- 🔁 Compute loops involving AI within dispatch or routing

---

## 🏗️ Architecture

AI requests are routed through a **metering interceptor** before and after the LLM call.

### 🔁 Request Flow (Diagram)

```mermaid
sequenceDiagram
	autonumber
	participant U as User / Command Center
	participant G as API Gateway
	participant M as AI Budgeting & Metering
	participant O as AI Orchestrator
	participant L as LLM Provider
	participant EJ as Event Journal

	U->>G: AI request
	G->>M: Check eligibility + budget
	M->>M: Read counters (daily/monthly)
	alt Budget exceeded
		M-->>G: Reject (deterministic error)
		M->>EJ: Append AITokenLimitExceeded
		G-->>U: 4xx (limit exceeded)
	else Budget available
		M-->>O: Allow + pass budget context
		O->>L: Execute prompt
		L-->>O: Response + token metadata
		O-->>M: Tokens used
		M->>M: Atomically update counters
		M->>EJ: Append AITokenUsageRecorded
		O-->>G: Response
		G-->>U: AI response
	end
```

### 🧠 Core Logic

1. Incoming AI request is intercepted
2. Budget check performed using plan limits + rolling counters
3. If within limits, request is allowed
4. LLM execution happens in orchestrator
5. Token usage metadata returns
6. Metering layer updates counters **atomically**
7. Event Journal records AI usage

**Hard rules:**

- AI cannot run if token budget is exceeded
- token usage must always be recorded before response completes
- no silent bypass of the metering layer

---

## 🗃️ Data Dependencies

- `ai_requests`
- `ai_token_usage`
- `usage_counters`
- `plans`
- `tenant_plan_state`
- `event_journal`

Optional Phase 1:

- `ai_model_cost_catalog` (static cost mapping)

---

## ⬆️ Upstream Inputs

- Command Center Interface
- API Gateway & Plan Enforcement
- AI Orchestrator (LLM request handler)

## ⬇️ Downstream Outputs

- Event Journal (AI usage events)
- Internal Admin Control Center (usage dashboards)
- Billing pipeline (future expansion)

---

## 🔌 Interfaces

### 🧩 Internal APIs

- `POST /ai/execute`
- `GET /ai/usage/summary`
- `GET /ai/usage/history`
- `POST /ai/usage/reset` (admin only)

*(AI execution endpoint is internal and invoked via orchestration layer.)*

### 📣 Events Emitted

- `AIRequestStarted`
- `AIRequestCompleted`
- `AITokenUsageRecorded`
- `AITokenLimitExceeded`
- `AIRequestBlocked`

---

## 🚨 Failure Modes

- 🧾 Missing token metadata from LLM provider
- 🔁 Token counter drift due to concurrent requests
- 🧩 Misconfigured plan token limits
- 🚫 AI requests bypassing metering interceptor
- 🔂 Malformed prompt causing repeated retries

### 🧯 Mitigations

- atomic token counter updates (single-row or partitioned counters)
- provider token usage validation + sanity checks
- strict gateway routing (all AI calls must pass interceptor)
- fallback estimation if provider metadata is unavailable

---

## 📈 Observability

### 📊 Metrics

- `ai_requests_total`
- `ai_tokens_consumed`
- `ai_token_limit_exceeded`
- `ai_request_latency_ms`
- `ai_cost_estimate_per_tenant`

### 🧾 Logs

- `AIRequestStarted`
- `AIRequestCompleted`
- `AITokenUsageRecorded`
- `AITokenLimitExceeded`

Each log includes:

- `tenant_id`
- `user_id`
- `request_id`
- `ai_model`
- `token_count`

### 📉 Budget / Spend Snapshot (Template)

| Tenant | Plan budget (month) | Tokens used (month) | Projected month-end | Notes |
| --- | --- | --- | --- | --- |
| <tenant> | <fill> | <fill> | <fill> | <fill> |

---

## 🔐 Security & Governance

- 🧷 Tenant isolation via `tenant_id` + RLS
- 🧾 Token budgets tied to plan limits
- 🔒 AI requests must originate from authenticated sessions
- 🚫 AI execution cannot bypass the gateway metering layer
- 📜 Token usage is journaled for audit traceability

### ✅ Governance Checklist

- [ ]  Budget check happens before LLM execution
- [ ]  Counter updates are atomic and idempotent
- [ ]  Every AI request has a `request_id` propagated end-to-end
- [ ]  Usage is written to Event Journal
- [ ]  Limit exceeded results are deterministic and auditable

---

## ⚙️ Scalability Considerations

- token counters updated via lightweight atomic operations
- metering service stateless and horizontally scalable
- usage summaries cached for dashboard queries
- provider cost catalog stored locally to avoid external dependency during accounting

---

## 🔗 Related Specifications

(Relation → Spec Registry)

---

## 🧰 Operational Runbooks

(Relation → Runbooks)

---

## 📝 Change History

- v1.0 Initial implementation with token usage accounting
- v1.1 Added plan-based token caps
- v1.2 Added cost estimation and admin usage visibility