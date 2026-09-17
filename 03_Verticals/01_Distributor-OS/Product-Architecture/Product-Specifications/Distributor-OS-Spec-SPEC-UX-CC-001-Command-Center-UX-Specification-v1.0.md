---
title: Command Center UX Specification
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-UX-CC-001-Command-Center-UX-Specification-v1.0.md
tags: [distributor-os, spec, migrated-from-notion]
---
# Command Center UX Specification

AI summary: The Command Center serves as the primary operational interface for distributors, focusing on managing execution through a control surface that surfaces signals, generates system plans, and enforces approval-gated execution while maintaining audit transparency. It features a three-column layout for operational signals, system plans, and decision panels, and integrates with various backend components. The design emphasizes being signal-driven rather than analytics-heavy, ensuring users can make informed operational decisions effectively.
Changelog: v1.0 (2026-03-06): Approved Command Center UX spec created and visually enhanced with diagrams, signal/KPI visuals, and governance flow.
Component: Frontend Layout System (../../Architecture/System%20Components/Frontend%20Layout%20System%2031b76485bdd680d0ae3af26618f6fd43.md), Frontend API Integration Layer (../../Architecture/System%20Components/Frontend%20API%20Integration%20Layer%2031b76485bdd680c98169d81085737b2f.md), Frontend State Architecture (../../Architecture/System%20Components/Frontend%20State%20Architecture%2031b76485bdd680078c74c0fdc71eeb87.md)
Created time: March 6, 2026 11:18 PM
Doc ID: SPEC-UX-CC-001
Effective Date: March 6, 2026
Last edited time: March 7, 2026 6:47 PM
Owner: Quintuple Technology
Reviewers: Quintuple Technology
Status: Approved
Type: Product Specification
Version: 1.0

<aside>
🧭

**Command Center — Operational Control Surface**

The daily operating console for distributors to manage execution.

Designed to surface **signals**, produce **system plans**, enforce **approval-gated execution**, and maintain **full audit transparency**.

</aside>

### Always visible

- ⚠️ Current operational risk
- 🧠 System recommendation + explanation
- ✅ Available decisions (approval-gated)

### Not the Command Center

- 📊 Analytics-heavy reporting
- 🧾 Manual CRUD workflows
- 🧩 Configuration labyrinths

---

## 🎯 Intent

Define the **Command Center** — the primary operational interface of MindFleet Distributor OS.

The Command Center is the **daily operating console** used by distributors to manage execution.

Unlike traditional ERP dashboards, the Command Center must function as a **control surface for operational decisions**.

The Command Center must support the execution lifecycle:

```
Intent → System Plan → Human Approval → Execution → Monitoring → Audit
```

```mermaid
flowchart LR
	I["📝 Intent"] --> P["🧠 System Plan"] --> A["🧑‍⚖️ Human Approval"] --> E["⚙️ Execution"] --> M["📡 Monitoring"] --> J["🧾 Audit"]
```

<aside>
🧑‍⚖️

**Governance rule:** nothing executes without explicit approval. All plan/override/execution events are journaled.

</aside>

The interface must:

- surface operational signals
- generate system plans
- enable approval-gated execution
- maintain full audit transparency

This interface must become the **default landing screen for all Admin and Manager roles**.

---

# Scope

The Command Center provides:

- operational signal monitoring
- command-driven system interaction
- dispatch planning initiation
- system-generated explanations
- approval workflows
- execution status monitoring

The Command Center **does not perform manual CRUD operations**.

Manual operations occur in SaaS fallback screens.

The Command Center is responsible for:

```
Operational decisions
System orchestration
Execution control
```

---

# 🧱 Architecture

The Command Center follows a **three-column operational console layout**.

```
Operational Signals | System Plan | Decision Panel
```

```mermaid
flowchart LR
	S["⚠️ Signals\n(risk + triggers)"] --> P["🧠 System Plan\n(draft + explanation)"] --> D["✅ Decisions\n(approve / override / execute)"]
	P --> X["📡 Execution Status\n(progress + exceptions)"]
	D --> X
	X --> J["🧾 Journal\n(audit trail)"]
```

<aside>
🧠

**Design invariant:** users must always see risk, recommendations, and available decisions in one screen.

</aside>

Layout structure:

```
┌─────────────────────────────────────────────┐
│ Command Input                               │
├───────────────┬─────────────────────────────┤
│ Signals       │ System Plan + Explanation   │
│               │                             │
│               │                             │
├───────────────┴───────────────┬─────────────┤
│ Execution Status               │ Decisions  │
└────────────────────────────────┴────────────┘
```

```mermaid
flowchart TB
	CI["⌨️ Command Input\n(intent capture)"]
	row1[" "]
	SIG["⚠️ Signals Panel"]
	PLAN["🧠 Plan + Explanation"]
	STAT["📡 Execution Status"]
	DEC["✅ Decision Panel"]
	CI --> SIG
	CI --> PLAN
	SIG --> STAT
	PLAN --> DEC
	STAT --> DEC
```

This structure ensures users always see:

1. **current operational risk**
2. **system recommendations**
3. **available decisions**

---

# Interfaces

The Command Center integrates with multiple backend components.

### Dispatch Engine

APIs:

```
POST /dispatch_runs
GET /dispatch_runs/{id}
POST /dispatch_runs/{id}/approve
POST /dispatch_runs/{id}/override
```

### Inventory System

APIs:

```
GET /inventory/summary
GET /inventory/risk
```

### Network System

APIs:

```
GET /shops
GET /shops/risk
```

### Journal System

APIs:

```
GET /journal/events
```

### Staff System

APIs:

```
GET /staff/capacity
GET /staff/utilization
```

---

# Command Center Components

## Command Input

The command input provides **intent-based interaction** with the system.

Input placeholder examples:

```
Plan today's dispatch
Show stock risk
Generate invoice batch
Check delivery delays
```

Quick action buttons must appear below input.

Buttons:

```
Plan Dispatch
Review Inventory
Check Capacity
View Network
```

These buttons generate structured commands.

---

## ⚠️ Operational Signals Panel

This panel shows **high-priority operational signals**.

```mermaid
xychart-beta
	title "Example: Signals severity mix"
	x-axis [High, Medium, Low]
	y-axis "Signals" 0 --> 10
	bar [2, 4, 6]
```

<aside>
⚡

Signals must be short, severe-first, and actionable (tap for details).

</aside>

Signals displayed:

| Signal | Description |
| --- | --- |
| Dispatch Required | dispatch not yet generated |
| Inventory Risk | low stock or SKU shortages |
| Capacity Risk | delivery capacity insufficient |
| SLA Risk | route completion risk |
| Collections Risk | payment delays |
| Data Quality | network data health |

Each signal contains:

- severity indicator
- short explanation
- navigation link

Example:

```
Inventory Risk: MEDIUM
SKU: Curd 125g
Stock coverage: 1.8 days
```

---

## 🧠 Dispatch Plan Panel

Displays system-generated dispatch draft.

```mermaid
xychart-beta
	title "Draft KPI snapshot (Example)"
	x-axis [Stops, Staff, Distance_km, Confidence_pct]
	y-axis "Value" 0 --> 200
	bar [168, 4, 112, 92]
```

Fields displayed:

Field

---

Dispatch Date

---

Total Stops

---

Staff Assigned

---

Estimated Distance

---

Dispatch Confidence

---

Example output:

```
Dispatch Draft Generated

Stops: 168
Staff Assigned: 4
Estimated Distance: 112 km
Dispatch Confidence: 92%
```

---

## Plan Explanation Panel

Every system plan must include transparent reasoning.

Panel title:

```
Why This Plan
```

Example reasoning:

```
Distance priority applied
Vehicle capacity balanced
Shop cadence respected
FIFO stock allocation enforced
```

This panel reinforces **system transparency**.

---

## ✅ Decision Panel

The Decision Panel controls dispatch lifecycle.

```mermaid
stateDiagram-v2
	[*] --> Draft
	Draft --> Approved: Approve Plan
	Draft --> Draft: Regenerate Draft
	Draft --> Draft: Modify / Override
	Approved --> InProgress: Start Execution
	InProgress --> Monitoring: View Dispatch Monitor
	Monitoring --> [*]
```

Available actions depend on dispatch state.

### Draft State

Buttons:

```
Approve Plan
Modify Plan
Regenerate Draft
Cancel
```

---

### Approved State

Buttons:

```
Start Execution
```

Message:

```
Dispatch locked for execution
```

---

### Execution State

Buttons:

```
View Dispatch Monitor
```

Message:

```
Execution in progress
```

---

# Override Interaction

Overrides allow managers to modify system plans.

Overrides must follow strict workflow.

```
Override → Reason Tag → Preview Impact → Confirm
```

Override types:

Type

---

Shop reassignment

---

Stop reordering

---

Stop skipping

---

Quantity adjustment

---

Reason tags:

```
CAPACITY
PRIORITY
SHOP_REQUEST
STAFF_ISSUE
OTHER
```

Overrides increment dispatch version.

Example:

```
Dispatch Version
v1 → v2
```

---

# Execution Status Panel

Shows real-time execution progress.

Metrics displayed:

| Metric | Description |
| --- | --- |
| Delivered Stops | completed deliveries |
| Pending Stops | remaining stops |
| Failed Stops | unsuccessful deliveries |
| ETA Risk | predicted delay |

Example:

```
Delivered: 42
Pending: 126
Failed: 3
ETA Risk: LOW
```

---

# Operational Signals Feed

Below the primary panels, the system displays **recent operational events**.

Examples:

```
Vehicle 3 approaching stop limit
Inventory risk detected for SKU Milk 500ml
3 delayed payments detected
```

Each event links to a relevant operational screen.

---

# Failure Modes

## Dispatch Generation Failure

Possible causes:

- missing shop data
- insufficient staff capacity
- invalid inventory model

System response:

```
Dispatch plan could not be generated.
Please review network configuration.
```

---

## Inventory Conflict

Example:

```
SKU insufficient for planned dispatch
```

Mitigation:

system suggests adjusting quantities.

---

## Capacity Insufficient

Example:

```
Delivery capacity insufficient
```

Mitigation:

system recommends splitting dispatch.

---

# 📡 Observability

The Command Center must capture operational metrics.

Metrics:

```
command_usage_rate
dispatch_generation_time
dispatch_approval_time
override_frequency
signal_interaction_rate
```

```mermaid
flowchart LR
	O1["⌨️ command_usage_rate"] --- O2["⏱️ dispatch_generation_time"] --- O3["🧑‍⚖️ dispatch_approval_time"]
	O3 --- O4["🛠️ override_frequency"] --- O5["👆 signal_interaction_rate"]
```

These metrics help measure:

- operational adoption
- system trust
- user engagement

---

# Notion Knowledge Base Registration

Create new entry in **Spec Registry**.

Title

```
Command Center UX Specification
```

Doc ID

```
SPEC-UX-CC-001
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
Command Center
Dispatch Planner
Dispatch Monitor
Operational Journal
AI Orchestration Control Plane
```

---

# Recommendation

The Command Center must remain **signal-driven**, not analytics-heavy.

Design rule:

```
Command Center surfaces actions, not reports.
```

Reports belong to the **Insights module**, not the Command Center.

---

# Stronger Alternative

Future versions may introduce an **Operational Intervention Engine**.

Example signals:

```
Vehicle overload predicted
Move 5 stops to Vehicle 4
```

These interventions would remain **approval-gated** to preserve governance.