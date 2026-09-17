---
title: MindFleet Frontend Design System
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-UX-DS-001-MindFleet-Frontend-Design-System-v1.0.md
tags: [distributor-os, spec, migrated-from-notion]
---
# MindFleet Frontend Design System

AI summary: The MindFleet Frontend Design System aims to provide a consistent, high-trust user experience across the MindFleet Distributor OS. It emphasizes operational authority, visual consistency, and cognitive efficiency while governing visual, component, interaction, and layout systems. Key features include a structured design architecture, a focus on accessibility, and observability metrics to enhance product improvements. The system mandates adherence to its guidelines to prevent UI drift and ensure coherent operational interfaces across various components.
Changelog: 2026-03-06: Initial visual enhancement pass (icons, diagrams, quick-reference sections) and metadata synced to doc context.
Component: Frontend Design System (../../Architecture/System%20Components/Frontend%20Design%20System%2031b76485bdd680d4ad1ef94e8b6e9e39.md)
Created time: March 6, 2026 6:10 AM
Doc ID: SPEC-UX-DS-001
Effective Date: March 6, 2026
Last edited time: March 7, 2026 6:45 PM
Owner: Quintuple Technology
Reviewers: Quintuple Technology
Status: Approved
Type: Product Specification
Version: 1.0

<aside>
🎛️

**MindFleet Frontend Design System**

- Console-first, governance-grade UI for Distributor OS
- High-density, fast decisions, low drift
- Multi-tenant + hybrid UX (Console + SaaS fallback)
</aside>

---

## 🎯 Intent

Define the **MindFleet Frontend Design System** to ensure consistent, high-trust, enterprise-grade user experience across the MindFleet Distributor OS.

The design system must:

- Reinforce **operational authority and governance**
- Enable **high-density operational interfaces**
- Maintain **visual consistency across all pods**
- Support **hybrid UX model (Console + SaaS fallback)**
- Scale to **multi-tenant enterprise environments**
- Reduce frontend design drift over time

The system must prioritize:

- Operational clarity
- Information hierarchy
- Cognitive efficiency
- Fast decision making

The design system applies to:

- Command Center
- Dispatch consoles
- Monitoring views
- Governance journals
- SaaS fallback pages
- Staff mobile UI

---

# 🧩 Scope

The MindFleet Design System governs:

### Visual System

- Typography
- Color hierarchy
- Density rules
- Layout grid
- Signal system

### Component System

Reusable UI primitives:

- Command input
- Operational cards
- Data tables
- Status indicators
- Console panels
- Modal interactions

### Interaction System

- Decision workflows
- Override flows
- approval gating
- error prevention
- audit visibility

### Layout System

Defines:

- console layouts
- page hierarchy
- domain grouping
- navigation model

### Accessibility & Performance

Ensure:

- keyboard navigation
- high contrast visibility
- fast rendering under heavy tables

---

# 🏗️ Architecture

```mermaid
flowchart TD
	A["🎨 Design Tokens"] --> B["🧱 Primitive Components"]
	B --> C["🧩 Composite Components"]
	C --> D["🖥️ Operational Layouts"]
	D --> E["📦 Pods / Surfaces"]
```

```mermaid
flowchart LR
	CC["Command Center"] --- DP["Dispatch Planner"] --- DM["Dispatch Monitor"]
	GJ["Governance Journal"] --- SF["SaaS Fallback"] --- SM["Staff Mobile"]
```

The design system follows a **4-layer structure**.

```
Design Tokens
↓
Primitive Components
↓
Composite Components
↓
Operational Layouts
```

---

# 1. 🎨 Design Tokens

Tokens define the **core visual language**.

### Typography

Primary font:

```
Inter
```

Fallback:

```
system-ui
```

Typography scale:

| Role | Size | Weight |
| --- | --- | --- |
| Console Title | 20px | 600 |
| Section Title | 16px | 600 |
| Table Header | 13px | 600 |
| Body | 13px | 400 |
| Meta / Signal | 12px | 400 |
| Micro labels | 11px | 400 |

Design rule:

- avoid oversized text
- prioritize compact readability

---

### Color Hierarchy

MindFleet uses **functional color semantics**, not decorative palettes.

Base palette:

| Purpose | Color |
| --- | --- |
| Background | #0F1115 |
| Surface | #161A20 |
| Panel | #1C2128 |
| Border | #2C323A |
| Text Primary | #E6E8EB |
| Text Secondary | #AAB2BD |

Signal colors:

| Signal | Color |
| --- | --- |
| Success | #22C55E |
| Warning | #F59E0B |
| Risk | #EF4444 |
| Info | #3B82F6 |
| Neutral | #64748B |

Rule:

- signals only appear when meaningful
- never decorative

---

### Status Badges

Standardized system status.

| Status | Meaning |
| --- | --- |
| DRAFT | system generated |
| APPROVED | locked for execution |
| IN_PROGRESS | execution underway |
| COMPLETED | dispatch finished |
| FAILED | issue occurred |
| CANCELLED | aborted run |

---

### Elevation

Panels must feel **structured and stable**.

| Level | Usage |
| --- | --- |
| Base | app background |
| Surface | page container |
| Panel | operational panels |
| Overlay | modal dialogs |

Shadow usage minimal.

---

# 2. 🧱 Primitive Components

Primitive components form the base building blocks.

---

## Buttons

Types:

| Type | Usage |
| --- | --- |
| Primary | approval actions |
| Secondary | modification |
| Ghost | navigation |
| Danger | irreversible operations |

Examples:

```
Approve Plan
Modify Plan
Regenerate Draft
Cancel Dispatch
```

Primary buttons appear **only for decision gates**.

---

## Input Fields

Inputs must remain minimal.

Types:

- text
- numeric
- dropdown
- command input

Command input used only in:

```
Command Center
```

Placeholder examples:

```
Plan today's dispatch
Show stock risk
Generate invoice batch
```

---

## Status Chips

Chips convey operational state.

Example:

```
[APPROVED]
[IN_PROGRESS]
[SLA RISK]
[STOCK LOW]
```

Rules:

- small
- consistent
- always uppercase

---

## Tables

Tables are the **primary operational visualization**.

Rules:

- dense rows
- sticky headers
- row hover highlight
- sortable columns

Default row height:

```
36px
```

---

# 3. 🧩 Composite Components

Composite components combine primitives.

---

## Operational Signal Card

Used in Command Center.

Structure:

```
Title
Value
Signal severity
Action link
```

Example:

```
Inventory Risk
HIGH
View Details →
```

Signals:

- dispatch required
- inventory risk
- SLA risk
- collections risk

---

## Dispatch Summary Panel

Displays system plan output.

Fields:

```
Staff Count
Stops
Distance
Confidence Score
Warnings
```

Includes:

```
WHY THIS PLAN
```

expandable explanation.

---

## Override Modal

Override interaction must follow strict pattern.

Fields:

```
Override Type
Reason Tag
Preview Impact
Confirm
```

Reason tags:

```
CAPACITY
PRIORITY
SHOP_REQUEST
STAFF_ISSUE
OTHER
```

Before/After preview required.

---

## Operational Journal Entry

Structure:

```
Timestamp
Event
Actor
Dispatch Version
Reason
Diff View
```

Events include:

- DispatchPlanned
- DispatchApproved
- DispatchOverridden
- DeliveryUpdated
- InvoiceIssued
- PaymentRecorded

---

# 4. 🖥️ Operational Layouts

Layouts define how screens are structured.

---

## Command Center Layout

Three-column console.

```
Signals | System Plan | Decision Panel
```

Structure:

```
┌ Signals ┐ ┌ Plan ┐ ┌ Decisions ┐
│ risks   │ │ draft │ │ approve  │
│ alerts  │ │ why   │ │ override │
└─────────┘ └───────┘ └──────────┘
```

This is the **primary operational interface**.

---

## Dispatch Planner Layout

Three areas.

```
Staff Capacity | Assignments Table | Map Panel
```

Left:

capacity bars

Center:

stop ordering

Right:

route visualization

---

## Dispatch Monitor Layout

Execution dashboard.

```
KPI Strip
↓
Stops Table
↓
Stop Detail Drawer
```

---

## Governance Journal Layout

Timeline view.

```
Event Feed
↓
Entry Expansion
↓
Diff Viewer
```

---

# Interfaces

The design system integrates with:

### Frontend Stack

Expected technologies:

- React
- Tailwind
- Component library layer

### Backend APIs

Interfaces used:

```
dispatch APIs
inventory APIs
staff APIs
invoice APIs
journal APIs
```

UI must assume **event-driven updates**.

---

# ⚠️ Failure Modes

<aside>
🛡️

**Operational UX guardrails**

- Prefer dense tables + clear hierarchy over decorative spacing
- Signals must be meaningful, explainable, and auditable
- Override flows must be gated + logged
</aside>

# Failure Modes

Potential UI risks.

### Information Overload

Too many signals.

Mitigation:

```
priority sorting
signal grouping
severity filters
```

---

### Misleading Signals

Incorrect severity display.

Mitigation:

```
strict signal mapping
design token enforcement
```

---

### Override Abuse

Users override frequently.

Mitigation:

```
reason tags
diff preview
journal recording
```

---

### Density Collapse

Overly spaced UI.

Mitigation:

```
table-first design
compact layout rules
```

---

# 📈 Observability

```mermaid
flowchart TD
	U["👤 User actions"] --> UI["🖥️ UI events"]
	UI --> T["📊 Telemetry"]
	T --> D["🧾 Governance Journal"]
	T --> M["📈 Metrics (latency, command usage)"]
	D --> A["🔍 Audit + RCA"]
	M --> P["🛠️ Product improvements"]
```

# Observability

Frontend must support observability signals.

Metrics:

```
dispatch generation time
page render latency
API request time
command execution latency
```

User interaction telemetry:

```
command usage frequency
override frequency
dispatch approval time
```

These metrics support:

- product improvement
- intelligence activation
- operational diagnostics

---

# Notion Knowledge Base Structure

Create the following pages inside the **Tech Knowledge Base**.

---

## Spec Registry Entry

Create new spec:

```
Title
MindFleet Frontend Design System

Doc ID
SPEC-UX-DS-001

Type
Product Specification

Status
Approved

Version
1.0

Component Relations
Frontend Console
Command Center
Dispatch Planner
Dispatch Monitor
Operational Journal
Staff Mobile UI
```

---

## Components Registry Entries

Add components:

```
Component
Command Center UI
Layer
Frontend
```

```
Component
Dispatch Planner UI
Layer
Frontend
```

```
Component
Operational Journal UI
Layer
Frontend
```

```
Component
Staff Mobile Console
Layer
Frontend
```

---

## ADR Reference

Create ADR:

```
ADR-UX-001
Operational Console UX Model
```

Decision:

```
MindFleet adopts console-first operational UX instead of SaaS dashboard.
```

---

# Recommendation

Enforce the following rule across engineering:

```
No UI screen may be built unless it conforms to the MindFleet Design System.
```

This prevents:

- UI drift
- SaaS style creep
- inconsistent signals

---

# Stronger Alternative (Future)

Phase 2 should introduce a **MindFleet Console Interaction Framework**:

Components:

```
Operational Signals Feed
AI Explanation Panels
Intervention Engine UI
```

This evolves the product from:

```
Operational Software
```

to

```
Operational Intelligence System
```

---

# Immediate Next Action

Create **three additional frontend specs** in the KB:

- [x]  SPEC-UX-CC-001
Command Center UX Specification
- [x]  SPEC-UX-DP-001
Dispatch Planner UX Specification
- [x]  SPEC-UX-SX-001
Staff Execution Mobile UX