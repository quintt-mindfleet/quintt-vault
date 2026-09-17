---
title: Semantic State System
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-UI-STATE-001-Semantic-State-System-v1.0.md
tags: [distributor-os, spec, migrated-from-notion]
---
# Semantic State System

AI summary: Semantic states provide a shared language between the system and operators, ensuring consistent and accessible visual signaling for operational workflows, alerts, approvals, inventory status, and system health. Key categories include success, warning, error, info, and pending, each with specific color and icon representations. Accessibility rules emphasize the use of icons and labels alongside color. The specification outlines operational workflow and inventory states, failure modes, and observability metrics to reduce operator errors and improve response times.
Component: Frontend Design System (../../Architecture/System%20Components/Frontend%20Design%20System%2031b76485bdd680d4ad1ef94e8b6e9e39.md), Frontend Theme System (../../Architecture/System%20Components/Frontend%20Theme%20System%2031b76485bdd680679dbef53e5fd6d063.md)
Created time: March 7, 2026 1:28 AM
Doc ID: SPEC-UI-STATE-001
Effective Date: March 7, 2026
Last edited time: March 7, 2026 6:51 PM
Owner: Quintuple Technology
Reviewers: Quintuple Technology
Status: Approved
Type: Product Specification
Version: 1.0

## 🎯 Intent

<aside>
🧭

Semantic states are a **shared language** between the system and the operator. They must be consistent, unambiguous, and accessible.

</aside>

Define the **visual meaning of operational states** used across the MindFleet interface.

Semantic states allow users to **recognize system status instantly**.

---

## Scope

Defines visual signaling for:

- operational workflows
- alerts
- approvals
- inventory status
- system health

---

## 🏗️ Architecture

Semantic states must use **dedicated color mappings** independent of brand color.

### 🔁 State Resolution Flow

```mermaid
flowchart LR
	EVT["Domain event\n(workflow/inventory/system)"] --> RULES["State rules\n(priority + guardrails)"]
	RULES --> SEM["Semantic state\n(success/warning/error/info/pending)"]
	SEM --> TOK["State tokens\n(color + icon + pattern)"]
	TOK --> UI["UI components\n(badges, banners, toasts)"]
	UI --> OBS["Telemetry\n(misclicks, overrides)"]
```

---

## 🧱 Core State Categories

<aside>
🎨

Each state maps to a **token set**: color, icon, and (where needed) pattern/outline for accessibility.

</aside>

| State | Meaning | Primary cue | Icon |
| --- | --- | --- | --- |
| success | completed or confirmed | Green | ✅ |
| warning | attention required | Yellow/Amber | ⚠️ |
| error | failure state | Red | ⛔ |
| info | neutral system message | Blue | ℹ️ |
| pending | awaiting action | Gray | ⏳ |

### 🧪 Accessibility Rules

- Do not rely on color alone (use icon + label + shape)
- Maintain sufficient contrast for text on badges and banners
- Use consistent placement of state badges near the primary entity name

---

## ⚙️ Operational Workflow States

<aside>
🧾

Workflow states are **domain-specific**, but must still resolve into the core semantic categories above for consistent UI behavior.

</aside>

| Workflow state | Usage | Resolves to | Badge example |
| --- | --- | --- | --- |
| draft | initial state | info | 📝 Draft |
| ready | ready for approval | pending | ⏳ Ready |
| approved | accepted by operator | success | ✅ Approved |
| executing | currently in operation | info | 🔄 Executing |
| completed | finished | success | 🏁 Completed |

### 🔁 State Machine (example)

```mermaid
stateDiagram-v2
	[*] --> draft
	draft --> ready
	ready --> approved
	approved --> executing
	executing --> completed
	ready --> draft: changes requested
	approved --> draft: rollback
```

---

## 📦 Inventory States

<aside>
📦

Inventory states should emphasize **operator actionability** (reorder, investigate, hold).

</aside>

| Inventory state | Meaning | Resolves to | Badge example |
| --- | --- | --- | --- |
| normal | healthy stock | success | ✅ Normal |
| low | nearing depletion | warning | ⚠️ Low |
| critical | urgent shortage | error | ⛔ Critical |

### 📉 Stock Level Trend (illustrative)

```mermaid
xychart-beta
	title "Stock level vs reorder threshold"
	x-axis [Mon, Tue, Wed, Thu, Fri]
	y-axis "Units" 0 --> 100
	line [90, 70, 55, 35, 20]
	line [40, 40, 40, 40, 40]
```

---

## 🔌 Interfaces

### UI Component API

```
<StatusBadge state="approved" />
<StateBanner severity="error" title="Telemetry missing" />
<InlineState state="pending" label="Awaiting approval" />
```

### Token Mapping (concept)

```
state.success  -> { color: green,  icon: "✅" }
state.warning  -> { color: amber,  icon: "⚠️" }
state.error    -> { color: red,    icon: "⛔" }
state.info     -> { color: blue,   icon: "ℹ️" }
state.pending  -> { color: gray,   icon: "⏳" }
```

---

## 🚨 Failure Modes

| Failure | Impact | Mitigation |
| --- | --- | --- |
| ambiguous states | operator confusion | define state dictionary + examples per module |
| brand color used as state | misinterpretation | separate brand palette vs semantic palette tokens |
| inconsistent mapping across modules | slower decisions, errors | central token mapping + lint rules |
| color-only signaling | accessibility failure | icon + text label + contrast standards |

---

## 📈 Observability

<aside>
📊

This spec is successful only if it reduces operator error and reduces time-to-correct-action.

</aside>

Metrics:

- operator misclick rate
- override frequency
- time-to-correct-action (TTCA)
- alert acknowledgment latency (p95)