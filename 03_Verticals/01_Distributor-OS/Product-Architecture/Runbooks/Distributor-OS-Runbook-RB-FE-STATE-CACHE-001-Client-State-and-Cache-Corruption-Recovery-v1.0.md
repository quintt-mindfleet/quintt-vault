---
title: Client State & Cache Corruption Recovery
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-FE-STATE-CACHE-001-Client-State-and-Cache-Corruption-Recovery-v1.0.md
tags: [distributor-os, runbook, migrated-from-notion]
---
# Client State & Cache Corruption Recovery

Component: Frontend State Architecture (../../Architecture/System%20Components/Frontend%20State%20Architecture%2031b76485bdd680078c74c0fdc71eeb87.md), Frontend API Integration Layer (../../Architecture/System%20Components/Frontend%20API%20Integration%20Layer%2031b76485bdd680c98169d81085737b2f.md), Staff Execution Mobile (../../Architecture/System%20Components/Staff%20Execution%20Mobile%2031c76485bdd68041a778c81198c30c42.md)
Created time: March 7, 2026 2:02 AM
Detection: Indicators:
- UI displaying stale data despite successful API response
- Mismatch between backend state and frontend rendering
- Unexpected UI states after navigation
- Repeated mutation retries

Monitoring sources:
- Frontend logs
- User reports
- Browser developer console errors
Escalation: L1: Frontend On-Call Engineer
L2: Platform Architect
Last Updated: March 7, 2026
Owner: Quintuple Technology
Runbook ID: RB-FE-STATE-CACHE-001
Severity: SEV2
Steps: Confirm scope:
- Determine whether issue affects all users, a specific tenant, or specific screens

Inspect state management layer:
- Check state store (Redux / Zustand / Context)
- Check query cache (React Query / SWR)
- Check mutation update handlers

Validate cache keys:
- Ensure cache keys include tenant_id
- Ensure cache keys include resource ID
- Ensure cache keys include query parameters

Invalidate corrupted cache:
- Invalidate query cache
- Reset client-side state
- Clear browser local storage/session storage

Validate mutation handlers:
- Ensure mutations update local cache correctly
- Ensure mutations trigger necessary re-fetches

Deploy fix if required:
- Include tenant scope in cache keys
- Reset state on login/tenant switch
- Correct mutation state updates
Trigger: Staff app error

<aside>
🧠

**Client State & Cache Corruption — Recovery Runbook (SEV2)**

- Use when UI is stale/duplicated/missing despite successful API responses.
</aside>

---

## 🆔 Runbook ID

RB-FE-STATE-CACHE-001

## 🚨 Trigger

Frontend state inconsistency causing incorrect UI behavior.

**Signals**

- UI showing outdated dispatch data
- Shop lists not updating after mutations
- Duplicated or missing records in UI
- Inconsistent counts between UI screens
- Mutation responses not reflected in UI

## 🔥 Severity

**SEV2**

---

## 🔎 Detection

**Indicators**

- UI displaying stale data despite successful API response
- Mismatch between backend state and frontend rendering
- Unexpected UI states after navigation
- Repeated mutation retries

**Monitoring sources**

- Frontend logs
- User reports
- Browser developer console errors

---

## 🧭 Diagnosis Map (fast path)

```mermaid
flowchart TD
	A[UI stale/incorrect after mutation] --> B{Backend data correct?}
	B -- "No / unknown" --> C[Validate API response + backend state]
	B -- "Yes" --> D{Cache key includes tenant_id + params?}
	D -- "No" --> E[Fix cache key + invalidate]
	D -- "Yes" --> F{Mutation handler updates cache?}
	F -- "No" --> G[Patch optimistic update / invalidate queries]
	F -- "Yes" --> H{Stale persisted state?}
	H -- "Yes" --> I[Clear local/session storage + reset store]
	H -- "No" --> J[Investigate re-render/selectors]
	E --> K[Verify recovery]
	G --> K
	I --> K
	J --> K
```

---

## ✅ Resolution Steps

### 1) 🌍 Confirm Scope

Identify whether issue occurs:

- across all users
- for a specific tenant
- only on certain screens

### 2) 🧩 Inspect State Management Layer

Check:

- state store (Redux / Zustand / Context)
- query cache (React Query / SWR)
- mutation update handlers

### 3) 🗝️ Validate Cache Keys

Ensure cache keys include:

- tenant_id
- resource ID
- query parameters

### 4) 🧹 Invalidate Corrupted Cache

Perform:

- query cache invalidation
- client-side state reset
- browser local storage cleanup

### 5) 🔁 Validate Mutation Handlers

Ensure mutations:

- update local cache correctly
- trigger necessary re-fetches

### 6) 🩹 Deploy Fix (if required)

Possible fixes:

- include tenant scope in cache keys
- reset state on login / tenant switch
- correct mutation state updates

---

## 📣 Escalation

- L1: Frontend On-Call Engineer
- L2: Platform Architect

---

## 🧪 Recovery Verification

- UI state matches backend data
- Mutations reflect immediately in UI
- No stale cache behavior observed