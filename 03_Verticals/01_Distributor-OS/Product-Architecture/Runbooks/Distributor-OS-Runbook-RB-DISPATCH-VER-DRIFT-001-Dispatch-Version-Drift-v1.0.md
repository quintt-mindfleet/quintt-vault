---
title: Dispatch Version Drift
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-DISPATCH-VER-DRIFT-001-Dispatch-Version-Drift-v1.0.md
tags: [distributor-os, runbook, migrated-from-notion]
---
# Dispatch Version Drift

Component: Dispatch Planning Engine (../../Architecture/System%20Components/Dispatch%20Planning%20Engine%2031976485bdd6809c950fda798cb2ffa1.md), Staff Execution Mobile (../../Architecture/System%20Components/Staff%20Execution%20Mobile%2031c76485bdd68041a778c81198c30c42.md)
Created time: March 6, 2026 12:48 AM
Detection: Signals: staff app dispatch_version mismatch; stale payload after override; metric dispatch_version_mismatch_count > 0; event_journal DispatchOverridden after DispatchStarted.
Escalation: L1 Backend On-Call Engineer
L2 Platform Architect
L3 Founder escalation
Last Updated: March 6, 2026
Owner: Quintuple Technology
Runbook ID: RB-DISPATCH-VER-DRIFT-001
Severity: SEV1
Steps: 1) Identify affected dispatch_run + current approved dispatch_version.
2) Determine staff device execution version (from request payload/logs).
3) Force refresh payload for affected assignment(s).
4) Push notification dispatch_update_required.
5) Reject stale writes with VERSION_CONFLICT.
6) Confirm client reload + latest stop order.
7) Verify dispatch_stops rows reflect latest dispatch_version.
8) Emit DispatchVersionResynced event.
Trigger: Staff app error

## 🚨 Trigger

Dispatch execution detected using a version different from the approved dispatch version.

Typical signals:

- Staff app reports `dispatch_version ≠ approved_version`
- Override performed after staff execution started
- Staff device operating on stale cached dispatch payload

## 🔍 Detection

Indicators that drift occurred:

1. `dispatch_stops.dispatch_version` differs from the latest `dispatch_runs.dispatch_version`.
2. Staff API request contains outdated `dispatch_version`.
3. Alert from metric:

```
dispatch_version_mismatch_count > 0
```

1. Event journal contains:

```
DispatchOverridden
```

after `DispatchStarted`.

## 🛠️ Resolution Steps

```mermaid
sequenceDiagram
	autonumber
	participant StaffApp as Staff app
	participant API as API gateway
	participant DB as DB (RLS)
	participant Worker as Dispatch service
	StaffApp->>API: Update stop (dispatch_version = X)
	API->>DB: Validate assignment ownership + version pin
	alt Version mismatch
		API-->>StaffApp: VERSION_CONFLICT
		Worker-->>StaffApp: dispatch_update_required
	else Version OK
		API->>DB: Apply allowed update (status/timestamps)
		API-->>StaffApp: OK
	end
```

1. Identify affected dispatch run:

```
SELECT id, dispatch_version, status
FROM dispatch_runs
WHERE id = <dispatch_run_id>;
```

1. Determine active staff execution version.
2. Compare against approved version.
3. If staff is executing outdated version:
- Force refresh dispatch payload for that staff assignment.
- Push notification to staff device:

```
dispatch_update_required
```

1. Prevent further updates from stale version by rejecting requests:

```
VERSION_CONFLICT
```

1. Confirm staff client reloads route.
2. Ensure updated version appears in `dispatch_stops`.

## 📣 Escalation

Level 1 — Backend On-Call Engineer

Level 2 — Platform Architect

Level 3 — Founder escalation

## ✅ Recovery Verification

<aside>
✅

Success criteria: staff requests carry the latest approved `dispatch_version`, the staff UI reflects latest stop order, and a `DispatchVersionResynced` event is present.

</aside>

Confirm:

1. Staff execution requests contain correct version.

```
dispatch_version == dispatch_runs.dispatch_version
```

1. No additional version mismatch events logged.
2. Staff route UI reflects latest stop order.
3. Event journal records correction:

```
DispatchVersionResynced
```

**Component:** Dispatch Planning Engine

**Severity:** SEV1