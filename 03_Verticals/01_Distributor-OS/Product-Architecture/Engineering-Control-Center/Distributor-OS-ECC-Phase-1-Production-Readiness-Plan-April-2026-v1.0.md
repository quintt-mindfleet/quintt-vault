---
title: Phase 1 Production Readiness Plan — April 2026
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Engineering-Control-Center/Distributor-OS-ECC-Phase-1-Production-Readiness-Plan-April-2026-v1.0.md
tags: [distributor-os, engineering-control-center, report, migrated-from-notion]
---
# Phase 1 Production Readiness Plan — April 2026

> **Dated snapshot**: This is a point-in-time report from April 2026, reflecting the
> engineering team's audit/readiness state at that date, not current state. Migrated
> for completeness as a historical record on 2026-09-17 (ENG-CTOPOD-20260917-12-A).

> **Classification:** Internal — Engineering Governance
> 

> **Date:** 2026-04-13
> 

> **Owner:** Anand Ganesan (AG)
> 

> **Team:** 3 Engineers + 1 Tech Architect
> 

> **Objective:** Make platform production-grade before first customer onboarding
> 

> **Timeline:** 3 weeks
> 

---

## Immediate Non-Code Actions (This Week — AG)

| # | Action | Platform | Priority |
| --- | --- | --- | --- |
| 1 | Upgrade Supabase to Pro plan | Supabase Dashboard | Today |
| 2 | Enable Point-in-Time Recovery (PITR) | Supabase → Settings → Backups | Today |
| 3 | Upgrade Render to Starter plan ($7/month) | Render Dashboard | Today |
| 4 | Change Render region to ap-south-1 (Mumbai) to match DB | Render | This week |
| 5 | Export full schema to SQL migration baseline | Supabase SQL Editor | This week |
| 6 | Add missing RLS policies for 5 tables | Supabase SQL Editor | This week |
| 7 | Unify all RLS to Pattern A (helper functions) | Supabase SQL Editor | Before tenant 1 |
| 8 | Enable auto-deploy on Render (main branch) | Render Dashboard | This week |

---

## Build Sequence

### Week 1 — Fix and Verify

- Fix all failing test files → 0 failures
- Lock CORS to production domains only (remove `origin: '*'`)
- Dual path deprecation — standardise on underscore, remove hyphen paths
- Wire dotenv at startup with env validation
- Add SIGTERM graceful shutdown handler
- Supabase + Render infra upgrades (AG, non-code)

### Week 2 — Gaps and Hardening

- Unify RLS patterns (4 patterns → Pattern A only)
- Add missing RLS policies (dispatch_stops, dispatch_assignments, inventory_allocations, warehouses, ai_prompts)
- DB schema cleanup (skus vs sku_catalog, usage_counters vs tenant_usage_counters)
- Commit migration baseline to repo
- Verify shop import validation pipeline
- Verify tenant onboarding state machine server-side enforcement
- Verify plan enforcement module wired correctly
- Universal version pinning on all PATCH operations

### Week 3 — Production Hardening

- RLS regression suite in CI
- Load test at 100 shops — verify dispatch compute < 10s
- Deploy routing service to Render
- Wire pg-boss queue for async dispatch compute
- Fix 3 staff app contract issues
- Wire console operational modules to live API
- Structured logging (Pino) + Sentry + 4 critical alerts
- Migration runner in CI/CD pipeline

---

## RLS Remediation — Missing Policies

The following 5 tables have RLS enabled but zero policies. Any authenticated user can read/write all rows. Fix before any customer is onboarded.

```sql
-- dispatch_stops
CREATE POLICY "dispatch_stops_select_admin_manager"
ON public.dispatch_stops FOR SELECT
USING (public.is_admin_or_manager(tenant_id));

CREATE POLICY "dispatch_stops_insert_admin_manager"
ON public.dispatch_stops FOR INSERT
WITH CHECK (public.is_admin_or_manager(tenant_id));

CREATE POLICY "dispatch_stops_update_admin_manager"
ON public.dispatch_stops FOR UPDATE
USING (public.is_admin_or_manager(tenant_id))
WITH CHECK (public.is_admin_or_manager(tenant_id));

CREATE POLICY "dispatch_stops_select_staff"
ON public.dispatch_stops FOR SELECT
USING (
  public.is_staff(tenant_id)
  AND assignment_id IN (
    SELECT id FROM public.dispatch_assignments
    WHERE staff_id = public.current_staff_id(tenant_id)
  )
);

-- dispatch_assignments
CREATE POLICY "dispatch_assignments_select_admin_manager"
ON public.dispatch_assignments FOR SELECT
USING (public.is_admin_or_manager(tenant_id));

CREATE POLICY "dispatch_assignments_select_staff_own"
ON public.dispatch_assignments FOR SELECT
USING (
  public.is_staff(tenant_id)
  AND staff_id = public.current_staff_id(tenant_id)
);

-- inventory_allocations, warehouses, ai_prompts
-- Apply standard admin_manager ALL policy to each
```

---

## Test Suite Governance Rule

Effective immediately:

> Any PR that modifies a `src/services/*.ts` file MUST include a corresponding change to its test file. If no test change is present, PR is blocked at review. No exceptions without explicit architect approval.
> 

Root causes fixed during audit:

- EventJournalService mock used `.log()` instead of `.logEvent()` — fixed
- event_category enum values drifted between service updates and tests — fixed
- Missing npm dependencies (bcrypt, jsonwebtoken, uuid, h3-js) — fixed via npm install
- Integration tests missing `/api` prefix on all route paths — fixed

---

## Production Readiness Checklist

The platform is production-grade when ALL of the following are true.

**Infrastructure**

- [ ]  Supabase on Pro plan with PITR enabled
- [ ]  Render on paid plan — no spin-down
- [ ]  API and DB in same region
- [ ]  Auto-deploy from main branch

**Database**

- [ ]  Migration baseline committed to repo
- [ ]  All RLS policies unified to Pattern A
- [ ]  Missing RLS policies added (5 tables)
- [ ]  Migration runner in CI

**API**

- [ ]  CORS locked to production domains
- [ ]  Dual path deprecation complete (underscore canonical)
- [ ]  Env validation at startup
- [ ]  Graceful shutdown handler
- [ ]  All tests passing (0 failures)

**Routing**

- [ ]  Routing service deployed
- [ ]  pg-boss queue wired
- [ ]  Dispatch compute async and tested at 100 shops

**Staff App**

- [ ]  Route fetch contract fixed
- [ ]  Delivery mutation contract fixed with version pinning
- [ ]  Session isolation on new login fixed

**Console**

- [ ]  All 5 operational module screens wired to live API
- [ ]  React Query cache tenant-scoped

**Quality**

- [ ]  RLS regression suite passing in CI
- [ ]  Load test at 100 shops passes < 10s
- [ ]  4 critical alerts configured

**Only when this checklist is 100% complete should first customer onboarding begin.**

---

*MindFleet Phase 1 Production Readiness Plan v1.0*

*Quintuple Technology — Internal Engineering Governance*

*Date: 2026-04-13*