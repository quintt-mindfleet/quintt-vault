---
title: MindFleet First Dispatch Experience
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-UX-FDE-001-MindFleet-First-Dispatch-Experience-v1.0.md
tags: [distributor-os, spec, migrated-from-notion]
---
# MindFleet First Dispatch Experience

AI summary: The First Dispatch Experience (FDE) is crucial for establishing trust and control for distributors interacting with MindFleet. It includes a guided operational flow from command center entry to execution monitoring, emphasizing transparency, explicit approval, and operational capability. Key steps involve generating a dispatch draft, providing operational explanations, and monitoring execution with real-time feedback. Metrics are captured to assess onboarding effectiveness, and recommendations include reinforcing user confidence post-approval.
Changelog: v1.0 (2026-03-06): Approved First Dispatch Experience spec created and formatted with diagrams and KPI visuals.
Component: Dispatch Planning Engine (../../Architecture/System%20Components/Dispatch%20Planning%20Engine%2031976485bdd6809c950fda798cb2ffa1.md), Frontend Layout System (../../Architecture/System%20Components/Frontend%20Layout%20System%2031b76485bdd680d0ae3af26618f6fd43.md), Frontend API Integration Layer (../../Architecture/System%20Components/Frontend%20API%20Integration%20Layer%2031b76485bdd680c98169d81085737b2f.md)
Created time: March 6, 2026 11:14 PM
Doc ID: SPEC-UX-FDE-001
Effective Date: March 6, 2026
Last edited time: March 7, 2026 6:46 PM
Owner: Quintuple Technology
Reviewers: Quintuple Technology
Status: Approved
Type: Product Specification
Version: 1.0

<aside>
🚀

**First Dispatch Experience (FDE) — Operational Proof Moment**

The first dispatch is the tenant’s first real interaction with MindFleet operations.

It must make the distributor feel: **trust**, **understanding**, and **control**.

</aside>

### Must demonstrate

- ✅ Operational capability
- 🔎 Transparent decisions (auditable)
- 🧑‍⚖️ Explicit approval gating
- 📡 Live execution feedback

### Positioning

- 🧠 Execution system (deterministic)
- 🚫 Not an ERP setup flow
- 🧾 Governance-first (journaled lifecycle)

---

## 🎯 Intent

Define the **MindFleet First Dispatch Experience (FDE)** — the first real operational interaction after onboarding.

This moment is critical for adoption because it determines whether the distributor:

- trusts the system
- understands the planning model
- feels in control of operations

The First Dispatch Experience must demonstrate the MindFleet execution philosophy:

```
Intent → System Plan → Human Approval → Execution → Audit
```

```mermaid
flowchart LR
	I["📝 Intent"] --> P["🧠 System Plan"] --> A["🧑‍⚖️ Human Approval"] --> E["⚙️ Execution"] --> J["🧾 Audit / Journal"]
```

The experience must:

- prove operational capability
- explain decisions transparently
- require explicit approval
- show real execution feedback

The FDE is the **first operational proof** that MindFleet is an **execution system**, not an ERP tool.

---

# Scope

The First Dispatch Experience applies to the **first operational dispatch created by the tenant**.

This flow includes:

1. Command Center prompt
2. Dispatch draft generation
3. System reasoning explanation
4. Approval gating
5. Execution activation
6. Monitoring feedback

The experience applies to the **COO Pod only**.

---

# 🧱 Architecture

The First Dispatch Experience follows a **guided operational flow**.

```
Command Center Prompt
→ Dispatch Draft Generation
→ Operational Explanation
→ Approval Gate
→ Execution Start
→ Live Monitoring
```

```mermaid
flowchart TD
	S1["1. 🕹️ Command Center Prompt"] --> S2["2. ⚡ Dispatch Draft"] --> S3["3. 🔍 Explain Why"] --> S4["4. 🧑‍⚖️ Approve"] --> S5["5. ▶️ Start Execution"] --> S6["6. 📡 Live Monitoring"] --> S7["7. 🧾 Governance Journal"]
```

This flow reinforces MindFleet’s deterministic execution model.

---

# Step 1 — Command Center Entry

After onboarding activation, the user lands in **Command Center**.

### System Message

Display a contextual onboarding message.

Title:

```
MindFleet is ready
```

Body text:

```
Your distribution network has been configured successfully.

You can now generate your first dispatch plan.
```

Primary CTA:

```
Plan Today's Dispatch
```

Secondary CTA:

```
Review Network Data
```

---

# Step 2 — Intent Input

User initiates dispatch planning.

### Command Input Placeholder

```
Plan today's dispatch
```

Quick action buttons:

```
Plan Dispatch
Review Inventory
Check Capacity
View Shop Network
```

Clicking **Plan Dispatch** triggers dispatch planning.

---

# Step 3 — Dispatch Draft Generation

MindFleet generates a **Dispatch Draft**.

### Dispatch Draft Panel

Fields:

| Field | Description |
| --- | --- |
| Dispatch Date | current date |
| Total Stops | calculated |
| Staff Assigned | number of staff |
| Estimated Distance | route estimate |
| Dispatch Confidence | confidence score |

Example output:

```
Dispatch Draft Generated

Stops: 168
Staff Assigned: 4
Estimated Distance: 112 km
Dispatch Confidence: 92%
```

```mermaid
xychart-beta
	title "Draft KPIs (Example)"
	x-axis [Stops, Staff, Distance_km, Confidence_pct]
	y-axis "Value" 0 --> 200
	bar [168, 4, 112, 92]
```

---

# Step 4 — Operational Explanation

The system must show **why the plan was generated**.

Title:

```
Why This Plan
```

Explanation example:

```
Distance priority applied
Vehicle capacity balanced
Shop cadence respected
FIFO stock allocation enforced
```

This explanation reinforces **system transparency and trust**.

---

# Step 5 — ⚠️ Risk Signals

The system must surface operational signals.

<aside>
🧭

Signals must be:

- **visible** before approval
- **actionable** (each has View Details)
- **traceable** (logged to journal)
</aside>

Example signals:

```
Inventory Risk: LOW
Capacity Risk: LOW
SLA Risk: LOW
```

If issues exist:

```
Capacity Risk: MEDIUM
Vehicle 2 approaching stop limit
```

Each signal must provide a **View Details** link.

---

# Step 6 — Dispatch Preview

Users must preview staff assignments.

### Preview Table

| Staff | Stops | Estimated Distance |
| --- | --- | --- |
| Staff A | 42 | 28 km |
| Staff B | 39 | 25 km |
| Staff C | 44 | 31 km |
| Staff D | 43 | 28 km |

This table represents the **draft dispatch plan**.

---

# Step 7 — Approval Gate

The user must explicitly approve execution.

Title:

```
Approve Dispatch Plan
```

Message:

```
Dispatch plans remain approval-gated.

MindFleet proposes the plan.
You approve execution.
```

Buttons:

Primary:

```
Approve Plan
```

Secondary:

```
Modify Plan
Regenerate Draft
Cancel
```

---

# Step 8 — Override Interaction

If user selects **Modify Plan**, override workflow begins.

Override modal fields:

| Field | Description |
| --- | --- |
| Override Type | reassignment / reorder / skip |
| Reason Tag | required |
| Impact Preview | before/after |

Reason tags:

```
CAPACITY
PRIORITY
SHOP_REQUEST
STAFF_ISSUE
OTHER
```

Example preview:

```
Shop moved from Staff B → Staff D
New stop count updated
Estimated distance adjusted
```

---

# Step 9 — Dispatch Approval

After approval:

System updates status:

```
Dispatch Status: APPROVED
Dispatch Version: v1
```

Message:

```
Dispatch locked for execution.
```

---

# Step 10 — Execution Activation

User starts dispatch execution.

Button:

```
Start Execution
```

System state:

```
Dispatch Status: IN_PROGRESS
```

Staff mobile consoles now receive route assignments.

---

# Step 11 — 📡 Execution Monitoring

User transitions to **Dispatch Monitor**.

### Monitoring Panel

KPI strip:

```mermaid
xychart-beta
	title "Live execution counters (Example)"
	x-axis [Delivered, Pending, Failed]
	y-axis "Stops" 0 --> 200
	bar [0, 168, 0]
```

| Metric | Value |
| --- | --- |
| Delivered | 0 |
| Pending | 168 |
| Failed | 0 |
| ETA Risk | LOW |

---

### Stops Table

Columns:

| Stop | Shop | Staff | Status |
| --- | --- | --- | --- |
| 1 | Kumar Traders | Staff A | Pending |
| 2 | Devi Stores | Staff A | Pending |

Status changes as staff update deliveries.

---

# Step 12 — 🧾 Governance Journal

The system records dispatch lifecycle events.

```mermaid
sequenceDiagram
	autonomous U as User
	participant MF as MindFleet
	participant J as Journal
	U->>MF: Plan today's dispatch
	MF->>J: DispatchPlanned (inputsHash)
	U->>MF: Approve Plan
	MF->>J: DispatchApproved (version)
	U->>MF: Start Execution
	MF->>J: DispatchExecutionStarted
	MF-->>U: Live monitoring updates
```

Example entries:

```
08:12
DispatchPlanned
InputsHash: 9F1A3C

08:15
DispatchApproved
Version: v1

08:17
DispatchExecutionStarted
```

If overrides occur:

```
08:18
DispatchOverridden
Reason: CAPACITY
Version: v2
```

This ensures **audit visibility**.

---

# Failure Modes

## Dispatch Generation Failure

Possible causes:

- insufficient shop data
- inventory model conflict

System response:

```
Dispatch could not be generated.
Please review network configuration.
```

---

## Capacity Insufficient

If stops exceed capacity:

```
Delivery capacity insufficient for full network.
Consider adding staff or splitting dispatch.
```

---

## Inventory Shortage

If SKU insufficient:

```
Inventory shortage detected for SKU: Curd 125g
```

System suggests adjustment.

---

# Observability

The First Dispatch Experience must capture operational metrics.

Metrics:

```
time_to_first_dispatch
dispatch_generation_time
dispatch_approval_time
override_frequency
first_dispatch_success_rate
```

These metrics measure onboarding effectiveness.

---

# Notion Knowledge Base Registration

Create new entry in **Spec Registry**.

Title

```
MindFleet First Dispatch Experience
```

Doc ID

```
SPEC-UX-FDE-001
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
Staff Mobile Console
```

---

# Recommendation

Add a small reinforcement panel after first dispatch approval.

Example:

```
First Dispatch Activated

168 stops scheduled
4 staff assigned
Estimated completion: 5h 20m
```

This confirms operational activation.

---

# Stronger Alternative

Add a **Dispatch Confidence Indicator**.

Example:

```
Dispatch Confidence: 92%
```

Factors:

- data quality
- route clustering
- inventory sufficiency

This helps users understand system reliability.