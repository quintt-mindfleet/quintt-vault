---
title: Distributor OS Components Registry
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Components/Distributor-OS-Components-Registry-v1.0.md
tags: [distributor-os, component, registry, migrated-from-notion]
---

# Distributor OS Components Registry

Migrated from the architecture-team Notion export on 2026-09-17 (ENG-CTOPOD-20260917-03-A).

| Component ID | Component Name | Layer | Owner | SLO | Risk Category | Criticality |
|---|---|---|---|---|---|---|
| COMP-AI-CTRL-001 | AI Orchestration Control Plane | AI Layer | Quintuple Technology | p95 admission+policy overhead < 50ms; p95 end-to-end control plane overhead (excluding provider) < 150ms; 100% requests journaled; 0 unauthorized tool executions. | Availability, Compliance, Cost Control, Governance, Observability, Operational Risk, Security | Tier 1 — Core Engine |
| COMP-FE-API-001 | Frontend API Integration Layer | Frontend | Quintuple Technology | All frontend API communication must pass through a governed integration layer with standardized request handling and error normalization | Data Integrity, Governance, Observability, Security | Tier 2 — Platform |
| COMP-FE-CL-001 | Frontend Component Library | Frontend | Quintuple Technology | All UI modules must use standardized components with zero design drift | Human Interface Risk, UX Consistency | Tier 3 — Interface |
| COMP-FE-DS-001 | Frontend Design System | Frontend | Quintuple Technology | Consistent UI semantics and accessibility compliance across all MindFleet modules | Human Interface Risk, UX Consistency | Tier 3 — Interface |
| COMP-FE-LAYOUT-001 | Frontend Layout System | Frontend | Quintuple Technology | All application screens conform to standardized layout templates and density rules | Human Interface Risk, UX Consistency | Tier 3 — Interface |
| COMP-FE-OBS-001 | Frontend Observability | Frontend | Quintuple Technology | All critical frontend errors, latency anomalies, and operator-friction signals are captured and traceable within the observability stack. | Incident Response, Observability, Operational Risk, Performance, UX Consistency | Tier 3 — Interface |
| COMP-FE-PERF-001 | Frontend Performance Architecture | Frontend | Quintuple Technology | Frontend interactions remain within defined latency and rendering budgets under operational data load | Availability, Cost Control, Observability, Performance, UX Consistency | Tier 2 — Platform |
| COMP-FE-SEC-001 | Frontend Security Model | Frontend | Quintuple Technology | No unauthorized UI access, sensitive data exposure, or tenant-context leakage through frontend behavior | Governance, Human Interface Risk, Privacy, Security | Tier 2 — Platform |
| COMP-FE-STAFF-001 | Staff Execution Mobile | Frontend | Quintuple Technology | p95 initial route load < 1s; p95 stop action ack < 500ms; no silent route version switching. | Availability, Incident Response, Observability, Operational Risk, Performance, Security, UX Consistency | Tier 3 — Interface |
| COMP-FE-STATE-001 | Frontend State Architecture | Frontend | Quintuple Technology | UI state must reflect backend source-of-truth with no stale operational decisions | Data Integrity, Human Interface Risk, Operational Risk, UX Consistency | Tier 2 — Platform |
| COMP-FE-TEST-001 | Frontend Testing Strategy | Frontend | Quintuple Technology | All critical user workflows and UI primitives are validated through automated tests before production release. | Governance, Operational Risk, Performance, UX Consistency | Tier 3 — Interface |
| COMP-FE-THEME-001 | Frontend Theme System | Frontend | Quintuple Technology | Theme tokens and brand semantics render consistently across all MindFleet modules without degrading readability | Governance, Human Interface Risk, UX Consistency | Tier 3 — Interface |
| P1-AIB-001 | AI Budgeting & Token Metering | AI Layer | Quintuple Technology | 99.9% token accounting accuracy; p95 < 40ms metering overhead per AI request | Cost Control, Governance, Security | Tier 1 — Core Engine |
| P1-CHS-001 | Conversation History Store | Database | Quintuple Technology | 99.9% message persistence success; p95 < 60ms write latency | Data Integrity, Privacy, Security | Tier 3 — Interface |
| P1-DB-001 | Database | Database |  |  |  |  |
| P1-DPE-001 | Dispatch Planning Engine | Backend | Quintuple Technology | Dispatch generation p95 < 10s for 1,000 shops; 99.9% successful dispatch jobs | Availability, Data Integrity, Performance | Tier 1 — Core Engine |
| P1-EJ-001 | Event Journal (Append-only) | Database | Quintuple Technology | 99.99% event write success; p95 < 50ms per event append | Compliance, Data Integrity, Observability, Security | Tier 1 — Core Engine |
| P1-GW-001 | API Gateway & Plan Enforcement | API | Quintuple Technology | 99.9% request availability with p95 latency < 120ms for policy checks | Availability, Cost Control, Security | Tier 1 — Core Engine |
| P1-IAC-001 | Internal Admin Control Center | Backend | Quintuple Technology | 99.9% admin operation availability; p95 < 200ms for tenant queries | Governance, Operational Risk, Security | Tier 2 — Platform |
| P1-OBS-001 | Observability Stack (Metrics/Logs/Tracing) | Backend | Quintuple Technology | 99.9% telemetry ingestion availability; metrics query p95 < 2s | Availability, Incident Response, Operational Risk | Tier 2 — Platform |
| P1-OSRM-001 | OSRM Service | Routing Engine | Quintuple Technology | 99.5% routing request success; p95 < 800ms for route calls within Chennai-scale graphs | Availability, Cost Control, Performance | Tier 1 — Core Engine |
| P1-RCACHE-001 | Routing Cache | Routing Engine |  |  |  |  |
| P1-RGW-001 | Routing Gateway & Worker Pool | Routing Engine | Quintuple Technology | 99.9% job acceptance; route cache generation p95 < 5s per assignment; queue lag p95 < 30s | Availability, Cost Control, Performance | Tier 1 — Core Engine |
| P1-TON-001 | Tenant Onboarding Service | Backend | Quintuple Technology | 99.9% onboarding flow availability; p95 < 300ms for state transitions | Availability, Cost Control, Data Integrity, Security | Tier 1 — Core Engine |
