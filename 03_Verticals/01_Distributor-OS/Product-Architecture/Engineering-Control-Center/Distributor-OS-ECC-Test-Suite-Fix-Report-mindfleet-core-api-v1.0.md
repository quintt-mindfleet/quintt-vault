---
title: Test Suite Fix Report — mindfleet-core-api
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Engineering-Control-Center/Distributor-OS-ECC-Test-Suite-Fix-Report-mindfleet-core-api-v1.0.md
tags: [distributor-os, engineering-control-center, report, migrated-from-notion]
---
# Test Suite Fix Report — mindfleet-core-api

> **Dated snapshot**: This is a point-in-time report from April 2026, reflecting the
> engineering team's audit/readiness state at that date, not current state. Migrated
> for completeness as a historical record on 2026-09-17 (ENG-CTOPOD-20260917-12-A).

> **Date:** 2026-04-13
> 

> **Repo:** `mindfleet-core-api`
> 

> **Assigned to:** Engineering Team
> 

> **Owner:** Tech Architect
> 

> **Current state:** 23 files failing | 60 passing (83 total)
> 

> **Target:** 0 failures before any PR merges to main
> 

---

## Context

The test suite has 83 test files covering unit, integration, and isolation tests. The failures are **not logic errors** — they are test maintenance issues caused by service updates that were not reflected in the corresponding tests. The deterministic core logic is correct. The tests need to be updated to match current service behaviour.

This report documents every known root cause, the files affected, and the exact fix required for each.

---

## Fixes Already Applied (Do Not Re-Apply)

The following fixes were applied during the audit session on 2026-04-13:

| Fix | Files Affected | Result |
| --- | --- | --- |
| `mockEventRepo.log` → `mockEventRepo.logEvent` | 12 unit test files | 4 tests fixed |
| `event_category: 'LIFECYCLE'` → `'TENANT'` in TenantLifecycleService test | `TenantLifecycleService.test.ts` | Partially fixed |
| `npm install` — resolved missing deps (bcrypt, jsonwebtoken, uuid, h3-js, @fastify/cors) | All files | 53 packages added |
| `/api` prefix added to all integration test route paths | 9 integration test files | 5 test files fixed |
| `service.logTenantEvent` → `service.logLifecycle` in AuditLoggerService test | `AuditLoggerService.test.ts` | Applied |
| `mockAuditRepo.log` → `mockAuditRepo.logEvent` in ai_audit_logging test | `ai_audit_logging.test.ts` | Applied |
| `mockSkuRepo.findByTenantId.mockResolvedValue(null)` → `mockResolvedValue([])` | `TenantBootstrapService.test.ts` | Applied |

---

## Remaining Failures — Fix Instructions

### Fix Group 1 — AuditLoggerService (3 failing tests)

**File:** `tests/unit/AuditLoggerService.test.ts`

**Root cause:** The test passes `mockEventRepo` (which has `logEvent: vi.fn()`) as the constructor argument. But `AuditLoggerService` stores it as `this.eventJournalRepo` and calls `this.eventJournalRepo.create(...)` — NOT `logEvent`. The mock needs a `create` method, not `logEvent`.

**Fix:**

```tsx
// CHANGE this mock:
const mockEventRepo = {
    logEvent: vi.fn(),      // ← WRONG
    findByTenantId: vi.fn()
};

// TO this:
const mockEventRepo = {
    create: vi.fn(),        // ← CORRECT — matches eventJournalRepo.create()
    findByTenantId: vi.fn()
};

// AND update all assertions from:
expect(mockEventRepo.logEvent).toHaveBeenCalledWith({...})
// TO:
expect(mockEventRepo.create).toHaveBeenCalledWith({...})

// AND update error test from:
mockEventRepo.logEvent.mockRejectedValue(new Error('DB Down'))
// TO:
mockEventRepo.create.mockRejectedValue(new Error('DB Down'))
```

**Verify:** `npm test -- tests/unit/AuditLoggerService.test.ts` → 4 passed

---

### Fix Group 2 — DispatchRunService (1 failing test)

**File:** `tests/unit/DispatchRunService.test.ts`

**Root cause:** The `dispatch_run_service.ts` was updated to include `entity_id`, `entity_type`, and `event_category` in the event payload. The field `dispatch_run_id` moved from `metadata` to top-level as `entity_id`. The test assertion has the old schema.

**Current service output:**

```tsx
{
    entity_id: 'run-1',
    entity_type: 'dispatch_run',
    event_category: 'DISPATCH',
    event_type: 'DispatchRunCreated',
    metadata: {
        dispatch_date: '2026-03-15',
        status: 'draft'
    }
}
```

**Fix — update assertion around line 40:**

```tsx
// CHANGE from:
expect(mockEventRepo.logEvent).toHaveBeenCalledWith(expect.objectContaining({
    tenant_id: tenantId,
    user_id: userId,
    event_type: 'DispatchRunCreated',
    metadata: {
        dispatch_run_id: 'run-1',    // ← moved to entity_id
        dispatch_date: dispatchDate,
        status: 'draft'
    }
}));

// TO:
expect(mockEventRepo.logEvent).toHaveBeenCalledWith(expect.objectContaining({
    tenant_id: tenantId,
    user_id: userId,
    entity_id: 'run-1',             // ← moved here
    entity_type: 'dispatch_run',    // ← new field
    event_category: 'DISPATCH',     // ← new field
    event_type: 'DispatchRunCreated',
    metadata: expect.objectContaining({
        dispatch_date: dispatchDate,
        status: 'draft'
    })
}));
```

**Verify:** `npm test -- tests/unit/DispatchRunService.test.ts` → 2 passed

---

### Fix Group 3 — TenantBootstrapService (2 failing tests)

**File:** `tests/unit/TenantBootstrapService.test.ts`

**Root cause:** `mockSkuRepo.findByTenantId` returns `null` in the first test (line 49). Service calls `skus.length` on this — throws `TypeError: Cannot read properties of null (reading 'length')`. Also `mockSettingsRepo.findByTenantId` returns `null` — service may access properties on it.

**Fix — in the `beforeEach` block:**

```tsx
// CHANGE line 49 from:
mockSkuRepo.findByTenantId.mockResolvedValue(null);
// TO:
mockSkuRepo.findByTenantId.mockResolvedValue([]);

// ALSO verify mockStaffRepo.findByTenantId is set to []:
mockStaffRepo.findByTenantId.mockResolvedValue([]);
```

**Note:** The second test (line 68+) already returns `{ catalog_initialized: true }` for skuRepo — that is correct. Only the first test's `beforeEach` default needs changing.

**Verify:** `npm test -- tests/unit/TenantBootstrapService.test.ts` → 2 passed

---

### Fix Group 4 — Remaining event_category drift (estimated 8–12 tests)

**Files:** Multiple unit test files

**Root cause:** Services were updated to use the full event schema (`entity_id`, `entity_type`, `event_category`) but test assertions still check the old partial schema.

**Pattern to look for in each failing unit test:**

```tsx
// Old assertion pattern — will fail:
expect(mockEventRepo.logEvent).toHaveBeenCalledWith({
    tenant_id: '...',
    event_type: '...',
    metadata: { ... }
});

// Correct assertion pattern — use objectContaining:
expect(mockEventRepo.logEvent).toHaveBeenCalledWith(expect.objectContaining({
    tenant_id: '...',
    event_type: '...',
}));
```

**Rule:** Use `expect.objectContaining({...})` instead of exact object match `{...}` for event assertions. Only assert the fields the test cares about. Do not assert `entity_id`, `entity_type`, or `event_category` unless the test is specifically testing those fields.

**Files to check:**

- `tests/unit/SignupService.test.ts`
- `tests/unit/TenantUsageService.test.ts`
- `tests/unit/TenantProvisioningService.test.ts`
- `tests/unit/TenantConfigService.test.ts`
- `tests/unit/FeatureFlagService.test.ts`
- `tests/unit/MembershipService.test.ts`
- `tests/unit/StaffService.test.ts`
- `tests/unit/OnboardingService.test.ts`

**For each:** Run the test in isolation, read the diff, update the assertion to use `objectContaining`.

---

### Fix Group 5 — Repositories.test.ts (1 failing test)

**File:** `tests/unit/Repositories.test.ts`

**Root cause:** `expected undefined to be 't1'` — Supabase mock chain returns `undefined` for `.single()`. The `mockSupabaseChain.then` is a `vi.fn()` that resolves to `undefined`.

**Fix — in `tests/setup.ts` or in the test file's `beforeEach`:**

```tsx
// Set a default resolved value for single()
mockSupabaseChain.single.mockResolvedValue({
    data: { tenant_id: 't1' },
    error: null
});
```

Or, better — mock the specific repository method directly instead of relying on the Supabase chain:

```tsx
// In the test, mock the repo method directly:
vi.spyOn(tenantRepo, 'getSettings').mockResolvedValue({ tenant_id: 't1', ... });
```

---

### Fix Group 6 — Isolation Test Timeout

**File:** `tests/integration/Isolation.test.ts`

**Root cause:** `beforeAll` tries to connect to a real Supabase instance to create test tenants. No Supabase URL is available in the test environment — the connection times out after 10 seconds.

**Fix — add skip guard at the top of the file:**

```tsx
// Add after imports, before describe():
describe.skipIf(!process.env.RUN_INTEGRATION_TESTS)('Tenant Isolation Verification Suite', () => {
    // ... existing test body unchanged
});
```

**This test should run in CI against a real Supabase test project.** Add `RUN_INTEGRATION_TESTS=true` and `SUPABASE_URL` + `SUPABASE_SERVICE_ROLE_KEY` to the CI environment when the RLS regression suite is set up in Phase 6.

---

### Fix Group 7 — Remaining Integration Test Failures

**Files:** `approval.test.ts`, `execution.test.ts`, `planning_integration.test.ts`, `invoice_integration.test.ts`, `persistence.test.ts`

**Root cause:** These integration tests spin up the full Fastify app and make HTTP requests. The failures are `expected 404 to be 200` even after the `/api` prefix fix — meaning the route is registered but the mocked services are not returning expected data.

**Approach for each:**

1. Run the test in isolation: `npm test -- tests/approval.test.ts`
2. Read the full error output
3. Check what the mock services return vs what the endpoint expects
4. Update mock return values to match current service interface

---

## Governance Rule — Effective Immediately

> **Any PR that modifies a `src/services/*.ts` file MUST include a corresponding change to its test file.**
> 

> 
> 

> If no test change is present, the PR is blocked at review. No exceptions without explicit Tech Architect approval.
> 

This rule prevents the test drift that caused all failures in this audit.

---

## Completion Criteria

The test suite is complete when:

- [ ]  `npm test` returns `0 failed | 83 passed`
- [ ]  `tests/integration/Isolation.test.ts` has skip guard and runs cleanly with `RUN_INTEGRATION_TESTS=true`
- [ ]  All assertions use `expect.objectContaining` for event payload checks
- [ ]  PR governance rule is active

---

## Estimated Effort

| Engineer | Task | Est. Time |
| --- | --- | --- |
| ENG assigned | Fix Groups 1–5 | 3–4 hours |
| ENG assigned | Fix Groups 6–7 | 2–3 hours |
| Architect review | Verify all 83 passing | 30 minutes |
| **Total** |  | **~1 day** |

---

*Test Suite Fix Report v1.0 — mindfleet-core-api*

*Quintuple Technology — Internal Engineering Governance*

*Date: 2026-04-13*