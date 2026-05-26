---
title: Distributor OS — System Architecture
type: vertical-kb
status: migrated-review-pending
canon_version: v1.0
last_updated: 2026-05-21
migrated_from: https://www.notion.so/31976485bdd681fcbe91d49d26397488
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - ctopod
related:
  - "[[Engineering-and-Technology-Blueprint-v1.0]]"
  - "[[Distributor-OS-Master-KB-v1.0]]"
  - "[[Distributor-OS-Data-Model-and-RLS-v1.0]]"
  - "[[8-Layer-Architecture]]"
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Distributor-OS-System-Architecture-v1.0.md
tags: [distributor-os, system-architecture, mermaid, migrated-from-notion, review-pending]
---

> [!note]
> Migrated from Notion (Architecture page) to Quintuple-KB vault on 2026-05-21. Status: **migrated-review-pending**. Layer mapping should be verified by Mano (Engineering Architect) and reconciled with the canonical [[8-Layer-Architecture]] document. Per-component registries (Frontend, Backend, API, Worker, Database, Routing, AI components) remain in their respective GitHub engineering documentation and are not part of this vault file.

## Intent

This document is the canonical entry point to the MindFleet / Distributor OS system architecture. It defines the layered system topology, the request and orchestration paths between layers, and the documentation standard every component within each layer must follow.

It is intentionally a topology document. The per-component specifications (one per box in the diagram) live in the Distributor OS GitHub engineering documentation, not in the vault.

## System Architecture Diagram

```mermaid
flowchart TB
	U["Users"] --> FE["Frontend\nWeb / Mobile"]

	%% Primary ingress
	FE --> GW["API Layer\nAPI Gateway (Auth + Tenant Context + Rate Limits + Plan Enforcement)"]
	GW --> SVC["Backend Services\nDeterministic business APIs"]

	%% Routing compute (sync control, async heavy compute)
	SVC --> RGW["Routing Gateway\nJob creation + validation"]
	RGW -->|"async"| Q["Worker Layer\nQueues + Jobs"]
	Q --> WK["Worker Pool\nRouting / heavy compute"]
	WK --> DB["Database Layer\nPostgres + RLS + Cache"]
	SVC -->|"sync"| DB

	%% AI as governed overlay
	GW --> AICP["AI Control Plane\nPrompt governance + Model routing + Budget + Tool validation"]
	AICP --> LLM["LLM Providers\n(OpenAI / Azure / etc.)"]
	AICP --> DB
	AICP --> TOOLS["Deterministic Tools\nBackend APIs / Jobs"]
	TOOLS --> SVC

	%% Cross-cutting concerns
	OBS["Observability\nLogs + Metrics + Traces"] -.-> FE
	OBS -.-> GW
	OBS -.-> SVC
	OBS -.-> RGW
	OBS -.-> WK
	OBS -.-> AICP
	OBS -.-> DB

	SEC["Security & Compliance\nRLS, DPDPA, Audit"] -.-> GW
	SEC -.-> SVC
	SEC -.-> AICP
	SEC -.-> DB
```

### How to read this

- Start at **Frontend** and follow the request path down to **Database**.
- **Routing Engine** determines orchestration and policy-driven paths.
- **AI Layer** contains models, prompts, context, guardrails, and evaluation.

## Layer Definitions

Each layer below is summarised at the topology level. Per-component documentation (Owner, Purpose, Interfaces, Dependencies, SLO/SLA, Security notes) is maintained in the Distributor OS GitHub engineering documentation, not duplicated here.

### Frontend Layer

User-facing surfaces (Web and Mobile). All user requests originate here and travel through the API Layer; the Frontend never reaches the Backend Services Layer, Routing Gateway, AI Control Plane, or Database directly.

🟡 TBC — verify with Mano: full list of Frontend components and their owners (currently maintained as a Notion database; needs vault-side index or explicit GitHub pointer).

### API Layer (API Gateway)

The single ingress point for all client requests. Responsible for:
- Authentication
- Tenant context resolution (binding every request to its `tenant_id`)
- Rate limits
- Plan enforcement

Routes to either Backend Services (deterministic business APIs) or the AI Control Plane (governed AI invocations).

🟡 TBC — verify with Mano: enumeration of API Gateway components.

### Backend Services Layer

Deterministic business APIs. Synchronous reads/writes against the Database Layer. Initiates asynchronous compute by handing work to the Routing Gateway.

🟡 TBC — verify with Mano: enumeration of Backend services.

### Worker Layer

Queues and worker pool. Receives jobs from the Routing Gateway, performs routing and heavy compute, persists results to the Database Layer.

🟡 TBC — verify with Mano: enumeration of worker types and queue topology.

### Database Layer

Postgres with Row-Level Security (RLS) and cache. Authoritative system of record. Every read and write is bound to a tenant context. See [[Distributor-OS-Data-Model-and-RLS-v1.0]] for the canonical tenant isolation pattern.

🟡 TBC — verify with Mano: enumeration of database components, caches, and replication topology.

### Routing Engine Layer

Sync control plane for routing decisions. The Routing Gateway validates and creates jobs synchronously; heavy compute executes asynchronously through the Worker Layer.

🟡 TBC — verify with Mano: enumeration of Routing Engine components and policy registry.

### AI Layer (AI Control Plane)

Governed overlay over both the Database Layer and Backend Services. Responsibilities:
- Prompt governance
- Model routing
- Budget enforcement
- Tool validation

Invokes external LLM providers (OpenAI / Azure / etc.) and Deterministic Tools (Backend APIs / Jobs) through validated entry points. The AI Layer never bypasses the API Gateway, never writes to the Database outside policy, and never invokes tools without validation.

🟡 TBC — verify with Mano: enumeration of AI Control Plane components, prompt registry, and tool registry.

### Observability (Cross-cutting)

Logs, Metrics, Traces — applied across every layer (Frontend, API Gateway, Backend Services, Routing Gateway, Worker Pool, AI Control Plane, Database). Dotted lines in the diagram indicate observability instrumentation, not request flow.

🟡 TBC — verify with Mano: observability stack composition (collector, store, dashboard, alerting).

### Security & Compliance (Cross-cutting)

Row-Level Security (RLS), DPDPA compliance, audit trail — applied across the API Gateway, Backend Services, AI Control Plane, and Database Layer. Dotted lines in the diagram indicate policy enforcement, not request flow.

See also: [[Distributor-OS-Data-Model-and-RLS-v1.0]] for the canonical RLS pattern.

## Component Documentation Standard

Every component in every layer must carry the following fields, kept consistent:

- **Owner**
- **Purpose**
- **Interfaces** (in / out)
- **Dependencies**
- **SLO / SLA impact**
- **Security & compliance notes** (DPDPA, data classes)

This standard is enforced through the Distributor OS engineering governance process. See [[Distributor-OS-Engineering-Governance-v1.0]].

## Relationship to Quintuple 8-Layer Architecture

> [!note]
> This architecture was documented before Quintuple's canonical [[8-Layer-Architecture]] was locked. The layer mapping should be verified by Mano (Engineering Architect) and updated to align with the 8-Layer Architecture canonical document. Status: migrated-review-pending.

The MindFleet system architecture is a vertical-specific instantiation; the 8-Layer Architecture is the Quintuple-wide canonical layering. Reconciliation work items expected:

- Map MindFleet Frontend → 8-Layer Architecture corresponding layer
- Map MindFleet API Gateway → 8-Layer Architecture corresponding layer
- Map MindFleet Backend Services → 8-Layer Architecture corresponding layer
- Map MindFleet Worker Layer → 8-Layer Architecture corresponding layer
- Map MindFleet Database Layer → 8-Layer Architecture corresponding layer
- Map MindFleet Routing Engine → 8-Layer Architecture corresponding layer
- Map MindFleet AI Control Plane → 8-Layer Architecture corresponding layer
- Map MindFleet Observability and Security cross-cutting layers → 8-Layer Architecture corresponding layers

🟡 TBC — Mano + AG to author the mapping table as a child document under `03_Verticals/01_Distributor-OS/Product-Architecture/` once 8-Layer Architecture canonical document is referenced.
