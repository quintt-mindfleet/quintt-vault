---
title: Interaction & Motion Rules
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-UI-MOTION-001-Interaction-and-Motion-Rules-v1.0.md
tags: [distributor-os, spec, migrated-from-notion]
---
# Interaction & Motion Rules

AI summary: Defines interaction behaviors and motion patterns for the MindFleet interface, emphasizing functional motion to confirm actions and guide attention. Includes specifications for various interaction states, motion timing, component APIs, and failure modes, while focusing on observability metrics to enhance user experience.
Changelog: v1.0 (Approved): Defined interaction state behaviors, motion timing tokens, transition rules, failure modes, and observability metrics.
Component: Frontend Design System (../../Architecture/System%20Components/Frontend%20Design%20System%2031b76485bdd680d4ad1ef94e8b6e9e39.md), Frontend Component Library (../../Architecture/System%20Components/Frontend%20Component%20Library%2031b76485bdd680ff9a4dfd6d31ffaf3d.md)
Created time: March 7, 2026 1:30 AM
Doc ID: SPEC-UI-MOTION-001
Effective Date: March 7, 2026
Last edited time: March 7, 2026 6:51 PM
Owner: Quintuple Technology
Reviewers: Quintuple Technology
Status: Approved
Type: Product Specification
Version: 1.0

## 🎯 Intent

<aside>
🎛️

**Principle:** motion is functional. It must confirm actions, show state changes, and guide attention — without adding cognitive load.

</aside>

Define consistent **interaction behavior and motion patterns** across the MindFleet interface.

Motion must communicate system state transitions without distracting operators.

---

## Scope

Includes:

- hover states
- focus states
- click feedback
- loading indicators
- panel transitions
- modal animations

---

## 🏗️ Architecture

Motion must follow **functional animation principles**.

Animations exist to:

- confirm actions
- show state changes
- guide attention

### 🔁 Interaction → State → Motion (system model)

```mermaid
flowchart LR
	INPUT["User input\n(click/hover/keyboard)"] --> STATE["UI state\n(hover/focus/active/loading)"]
	STATE --> MOTION["Motion primitive\n(fade/slide/scale)"]
	MOTION --> FEEDBACK["Operator feedback\n(confirm + guide)"]
	FEEDBACK --> METRICS["Telemetry\n(latency, completion time)"]
```

---

## 🧩 Interaction States

<aside>
🖱️

Every interactive control must have: **hover**, **focus**, **active**, **disabled**, and **loading** behavior.

</aside>

| State | Behavior | Do | Don’t |
| --- | --- | --- | --- |
| hover | subtle elevation + background tint | +1 elevation; 2–4px shadow change | large movement or long animations |
| focus | visible focus ring (keyboard) | 2px ring; high contrast | remove focus outline |
| active | pressed feedback (scale or inset) | scale 0.98 or inset shadow | bounce / elastic effects |
| disabled | reduced opacity + no hover | communicate non-interactive state | allow click feedback |
| loading | spinner/skeleton + block double-submit | disable control; show progress | freeze UI with no indicator |

---

## ⏱️ Motion Timing

<aside>
⏱️

Use short, consistent durations. Prefer easing that feels responsive (e.g., ease-out).

</aside>

| Motion type | Duration | Easing | Notes |
| --- | --- | --- | --- |
| micro interaction | 120ms | ease-out | hover/active |
| panel transition | 200ms | ease-in-out | side panels, drawers |
| modal entry | 250ms | ease-out | fade + slight scale |
| modal exit | 180ms | ease-in | faster exit reduces friction |

### 📊 Duration Map (relative)

```mermaid
xychart-beta
	title "Motion duration (ms)"
	x-axis [micro, panel, modal_in, modal_out]
	y-axis "ms" 0 --> 300
	bar [120, 200, 250, 180]
```

---

## 🔌 Interfaces

### Component API (examples)

```
<Button state="loading" />
<IconButton state="disabled" />
<Panel transition="slide" />
<Modal transition="fadeScale" />
```

### Motion Tokens (example)

```
--motion-fast: 120ms
--motion-base: 200ms
--motion-slow: 250ms

--ease-standard: cubic-bezier(...)
--ease-emphasized: cubic-bezier(...)
```

---

## 🚨 Failure Modes

| Failure | Impact | Mitigation |
| --- | --- | --- |
| excessive animation | distraction | cap durations; avoid bounce; respect reduced-motion |
| missing feedback | user uncertainty | standardize active/loading states |
| inconsistent timing across modules | UX feels “stitched” | motion tokens + lintable rules |
| no keyboard focus styling | accessibility failure | mandatory focus ring spec |

---

## 📈 Observability

<aside>
📡

Instrument motion and interaction to ensure it improves outcomes (speed + confidence).

</aside>

Metrics:

- interaction latency
- user action completion time
- double-submit rate (proxy for missing loading feedback)
- misclick rate near critical controls