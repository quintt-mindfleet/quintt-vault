---
title: MindFleet Repository Architecture Strategy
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-REPO-001-MindFleet-Repository-Architecture-Strategy-v1.0.md
tags: [distributor-os, adr, migrated-from-notion]
---
# MindFleet Repository Architecture Strategy

ADR ID: ADR-REPO-001
AI summary: MindFleet will adopt a multi-repo architecture to support a governance-first, multi-tenant operating system. This structure ensures independent deployment, clear ownership, and predictable costs while isolating operational domains. Key repos include frontend, API, routing, AI, and infrastructure, with strict governance rules to maintain boundaries and prevent coupling. Positive outcomes include stronger architectural boundaries and better cost control, while challenges involve mandatory contract discipline and slower cross-repo changes. A phased rollout is recommended if execution capacity is limited.
Consequences: Positive: strong boundaries, lower blast radius, independent scaling, clearer ownership, better cost control. Negative: contract discipline mandatory, slower cross-repo refactors, heavier dev setup, shared-library temptation. Mitigations: introduce contracts repo, auto-generate clients, standardize CI templates, enforce ADR for boundary changes.
Context: MindFleet is being rebuilt as a governance-first, multi-tenant, deterministic operating system with clear separation between: deterministic operational core; routing compute infrastructure; AI orchestration layer; frontend execution surface; infrastructure / deployment control plane. Designed for: 1000+ tenant scale, independent operational domains, strict ownership boundaries, predictable infra cost, high release safety. Repo model must support: independent deployment of compute-heavy services, isolated failure domains, clean CI boundaries, strong code ownership, future team specialization.
Created time: March 7, 2026 2:25 AM
Date: March 7, 2026
Decision Detail: Decision: adopt a contract-first multi-repo architecture with core repos (frontend, api, routing, ai, infra) and optional (contracts, docs). Governance rules: keep deterministic core out of AI, isolate routing cadence, contract-first integration, infra governed separately.
Last edited by: Quintuple Technology
Last edited time: March 7, 2026 2:28 AM
Status: Accepted

## Context 🧭

<aside>
🧩

**Decision type:** Governance + delivery architecture

**Drivers:** 1000+ tenant scale, strict ownership, predictable cost, high release safety

</aside>

### Platform surfaces to keep isolated

- 🧠 deterministic operational core
- 🛰️ routing compute infrastructure
- 🤖 AI orchestration layer
- 🖥️ frontend execution surface
- ⚙️ infrastructure / deployment control plane

### Non-negotiable system goals

- 📈 1000+ tenant scale
- 🧱 independent operational domains
- 🔐 strict ownership boundaries
- 💸 predictable infra cost
- 🧯 high release safety

### Repository structure must enable

- 🚀 independent deployment of compute-heavy services
- 🧨 isolated failure domains
- 🧪 clean CI boundaries
- 👥 strong code ownership
- 🧑‍🔧 future team specialization

### Candidates

#### Option A — Monorepo

**Advantages**

- easier refactoring across modules
- single dependency graph
- unified versioning
- simpler initial setup
- easier shared type and contract reuse

**Disadvantages**

- CI pipelines become heavy as system grows
- routing / AI / frontend changes share one release surface
- weak ownership boundaries
- higher blast radius from bad merges
- increased risk of accidental coupling
- difficult infra isolation for cost-heavy services

#### Option B — Multi-Repo

**Advantages**

- clear service ownership
- isolated deployment pipelines
- independent infra scaling
- smaller CI scope per service
- stronger security and access boundaries
- better fit for routing / AI / frontend divergence

**Disadvantages**

- cross-repo contract management required
- harder large-scale refactors
- shared type reuse becomes more deliberate
- version compatibility discipline becomes mandatory

### Why this is governance-critical for MindFleet

- routing is infra-sensitive and compute-heavy
- AI orchestration has separate governance and budget controls
- frontend must evolve independently from backend compute
- infra must remain cleanly separable from product code
- deterministic core must not get entangled with AI code paths

```mermaid
flowchart TB
	U["Tenant requests"] --> FE["Frontend<br>(mindfleet-frontend)"]
	FE --> API["Deterministic API Core<br>(mindfleet-api)"]
	API --> ROUTE["Routing Compute<br>(mindfleet-routing)"]
	API --> AI["AI Orchestration<br>(mindfleet-ai)"]
	INFRA["IaC + CI/CD Templates<br>(mindfleet-infra)"] -. deploys .-> FE
	INFRA -. deploys .-> API
	INFRA -. deploys .-> ROUTE
	INFRA -. deploys .-> AI
	CONTRACTS["Contract Registry<br>(mindfleet-contracts)"] --> FE
	CONTRACTS --> API
	CONTRACTS --> AI
```

This makes repository structure a governance decision, not a convenience decision.

---

## Decision

Adopt a **multi-repo architecture** for MindFleet.

### Canonical repo set

### 1. `mindfleet-frontend`

Purpose:

- web frontend
- staff execution UI
- design system
- frontend observability
- frontend test harness

### 2. `mindfleet-api`

Purpose:

- core backend APIs
- auth/session middleware
- deterministic business workflows
- tenant-safe API contracts
- event journal writes

### 3. `mindfleet-routing`

Purpose:

- routing gateway
- worker pool
- OSRM integration
- route cache generation
- dispatch geometry compute

### 4. `mindfleet-ai`

Purpose:

- AI orchestration control plane
- prompt registry
- tool invocation governance
- token metering integration
- explanation generation

### 5. `mindfleet-infra`

Purpose:

- infrastructure as code
- deployment environments
- CI/CD shared modules
- observability stack definitions
- secrets and runtime topology templates

### Optional later repos

### 6. `mindfleet-contracts`

Purpose:

- OpenAPI specs
- shared JSON schemas
- generated client/server types
- event schema definitions

### 7. `mindfleet-docs`

Purpose:

- generated technical docs
- release notes
- architecture exports
- operational policy templates

### Hard governance rules

### Rule 1 — No shared business logic across repos by copy-paste

Shared contracts must be versioned artifacts, not ad hoc duplication.

### Rule 2 — Deterministic core remains outside AI repo

`mindfleet-ai` may orchestrate or explain, but must not own operational mutation logic.

### Rule 3 — Routing remains isolated from API release cadence

Routing performance fixes, worker tuning, and OSRM changes must be deployable independently.

### Rule 4 — Frontend and backend communicate through contract-first integration

No implicit type-sharing through direct source imports across repos.

### Rule 5 — Infra changes are governed separately

Infra must remain reviewable independently from application feature work.

### Execution model

Use **contract-first multi-repo**, not ad hoc multi-repo.

That means:

- OpenAPI / schema registry governs interfaces
- generated clients are published/versioned
- CI validates compatibility before merge
- breaking changes require explicit version bump + approval

---

## Alternatives Considered

### Alternative 1 — Full Monorepo

**Rejected** for long-term system truth.

Why rejected:

- routing, AI, frontend, and infra have different scaling and release profiles
- CI cost and blast radius will grow quickly
- weak boundaries invite architectural drift
- AI and deterministic core separation becomes harder to enforce operationally

This would optimize for early convenience but create governance debt.

### Alternative 2 — Monorepo now, split later

**Partially viable but not preferred**.

Why not preferred:

- split-later migrations are usually expensive
- ownership boundaries get socially established before technically enforced
- shared imports and hidden dependencies accumulate quickly
- repo split during customer growth is risky

This is only acceptable if the team is extremely small and speed is the only variable. That is not the architecture posture MindFleet is targeting.

### Alternative 3 — Hybrid model with application monorepo + infra separate

Example:

- monorepo for frontend/api/ai
- separate routing
- separate infra

**Better than full monorepo, but still structurally weak**.

Why not chosen:

- API and AI still risk coupling
- frontend and backend CI remain entangled
- deterministic core governance remains less explicit than required

---

## Consequences

### Positive Consequences

### 1. Stronger architectural boundaries

This directly supports the deterministic-core-first model.

### 2. Lower blast radius

A frontend failure does not contaminate routing release cadence.

An AI experiment does not touch dispatch compute.

### 3. Independent scaling

Routing infra, AI infra, and product APIs can scale according to actual workload.

### 4. Cleaner ownership

Future teams can own:

- frontend
- platform/backend
- routing
- AI/control plane
- infrastructure

without repo-level ambiguity.

### 5. Better cost control

Heavy CI and infra workloads stay isolated.

Routing and AI cost can be measured independently.

### Negative Consequences

### 1. Contract discipline becomes mandatory

You must invest early in schema/version governance.

### 2. Cross-repo changes become slower

Large refactors need coordination across repos.

### 3. Developer setup is slightly heavier

Local development requires better tooling and environment orchestration.

### 4. Shared library temptation increases

If unmanaged, teams will create uncontrolled shared packages.

This must be prevented.

### Mitigations

### Mitigation A — Introduce `mindfleet-contracts`

Use this as the canonical interface repo once API surface stabilizes.

### Mitigation B — Generate clients automatically

Do not hand-maintain frontend API types in parallel.

### Mitigation C — Standardize CI/CD templates

Centralize reusable pipeline patterns in `mindfleet-infra`.

### Mitigation D — Enforce ADR for repo-boundary changes

Any service boundary collapse or shared-package introduction requires an ADR.

---

## Recommendation

Adopt **multi-repo now**, not later.

This is the correct decision because MindFleet is not a simple SaaS web app. It is a **multi-surface operational platform** with materially different runtime and governance characteristics across:

- frontend
- deterministic API core
- routing compute
- AI orchestration
- infrastructure

A monorepo would optimize for convenience while increasing future architecture debt, CI cost, and boundary erosion.

---

## Stronger Alternative

If execution capacity is constrained in the next 30–45 days, use a **phased multi-repo rollout**:

### Phase 1

Create immediately:

- `mindfleet-frontend`
- `mindfleet-api`
- `mindfleet-routing`
- `mindfleet-infra`

Keep AI orchestration temporarily inside `mindfleet-api` as a clearly isolated module.

### Phase 2

Extract to:

- `mindfleet-ai`
- `mindfleet-contracts`

This reduces immediate overhead while preserving the correct target architecture.

This phased model is stronger than forcing full repo fragmentation on day one if team bandwidth is thin.