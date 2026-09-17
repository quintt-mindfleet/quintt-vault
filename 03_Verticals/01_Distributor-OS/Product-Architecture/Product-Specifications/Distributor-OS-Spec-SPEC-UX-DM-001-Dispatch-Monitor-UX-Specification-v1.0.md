---
title: Dispatch Monitor UX Specification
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-UX-DM-001-Dispatch-Monitor-UX-Specification-v1.0.md
tags: [distributor-os, spec, migrated-from-notion]
---
# Dispatch Monitor UX Specification

AI summary: The Dispatch Monitor is a real-time operational interface designed for managers to monitor dispatch execution, ensuring rapid issue detection and status clarity without allowing plan changes. It provides live delivery progress, route completion tracking, and failure monitoring, while integrating with existing execution tracking systems. The interface features a three-layer layout for efficient status identification and includes operational metrics for observability. Alerts for operational issues and limited intervention actions are also part of its functionality, emphasizing clarity and quick problem detection.
Changelog: v1.0 (2026-03-06): Approved Dispatch Monitor UX spec created and visually enhanced with monitoring layout diagrams, KPI/progress visuals, status transition model, alert + intervention flow, and observability metrics.
Component: Frontend Layout System (../../Architecture/System%20Components/Frontend%20Layout%20System%2031b76485bdd680d0ae3af26618f6fd43.md), Frontend API Integration Layer (../../Architecture/System%20Components/Frontend%20API%20Integration%20Layer%2031b76485bdd680c98169d81085737b2f.md), Frontend Observability (../../Architecture/System%20Components/Frontend%20Observability%2031b76485bdd6803090aaedd65beae4b8.md), Frontend State Architecture (../../Architecture/System%20Components/Frontend%20State%20Architecture%2031b76485bdd680078c74c0fdc71eeb87.md)
Created time: March 6, 2026 11:33 PM
Doc ID: SPEC-UX-DM-001
Effective Date: March 6, 2026
Last edited time: March 7, 2026 6:48 PM
Owner: Quintuple Technology
Reviewers: Quintuple Technology
Status: Approved
Type: Product Specification
Version: 1.0

<aside>
📡

**Dispatch Monitor — Live Execution Control View (Managers/Owners)**

A real-time operational interface to monitor dispatch execution after a run starts.

Optimized for **rapid issue detection**, **status clarity**, and **safe interventions** (without changing the plan).

**Rule:** Monitor observes and intervenes operationally; planning changes happen in Dispatch Planner via structured overrides.

</aside>

### Must provide

- 🟢 Live delivery progress
- ✅ Stop status visibility
- 🧭 Route completion tracking
- ❌ Failure monitoring
- 👥 Staff workload view
- ⏱️ ETA / completion estimates

### Must not allow

- 🚫 Dispatch plan edits
- 🚫 Route re-optimization in monitor
- 🚫 Unstructured overrides

---

## 🎯 Intent

Define the **Dispatch Monitor** — the real-time operational interface used by managers and owners to monitor dispatch execution after a dispatch run has started.

The Dispatch Monitor must provide:

- real-time delivery progress
- stop status visibility
- route completion tracking
- failure monitoring
- operational intervention capability

The Dispatch Monitor must function as the **live execution control view** during delivery operations.

This interface reinforces the MindFleet execution lifecycle:

```
Plan → Approve → Execute → Monitor → Audit
```

```mermaid
flowchart LR
	P["🧠 Plan"] --> A["✅ Approve"] --> E["⚙️ Execute"] --> M["📡 Monitor"] --> J["🧾 Audit"]
```

<aside>
🧑‍⚖️

**Governance boundary:** Monitor can flag and act operationally, but cannot change the dispatch structure.

</aside>

The Dispatch Monitor specifically supports the **Monitor stage**.

---

# Scope

The Dispatch Monitor provides visibility into:

- dispatch progress
- stop completion status
- staff workload
- delivery failures
- estimated route completion

The Dispatch Monitor must **not allow dispatch plan changes**.

All structural changes must occur through:

- Dispatch Planner
- structured overrides

The monitor exists for:

```
operational awareness
execution tracking
issue detection
```

---

# 🧱 Architecture

The Dispatch Monitor follows a **three-layer monitoring layout**.

```
KPI Strip
→ Dispatch Progress Table
→ Stop Detail Drawer
```

```mermaid
flowchart TB
	K["📊 KPI Strip\n(delivered • pending • failed • staff active • ETA risk)"] --> T["📋 Progress Table\n(all stops + status + ETA + last update)"] --> D["🧾 Stop Detail Drawer\n(context + items + timestamps + failure reason)"]
```

Layout structure:

```
┌──────────────────────────────────────────────┐
│ Dispatch Overview (KPI Strip)                │
├──────────────────────────────────────────────┤
│ Stop Execution Table                         │
│                                              │
│                                              │
├──────────────────────────────────────────────┤
│ Stop Detail Drawer                           │
└──────────────────────────────────────────────┘
```

<aside>
⚡

Top-to-bottom scanning is intentional: **KPIs → exceptions in table → detail drawer for action**.

</aside>

This layout ensures managers can quickly identify operational status.

---

# Interfaces

The Dispatch Monitor integrates with the execution tracking systems.

### Dispatch System

APIs:

```
GET /dispatch_runs/{id}
GET /dispatch_runs/{id}/status
```

---

### Staff Execution System

APIs:

```
GET /staff/stops/status
POST /staff/stops/{id}/status
```

---

### Operational Journal

APIs:

```
GET /journal/events
```

---

# Dispatch Overview (KPI Strip)

Displays high-level operational metrics.

Metrics displayed:

| Metric | Description |
| --- | --- |
| Delivered | completed stops |
| Pending | remaining stops |
| Failed | failed deliveries |
| Staff Active | active staff count |
| ETA Risk | predicted delay level |

Example display:

```
Delivered: 42
Pending: 126
Failed: 3
Staff Active: 4
ETA Risk: LOW
```

```mermaid
xychart-beta
	title "KPI strip counters (Example)"
	x-axis [Delivered, Pending, Failed]
	y-axis "Stops" 0 --> 200
	bar [42, 126, 3]
```

The KPI strip must update automatically.

---

# 📋 Dispatch Progress Table

Displays all stops associated with the dispatch.

```mermaid
pie title "Stop status distribution (Example)"
	"DELIVERED" : 42
	"PENDING" : 126
	"FAILED" : 3
```

Displays all stops associated with the dispatch.

Columns:

Column

---

Stop Order

---

Shop Name

---

Staff Assigned

---

Status

---

ETA

---

Last Update

---

Example:

| Stop | Shop | Staff | Status |
| --- | --- | --- | --- |
| 1 | Kumar Traders | Staff A | Delivered |
| 2 | Devi Stores | Staff A | Pending |
| 3 | Anand Stores | Staff B | Failed |

Status indicators:

```
PENDING
ARRIVED
DELIVERED
FAILED
```

Rows must support:

- sorting
- filtering
- search

---

# 🔄 Stop Status Updates

Stop statuses update based on staff actions.

Status transitions:

```
Pending → Arrived → Delivered
```

or

```
Pending → Arrived → Failed
```

```mermaid
stateDiagram-v2
	[*] --> Pending
	Pending --> Arrived
	Arrived --> Delivered
	Arrived --> Failed
	Delivered --> [*]
	Failed --> [*]
```

Status updates must appear immediately in the monitor.

---

# Stop Detail Drawer

Clicking a stop opens the detail drawer.

Fields displayed:

Field

---

Shop Name

---

Address

---

Assigned Staff

---

Delivery Items

---

Stop Status

---

Arrival Time

---

Completion Time

---

Failure Reason

---

Example:

```
Shop: Kumar Traders
Assigned Staff: Staff A
Status: Delivered
Arrival Time: 09:12
Completion Time: 09:16
```

---

# Delivery Failure Visibility

Failed deliveries must be clearly visible.

Example:

```
Stop Failed

Reason: Shop Closed
Reported By: Staff B
Time: 10:42
```

Failure entries must link to operational journal.

---

# 👥 Staff Activity Panel

Displays staff progress summary.

```mermaid
xychart-beta
	title "Staff completion (Example)"
	x-axis [Staff_A, Staff_B, Staff_C]
	y-axis "Stops completed" 0 --> 50
	bar [30, 28, 32]
```

Displays staff progress summary.

Fields:

Field

---

Staff Name

---

Stops Assigned

---

Stops Completed

---

Current Stop

---

Example:

| Staff | Assigned | Completed |
| --- | --- | --- |
| Staff A | 42 | 30 |
| Staff B | 39 | 28 |
| Staff C | 44 | 32 |

This panel helps managers track workforce progress.

---

# 🚨 Execution Alerts

The monitor must surface alerts when operational issues arise.

```mermaid
flowchart LR
	D1["Delay detected"] --> A1["Alert card"] --> L1["Link to stop / staff"] --> I1["Intervention options"]
	F1["Failure cluster"] --> A1
	R1["ETA risk rising"] --> A1
```

The monitor must surface alerts when operational issues arise.

Examples:

```
Staff C delayed at stop 12
3 consecutive delivery failures detected
Vehicle route delay predicted
```

Alerts must include navigation links.

---

# 🛠️ Intervention Actions

The Dispatch Monitor must allow **limited operational interventions**.

Allowed actions:

```
Contact Staff
View Shop Details
View Route
```

```mermaid
flowchart LR
	M["📡 Monitor"] --> C["📞 Contact Staff"]
	M --> S["🏪 View Shop Details"]
	M --> R["🗺️ View Route"]
	M -->|"for plan change"| DP["🗺️ Dispatch Planner"]
```

Direct dispatch changes are not allowed.

Managers must open Dispatch Planner to modify plans.

---

# Route Completion Summary

When dispatch completes.

Example screen:

```
Dispatch Completed

Total Stops: 168
Delivered: 159
Failed: 9
Completion Time: 5h 14m
```

Summary must link to journal entries.

---

# Failure Modes

## Stop Update Delay

If staff device loses connectivity.

Example:

```
Stop update pending from Staff B
```

Mitigation:

system retries updates.

---

## Dispatch Status Conflict

If multiple updates occur simultaneously.

Example:

```
Stop status conflict detected
```

Mitigation:

system reconciles latest timestamp.

---

## Staff Device Failure

Example:

```
Staff device offline
```

Mitigation:

manager receives alert.

---

# 📡 Observability

The Dispatch Monitor must track operational metrics.

Metrics:

```
real_time_update_latency
dispatch_completion_rate
failure_rate_per_dispatch
average_delivery_time
staff_delay_frequency
```

```mermaid
flowchart LR
	M1["⏱️ real_time_update_latency"] --- M2["✅ dispatch_completion_rate"] --- M3["❌ failure_rate_per_dispatch"]
	M3 --- M4["🕒 average_delivery_time"] --- M5["🐢 staff_delay_frequency"]
```

These metrics feed operational intelligence models.

---

# Notion Knowledge Base Registration

Create entry in **Spec Registry**.

Title

```
Dispatch Monitor UX Specification
```

Doc ID

```
SPEC-UX-DM-001
```

Type

```
Product Specification
```

Status

```
Approved
```

Version

```
1.0
```

Component Relations

```
Dispatch Monitor
Staff Execution Console
Operational Journal
Dispatch Engine
```

---

# Recommendation

The Dispatch Monitor must prioritize **clarity and rapid problem detection**.

Design rule:

```
Operational problems must be visible within 5 seconds.
```

Managers must immediately identify:

- delays
- failures
- route completion progress

---

# Stronger Alternative

Future versions may introduce **predictive monitoring signals**.

Example:

```
Stop delay predicted at cluster 3
Suggested intervention: adjust route order
```

These signals would remain **approval-gated**.