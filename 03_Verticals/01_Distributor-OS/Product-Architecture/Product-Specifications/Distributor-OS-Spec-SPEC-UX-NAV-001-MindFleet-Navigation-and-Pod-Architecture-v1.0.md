---
title: MindFleet Navigation & Pod Architecture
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-UX-NAV-001-MindFleet-Navigation-and-Pod-Architecture-v1.0.md
tags: [distributor-os, spec, migrated-from-notion]
---
# MindFleet Navigation & Pod Architecture

AI summary: The navigation architecture features a two-layer model supporting operational clarity and minimal cognitive load, with the COO Pod active in Phase 1. Future phases will introduce additional pods for finance, supply chain, intelligence, and administration. The system emphasizes role-based access, ensuring users see only relevant screens, and includes a persistent sidebar for navigation. Observability metrics will track usage patterns to enhance user experience.
Changelog: v1.0 (2026-03-06): Approved navigation & pod architecture spec created and visually enhanced with hierarchy diagrams, sidebar layout, pod activation roadmap, role-based access model, and observability visuals.
Component: Frontend Layout System (../../Architecture/System%20Components/Frontend%20Layout%20System%2031b76485bdd680d0ae3af26618f6fd43.md), Frontend Security Model (../../Architecture/System%20Components/Frontend%20Security%20Model%2031b76485bdd680cbb609e8077b42faa4.md)
Created time: March 6, 2026 11:43 PM
Doc ID: SPEC-UX-NAV-001
Effective Date: March 6, 2026
Last edited time: March 7, 2026 6:49 PM
Owner: Quintuple Technology
Reviewers: Quintuple Technology
Status: Approved
Type: Product Specification
Version: 1.0

<aside>
🧭

**MindFleet Navigation & Pod Architecture — Role-Centric OS Navigation**

A two-layer navigation model that keeps cognitive load low while supporting long-term expansion into multiple operational pods.

**Phase 1:** only the **COO Pod** is active.

</aside>

### Architectural philosophy

- 🧩 Pod-based operational domains
- ⌨️ Console-first interaction
- 🌱 Progressive expansion across roles

### Navigation outcomes

- 🧠 Minimal cognitive load
- 🧭 Operational clarity
- 🏗️ Scalable product architecture

---

## 🎯 Intent

Define the **global navigation architecture and pod structure** used across the MindFleet Operating System.

The navigation system must support the architectural philosophy of MindFleet:

- **Pod-based operational domains**
- **console-first interaction**
- **progressive expansion across roles**

The navigation must ensure:

- operational clarity
- minimal cognitive load
- scalable product architecture

The navigation system must support the long-term structure where MindFleet expands into multiple operational pods.

---

# Scope

This specification governs:

- global navigation layout
- pod architecture
- navigation hierarchy
- role-based navigation access
- cross-pod navigation rules

The navigation system must support:

```
COO Pod (Phase 1)
CFO Pod (Phase 2)
Supply Pod (Future)
Intelligence Pod (Future)
Admin Pod (Future)
```

```mermaid
flowchart LR
	P1["Phase 1\n✅ COO"] --> P2["Phase 2\n➕ CFO"] --> PF["Future\n➕ Supply + Intelligence + Admin"]
```

However, **Phase 1 only activates the COO Pod**.

---

# 🧱 Architecture

MindFleet navigation is based on a **two-layer navigation model**.

```
System Navigation
→ Pod Navigation
→ Screen Navigation
```

```mermaid
flowchart TD
	SYS["🧭 System Navigation"] --> POD["🧩 Pod Navigation"] --> SCR["📄 Screen Navigation"]
	SYS --- TEN["🏢 Tenant Selector"]
	SYS --- SET["⚙️ Settings"]
```

<aside>
🧠

Pods are **operational domains** (responsibility-based), not internal software modules.

</aside>

Hierarchy structure:

```
MindFleet OS
 ├─ Pods
 │   ├─ COO
 │   ├─ CFO
 │   ├─ Supply
 │   ├─ Intelligence
 │   └─ Admin
 │
 └─ Screens
```

```mermaid
flowchart TB
	OS["MindFleet OS"] --> P["Pods"]
	P --> COO["COO"]
	P --> CFO["CFO"]
	P --> SUP["Supply"]
	P --> INT["Intelligence"]
	P --> ADM["Admin"]
	COO --> COO_S["Screens"]
	CFO --> CFO_S["Screens"]
	SUP --> SUP_S["Screens"]
	INT --> INT_S["Screens"]
	ADM --> ADM_S["Screens"]
```

Pods represent **operational domains**, not software modules.

---

# 🧭 Navigation Layout

The navigation UI must use a **persistent left sidebar**.

Layout structure:

```
┌──────────────────────────────────────────┐
│ Tenant Selector                          │
├──────────────────────────────────────────┤
│ Active Pod                               │
├──────────────────────────────────────────┤
│ Pod Navigation                           │
│                                          │
│                                          │
├──────────────────────────────────────────┤
│ Settings                                 │
└──────────────────────────────────────────┘
```

```mermaid
flowchart TB
	TEN["🏢 Tenant Selector"] --> POD["🧩 Pod Selector (Active Pod)"] --> NAV["📚 Pod Screens"] --> SET["⚙️ Settings"]
```

<aside>
📌

**Persistence rule:** sidebar remains visible across all screens to maintain orientation.

</aside>

The navigation sidebar must remain visible across all screens.

---

# Pod Architecture

Pods represent **organizational roles** within the distributor business.

Each pod contains:

- operational console
- supporting screens
- operational insights

Pods must remain **independent execution domains**.

---

# COO Pod (Phase 1)

The COO Pod manages **daily operations execution**.

Primary responsibilities:

```
dispatch planning
delivery execution
inventory allocation
staff coordination
operational monitoring
```

Screens inside COO Pod:

```
Command Center
Dispatch Planner
Dispatch Monitor
Shops Registry
Inventory Ledger
Staff Management
Invoices
Payments
Operational Journal
Signals / Insights
```

The Command Center must remain the **default landing screen**.

---

# CFO Pod (Future)

The CFO Pod manages **financial operations**.

Expected capabilities:

```
revenue analytics
collections management
credit exposure
cashflow monitoring
financial reporting
```

Future screens:

```
Finance Command Center
Revenue Dashboard
Collections Pipeline
Credit Risk
Cashflow Forecast
Financial Journal
```

---

# Supply Pod (Future)

The Supply Pod manages **supply chain coordination**.

Capabilities:

```
supplier management
purchase planning
warehouse replenishment
stock movement tracking
```

Expected screens:

```
Supply Console
Purchase Planner
Supplier Registry
Warehouse Movements
Supply Signals
```

---

# Intelligence Pod (Future)

The Intelligence Pod surfaces **operational insights and predictions**.

Capabilities:

```
demand prediction
dispatch optimization
credit risk signals
inventory forecasting
benchmark analytics
```

Expected screens:

```
Intelligence Dashboard
Prediction Signals
Operational Insights
Intervention Engine
```

---

# Admin Pod (Future)

The Admin Pod manages **system governance and configuration**.

Capabilities:

```
user roles
tenant configuration
policy management
system integrations
audit configuration
```

Expected screens:

```
User Management
Role Configuration
System Policies
Integrations
Tenant Settings
```

---

# 📄 Screen Navigation

Inside each pod, screens appear in the sidebar under the pod section.

Example for COO Pod:

```
COO POD

Command Center
Dispatch Planner
Dispatch Monitor
Shops
Inventory
Staff
Invoices
Payments
Operational Journal
Signals
```

```mermaid
flowchart TB
	COO["🧩 COO Pod"] --> CC["🧭 Command Center (default)"]
	COO --> DP["🗺️ Dispatch Planner"]
	COO --> DM["📡 Dispatch Monitor"]
	COO --> SH["🏪 Shops Registry"]
	COO --> INV["📦 Inventory Ledger"]
	COO --> ST["👥 Staff Management"]
	COO --> FIN["💳 Invoices & Payments"]
	COO --> OJ["🧾 Operational Journal"]
	COO --> SIG["📈 Signals / Insights"]
```

Screens must follow a **logical operational grouping**.

---

# 🧑‍⚖️ Role-Based Navigation

Navigation visibility must adapt based on user roles.

```mermaid
flowchart LR
	Admin["👑 Admin"] --> All["All pods + all screens"]
	Mgr["🧑‍💼 Manager"] --> COOOnly["COO pod + operational screens + journal"]
	Staff["🚚 Staff"] --> Mobile["Staff mobile console only"]
	Staff --> Hide["Hide full sidebar"]
```

### Admin

Access:

```
All pods
All screens
```

---

### Manager

Access:

```
COO Pod
Operational screens
Journal visibility
```

No access to:

```
Admin Pod
System configuration
```

---

### Staff

Access limited to:

```
Staff Mobile Console
Assigned Routes
Stop Updates
```

Staff users must **not see the full navigation sidebar**.

---

# Tenant Selector

The top of the navigation must include a **tenant selector**.

Example:

```
Tenant

MYLK Factory
A3 Holding
Mini Mart Distributors
```

Switching tenant reloads the operational context.

---

# 🔀 Cross-Pod Navigation

Users must be able to switch pods using the **Pod Selector**.

Example:

```
Active Pod

COO
CFO
Supply
```

Only enabled pods appear.

```mermaid
flowchart LR
	Enabled["Enabled pods"] --> Selector["Pod Selector"] --> Screens["Pod screens list"]
	Enabled --> Phase1["Phase 1: COO only"]
```

Phase 1 shows:

```
COO
```

---

# Navigation Behavior Rules

Rule 1:

```
Command Center must be the default landing screen.
```

Rule 2:

```
Pods must not expose internal system modules.
```

Example:

Bad:

```
Dispatch Engine
Inventory Service
```

Correct:

```
Dispatch Planner
Inventory Ledger
```

---

Rule 3:

```
Operational screens must appear before reporting screens.
```

Example:

```
Command Center
Dispatch Planner
Dispatch Monitor
Signals
```

---

# Failure Modes

## Navigation Overload

Too many screens visible.

Mitigation:

```
role-based filtering
pod-based grouping
```

---

## Cross-Pod Confusion

Users switching pods accidentally.

Mitigation:

```
clear pod labels
pod icons
pod header color
```

---

## Staff Access Leak

Staff users viewing management screens.

Mitigation:

```
strict RLS + UI access filtering
```

---

# 📡 Observability

Navigation telemetry must capture:

```
screen_visit_frequency
pod_switch_frequency
command_center_usage_rate
screen_abandonment_rate
```

```mermaid
flowchart LR
	M1["👣 screen_visit_frequency"] --- M2["🔀 pod_switch_frequency"] --- M3["🧭 command_center_usage_rate"] --- M4["🚪 screen_abandonment_rate"]
```

These metrics help identify UX friction.

These metrics help identify UX friction.

---

# Notion Knowledge Base Registration

Create entry in **Spec Registry**.

Title

```
MindFleet Navigation & Pod Architecture
```

Doc ID

```
SPEC-UX-NAV-001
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
Admin Console
```

---

# Recommendation

Pods must remain **role-centric rather than feature-centric**.

Design rule:

```
MindFleet organizes work by responsibility, not by software modules.
```

This reinforces the product identity as an **operating system**.

---

# Stronger Alternative

Future versions may introduce **dynamic pod activation**.

Example:

```
Pods activate automatically based on tenant scale.
```

Small distributors:

```
COO Pod only
```

Large distributors:

```
COO + CFO + Intelligence Pods
```