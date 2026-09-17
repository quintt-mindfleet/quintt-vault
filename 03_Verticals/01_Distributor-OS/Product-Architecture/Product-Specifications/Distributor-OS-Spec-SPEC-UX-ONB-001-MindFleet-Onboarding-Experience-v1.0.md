---
title: MindFleet Onboarding Experience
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-UX-ONB-001-MindFleet-Onboarding-Experience-v1.0.md
tags: [distributor-os, spec, migrated-from-notion]
---
# MindFleet Onboarding Experience

AI summary: The MindFleet Onboarding Wizard aims to establish trust and demonstrate operational intelligence, enabling users to configure a minimum viable operational model and achieve their first dispatch in 3–5 minutes. The onboarding process includes six steps: Welcome Handshake, Business Profile, Distribution Network, Product Inventory, Delivery Resources, and Dispatch Simulation, while avoiding long configurations and manual data entry. Post-onboarding, users gain access to the Command Center for daily operations, with metrics captured for continuous improvement.
Changelog: v1.0 (2026-03-06): Approved onboarding wizard spec created and formatted for presentation.
Component: Tenant Onboarding Service (../../Architecture/System%20Components/Tenant%20Onboarding%20Service%2031976485bdd680f591b1e35d1235b570.md), Frontend Layout System (../../Architecture/System%20Components/Frontend%20Layout%20System%2031b76485bdd680d0ae3af26618f6fd43.md), Frontend API Integration Layer (../../Architecture/System%20Components/Frontend%20API%20Integration%20Layer%2031b76485bdd680c98169d81085737b2f.md)
Created time: March 6, 2026 11:07 PM
Doc ID: SPEC-UX-ONB-001
Effective Date: March 6, 2026
Last edited time: March 7, 2026 6:46 PM
Owner: Quintuple Technology
Reviewers: Quintuple Technology
Status: Approved
Type: Product Specification
Version: 1.0

<aside>
🤝

**MindFleet Onboarding Wizard (Phase 1: COO Pod Activation)**

**Goal:** Establish trust, show operational intelligence, configure the minimum viable operational model, and get to the first dispatch in **3–5 minutes**.

**Principle:** *MindFleet proposes, you approve.*

</aside>

### Quick outcomes

- ✅ Trust established through transparent interpretation
- ⚡ First dispatch simulated before activation
- 🧠 Minimum viable operational model configured

### Avoid

- 🧾 ERP-style setup forms
- 🐢 Long configuration steps
- ⌨️ Manual-heavy data entry

---

## 🎯 Intent

Define the **MindFleet Onboarding Wizard** that serves as the first operational handshake between a distributor and the MindFleet system.

The onboarding experience must:

- Establish **trust in the system**
- Demonstrate **operational intelligence immediately**
- Configure the **minimum viable operational model**
- Enable the user to **run their first dispatch quickly**

The onboarding must reinforce MindFleet’s philosophy:

```
Understand Network
→ Model Operations
→ Simulate Dispatch
→ Activate Command Center
```

```mermaid
flowchart LR
	A["🗺️ Understand Network"] --> B["🧩 Model Operations"] --> C["🧪 Simulate Dispatch"] --> D["🕹️ Activate Command Center"]
```

<aside>
🔍

**Trust mechanic (repeat every step):**

- User provides minimal input
- MindFleet shows interpretation + confidence + risks
- User approves to continue
</aside>

The onboarding experience must avoid:

- ERP-style setup forms
- long configuration steps
- manual-heavy data entry

Target onboarding duration:

```
3–5 minutes
```

---

# Scope

The onboarding wizard covers the following setup areas:

1. Distributor profile
2. Distribution network
3. Product inventory
4. Delivery resources
5. Operational simulation
6. Command Center activation

The onboarding is limited to **Phase 1 (COO Pod activation)**.

Additional configuration such as:

- finance integrations
- analytics configuration
- advanced policies

are deferred to later interactions.

---

# 🧱 Architecture

The onboarding experience is a **6-step operational activation flow**.

```
Welcome Handshake
→ Business Profile
→ Distribution Network
→ Product Inventory
→ Delivery Resources
→ Dispatch Simulation
→ Activate Command Center
```

```mermaid
flowchart TD
	S0["0. 🤝 Welcome Handshake"] --> S1["1. 🏢 Business Profile"] --> S2["2. 🗺️ Distribution Network"] --> S3["3. 📦 Product Inventory"] --> S4["4. 🚚 Delivery Resources"] --> S5["5. 🧪 Dispatch Simulation"] --> S6["6. 🕹️ Activate Command Center"]
```

<aside>
🧠

Each step must show **system interpretation of the data** (summary, signals, and implied operational model) to reinforce trust.

</aside>

Each step must show **system interpretation of the data** to reinforce trust.

---

# Step 0 — Welcome Handshake

### Purpose

Introduce MindFleet as an **operational system**, not software.

### Screen Layout

Center-aligned panel.

Elements:

- Product identity
- Setup description
- Activation CTA

### Script

Title:

```
Welcome to MindFleet
```

Body text:

```
MindFleet will configure your distribution network and activate
operational intelligence for your business.

This setup takes about 5 minutes.
```

Primary button:

```
Start Setup
```

Secondary option:

```
Import Existing Data
```

Optional informational note:

```
All operations remain approval-gated. MindFleet proposes plans,
you approve execution.
```

---

# Step 1 — Business Profile

### Purpose

Capture basic operational context.

### Screen Title

```
Tell MindFleet about your business
```

### Input Fields

| Field | Type |
| --- | --- |
| Distributor Name | text |
| Industry Type | dropdown |
| Primary Warehouse Location | location input |
| Working Days | multi-select |
| Typical Dispatch Time | time selector |

### Additional Operational Inputs

| Field | Type |
| --- | --- |
| Number of Shops | numeric |
| Number of Delivery Staff | numeric |
| Number of Vehicles | numeric |

### 🧾 System Interpretation Panel

Right side preview panel.

Example output:

```
Network Overview

Shops: 200
Staff: 4
Vehicles: 2

Estimated Daily Capacity
≈ 180 Stops
```

```mermaid
xychart-beta
	title "Estimated Capacity (Example)"
	x-axis [Shops, Capacity\(stops\)]
	y-axis "Count" 0 --> 220
	bar [200, 180]
```

### System Message

```
MindFleet will use this information to model dispatch capacity.
```

---

# Step 2 — Distribution Network

### Purpose

Import the retailer network.

### Screen Title

```
Import Your Shop Network
```

### Import Methods

| Option | Description |
| --- | --- |
| Upload Excel | Upload spreadsheet |
| Paste Sheet Data | Copy-paste rows |
| Manual Entry | Add individual shops |

### Required Shop Fields

Field

---

Shop Name

---

Address

---

Contact Number

---

Delivery Cadence

---

Priority Level

---

### 🧭 System Analysis Panel

After import, system runs a **network analysis preview**.

Example:

```
Network Analysis

Total Shops: 200
Geo Clusters Detected: 4
Average Cluster Size: 50 shops
```

```mermaid
pie title "Example: Cluster composition"
	"Cluster A" : 50
	"Cluster B" : 50
	"Cluster C" : 50
	"Cluster D" : 50
```

### Data Quality Check

Example signals:

```
12 shops missing coordinates
3 duplicate records
```

### System Message

```
MindFleet will automatically cluster shops during dispatch planning.
```

---

# Step 3 — Product Inventory

### Purpose

Define SKU structure and inventory tracking.

### Screen Title

```
Configure Product Inventory
```

### SKU Fields

Field

---

Product Name

---

Category

---

Unit Size

---

Batch Tracking Enabled

---

Expiry Tracking

---

### Inventory Preview Panel

Example:

```
Inventory Model

SKU Count: 10
Batch Tracking: Enabled
FIFO Allocation: Active
```

### System Explanation

```
MindFleet allocates stock using FIFO to minimize expiry risk
and inventory leakage.
```

---

# Step 4 — Delivery Resources

### Purpose

Define delivery workforce and capacity.

### Screen Title

```
Configure Delivery Resources
```

### Staff Fields

Field

---

Staff Name

---

Role

---

Vehicle Assigned

---

Daily Stop Capacity

---

### Vehicle Fields

Field

---

Vehicle Name

---

Vehicle Type

---

Max Stop Capacity

---

### 📈 Capacity Analysis Panel

Example:

```
Delivery Capacity Analysis

Staff: 4
Vehicles: 2
Estimated Capacity: 180 Stops
```

```mermaid
xychart-beta
	title "Stops capacity (Example)"
	x-axis [Staff, Vehicles]
	y-axis "Count" 0 --> 5
	bar [4, 2]
```

### Risk Indicator

Example:

```
Capacity Risk: LOW
```

---

# Step 5 — Operational Simulation

### Purpose

Demonstrate MindFleet dispatch planning before activation.

### Screen Title

```
Simulate Your First Dispatch
```

### 🧪 Simulation Output Panel

Example:

```
Simulated Dispatch Plan

Stops: 168
Staff Assigned: 4
Estimated Distance: 112 km
Dispatch Confidence: 92%
```

```mermaid
xychart-beta
	title "Simulation confidence (Example)"
	x-axis [Confidence\(\%\)]
	y-axis "Score" 0 --> 100
	bar [92]
```

### Explanation Panel

Title:

```
Why This Plan
```

Content example:

```
Distance priority applied
Vehicle capacity balanced
Shop cadence respected
Inventory FIFO allocation applied
```

### System Message

```
MindFleet uses deterministic planning logic to generate
dispatch plans that remain fully auditable.
```

---

# Step 6 — Activate Command Center

### Purpose

Complete onboarding and transition to operations.

### Screen Title

```
Your distribution network is ready
```

### Activation Message

```
MindFleet has successfully configured your network.

You can now begin managing daily operations from the
Command Center.
```

### Operational Readiness Panel

Example:

```
Operational Readiness

Network Data Quality: 94%
Dispatch Capacity: Sufficient
Inventory Coverage: 4 days
```

### CTA

Primary button:

```
Activate Command Center
```

---

# Post-Onboarding System Message

After activation, show message inside Command Center.

Example:

```
MindFleet is ready.

Start by planning today's dispatch.
```

Highlight CTA:

```
Plan Dispatch
```

---

# Failure Modes

## Data Import Errors

Potential issues:

- invalid shop addresses
- duplicate shop records

Mitigation:

```
Inline validation
Duplicate detection
Missing field alerts
```

---

## Capacity Mismatch

Example:

```
Shops exceed delivery capacity
```

Mitigation:

System shows warning:

```
Current resources may not cover all shops in a single dispatch.
```

---

## Inventory Model Conflict

Example:

```
batch tracking disabled but expiry provided
```

Mitigation:

system enforces consistent SKU model.

---

# 📡 Observability

The onboarding system must capture metrics for product improvement.

Metrics:

```
Onboarding completion rate
Time to activation
Step abandonment rate
Data import error rate
Simulation engagement rate
```

```mermaid
flowchart LR
	M1["✅ Completion rate"] --- M2["⏱️ Time to activation"] --- M3["🚪 Step abandonment"]
	M3 --- M4["⚠️ Import error rate"] --- M5["🧪 Simulation engagement"]
```

These metrics support:

- onboarding optimization
- conversion tracking
- product adoption insights

---

# Notion Knowledge Base Registration

Create the following entry in the **Spec Registry**.

Title

```
MindFleet Onboarding Experience
```

Doc ID

```
SPEC-UX-ONB-001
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
Shops Registry
Inventory Ledger
Staff Management
Dispatch Planner
```

---

# Recommendation

Enforce the rule:

```
Every tenant must complete onboarding before
Command Center access is enabled.
```

This ensures:

- structured network configuration
- consistent operational modeling
- high first-dispatch success rate