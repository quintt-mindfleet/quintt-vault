---
title: "Distributor OS — Engineering Index"
type: product-index
status: living
version: v1.0
last_updated: 2026-11-07
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - ctopod
  - masterpod
  - pmopod
related:
  - "[[Engineering-and-Technology-Blueprint-v1.0]]"
  - "[[Folder-Structure-and-Taxonomy-v1.0]]"
  - "[[Distributor-OS-Technical-Status-v1.0]]"
  - "[[Distributor-OS-Master-KB-v1.0]]"
tags: [distributor-os, product-index, engineering, index]
---

# Distributor OS — Engineering Index

> **Function-level outline. Detailed files live in the vertical.**
>
> Each entry links to the authoritative file in `03_Verticals/01_Distributor-OS/`. This index is a navigation hub.

---

## Overview & Status

| Document | Purpose |
|----------|---------|
| [[Distributor-OS-Technical-Status-v1.0]] | Current technical status |
| [[Distributor-OS-Build-State-Register-v0.1]] | Build state register |
| [[Distributor-OS-Pilot-Ready-Plan-v0.1]] | Pilot ready plan |
| `03_Verticals/01_Distributor-OS/Distributor-OS-Master-KB-v1.0.md` | Master KB — authoritative reference |
| `03_Verticals/01_Distributor-OS/Distributor-OS-Programme-State-March-2026-v1.0.md` | Programme state (March 2026) |

## ADR

| Document | Vertical Link |
|----------|--------------|
| ADR-AI-001-AI-Governance-Boundary | → `03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-AI-001-AI-Governance-Boundary-v1.0.md` |
| ADR-AIO-001-Centralized-AI-Orchestration-Control-Plane | → `03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-AIO-001-Centralized-AI-Orchestration-Control-Plane-v1.0.md` |
| ADR-API-001-Shop-Update-Semantics-and-Tenant-Safe-Not-Found-Behavior | → `03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-API-001-Shop-Update-Semantics-and-Tenant-Safe-Not-Found-Behavior-v1.0.md` |
| ADR-API-GOV-001-API-Governance-Deterministic-Core-and-Financial-Integrity | → `03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-API-GOV-001-API-Governance-Deterministic-Core-and-Financial-Integrity-v1.0.md` |
| ADR-COMPUTE-001-Asynchronous-Dispatch-Compute-Architecture | → `03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-COMPUTE-001-Asynchronous-Dispatch-Compute-Architecture-v1.0.md` |
| ADR-DATA-001-Single-Database-Multi-Tenant-Topology | → `03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-DATA-001-Single-Database-Multi-Tenant-Topology-v1.0.md` |
| ADR-DISPATCH-001-Dispatch-Lifecycle-Governance-Versioning-Lock-Gate-Optimistic-Concurrency | → `03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-DISPATCH-001-Dispatch-Lifecycle-Governance-Versioning-Lock-Gate-Optimistic-Concurrency-v1.0.md` |
| ADR-EVENT-001-Event-Journal-as-Append-Only-Replay-Backbone | → `03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-EVENT-001-Event-Journal-as-Append-Only-Replay-Backbone-v1.0.md` |
| ADR-EXEC-001-Staff-Execution-Correctness-Version-Pinned-Writes-Self-Access-Artifact-Integrity | → `03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-EXEC-001-Staff-Execution-Correctness-Version-Pinned-Writes-Self-Access-Artifact-Integrity-v1.0.md` |
| ADR-FIN-001-Financial-Integrity-Rules-Invoices-and-Payments | → `03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-FIN-001-Financial-Integrity-Rules-Invoices-and-Payments-v1.0.md` |
| ADR-FIN-002-SKU-Pricing-and-Invoice-Payment-Terms-Model | → `03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-FIN-002-SKU-Pricing-and-Invoice-Payment-Terms-Model-v1.0.md` |
| ADR-IDENTITY-RLS-001-Tenant-Isolation-and-Application-Identity-Mapping | → `03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-IDENTITY-RLS-001-Tenant-Isolation-and-Application-Identity-Mapping-v1.0.md` |
| ADR-INV-CONC-001-Inventory-Allocation-Concurrency-and-Row-Locking-Model | → `03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-INV-CONC-001-Inventory-Allocation-Concurrency-and-Row-Locking-Model-v1.0.md` |
| ADR-INV-ORD-001-Inventory-and-Orders-Hardening-Defaults-Journal-No-Negative-Idempotent-Confirm | → `03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-INV-ORD-001-Inventory-and-Orders-Hardening-Defaults-Journal-No-Negative-Idempotent-Confirm-v1.0.md` |
| ADR-MAP-001-Hybrid-Map-Provider-Strategy | → `03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-MAP-001-Hybrid-Map-Provider-Strategy-v1.0.md` |
| ADR-PHASE1-001-Phase-1-API-and-Governance-Layer | → `03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-PHASE1-001-Phase-1-API-and-Governance-Layer-v1.0.md` |
| ADR-REPO-001-MindFleet-Repository-Architecture-Strategy | → `03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-REPO-001-MindFleet-Repository-Architecture-Strategy-v1.0.md` |
| ADR-ROUTE-001-Routing-Engine-and-Distance-Cache-Strategy | → `03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-ROUTE-001-Routing-Engine-and-Distance-Cache-Strategy-v1.0.md` |
| ADR-ROUTE-WORKER-001-Routing-Worker-Pool-and-Queue-Architecture | → `03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-ROUTE-WORKER-001-Routing-Worker-Pool-and-Queue-Architecture-v1.0.md` |
| ADR-Registry | → `03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-Registry-v1.0.md` |
| ADR-Template | → `03_Verticals/01_Distributor-OS/Product-Architecture/ADR/Distributor-OS-ADR-Template-v1.0.md` |

## Components

| Document | Vertical Link |
|----------|--------------|
| Component-COMP-AI-CTRL-001-AI-Orchestration-Control-Plane | → `03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-COMP-AI-CTRL-001-AI-Orchestration-Control-Plane-v1.0.md` |
| Component-COMP-FE-API-001-Frontend-API-Integration-Layer | → `03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-COMP-FE-API-001-Frontend-API-Integration-Layer-v1.0.md` |
| Component-COMP-FE-CL-001-Frontend-Component-Library | → `03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-COMP-FE-CL-001-Frontend-Component-Library-v1.0.md` |
| Component-COMP-FE-DS-001-Frontend-Design-System | → `03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-COMP-FE-DS-001-Frontend-Design-System-v1.0.md` |
| Component-COMP-FE-LAYOUT-001-Frontend-Layout-System | → `03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-COMP-FE-LAYOUT-001-Frontend-Layout-System-v1.0.md` |
| Component-COMP-FE-OBS-001-Frontend-Observability | → `03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-COMP-FE-OBS-001-Frontend-Observability-v1.0.md` |
| Component-COMP-FE-PERF-001-Frontend-Performance-Architecture | → `03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-COMP-FE-PERF-001-Frontend-Performance-Architecture-v1.0.md` |
| Component-COMP-FE-SEC-001-Frontend-Security-Model | → `03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-COMP-FE-SEC-001-Frontend-Security-Model-v1.0.md` |
| Component-COMP-FE-STAFF-001-Staff-Execution-Mobile | → `03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-COMP-FE-STAFF-001-Staff-Execution-Mobile-v1.0.md` |
| Component-COMP-FE-STATE-001-Frontend-State-Architecture | → `03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-COMP-FE-STATE-001-Frontend-State-Architecture-v1.0.md` |
| Component-COMP-FE-TEST-001-Frontend-Testing-Strategy | → `03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-COMP-FE-TEST-001-Frontend-Testing-Strategy-v1.0.md` |
| Component-COMP-FE-THEME-001-Frontend-Theme-System | → `03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-COMP-FE-THEME-001-Frontend-Theme-System-v1.0.md` |
| Component-P1-AIB-001-AI-Budgeting-and-Token-Metering | → `03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-P1-AIB-001-AI-Budgeting-and-Token-Metering-v1.0.md` |
| Component-P1-CHS-001-Conversation-History-Store | → `03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-P1-CHS-001-Conversation-History-Store-v1.0.md` |
| Component-P1-DB-001-Database | → `03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-P1-DB-001-Database-v1.0.md` |
| Component-P1-DPE-001-Dispatch-Planning-Engine | → `03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-P1-DPE-001-Dispatch-Planning-Engine-v1.0.md` |
| Component-P1-EJ-001-Event-Journal-Append-only | → `03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-P1-EJ-001-Event-Journal-Append-only-v1.0.md` |
| Component-P1-GW-001-API-Gateway-and-Plan-Enforcement | → `03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-P1-GW-001-API-Gateway-and-Plan-Enforcement-v1.0.md` |
| Component-P1-IAC-001-Internal-Admin-Control-Center | → `03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-P1-IAC-001-Internal-Admin-Control-Center-v1.0.md` |
| Component-P1-OBS-001-Observability-Stack-Metrics-Logs-Tracing | → `03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-P1-OBS-001-Observability-Stack-Metrics-Logs-Tracing-v1.0.md` |
| Component-P1-OSRM-001-OSRM-Service | → `03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-P1-OSRM-001-OSRM-Service-v1.0.md` |
| Component-P1-RCACHE-001-Routing-Cache | → `03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-P1-RCACHE-001-Routing-Cache-v1.0.md` |
| Component-P1-RGW-001-Routing-Gateway-and-Worker-Pool | → `03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-P1-RGW-001-Routing-Gateway-and-Worker-Pool-v1.0.md` |
| Component-P1-TON-001-Tenant-Onboarding-Service | → `03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-P1-TON-001-Tenant-Onboarding-Service-v1.0.md` |
| Component-Template | → `03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-Template-v1.0.md` |
| Component-Untitled | → `03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Component-Untitled-v1.0.md` |
| Components-Registry | → `03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Components-Registry-v1.0.md` |

## Data-Model

| Document | Vertical Link |
|----------|--------------|
| Data-Model-Registry | → `03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Data-Model-Registry-v1.0.md` |
| Table-ai_requests | → `03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-ai_requests-v1.0.md` |
| Table-ai_usage_limits | → `03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-ai_usage_limits-v1.0.md` |
| Table-dispatch_assignments | → `03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-dispatch_assignments-v1.0.md` |
| Table-dispatch_line_items | → `03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-dispatch_line_items-v1.0.md` |
| Table-dispatch_route_cache | → `03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-dispatch_route_cache-v1.0.md` |
| Table-dispatch_runs | → `03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-dispatch_runs-v1.0.md` |
| Table-dispatch_stops | → `03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-dispatch_stops-v1.0.md` |
| Table-event_journal | → `03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-event_journal-v1.0.md` |
| Table-inventory_batches | → `03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-inventory_batches-v1.0.md` |
| Table-inventory_ledger | → `03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-inventory_ledger-v1.0.md` |
| Table-invoice_lines | → `03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-invoice_lines-v1.0.md` |
| Table-invoices | → `03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-invoices-v1.0.md` |
| Table-payments | → `03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-payments-v1.0.md` |
| Table-shop_sku_profiles | → `03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-shop_sku_profiles-v1.0.md` |
| Table-shops | → `03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-shops-v1.0.md` |
| Table-skus | → `03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-skus-v1.0.md` |
| Table-staff_profiles | → `03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-staff_profiles-v1.0.md` |
| Table-tenant_memberships | → `03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-tenant_memberships-v1.0.md` |
| Table-tenant_settings | → `03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-tenant_settings-v1.0.md` |
| Table-tenants | → `03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-tenants-v1.0.md` |
| Table-users | → `03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-users-v1.0.md` |
| Table-vehicles | → `03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-vehicles-v1.0.md` |
| Table-warehouses | → `03_Verticals/01_Distributor-OS/Product-Architecture/Data-Model/Distributor-OS-Table-warehouses-v1.0.md` |

## Engineering-Control-Center

| Document | Vertical Link |
|----------|--------------|
| ECC-Phase-1-AS-IS-Audit-Report-April-2026 | → `03_Verticals/01_Distributor-OS/Product-Architecture/Engineering-Control-Center/Distributor-OS-ECC-Phase-1-AS-IS-Audit-Report-April-2026-v1.0.md` |
| ECC-Phase-1-Production-Readiness-Plan-April-2026 | → `03_Verticals/01_Distributor-OS/Product-Architecture/Engineering-Control-Center/Distributor-OS-ECC-Phase-1-Production-Readiness-Plan-April-2026-v1.0.md` |
| ECC-Step-3-Enhancement-and-Strengthening-Recommendations | → `03_Verticals/01_Distributor-OS/Product-Architecture/Engineering-Control-Center/Distributor-OS-ECC-Step-3-Enhancement-and-Strengthening-Recommendations-v1.0.md` |
| ECC-Test-Suite-Fix-Report-mindfleet-core-api | → `03_Verticals/01_Distributor-OS/Product-Architecture/Engineering-Control-Center/Distributor-OS-ECC-Test-Suite-Fix-Report-mindfleet-core-api-v1.0.md` |

## Product-Specifications

| Document | Vertical Link |
|----------|--------------|
| Product-Specifications-Registry | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Product-Specifications-Registry-v1.0.md` |
| Spec-ADR-RLS-001-ADR-RLS-Tenant-Isolation | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-ADR-RLS-001-ADR-RLS-Tenant-Isolation-v1.0.md` |
| Spec-FIN-SPEC-001-Financial-Documents-and-Payment-Recording-Model | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-FIN-SPEC-001-Financial-Documents-and-Payment-Recording-Model-v1.0.md` |
| Spec-MF-SPEC-AICP-001-AI-Orchestration-Control-Plane | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-MF-SPEC-AICP-001-AI-Orchestration-Control-Plane-v1.0.md` |
| Spec-MF-SPEC-ASYNC-001-Job-Queue-and-Worker-Orchestration-Architecture | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-MF-SPEC-ASYNC-001-Job-Queue-and-Worker-Orchestration-Architecture-v1.0.md` |
| Spec-SPEC-AIB-001-AI-Budgeting-and-Token-Metering | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-AIB-001-AI-Budgeting-and-Token-Metering-v1.0.md` |
| Spec-SPEC-AIO-001-AI-Orchestration-Control-Plane | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-AIO-001-AI-Orchestration-Control-Plane-v1.0.md` |
| Spec-SPEC-AUTH-001-Tenant-Authentication-and-Authorization-Model | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-AUTH-001-Tenant-Authentication-and-Authorization-Model-v1.0.md` |
| Spec-SPEC-CHS-001-Conversation-History-Store | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-CHS-001-Conversation-History-Store-v1.0.md` |
| Spec-SPEC-DBOBS-001-Database-Observability-and-Concurrency-Telemetry | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-DBOBS-001-Database-Observability-and-Concurrency-Telemetry-v1.0.md` |
| Spec-SPEC-DPE-001-Dispatch-Planning-Engine | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-DPE-001-Dispatch-Planning-Engine-v1.0.md` |
| Spec-SPEC-DS-TOK-001-Design-Tokens | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-DS-TOK-001-Design-Tokens-v1.0.md` |
| Spec-SPEC-DV-001-Dispatch-Versioning-and-Artifact-Integrity | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-DV-001-Dispatch-Versioning-and-Artifact-Integrity-v1.0.md` |
| Spec-SPEC-EJ-001-Event-Journal-Architecture | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-EJ-001-Event-Journal-Architecture-v1.0.md` |
| Spec-SPEC-FE-OBS-001-Frontend-Observability-Specification | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-FE-OBS-001-Frontend-Observability-Specification-v1.0.md` |
| Spec-SPEC-FLAG-001-Tenant-Feature-Flag-Framework | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-FLAG-001-Tenant-Feature-Flag-Framework-v1.0.md` |
| Spec-SPEC-IAC-001-Internal-Admin-Control-Center | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-IAC-001-Internal-Admin-Control-Center-v1.0.md` |
| Spec-SPEC-INV-001-Inventory-Allocation-and-FIFO-Ledger | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-INV-001-Inventory-Allocation-and-FIFO-Ledger-v1.0.md` |
| Spec-SPEC-OBS-001-Observability-and-Telemetry-Framework | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-OBS-001-Observability-and-Telemetry-Framework-v1.0.md` |
| Spec-SPEC-OSRM-001-OSRM-Routing-Infrastructure | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-OSRM-001-OSRM-Routing-Infrastructure-v1.0.md` |
| Spec-SPEC-OVR-001-Override-Governance-System | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-OVR-001-Override-Governance-System-v1.0.md` |
| Spec-SPEC-P1-GW-001-API-Gateway-and-Plan-Enforcement | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-P1-GW-001-API-Gateway-and-Plan-Enforcement-v1.0.md` |
| Spec-SPEC-RATE-001-API-Rate-Limiting-and-Quota-Enforcement | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-RATE-001-API-Rate-Limiting-and-Quota-Enforcement-v1.0.md` |
| Spec-SPEC-RCACHE-001-Routing-Cache-Strategy | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-RCACHE-001-Routing-Cache-Strategy-v1.0.md` |
| Spec-SPEC-REPO-001-Repository-Governance-and-Delivery-Model | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-REPO-001-Repository-Governance-and-Delivery-Model-v1.0.md` |
| Spec-SPEC-RGW-001-Routing-Gateway-and-Worker-Pool | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-RGW-001-Routing-Gateway-and-Worker-Pool-v1.0.md` |
| Spec-SPEC-ROUTE-001-Routing-Optimization-Strategy | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-ROUTE-001-Routing-Optimization-Strategy-v1.0.md` |
| Spec-SPEC-TON-001-Tenant-Provisioning-and-Onboarding-Workflow | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-TON-001-Tenant-Provisioning-and-Onboarding-Workflow-v1.0.md` |
| Spec-SPEC-UI-A11Y-001-Accessibility-Standard | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-UI-A11Y-001-Accessibility-Standard-v1.0.md` |
| Spec-SPEC-UI-DATA-001-Content-and-Data-Presentation | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-UI-DATA-001-Content-and-Data-Presentation-v1.0.md` |
| Spec-SPEC-UI-MOTION-001-Interaction-and-Motion-Rules | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-UI-MOTION-001-Interaction-and-Motion-Rules-v1.0.md` |
| Spec-SPEC-UI-STATE-001-Semantic-State-System | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-UI-STATE-001-Semantic-State-System-v1.0.md` |
| Spec-SPEC-UX-CC-001-Command-Center-UX-Specification | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-UX-CC-001-Command-Center-UX-Specification-v1.0.md` |
| Spec-SPEC-UX-CCM-001-Command-Console-Interaction-Model | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-UX-CCM-001-Command-Console-Interaction-Model-v1.0.md` |
| Spec-SPEC-UX-DM-001-Dispatch-Monitor-UX-Specification | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-UX-DM-001-Dispatch-Monitor-UX-Specification-v1.0.md` |
| Spec-SPEC-UX-DP-001-Dispatch-Planner-UX-Specification | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-UX-DP-001-Dispatch-Planner-UX-Specification-v1.0.md` |
| Spec-SPEC-UX-DS-001-MindFleet-Frontend-Design-System | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-UX-DS-001-MindFleet-Frontend-Design-System-v1.0.md` |
| Spec-SPEC-UX-FDE-001-MindFleet-First-Dispatch-Experience | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-UX-FDE-001-MindFleet-First-Dispatch-Experience-v1.0.md` |
| Spec-SPEC-UX-NAV-001-MindFleet-Navigation-and-Pod-Architecture | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-UX-NAV-001-MindFleet-Navigation-and-Pod-Architecture-v1.0.md` |
| Spec-SPEC-UX-OJ-001-Operational-Journal-UX-Specification | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-UX-OJ-001-Operational-Journal-UX-Specification-v1.0.md` |
| Spec-SPEC-UX-ONB-001-MindFleet-Onboarding-Experience | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-UX-ONB-001-MindFleet-Onboarding-Experience-v1.0.md` |
| Spec-SPEC-UX-SIG-001-Operational-Signals-and-Alert-System | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-UX-SIG-001-Operational-Signals-and-Alert-System-v1.0.md` |
| Spec-SPEC-UX-SX-001-Staff-Execution-Mobile-UX | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-UX-SX-001-Staff-Execution-Mobile-UX-v1.0.md` |
| Spec-Template | → `03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-Template-v1.0.md` |

## Release-and-Roadmap

| Document | Vertical Link |
|----------|--------------|
| Milestone-AI-Operational-Advisor | → `03_Verticals/01_Distributor-OS/Product-Architecture/Release-and-Roadmap/Distributor-OS-Milestone-AI-Operational-Advisor-v1.0.md` |
| Milestone-Autonomous-Dispatch-Optimization | → `03_Verticals/01_Distributor-OS/Product-Architecture/Release-and-Roadmap/Distributor-OS-Milestone-Autonomous-Dispatch-Optimization-v1.0.md` |
| Milestone-Demand-Forecasting-Engine | → `03_Verticals/01_Distributor-OS/Product-Architecture/Release-and-Roadmap/Distributor-OS-Milestone-Demand-Forecasting-Engine-v1.0.md` |
| Milestone-Dispatch-Auto-Rebalancing | → `03_Verticals/01_Distributor-OS/Product-Architecture/Release-and-Roadmap/Distributor-OS-Milestone-Dispatch-Auto-Rebalancing-v1.0.md` |
| Milestone-Financial-Recording-Infrastructure | → `03_Verticals/01_Distributor-OS/Product-Architecture/Release-and-Roadmap/Distributor-OS-Milestone-Financial-Recording-Infrastructure-v1.0.md` |
| Milestone-Frontend-Operational-Console | → `03_Verticals/01_Distributor-OS/Product-Architecture/Release-and-Roadmap/Distributor-OS-Milestone-Frontend-Operational-Console-v1.0.md` |
| Milestone-Multi-Tenant-Fleet-Optimization | → `03_Verticals/01_Distributor-OS/Product-Architecture/Release-and-Roadmap/Distributor-OS-Milestone-Multi-Tenant-Fleet-Optimization-v1.0.md` |
| Milestone-Observability-Stack-Activation | → `03_Verticals/01_Distributor-OS/Product-Architecture/Release-and-Roadmap/Distributor-OS-Milestone-Observability-Stack-Activation-v1.0.md` |
| Milestone-Phase-1-Platform-Core-Completion | → `03_Verticals/01_Distributor-OS/Product-Architecture/Release-and-Roadmap/Distributor-OS-Milestone-Phase-1-Platform-Core-Completion-v1.0.md` |
| Milestone-Tenant-Onboarding-Automation | → `03_Verticals/01_Distributor-OS/Product-Architecture/Release-and-Roadmap/Distributor-OS-Milestone-Tenant-Onboarding-Automation-v1.0.md` |
| Release-Roadmap-Registry | → `03_Verticals/01_Distributor-OS/Product-Architecture/Release-and-Roadmap/Distributor-OS-Release-Roadmap-Registry-v1.0.md` |

## Runbooks

| Document | Vertical Link |
|----------|--------------|
| Runbook-RB-AI-BUDGET-EXHAUST-001-AI-Budget-Exhaustion | → `03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-AI-BUDGET-EXHAUST-001-AI-Budget-Exhaustion-v1.0.md` |
| Runbook-RB-API-GW-001-API-Gateway-Incident-Response | → `03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-API-GW-001-API-Gateway-Incident-Response-v1.0.md` |
| Runbook-RB-DB-CONN-SAT-001-Database-Connection-Saturation | → `03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-DB-CONN-SAT-001-Database-Connection-Saturation-v1.0.md` |
| Runbook-RB-DISPATCH-ENGINE-001-Dispatch-Engine-Failure-Recovery | → `03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-DISPATCH-ENGINE-001-Dispatch-Engine-Failure-Recovery-v1.0.md` |
| Runbook-RB-DISPATCH-VER-DRIFT-001-Dispatch-Version-Drift | → `03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-DISPATCH-VER-DRIFT-001-Dispatch-Version-Drift-v1.0.md` |
| Runbook-RB-EJ-LAG-001-Event-Journal-Lag | → `03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-EJ-LAG-001-Event-Journal-Lag-v1.0.md` |
| Runbook-RB-FE-API-CONNECT-001-API-Connectivity-Failure-Recovery | → `03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-FE-API-CONNECT-001-API-Connectivity-Failure-Recovery-v1.0.md` |
| Runbook-RB-FE-AUTH-SESSION-001-Authentication-and-Session-Failure-Recovery | → `03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-FE-AUTH-SESSION-001-Authentication-and-Session-Failure-Recovery-v1.0.md` |
| Runbook-RB-FE-BUILD-FAILURE-001-Frontend-Build-Failure-Recovery | → `03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-FE-BUILD-FAILURE-001-Frontend-Build-Failure-Recovery-v1.0.md` |
| Runbook-RB-FE-DEPLOY-ROLLBACK-001-Frontend-Deployment-Rollback | → `03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-FE-DEPLOY-ROLLBACK-001-Frontend-Deployment-Rollback-v1.0.md` |
| Runbook-RB-FE-DESIGN-SYSTEM-001-Design-System-Integrity-Recovery | → `03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-FE-DESIGN-SYSTEM-001-Design-System-Integrity-Recovery-v1.0.md` |
| Runbook-RB-FE-OBSERVABILITY-001-Frontend-Observability-Incident-Recovery | → `03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-FE-OBSERVABILITY-001-Frontend-Observability-Incident-Recovery-v1.0.md` |
| Runbook-RB-FE-PERF-DEGRADE-001-Frontend-Performance-Degradation-Investigation | → `03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-FE-PERF-DEGRADE-001-Frontend-Performance-Degradation-Investigation-v1.0.md` |
| Runbook-RB-FE-STATE-CACHE-001-Client-State-and-Cache-Corruption-Recovery | → `03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-FE-STATE-CACHE-001-Client-State-and-Cache-Corruption-Recovery-v1.0.md` |
| Runbook-RB-FE-TENANT-LEAK-001-Tenant-Context-Leakage-Investigation | → `03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-FE-TENANT-LEAK-001-Tenant-Context-Leakage-Investigation-v1.0.md` |
| Runbook-RB-FE-TEST-FAILURE-001-Automated-Test-Failure-Investigation | → `03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-FE-TEST-FAILURE-001-Automated-Test-Failure-Investigation-v1.0.md` |
| Runbook-RB-FE-UI-RENDER-001-UI-Rendering-Failure-Recovery | → `03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-FE-UI-RENDER-001-UI-Rendering-Failure-Recovery-v1.0.md` |
| Runbook-RB-INV-ALLOC-CONFLICT-001-Inventory-Allocation-Conflict | → `03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-INV-ALLOC-CONFLICT-001-Inventory-Allocation-Conflict-v1.0.md` |
| Runbook-RB-PAY-RECON-ERR-001-Payment-Reconciliation-Error | → `03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-PAY-RECON-ERR-001-Payment-Reconciliation-Error-v1.0.md` |
| Runbook-RB-PLATFORM-CROSS-DEPLOY-001-Cross-Repository-Deployment-Coordination | → `03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-PLATFORM-CROSS-DEPLOY-001-Cross-Repository-Deployment-Coordination-v1.0.md` |
| Runbook-RB-ROUTE-CACHE-MISS-001-Routing-Cache-Miss-Storm | → `03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-ROUTE-CACHE-MISS-001-Routing-Cache-Miss-Storm-v1.0.md` |
| Runbook-RB-ROUTE-OSRM-FAIL-001-Routing-Engine-Failure | → `03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-ROUTE-OSRM-FAIL-001-Routing-Engine-Failure-v1.0.md` |
| Runbook-RB-ROUTING-WORKER-001-Routing-Worker-Failure-Recovery | → `03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-ROUTING-WORKER-001-Routing-Worker-Failure-Recovery-v1.0.md` |
| Runbook-RB-SEC-TENANT-ISOLATION-001-Tenant-Isolation-Incident-Response | → `03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-SEC-TENANT-ISOLATION-001-Tenant-Isolation-Incident-Response-v1.0.md` |
| Runbook-RB-WORKER-BACKLOG-002-Dispatch-Worker-Pool-Backlog | → `03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-WORKER-BACKLOG-002-Dispatch-Worker-Pool-Backlog-v1.0.md` |
| Runbooks-Registry | → `03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbooks-Registry-v1.0.md` |

## Observability

| Document | Vertical Link |
|----------|--------------|
| Alert-Catalog-Registry | → `03_Verticals/01_Distributor-OS/Product-Architecture/Observability/Distributor-OS-Alert-Catalog-Registry-v1.0.md` |
| Metric-Catalog-Registry | → `03_Verticals/01_Distributor-OS/Product-Architecture/Observability/Distributor-OS-Metric-Catalog-Registry-v1.0.md` |

---

## Navigation

| Level | Path | Contents |
|-------|------|----------|
| Function | `02_Functions/03_Engineering-and-Technology/` | Engineering standards, ADRs, infrastructure, audits, build packets |
| Product | `08_Products/Distributor-OS/` | This index + status/tracker docs |
| Vertical | `03_Verticals/01_Distributor-OS/` | All detailed architecture, specs, ADRs, components, data model, runbooks, observability |

---

## CHANGELOG

| Version | Date | Change | Author |
|---------|------|--------|--------|
| v1.0 | 2026-11-07 | Initial index. 266 detailed documents in vertical. 8 sub-folders: ADR (21), Components (27), Data-Model (24), Engineering-Control-Center (4), Observability (100), Product-Specifications (44), Release-and-Roadmap (11), Runbooks (26). Option A format. | masterpod (Strategy & Capital) |
