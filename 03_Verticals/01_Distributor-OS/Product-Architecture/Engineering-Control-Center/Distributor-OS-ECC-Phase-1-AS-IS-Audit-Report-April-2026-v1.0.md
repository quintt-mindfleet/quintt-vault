---
title: Phase 1 AS-IS Audit Report — April 2026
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Engineering-Control-Center/Distributor-OS-ECC-Phase-1-AS-IS-Audit-Report-April-2026-v1.0.md
tags: [distributor-os, engineering-control-center, report, migrated-from-notion]
---
# Phase 1 AS-IS Audit Report — April 2026

> **Dated snapshot**: This is a point-in-time report from April 2026, reflecting the
> engineering team's audit/readiness state at that date, not current state. Migrated
> for completeness as a historical record on 2026-09-17 (ENG-CTOPOD-20260917-12-A).

> **Classification:** Internal — Engineering Governance
> 

> **Date:** 2026-04-13
> 

> **Scope:** All 5 production repositories + Supabase + Render
> 

> **Audited by:** Principal Systems Architect
> 

> **Status:** FINAL
> 

---

## Audit Context

This audit was conducted on the greenfield production platform (5 repositories) before the first customer is onboarded. MYLK Factory runs on a separate monolithic repo and is not in scope. The purpose of this audit is to determine whether the platform is production-grade and identify what must be completed before onboarding begins.

---

## Infrastructure State

### Render Deployment

| Parameter | Value | Status |
| --- | --- | --- |
| Blueprint | MindFleet Core API | ✅ |
| Service | mindfleet-core-api | ✅ |
| Runtime | Docker | ✅ |
| Branch | main | ✅ |
| Region | Singapore | ⚠️ DB is Mumbai — cross-region latency |
| Plan | Free | 🔴 Spins down after inactivity |
| Auto-deploy | Off | ⚠️ Manual deploys only |
| Queue/Redis | Not configured | 🔴 |

### Supabase

| Parameter | Value | Status |
| --- | --- | --- |
| Region | South Asia — Mumbai | ✅ |
| Plan | FREE (NANO) | 🔴 Must upgrade |
| Instance | t4g.nano (512MB) | 🔴 Undersized |
| Last Migration | No migrations | 🔴 Schema is manual |
| Backups | None | 🔴 No recovery path |

---

## Repository State Summary

### mindfleet-core-api

| Dimension | Finding |
| --- | --- |
| Framework | Fastify |
| Routes registered | 45 route files, all registered in app.ts |
| Auth middleware | tenantContextMiddleware — global preHandler ✅ |
| Dispatch lifecycle | Fully implemented ✅ |
| Inventory + FIFO | Fully implemented ✅ |
| Invoice + Payment | Fully implemented ✅ |
| AI control plane | Implemented (Anthropic, OpenAI, Mistral, Internal adapters) ✅ |
| Event journal | Implemented with export + replay ✅ |
| CORS | 🔴 origin: '*' — must lock to production domains |
| Dual path naming | 🔴 Both /dispatch_runs and /dispatch-runs registered |
| Tests | 83 files — 29 failing (test drift, not logic errors) |
| Graceful shutdown | ❌ No SIGTERM handler |
| Env validation | ❌ dotenv installed, not imported |

### mindfleet-console

| Dimension | Finding |
| --- | --- |
| Framework | Next.js 15 App Router, React 19, TypeScript strict |
| Onboarding wizard | ✅ All 7 steps functional |
| Command Center | ✅ Intent → Plan → Approve flow |
| Dispatch Planner | ✅ Partial — 3-column layout present |
| Dispatch Monitor | ✅ Polling-based stop updates |
| Shops/Inventory/Staff/Invoices/Payments | 🔴 Placeholder pages only |
| React Query cache | ⚠️ Not tenant-scoped — multi-tenant leakage risk |
| localStorage for state | ⚠️ Shared device risk |

### mindfleet-routing

| Dimension | Finding |
| --- | --- |
| Algorithm | Nearest Neighbor + 2-opt + OSRM ✅ |
| dispatch_version | Strongly modelled ✅ |
| Job queue | Abstraction only — no concrete queue (BullMQ/pg-boss) |
| POST /routing/jobs | Returns 202 but does NOT enqueue |
| Deployed | 🔴 Not deployed |
| Distance cache | 0 rows — never populated |

### mindfleet-staff-app

| Dimension | Finding |
| --- | --- |
| Auth | ✅ Staff login + bootstrap |
| Route view | ✅ Implemented but wrong contract |
| Route fetch path | 🔴 GET /staff/routes — should be GET /dispatch_runs/:id/staff/:staff_id/route |
| Delivery path | 🔴 POST /deliveries — should be POST /deliveries/:dispatch_stop_id/status |
| Version pinning | 🔴 Not implemented |
| Session isolation | 🔴 Cached route not cleared on new login |
| Cash collection | 🔴 Not implemented |

### mindfleet-infra

| Dimension | Finding |
| --- | --- |
| IaC | None — governance tooling only |
| CI/CD | GitHub Actions — repo health check only |
| Deploy automation | None |
| Supabase migrations | None |

---

## Database State (Supabase)

### Schema

- 38 tables, all RLS-enabled
- rls_auto_enable() event trigger — auto-enables RLS on new tables ✅
- allocate_inventory_fifo() — FOR UPDATE locking, correct FIFO ✅
- validate_dispatch_stop_consistency() — tenant/run/version integrity trigger ✅
- record_invoice_payment() — atomic with overpayment guard ✅
- create_tenant_with_admin() — full transactional provisioning ✅

### RLS Issues

| Issue | Severity |
| --- | --- |
| 4 different RLS patterns (Pattern A: helper functions, B: auth_utils, C: JWT claim, D: session var) | 🔴 SEV-1 — must unify to Pattern A |
| dispatch_stops — RLS enabled, zero policies | 🔴 SEV-1 |
| dispatch_assignments — RLS enabled, zero policies | 🔴 SEV-1 |
| inventory_allocations — RLS enabled, zero policies | 🔴 SEV-1 |
| warehouses — RLS enabled, zero policies | 🔴 SEV-1 |
| ai_prompts — RLS enabled, zero policies | 🔴 SEV-1 |

### Data Observations

| Table | Rows | Note |
| --- | --- | --- |
| event_journal | 688 | System generating events ✅ |
| shops | 54 | Expected ~234 for MYLK — data migration incomplete |
| tenants | 53 | Simulation/seed data — 1 real tenant |
| dispatch_route_cache | 0 | Routing never connected |
| distance_cache | 0 | OSRM never called |
| payments | 0 | No payments recorded |

---

## Test Suite State

| Metric | State |
| --- | --- |
| Total test files | 83 |
| Passing | 54 files |
| Failing | 29 files |
| Root cause 1 | EventJournalService mock used .log() instead of .logEvent() — fixed |
| Root cause 2 | event_category value drift — tests used old enum values — partially fixed |
| Root cause 3 | Missing npm dependencies — fixed via npm install |
| Isolation test | Timeout in beforeAll — needs skip guard for non-DB environments |
| Governance gap | Services updated without corresponding test updates |

---

## Critical Risk Register

### SEV-1 — Blocks production integrity

| # | Risk | Location |
| --- | --- | --- |
| S1-01 | Supabase on free plan — DB pauses after inactivity | Supabase |
| S1-02 | No DB backups | Supabase |
| S1-03 | No migration system — schema cannot be reproduced | Supabase / infra |
| S1-04 | Inconsistent RLS patterns (4 patterns) | Supabase |
| S1-05 | dispatch_stops / dispatch_assignments / inventory_allocations / warehouses / ai_prompts — zero RLS policies | Supabase |
| S1-06 | CORS origin: '*' — any domain can call the API | mindfleet-core-api |
| S1-07 | Staff app route fetch not version-pinned | mindfleet-staff-app |
| S1-08 | Session cache not cleared on new staff login | mindfleet-staff-app |

### SEV-2 — Blocks first customer

| # | Risk | Location |
| --- | --- | --- |
| S2-01 | Render free plan — API spins down | Render |
| S2-02 | API (Singapore) vs DB (Mumbai) cross-region latency | Infra |
| S2-03 | No async dispatch worker / queue | All repos |
| S2-04 | Routing service not deployed | mindfleet-routing |
| S2-05 | Staff app API contract wrong | mindfleet-staff-app |
| S2-06 | Console operational screens are placeholders | mindfleet-console |
| S2-07 | 29 test files failing | mindfleet-core-api |

---

## What Is Actually Working

- Full dispatch lifecycle API — implemented and registered
- Full inventory + FIFO API — implemented
- Full invoice + payment engine — implemented
- Full tenant lifecycle + onboarding — implemented
- Full AI control plane with 4 provider adapters — implemented
- Event journal with export + replay — implemented
- tenantContextMiddleware — global preHandler on all routes
- Supabase DB — healthy, 688 journal events accumulating
- Console onboarding wizard — 7 steps functional
- Console Command Center — intent → plan → approve flow functional
- Staff auth + route view — functional (wrong contract)

---

## Immediate Non-Code Actions Required

| # | Action | Owner | Priority |
| --- | --- | --- | --- |
| 1 | Upgrade Supabase to Pro plan | AG | Today |
| 2 | Enable Supabase PITR | AG | Today |
| 3 | Upgrade Render to Starter plan | AG | Today |
| 4 | Fix Render region to match DB region | AG | This week |
| 5 | Export schema to SQL migration baseline | Architect | This week |
| 6 | Add missing RLS policies (5 tables) | Architect | This week |
| 7 | Unify RLS to Pattern A | Architect | Before tenant 1 |
| 8 | Enable auto-deploy on Render | AG | This week |

---

*Audit conducted: 2026-04-13*

*Next: Phase 1 Production Readiness Plan — see linked document*