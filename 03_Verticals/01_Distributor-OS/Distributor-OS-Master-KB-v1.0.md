---
title: Distributor OS — Master Knowledge Base
type: vertical-kb
status: migrated-review-pending
canon_version: v1.0
last_updated: 2026-05-21
migrated_from: https://www.notion.so/31976485bdd680868d81daf2c8f1886b
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - ctopod
  - masterpod
  - salespod
related:
  - "[[Engineering-and-Technology-Blueprint-v1.0]]"
  - "[[Business-Sales-and-GTM-Blueprint-v1.0]]"
  - "[[Finance-and-Capital-Operations-Blueprint-v1.0]]"
  - "[[Distributor-OS-System-Architecture-v1.0]]"
  - "[[Distributor-OS-Data-Model-and-RLS-v1.0]]"
  - "[[Distributor-OS-Engineering-Governance-v1.0]]"
  - "[[Distributor-OS-API-Governance-v1.0]]"
  - "[[Distributor-OS-ADR-Governance-v1.0]]"
  - "[[Distributor-OS-Runbook-Standard-v1.0]]"
  - "[[Distributor-OS-Programme-State-March-2026-v1.0]]"
vault_path: 03_Verticals/01_Distributor-OS/Distributor-OS-Master-KB-v1.0.md
tags: [distributor-os, master-kb, vertical-overview, migrated-from-notion, review-pending]
---

> [!note]
> Migrated and synthesized from the Notion Tech KB and PMO KB on 2026-05-21. This document is the **entry point** for everything under `03_Verticals/01_Distributor-OS/`. Per-component engineering specifications, individual API contracts, individual ADRs, individual runbooks, and the task/epic/portfolio databases remain in the Distributor OS GitHub repositories and are not duplicated into the vault.

## What This Folder Contains

`03_Verticals/01_Distributor-OS/` houses the canonical Quintuple-vault documentation for the **Distributor OS** vertical — the first commercial instantiation of MindFleet, governing Layer A's external platform reality. This folder contains:

- **Vertical-level governance documents**: architectural rules, data isolation doctrine, API standards, ADR framework, runbook standard.
- **Programme state snapshots**: point-in-time records of the build programme.
- **Cross-references** to the function blueprints (Engineering, Sales/GTM, Finance, Operations, CX) that govern Distributor OS execution at the Quintuple-function level.

What this folder does **not** contain:

- Per-component specs, per-endpoint API contracts, per-decision ADRs, per-incident runbooks — these live in the Distributor OS GitHub repositories' engineering documentation.
- Task / epic / portfolio / sprint tracking — these live in the operational execution tooling (currently GitHub / Asana).

---

## Distributor OS — Platform Overview

Distributor OS is the **Distribution Console** of MindFleet — the first vertical-specific deployment of the MindFleet AI-Native Operating System. Phase 1 scope is the COO Pod (operations / dispatch / routing / inventory / financial integrity for distributors).

The platform is a governance-first AI Operating System for distributors. It enforces:

- **Tenant isolation** at every layer (database via RLS, API via tenant-bound tokens).
- **Deterministic core** with **AI as governed overlay** (AI Control Plane).
- **Append-only audit trails** for financial and operational integrity.
- **Spec-first, ADR-binding engineering discipline**.

---

## System Architecture (reference)

Full architectural topology and layer definitions: [[Distributor-OS-System-Architecture-v1.0]].

Headline structure:

- Frontend (Web / Mobile) → API Gateway (Auth + Tenant Context + Rate Limits + Plan Enforcement)
- API Gateway → Backend Services (deterministic) OR AI Control Plane (governed AI)
- Backend → Routing Gateway (sync) → Worker Layer (async heavy compute)
- All persistence via Database Layer (Postgres + RLS + Cache)
- Cross-cutting: Observability (logs/metrics/traces) and Security & Compliance (RLS, DPDPA, Audit)

---

## Repository Architecture

The Distributor OS programme is organised across **eight repositories**, each owning a distinct architectural layer:

```text
MindFleet Distribution OS
├── Frontend Console          ← mindfleet-frontend
├── Backend Core              ← mindfleet-api
├── Routing & Worker Infra    ← mindfleet-routing
├── AI Control Plane          ← mindfleet-ai
├── Platform / Tenant Found.  ← mindfleet-platform
├── Staff App                 ← mindfleet-staff
├── Platform Reliability      ← mindfleet-infra
└── QA / Contract / E2E       ← mindfleet-qa
```

Each repository carries its own engineering documentation (component specs, runbooks, ADRs) governed by the standards in this folder.

---

## Build Status — Point-in-Time (March 2026)

The most recent snapshot of the build programme is [[Distributor-OS-Programme-State-March-2026-v1.0]] (as of 15 March 2026):

| Project | Status |
|---------|--------|
| Frontend Console | Active (20/20 tasks done) |
| Backend Core | Complete (19/20) |
| Routing & Worker Infra | Complete (20/20) |
| AI Control Plane | Complete (20/20) |
| Platform / Tenant Foundation | In Progress (12/14) |
| Staff App | Not Started (0/20) |
| Platform Reliability | Near Complete (19/21) |
| QA / Contract / E2E | Placeholder (1/1) |

🟡 TBC — current state as of 2026-05-21 to be reconciled by Mano. Active blockers from March 2026 (Staff App resource assignment, QA framework, missing due dates) should be re-validated.

---

## Knowledge Base Map

The Tech KB is organised into eight domains, each mapped to a canonical document or to engineering documentation in GitHub:

```mermaid
flowchart TB
  KB["Tech Knowledge Base"]

  KB --> ARCH["Architecture"]
  KB --> SPECS["Product Specifications"]
  KB --> ADR["Architecture Decisions (ADR)"]
  KB --> API["API Contracts"]
  KB --> DM["Data Model & RLS"]
  KB --> RUN["Runbooks & Operations"]
  KB --> REL["Release & Roadmap"]
  KB --> GOV["Engineering Governance"]
```

**Mapping to vault documents:**

- Architecture → [[Distributor-OS-System-Architecture-v1.0]]
- Product Specifications → GitHub (per-spec)
- ADR (framework) → [[Distributor-OS-ADR-Governance-v1.0]]; individual ADRs → GitHub
- API Contracts (governance) → [[Distributor-OS-API-Governance-v1.0]]; individual contracts → GitHub
- Data Model & RLS → [[Distributor-OS-Data-Model-and-RLS-v1.0]]
- Runbooks (standard) → [[Distributor-OS-Runbook-Standard-v1.0]]; individual runbooks → GitHub
- Release & Roadmap → 🟡 TBC — not yet migrated to vault
- Engineering Governance → [[Distributor-OS-Engineering-Governance-v1.0]]

---

## Related Documents

- [[Engineering-and-Technology-Blueprint-v1.0]]
- [[Business-Sales-and-GTM-Blueprint-v1.0]]
- [[Finance-and-Capital-Operations-Blueprint-v1.0]]
- [[Distributor-OS-System-Architecture-v1.0]]
- [[Distributor-OS-Data-Model-and-RLS-v1.0]]
- [[Distributor-OS-Engineering-Governance-v1.0]]
- [[Distributor-OS-API-Governance-v1.0]]
- [[Distributor-OS-ADR-Governance-v1.0]]
- [[Distributor-OS-Runbook-Standard-v1.0]]
- [[Distributor-OS-Programme-State-March-2026-v1.0]]
