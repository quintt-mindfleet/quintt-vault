---
title: Repository Governance & Delivery Model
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-REPO-001-Repository-Governance-and-Delivery-Model-v1.0.md
tags: [distributor-os, spec, migrated-from-notion]
---
# Repository Governance & Delivery Model

AI summary: The governance model for MindFleet's multi-repo architecture aims to enforce clean service boundaries, maintain API contract stability, and enable independent scaling. It outlines repository responsibilities, branch strategies, pull request governance, and cross-repository contract management. Each repository has defined ownership and must adhere to security and tenant isolation rules, ensuring independent deployment and observability across services.
Changelog: v1.0 — Initial draft.
Component: Internal Admin Control Center (../../Architecture/System%20Components/Internal%20Admin%20Control%20Center%2031976485bdd6806e8030ca70b8dc90a0.md)
Created time: March 7, 2026 2:37 AM
Doc ID: SPEC-REPO-001
Effective Date: March 7, 2026
Last edited time: March 7, 2026 6:52 PM
Owner: Quintuple Technology
Reviewers: Quintuple Technology
Status: Approved
Type: Product Specification
Version: v1.0

<aside>
🧭

**Repository Governance & Delivery Model**

Purpose: enforce clean service boundaries, protect deterministic execution, keep API contracts stable, reduce CI blast radius, and enable independent scaling.

</aside>

---

## 🎯 Intent

Define the governance model, repository structure, release discipline, and operational rules for MindFleet’s phased multi-repo architecture.

The objective is to:

- 🧱 enforce clean service boundaries
- 🔒 protect deterministic execution components
- 📜 maintain API contract stability across repositories
- 💥 reduce CI blast radius
- 📈 enable independent infrastructure scaling
- 👥 support multi-team engineering growth

This specification operationalizes the architectural decision documented in **ADR-REPO-001**.

The repository architecture must ensure that:

- ✅ deterministic core services remain stable
- ⚙️ routing compute infrastructure scales independently
- 🤖 AI orchestration remains isolated from operational execution
- 🔁 frontend and backend evolve without contract drift

---

## 🧩 Scope

This specification governs:

- repository topology
- repository ownership
- branch and release management
- cross-repository dependency management
- API contract governance
- CI/CD standards
- deployment promotion flows
- rollback strategy
- operational monitoring across repositories

Repositories covered under this governance model:

Phase 1 repositories:

- `mindfleet-frontend`
- `mindfleet-api`
- `mindfleet-routing`
- `mindfleet-infra`

Phase 2 repositories:

- `mindfleet-ai`
- `mindfleet-contracts`

The governance rules apply to all future services added to the MindFleet architecture.

---

## 🏗️ Architecture

### 🗂️ Repository Topology

The MindFleet system uses a **service-oriented multi-repo architecture**.

```
mindfleet-frontend
mindfleet-api
mindfleet-routing
mindfleet-infra
mindfleet-ai (Phase 2)
mindfleet-contracts (Phase 2)
```

Each repository corresponds to a bounded architectural domain.

<aside>
🧠

**Rule of thumb**: bounded domain = repo boundary. If the ownership team changes, it usually deserves its own repo.

</aside>

---

### 🧭 Service Interaction Model (Diagram)

```mermaid
flowchart TB
	FE["mindfleet-frontend<br>Web App + Staff UI"] --> API["mindfleet-api<br>Deterministic workflows"]
	API --> ROUTE["mindfleet-routing<br>Workers + OSRM"]
	API --> AI["mindfleet-ai (Phase 2)<br>Orchestration + prompts"]
	CONTRACTS["mindfleet-contracts (Phase 2)<br>OpenAPI + Schemas"] -. "contract-first" .-> FE
	CONTRACTS -. "contract-first" .-> API
	CONTRACTS -. "contract-first" .-> ROUTE
	CONTRACTS -. "contract-first" .-> AI
```

Key constraints:

- 🚫 Direct cross-repository source imports are prohibited.
- 📦 All service communication must be **contract-first** (versioned schemas).

---

### 📌 Repository Responsibilities

#### 🖥️ mindfleet-frontend

Responsibilities:

- web application
- staff execution UI
- command center interface
- design system
- frontend observability
- frontend test harness

Layer classification: **Frontend**

---

#### 🧠 mindfleet-api

Responsibilities:

- deterministic operational workflows
- authentication and session management
- dispatch planning orchestration
- inventory and invoice APIs
- tenant-scoped business logic
- event journal writes

Layer classification: **Backend**

<aside>
🔒

**Hard rule**: AI orchestration must not execute operational mutations.

</aside>

---

#### ⚙️ mindfleet-routing

Responsibilities:

- routing gateway
- route computation workers
- OSRM integration
- distance caching
- route optimization services

Layer classification: **Routing Engine / Worker**

Important rule: routing infrastructure must remain deployable independently from API.

---

#### 🏗️ mindfleet-infra

Responsibilities:

- infrastructure as code
- deployment environment configuration
- CI/CD pipeline definitions
- observability stack configuration
- secrets management templates

Layer classification: **Infrastructure**

---

#### 🤖 mindfleet-ai (Phase 2)

Responsibilities:

- AI orchestration control plane
- prompt registry
- AI tool invocation governance
- token metering
- LLM provider routing
- explanation generation

Layer classification: **AI Layer**

<aside>
⛔

**Important constraint**: AI must not participate in deterministic compute loops.

</aside>

---

#### 📜 mindfleet-contracts (Phase 2)

Responsibilities:

- OpenAPI specifications
- JSON schema definitions
- event schema registry
- generated client SDK artifacts
- version compatibility validation

Layer classification: **API Contracts**

---

## 🌿 Branch Strategy

Standard branch model:

```
main
develop
feature/*
release/*
hotfix/*
```

Branch definitions:

- `main`: Production-ready code only.
- `develop`: Integration branch for upcoming releases.
- `feature/*`: Short-lived branches for feature development.
- `release/*`: Staging preparation branches.
- `hotfix/*`: Emergency production fixes.

```mermaid
flowchart LR
	F[feature/*] --> D[develop]
	D --> R[release/*]
	R --> M[main]
	M --> H[hotfix/*]
	H --> M
```

---

## ✅ Pull Request Governance

Rules:

- ⛔ direct commits to `main` prohibited
- 👀 minimum two code reviews required
- 🧪 CI pipeline must pass before merge
- 🛡️ protected branches enforced

CODEOWNERS configuration must be enforced for ownership and review routing.

---

## 🚀 Environment Promotion Model

Environments:

```
dev
staging
production
```

Promotion flow:

```
feature → develop → staging → production
```

Rules:

- Dev: automatic deployment on merge to `develop`.
- Staging: manual approval required.
- Production: release manager approval required.

```mermaid
sequenceDiagram
	autonomous Dev
	participant Dev as Dev
	participant Staging as Staging
	participant Prod as Production
	Dev->>Staging: Promote (manual approval)
	Staging->>Prod: Promote (release manager)
```

---

## 🧪 CI/CD Pipeline Standard

Each repository must include standardized CI stages:

1. Lint
2. Type validation
3. Unit tests
4. Contract validation
5. Build artifact creation
6. Deployment pipeline execution

Routing and API repositories must include additional integration tests.

<aside>
🧯

**Blast radius principle**: a change in one repo should only rebuild/redeploy what that repo owns, unless an intentional contract change requires coordinated rollout.

</aside>

---

## 📜 Cross-Repository Contract Governance

All service interfaces must follow **contract-first design**.

Contracts must be defined in:

```
mindfleet-contracts
```

Rules:

- API changes require schema updates
- backward compatibility required for one release cycle
- breaking changes require version bump
- contract validation enforced in CI

Frontend clients must be generated from contract definitions.

---

## 👥 Repository Ownership

Each repository must have an assigned ownership group.

| Repository | Owner |
| --- | --- |
| mindfleet-frontend | Frontend Team |
| mindfleet-api | Platform Team |
| mindfleet-routing | Infrastructure Team |
| mindfleet-infra | DevOps Team |
| mindfleet-ai | AI Platform Team |
| mindfleet-contracts | Platform Architecture |

Ownership ensures:

- code review accountability
- architectural discipline
- operational reliability

---

## 🔐 Security and Tenant Isolation

Repositories must enforce tenant isolation guarantees.

Rules:

- `tenant_id` must be included in all backend queries
- frontend must never cache data across tenant contexts
- API contracts must enforce tenant-scoped responses

Cross-tenant data leakage is classified as **SEV1 security incident**.

---

## 🧷 Deployment Independence

Repositories must remain independently deployable.

Example scenarios:

- routing optimization improvement
- frontend UI release
- AI model provider change

These deployments must not require synchronized releases unless contract changes occur.

---

## 🔌 Interfaces

### API Interfaces

Defined via OpenAPI specifications.

Primary interface:

```
Frontend → API
```

Secondary interfaces:

```
API → Routing Engine
API → AI Orchestrator
```

Contracts must be versioned and validated in CI pipelines.

---

### Event Interfaces

Event-driven architecture used for internal state transitions.

Examples:

- DispatchPlanned
- DispatchApproved
- DispatchOverridden
- DeliveryCompleted
- InvoiceIssued

Event schemas must be documented in the contracts repository.

---

### Observability Interfaces

Repositories must emit telemetry events including:

- request latency
- error rate
- deployment version
- service health metrics

Observability systems aggregate telemetry across repositories.

---

## 🧨 Failure Modes

### Contract Drift

Frontend and backend deploy incompatible versions.

Mitigation:

- schema validation in CI
- version compatibility enforcement

---

### Cross-Repo Deployment Mismatch

Frontend deployed before compatible backend.

Mitigation:

- staging environment validation
- release promotion checks

---

### Routing Service Failure

Routing worker failure blocks dispatch planning.

Mitigation:

- worker pool redundancy
- retry queue mechanism

---

### AI Service Instability

AI orchestration failure affecting explanations.

Mitigation:

- AI layer optional fallback
- deterministic core unaffected

---

### CI Pipeline Fragmentation

Different repositories using inconsistent CI processes.

Mitigation:

- standardized CI templates maintained in infrastructure repository

---

## 📈 Observability

Each repository must emit telemetry covering:

Operational metrics:

- request latency
- error rate
- throughput
- queue depth
- deployment version

Monitoring systems must support:

- cross-repository trace correlation
- deployment impact analysis
- service dependency visualization

Alerting thresholds must be configured for:

- API error rate spikes
- routing worker queue backlog
- authentication failures
- frontend error surges

Observability dashboards must allow operational teams to diagnose incidents spanning multiple repositories.