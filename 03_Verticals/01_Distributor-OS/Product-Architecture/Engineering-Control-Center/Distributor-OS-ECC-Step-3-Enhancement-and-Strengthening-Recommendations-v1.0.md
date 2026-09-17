---
title: Step 3 — Enhancement & Strengthening Recommendations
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Engineering-Control-Center/Distributor-OS-ECC-Step-3-Enhancement-and-Strengthening-Recommendations-v1.0.md
tags: [distributor-os, engineering-control-center, report, migrated-from-notion]
---
# Step 3 — Enhancement & Strengthening Recommendations

> **Dated snapshot**: This is a point-in-time report from April 2026, reflecting the
> engineering team's audit/readiness state at that date, not current state. Migrated
> for completeness as a historical record on 2026-09-17 (ENG-CTOPOD-20260917-12-A).

> **Classification:** Internal — Engineering Governance
> 

> **Date:** 2026-04-13
> 

> **Scope:** Deterministic Core only. Intelligence Layer excluded (Phase 2).
> 

> **Status:** Approved for execution
> 

---

## Enhancement 1 — API Gateway as a Shared Package

When the routing service and AI layer come online, all services need the same auth/tenant/rate-limit logic. Extract once in Phase 6.

**Target structure:**

```
packages/gateway-core/
  auth.middleware.ts
  tenant-context.ts
  plan-enforcement.ts
  rate-limiter.ts
  correlation.ts
  observability.ts
```

Every service imports `@mindfleet/gateway-core`. One codebase. One set of tests.

**Add to Phase 6 (Production Hardening)**

---

## Enhancement 2 — Tenant Onboarding State Machine Must Be in the API

The console onboarding wizard has no server-side truth. State lives only in localStorage and Zustand. If a user clears the browser, onboarding is lost. More critically, there is nothing to enforce readiness gates server-side.

**Required server-side state machine:**

```
REGISTERED → PLAN_SELECTED → TRIAL_ACTIVE → COMPANY_CONFIGURED
→ OPS_CONFIGURED → TEAM_CONFIGURED → READY
```

**Readiness gate — enforce at dispatch endpoint:**

```tsx
if (onboarding_state !== 'READY') {
  throw new Error('TENANT_NOT_READY');
}
```

**Add to Phase 1**

---

## Enhancement 3 — Plan Enforcement Must Be Real

Without plan enforcement, every customer stays on Foundation tier forever. No upgrade pressure, no commercial conversion.

**Plan limits to enforce:**

| Limit | Foundation | Command | Governance |
| --- | --- | --- | --- |
| Shops | ≤ 100 | ≤ 500 | ≤ 1000+ |
| Staff | ≤ 5 | ≤ 15 | Unlimited |
| Dispatch runs/day | 1 | 3 | Unlimited |

The `tenant_plan_state` and `tenant_usage_counters` tables exist. They need wiring.

**Add to Phase 2**

---

## Enhancement 4 — Shop Import Pipeline Validation

For a distributor onboarding 100–500 shops, a broken import pipeline means shops with missing geo coordinates, duplicates, and missing cadence data — all of which break dispatch.

**Required validation layers:**

- Schema validation (Zod) — required fields
- Geocoding fallback if lat/lng missing
- Deduplication check (phone + tenant_id)
- Minimum precision check (4 decimal places)
- Import result: imported count, rejected count, rejection details

**Add to Phase 1**

---

## Enhancement 5 — Dispatch Performance Must Be Verified Before Customer 1

The 10-second target has never been measured. The distance cache and route cache both have 0 rows.

**Required before first onboarding:**

1. Seed distance cache with synthetic Chennai geography data
2. Run benchmark: 1000 shops / 15 staff / 10 iterations
3. Confirm p95 < 10 seconds
4. If fails: define degradation response (partial plan at timeout)

**Add to Phase 6**

---

## Enhancement 6 — Event Journal Completeness

Every API mutation must emit a corresponding journal event in the same DB transaction.

**Missing event taxonomy (must add):**

- `dispatch.run.created`, `dispatch.run.approved`, `dispatch.run.override`, `dispatch.run.completed`, `dispatch.run.failed`
- `inventory.batch.added`, `inventory.allocated`, `inventory.low_stock`, `inventory.stockout`
- `delivery.stop.started`, `delivery.stop.completed`, `delivery.stop.failed`, `delivery.cash.collected`
- `invoice.generated`, `invoice.payment.recorded`
- `tenant.ready`, `tenant.trial.started`, `tenant.trial.expired`, `tenant.suspended`
- `override.created`, `plan.limit.hit`, `plan.limit.blocked`

**Rule:** If event write fails, mutation rolls back. Journal is not optional observability.

---

## Enhancement 7 — Database Schema Cleanup

Resolve before Phase 1 coding starts:

1. **`skus` vs `sku_catalog`** — FK evidence shows `sku_catalog` is canonical. Migrate data, drop `skus`.
2. **`usage_counters` vs `tenant_usage_counters`** — `increment_tenant_usage()` writes to `tenant_usage_counters`. Identify and drop `usage_counters` if redundant.
3. **`create_contact_submission()` in app DB** — writes to `website` schema. Document as controlled exception or migrate to separate project.

---

## Enhancement 8 — `mindfleet-ai` Scaffold (Phase 2 Readiness)

Three decisions to lock now so Phase 2 starts cleanly:

**Decision 1 — Tool Endpoint Contract Standard**

```
/v1/tools/dispatch/create
/v1/tools/dispatch/approve
/v1/tools/dispatch/explain/:id
/v1/tools/inventory/summary
/v1/tools/shops/list
/v1/tools/signals/current
```

Versioned. Breaking changes require new version. Defined in Phase 1 so Phase 2 cannot break them.

**Decision 2 — Provider Abstraction Interface**

```tsx
interface AIProvider {
  name: 'anthropic' | 'openai' | 'ollama';
  complete(request: AIRequest): Promise<AIResponse>;
  countTokens(request: AIRequest): number;
  estimateCost(tokens: TokenUsage): number;
}
```

**Decision 3 — Deployment model**

- Separate Render service
- LLM API keys live only in `mindfleet-ai` — never in `mindfleet-core-api`
- Communication to core-api via authenticated internal HTTP

---

## Enhancement 9 — Observability Minimum

**Four alerts that must exist before Customer 1:**

| Alert | Threshold | Action |
| --- | --- | --- |
| Dispatch compute time | > 10s for 3 consecutive runs | Page architect |
| API error rate | > 2% over 5 minutes | Page architect |
| DB CPU | > 80% sustained | Upgrade Supabase instance |
| Failed dispatch job | Any terminal failure | Notify tenant admin + page architect |

**Stack:** Pino structured logging (free), Sentry error tracking (free tier), Render built-in metrics.

---

## Enhancement Priority Matrix

| # | Enhancement | Phase | Impact |
| --- | --- | --- | --- |
| 1 | Gateway shared package | Phase 6 | High — enables clean service integration |
| 2 | Onboarding state machine in API | Phase 1 | Critical — no server truth without it |
| 3 | Plan enforcement wired | Phase 2 | Critical — commercial moat enforcement |
| 4 | Shop import validation | Phase 1 | High — prevents data quality failures |
| 5 | Dispatch performance benchmark | Phase 6 | Critical — validates 10s target |
| 6 | Event journal taxonomy | Phase 1+2 | High — audit trail completeness |
| 7 | DB schema cleanup | Pre-Phase 1 | Medium — prevents development confusion |
| 8 | mindfleet-ai scaffold | Phase 6 | High — clean Phase 2 start |
| 9 | Observability: Pino + Sentry + 4 alerts | Phase 6 | Critical — cannot operate blind |

---

## What Production-Grade Means for MindFleet

A distributor with 500 shops and 10 staff can onboard in under 30 minutes, run their first dispatch in under 60 seconds, have every delivery tracked, every invoice generated, every payment recorded — and none of their data is visible to any other distributor under any circumstance.

A second distributor can onboard the same day without the first distributor's dispatch slowing down, their RLS policies being bypassed, or their plan limits being ignored.

When something goes wrong, the event journal tells you exactly what happened, who did it, when, and in what order.

When the team pushes a schema change, a migration file is the source of truth. When the architect wants to know if tenant B can read tenant A's shops, a CI test answers that in 30 seconds.

---

*Step 3 Enhancement Recommendations v1.0*

*Quintuple Technology — Internal Engineering Governance*

*Date: 2026-04-13*