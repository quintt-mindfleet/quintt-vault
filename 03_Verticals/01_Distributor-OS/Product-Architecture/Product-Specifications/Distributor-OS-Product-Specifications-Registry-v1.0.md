---
title: Distributor OS Product Specifications Registry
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Product-Specifications-Registry-v1.0.md
tags: [distributor-os, spec, registry, migrated-from-notion]
---

# Distributor OS Product Specifications Registry

Migrated from the architecture-team Notion export on 2026-09-17 (ENG-CTOPOD-20260917-07-A).

| Doc ID | Title | Type | Status | Version | Supersedes | Superseded By |
| --- | --- | --- | --- | --- | --- | --- |
| SPEC-P1-GW-001 | API Gateway & Plan Enforcement | Product Specification | Approved | 1.0 |  |  |
| SPEC-AUTH-001 | Tenant Authentication & Authorization Model | Product Specification | Approved | 1.0 |  |  |
| SPEC-RATE-001 | API Rate Limiting & Quota Enforcement | Product Specification | Approved | 1.0 |  |  |
| SPEC-TON-001 | Tenant Provisioning & Onboarding Workflow | Product Specification | Approved | 1.0 |  |  |
| SPEC-FLAG-001 | Tenant Feature Flag Framework | Product Specification | Approved | 1.0 |  |  |
| SPEC-DPE-001 | Dispatch Planning Engine | Product Specification | Approved | 1.0 |  |  |
| SPEC-ROUTE-001 | Routing Optimization Strategy | Product Specification | Approved | 1.0 |  |  |
| SPEC-INV-001 | Inventory Allocation & FIFO Ledger | Product Specification | Approved | 1.0 |  |  |
| SPEC-OVR-001 | Override Governance System | Product Specification | Approved | 1.0 |  |  |
| SPEC-IAC-001 | Internal Admin Control Center | Product Specification | Approved | 1.0 |  |  |
| SPEC-OBS-001 | Observability & Telemetry Framework | Product Specification | Approved | 1.0 |  |  |
| SPEC-RGW-001 | Routing Gateway & Worker Pool | Product Specification | Approved | 1.0 |  |  |
| SPEC-OSRM-001 | OSRM Routing Infrastructure | Product Specification | Approved | 1.0 |  |  |
| SPEC-EJ-001 | Event Journal Architecture | Product Specification | Approved | 1.0 |  |  |
| SPEC-CHS-001 | Conversation History Store | Product Specification | Approved | 1.0 |  |  |
| SPEC-AIB-001 | AI Budgeting & Token Metering | Product Specification | Approved | 1.0 |  |  |
| SPEC-AIO-001 | AI Orchestration Control Plane | Product Specification | Approved | 1.0 |  |  |
| SPEC-DV-001 | Dispatch Versioning & Artifact Integrity | Product Specification | Approved | 1.0 |  |  |
| SPEC-RCACHE-001 | Routing Cache Strategy | Product Specification | Approved | 1.0 |  |  |
| SPEC-UX-DS-001 | MindFleet Frontend Design System | Product Specification | Approved | 1.0 |  |  |
| SPEC-UX-ONB-001 | MindFleet Onboarding Experience | Product Specification | Approved | 1.0 |  |  |
| SPEC-UX-FDE-001 | MindFleet First Dispatch Experience | Product Specification | Approved | 1.0 |  |  |
| SPEC-UX-CC-001 | Command Center UX Specification | Product Specification | Approved | 1.0 |  |  |
| SPEC-UX-DP-001 | Dispatch Planner UX Specification | Product Specification | Approved | 1.0 |  |  |
| SPEC-UX-SX-001 | Staff Execution Mobile UX | Product Specification | Approved | 1.0 |  |  |
| SPEC-UX-DM-001 | Dispatch Monitor UX Specification | Product Specification | Approved | 1.0 |  |  |
| SPEC-UX-OJ-001 | Operational Journal UX Specification | Product Specification | Approved | 1.0 |  |  |
| SPEC-UX-NAV-001 | MindFleet Navigation & Pod Architecture | Product Specification | Approved | 1.0 |  |  |
| SPEC-UX-SIG-001 | Operational Signals & Alert System | Product Specification | Approved | 1.0 |  |  |
| SPEC-UX-CCM-001 | Command Console Interaction Model | Product Specification | Approved | 1.0 |  |  |
| SPEC-DS-TOK-001 | Design Tokens | Product Specification | Approved | 1.0 |  |  |
| SPEC-UI-STATE-001 | Semantic State System | Product Specification | Approved | 1.0 |  |  |
| SPEC-UI-MOTION-001 | Interaction & Motion Rules | Product Specification | Approved | 1.0 |  |  |
| SPEC-UI-DATA-001 | Content & Data Presentation | Product Specification | Approved | 1.0 |  |  |
| SPEC-UI-A11Y-001 | Accessibility Standard | Product Specification | Approved | 1.0 |  |  |
| SPEC-REPO-001 | Repository Governance & Delivery Model | Product Specification | Approved | v1.0 |  |  |
| FIN-SPEC-001 | Financial Documents & Payment Recording Model | Product Specification | Approved | 1.0 |  |  |
| MF-SPEC-AICP-001 | AI Orchestration Control Plane | Product Specification | Approved | 0.1 |  |  |
| MF-SPEC-ASYNC-001 | Job Queue & Worker Orchestration Architecture | Product Specification | Approved | 0.1 |  |  |
| SPEC-DBOBS-001 | Database Observability & Concurrency Telemetry | Product Specification | Approved | 0.1 |  |  |
| SPEC-FE-OBS-001 | Frontend Observability Specification | Product Specification | Approved | 1.0 |  |  |
| ADR-RLS-001 | ADR — RLS Tenant Isolation | Product Specification | Approved | 1.0 |  |  |

> **Migration notes**: Two specs share title 'AI Orchestration Control Plane' — SPEC-AIO-001 (v1.0, canonical control-plane spec) and MF-SPEC-AICP-001 (v0.1, detailed extension spec). Both migrated under their Doc IDs. Trailing backtick in 'Dispatch Planning Engine`' title/filename/H1 stripped as a data-integrity fix (spec SPEC-DPE-001). Both ADR-RLS-001 and SPEC-FE-OBS-001 rows are stub metadata-only docs with registry Doc IDs; migrated under standard Doc-ID naming. 'Spec Template' has no Doc ID and is migrated as Distributor-OS-Spec-Template-v1.0.md (status: draft).
