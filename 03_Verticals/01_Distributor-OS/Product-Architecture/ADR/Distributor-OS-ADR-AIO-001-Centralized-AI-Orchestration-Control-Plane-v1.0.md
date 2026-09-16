---
title: Centralized AI Orchestration Control Plane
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-AIO-001-Centralized-AI-Orchestration-Control-Plane-v1.0.md
tags: [distributor-os, adr, migrated-from-notion]
---
# Centralized AI Orchestration Control Plane

ADR ID: ADR-AIO-001
AI summary: Centralize all LLM-backed features behind a governed AI control plane (gateway + policy + orchestrator + provider routing) to enforce budgets, permissions, observability, fallbacks, and structured execution; prohibit direct feature/provider integrations.
Components: API Gateway & Plan Enforcement, AI Budgeting & Token Metering, AI Orchestration Control Plane
Consequences: Positive: consistent prompt governance; centralized budget/safety enforcement; easier provider swap/fallback; better observability + cost attribution; cleaner boundary between AI surfaces and deterministic execution.

Negative: more infrastructure/abstraction upfront; feature teams must integrate through the governed layer; control-plane outages become a critical incident domain.
Context: Existing governance ADRs already lock the AI boundary: AI is read-first, suggest-only, and cannot directly mutate deterministic operational state. AI usage must be metered, budgeted, and observable.

The broader architecture defines a control-plane pattern where tenant requests flow through an AI gateway, policy engine, orchestrator, and then the selected provider. The system assumes structured execution: Intent → Tool Plan → Validation → Execution → Journal → Memory Update (not free-form chat access).

Without a formal ADR for the control-plane topology, risks include provider-specific logic leaking into product code, inconsistent prompt governance, fragmented budget enforcement, uncontrolled tool invocation, and inconsistent fallback/kill-switch behavior.
Created time: March 7, 2026 3:35 PM
Date: March 7, 2026
Decision Detail: Adopt a centralized AI orchestration control plane as the only sanctioned execution path for LLM-backed features. All AI requests must flow through the orchestrator (no direct frontend-to-provider and no feature-level provider SDK calls). The control plane owns prompt/template selection, model routing, budget enforcement, tool-plan generation, policy/permission checks, observability, journaling, fallbacks, and kill-switches. Tool invocation is explicitly permissioned and policy-gated; deterministic backends remain the authority for state mutations.
Last edited by: Quintuple Technology
Last edited time: March 7, 2026 5:49 PM
Related Specs: AI Orchestration Control Plane, AI Budgeting & Token Metering, API Gateway & Plan Enforcement
Status: Accepted

<aside>
🛡️

**ADR-AIO-001 — Centralized AI Orchestration Control Plane**

- Goal: governance-first AI execution with **budgeting, auditability, and kill-switches**
- Principle: **no direct feature → provider access**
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

Route every AI request through a **single orchestration layer** that validates intent, plans tools, enforces policy/budget, journals, and applies fallbacks.

</aside>

### Control-plane topology

```mermaid
graph LR
	U["Tenant / User"] --> FE["Product UI / Feature"]
	FE --> GW["AI Gateway"]
	GW --> PE["Policy Engine\n(permissions + guardrails)"]
	PE --> ORCH["Orchestrator\n(intent → plan → validate → execute)"]
	ORCH --> ROUTE["Provider Router\n(cost/latency/capability)"]
	ROUTE --> LLM["LLM Provider(s)"]
	ORCH --> TOOLS["Approved Tools / APIs\n(deterministic validation)"]
	ORCH --> J["Journal + Observability\n(traces, costs, events)"]
	ORCH --> MEM["Memory Update\n(governed)"]
	LLM --> ORCH
	TOOLS --> ORCH
	ORCH --> FE
```

### Governed execution pipeline (canonical)

```mermaid
sequenceDiagram
	participant F as Feature
	participant G as AI Gateway
	participant P as Policy Engine
	participant O as Orchestrator
	participant R as Provider Router
	participant L as LLM Provider
	participant T as Tools/APIs
	participant J as Journal
	F->>G: Request + context
	G->>P: Evaluate permissions + guardrails
	P->>O: Allowed intents + constraints
	O->>R: Select provider/model
	R->>L: Prompt + tool schema
	L-->>O: Intent + tool plan
	O->>P: Validate plan against policy/budget
	O->>T: Execute approved tools (deterministic)
	O->>J: Persist trace + costs + events
	O-->>F: Normalized response (+ fallback if needed)
```

### What the control plane owns

- 🔐 **Permissions + policy gating** (tool allowlist, mutation rules)
- 💰 **Budgeting + metering** (tenant limits, cost attribution)
- 🧩 **Prompt governance** (templates, versioning)
- 🔁 **Fallbacks + kill-switch** (provider outage, budget exhaustion)
- 🧾 **Journaling + observability** (audit trail, traces)

## Context

Existing governance ADRs already lock the AI boundary: AI is read-first, suggest-only, and cannot directly mutate deterministic operational state. AI usage must be metered, budgeted, and observable.

However, the broader architecture also defines a control-plane pattern where tenant requests flow through an AI gateway, policy engine, orchestrator, and then the selected provider. The architecture assumes structured execution of `Intent → Tool Plan → Validation → Execution → Journal → Memory Update`, not free-form chat access. 
Economic architecture

Without a formal ADR for the control-plane topology, the system risks:

- provider-specific logic leaking into product code
- inconsistent prompt governance
- fragmented budget enforcement
- uncontrolled tool invocation paths
- inability to apply consistent fallback and kill-switch logic

## Decision

MindFleet will adopt a **centralized AI orchestration control plane** as the only sanctioned execution path for LLM-backed features.

### Decision Details

1. **All AI requests must pass through a single orchestration layer**
    - no direct frontend-to-provider access
    - no feature-level direct provider SDK calls
    - no bypass of policy or budget checks
2. **The control plane owns**
    - prompt template selection
    - model/provider routing
    - tenant-level budget enforcement
    - response normalization
    - structured tool-plan generation
    - observability and request journaling
    - provider fallback logic
    - feature gating / kill-switch behavior
3. **AI requests must be structured around governed execution**
    - user intent
    - validated tool/action plan
    - deterministic API/tool invocation
    - explicit journal trail
    - optional narrative/explanation output
4. **Tool invocation is permissioned and policy-gated**
    - AI cannot call arbitrary backend surfaces
    - only approved tools/actions may be invoked
    - destructive or state-mutating actions still require deterministic backend validation and approval rules
5. **Provider selection remains a routing concern of the control plane**
    - heavy reasoning, long context, low-cost routine, and fallback modes are decided centrally
    - provider choice must be deterministic from policy and context, not ad hoc by feature owner
6. **Graceful degradation is required**
    - provider outage, budget exhaustion, or malformed output must degrade AI features without affecting deterministic operational flows

## Alternatives Considered

### 1. Feature-specific AI integrations

Rejected.

This creates policy drift, duplicated budgeting logic, fragmented prompts, and inconsistent observability.

### 2. Direct free-chat model with no structured tool orchestration

Rejected.

This weakens governance, reduces auditability, and increases mutation risk.

### 3. Provider-specific orchestration inside each module

Rejected.

This increases coupling and makes fallback, cost controls, and testing inconsistent.

## Consequences

### Positive

- Stronger prompt governance
- Centralized budget and safety enforcement
- Easier provider replacement and fallback management
- Better observability and cost attribution
- Cleaner contract between AI surfaces and deterministic backend execution

### Negative

- More infrastructure and abstraction up front
- Feature teams must integrate through a governed layer rather than directly
- Control-plane failures become an important incident domain

### Follow-on Requirements

- AI request and AI limit tables
- provider routing rules
- fallback policy
- feature-flag integration
- prompt versioning model
- runbook for provider outage and AI budget exhaustion