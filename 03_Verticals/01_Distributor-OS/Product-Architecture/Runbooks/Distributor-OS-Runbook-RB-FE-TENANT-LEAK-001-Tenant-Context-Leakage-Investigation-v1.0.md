---
title: Tenant Context Leakage Investigation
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-FE-TENANT-LEAK-001-Tenant-Context-Leakage-Investigation-v1.0.md
tags: [distributor-os, runbook, migrated-from-notion]
---
# Tenant Context Leakage Investigation

Component: Tenant Onboarding Service (../../Architecture/System%20Components/Tenant%20Onboarding%20Service%2031976485bdd680f591b1e35d1235b570.md), Frontend Security Model (../../Architecture/System%20Components/Frontend%20Security%20Model%2031b76485bdd680cbb609e8077b42faa4.md), Frontend State Architecture (../../Architecture/System%20Components/Frontend%20State%20Architecture%2031b76485bdd680078c74c0fdc71eeb87.md), Frontend API Integration Layer (../../Architecture/System%20Components/Frontend%20API%20Integration%20Layer%2031b76485bdd680c98169d81085737b2f.md)
Created time: March 7, 2026 1:55 AM
Detection: Indicators:
- tenant_id mismatch between frontend state and API response
- API response payload contains foreign tenant entity IDs
- RLS audit logs show denied queries followed by unexpected frontend rendering
- Error logs indicating stale auth context or token reuse
- Session replay tools showing cross-tenant navigation paths

Monitoring sources:
- Frontend telemetry (Sentry / error tracking)
- Backend audit logs
- API gateway request logs
- Auth token validation logs
Escalation: L1: Frontend On-Call Engineer
L2: Platform Architect
L3: Security Incident Response Lead

If confirmed cross-tenant API leakage:
- Escalate to SEV0 security breach protocol
Last Updated: March 7, 2026
Owner: Quintuple Technology
Runbook ID: RB-FE-TENANT-LEAK-001
Severity: SEV1
Steps: Immediate containment:
- Disable affected UI screens via feature flag if leakage confirmed
- Force logout of active sessions for affected tenants
- Invalidate session tokens via auth provider

Confirm impact scope:
- Identify affected tenants
- Identify impacted entities (shops, routes/dispatch runs, invoices, staff)
- Determine whether leakage is UI-only or present in API responses

Validate backend isolation:
- Inspect RLS enforcement on affected tables
- Confirm tenant_id is included in query filters
- Validate API gateway tenant middleware

Inspect frontend context handling:
- Look for stale React state
- Verify tenant context provider correctness
- Check cached API responses
- Check SWR/React Query cache keys

Invalidate client caches:
- Purge browser cache
- Reset local storage keys
- Clear query caches

Patch & deploy:
- Enforce tenant context in API query keys
- Reset state on tenant switch
- Include tenant_id in cache keys
- Correct routing guards
- Redeploy frontend build if required
Trigger: Manual report

<aside>
🛡️

**SEV1 Security Incident Runbook — Tenant Context Leakage (Frontend)**

- If cross-tenant *API* leakage is confirmed, immediately escalate to **SEV0**.
</aside>

---

## 🆔 Runbook ID

RB-FE-TENANT-LEAK-001

## 🚨 Trigger

Signals indicating potential cross-tenant data exposure in the frontend:

- User reports seeing shops, routes, invoices, or staff belonging to another tenant
- Observability alerts indicating mismatched `tenant_id` in API responses
- Sentry/Telemetry logs showing tenant context mismatch between session token and response payload
- Unexpected data appearing after login switch between tenants
- QA / automated tests detecting cross-tenant UI rendering

## 🔥 Severity

**SEV1 – Security Incident**

---

## 🔎 Detection

**Indicators**

- `tenant_id` mismatch between frontend state and API response
- API response payload contains foreign tenant entity IDs
- RLS audit logs show denied queries followed by unexpected frontend rendering
- Error logs indicating stale auth context or token reuse
- Session replay tools showing cross-tenant navigation paths

**Monitoring sources**

- Frontend telemetry (Sentry / error tracking)
- Backend audit logs
- API gateway request logs
- Auth token validation logs

---

## 🧭 Triage Map (at-a-glance)

```mermaid
flowchart TD
	A[Alert / Report: Cross-tenant UI data] --> B{Is leakage in API response?}
	B -- "Yes" --> C[SEV0: Security breach protocol]
	B -- "No / Unclear" --> D[SEV1: Frontend context + cache investigation]
	D --> E[Check tenant context provider + state reset]
	D --> F[Check SWR/React Query cache keys include tenant_id]
	D --> G[Check API gateway middleware tenant propagation]
	G --> H[Validate RLS + tenant_id query filters]
	E --> I[Patch + redeploy]
	F --> I
	H --> I
	I --> J[Recovery verification + regression tests]
```

---

## ✅ Resolution Steps

### 1) 🚧 Immediate Containment

- Temporarily disable affected UI screens via feature flag if leakage confirmed
- Force logout of active sessions for affected tenants
- Invalidate session tokens via auth provider

### 2) 🧩 Confirm Impact Scope

- Identify affected tenants
- Identify impacted entities (shops, dispatch runs, invoices)
- Verify whether leakage is UI rendering only or actual API response issue

### 3) 🧱 Validate Backend Isolation

- Inspect RLS enforcement on affected tables
- Confirm `tenant_id` is included in query filters
- Validate API gateway tenant middleware

### 4) 🧠 Inspect Frontend Context Handling

Check for:

- stale React state
- incorrect tenant context provider
- cached API responses
- incorrect SWR/React Query cache key

### 5) 🧹 Invalidate Client Caches

- Purge browser cache
- Reset local storage keys
- Clear query caches

### 6) 🩹 Patch Issue

Possible fixes:

- enforce tenant context in API query keys
- reset state on tenant switch
- include tenant_id in cache keys
- correct routing guards

### 7) 🚀 Redeploy frontend build (if required)

---

## 📣 Escalation

- L1: Frontend On-Call Engineer
- L2: Platform Architect
- L3: Security Incident Response Lead

**If confirmed cross-tenant API leakage:**

→ escalate to **SEV0 security breach protocol**

---

## 🧪 Recovery Verification

- Validate that API responses contain only correct `tenant_id`
- Verify UI renders only tenant-scoped entities
- Execute cross-tenant regression tests
- Validate RLS policies through backend queries
- Confirm no recurrence in telemetry within monitoring window