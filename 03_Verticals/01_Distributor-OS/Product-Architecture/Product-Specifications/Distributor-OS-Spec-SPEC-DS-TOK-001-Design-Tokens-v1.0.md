---
title: Design Tokens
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-DS-TOK-001-Design-Tokens-v1.0.md
tags: [distributor-os, spec, migrated-from-notion]
---
# Design Tokens

AI summary: Design tokens serve as the single source of truth for UI styling, ensuring consistent visual design across the MindFleet interface. They include primitives for color, typography, spacing, elevation, and z-index, implemented as CSS variables or Tailwind extensions. The architecture supports centralized control of UI appearance and predictable behavior, while failure modes focus on preventing design drift and layout inconsistencies. Observability metrics are established to monitor token adoption and detect hardcoded styles during CI processes.
Changelog: v1.0 (Approved): Initial token system definition covering primitives, implementation interfaces, failure modes, and CI observability metrics.
Component: Frontend Design System (../../Architecture/System%20Components/Frontend%20Design%20System%2031b76485bdd680d4ad1ef94e8b6e9e39.md)
Created time: March 7, 2026 1:24 AM
Doc ID: SPEC-DS-TOK-001
Effective Date: March 7, 2026
Last edited time: March 7, 2026 6:37 PM
Owner: Quintuple Technology
Reviewers: Quintuple Technology
Status: Approved
Type: Product Specification
Version: 1.0

## 🎯 Intent

<aside>
🎨

**Design tokens are the single source of truth for UI styling.** No hard-coded values in components.

</aside>

Define the **primitive visual variables** used across the MindFleet interface.

Design tokens ensure:

- consistent visual styling across modules
- centralized control of UI appearance
- theme compatibility
- predictable UI behavior for engineers

All UI styling must be derived from tokens rather than hard-coded values.

---

## Scope

### Includes

- color system
- typography scale
- spacing scale
- border radius
- elevation levels
- motion timing tokens
- z-index hierarchy

### Excludes

- component styling implementation
- layout rules
- semantic state mappings
- theme resolution logic

---

## 🏗️ Architecture

Design tokens are defined as **atomic primitives** and consumed by:

- component library
- layout system
- theme system

Tokens must be implemented as **CSS variables or Tailwind theme extensions**.

### 🔁 Token Consumption Flow

```mermaid
flowchart LR
	TOK["Token source<br>(JSON / TS / CSS)"] --> BUILD["Build step<br>(generate CSS vars + Tailwind config)"]
	BUILD --> CSS["CSS variables<br>:root + theme scopes"]
	BUILD --> TW["Tailwind theme extensions"]
	CSS --> UI["Component library"]
	TW --> UI
	UI --> APP["MindFleet App UI"]
	APP --> AUDIT["CI linting / hardcoded detection"]
	AUDIT --> TOK
```

---

## 🧱 Token Categories

<aside>
🧩

Prefer a small set of primitives + systematic scales. Avoid one-off tokens that encode component semantics.

</aside>

### 🎨 Color Tokens

| Token | Purpose | Example (light) | Example (dark) |
| --- | --- | --- | --- |
| `--color-surface-base` | application background | #FFFFFF | #0B0F14 |
| `--color-surface-panel` | operational panels | #F7F8FA | #121923 |
| `--color-text-primary` | main text | #0B1220 | #E6EDF7 |
| `--color-text-secondary` | secondary labels | #4B5563 | #9AA4B2 |
| `--color-border-default` | UI borders | #E5E7EB | #223042 |

### 🌈 Color Scale Diagram (example)

```mermaid
graph LR
	S50["neutral-50"] --> S100["neutral-100"] --> S200["neutral-200"] --> S300["neutral-300"] --> S400["neutral-400"] --> S500["neutral-500"] --> S600["neutral-600"] --> S700["neutral-700"] --> S800["neutral-800"] --> S900["neutral-900"]
```

---

### 🔤 Typography Tokens

<aside>
🅰️

Use a **type scale** and map text styles in the component library to tokens (not raw px).

</aside>

| Token | Value Example |
| --- | --- |
| `--font-family-primary` | system / sans-serif stack |
| `--font-size-xs` | 12px |
| `--font-size-sm` | 14px |
| `--font-size-md` | 16px |
| `--font-size-lg` | 20px |
| `--font-size-xl` | 24px |

---

### 📏 Spacing Tokens

<aside>
📐

Spacing should be a **scale** (4px base recommended) to keep layouts consistent.

</aside>

| Token | Value |
| --- | --- |
| `--space-xs` | 4px |
| `--space-sm` | 8px |
| `--space-md` | 12px |
| `--space-lg` | 16px |
| `--space-xl` | 24px |

---

### 🪄 Elevation Tokens

| Token | Purpose | Example value |
| --- | --- | --- |
| `--elevation-1` | panel shadow | `0 1px 2px rgba(0,0,0,0.06)` |
| `--elevation-2` | modal shadow | `0 8px 24px rgba(0,0,0,0.12)` |
| `--elevation-3` | floating UI | `0 16px 48px rgba(0,0,0,0.16)` |

### 🧭 Layering Model (z-index)

```mermaid
flowchart TB
	Z0["z-0: base"] --> Z10["z-10: sticky"] --> Z20["z-20: dropdown"] --> Z30["z-30: modal"] --> Z40["z-40: toast"] --> Z50["z-50: overlay"]
```

---

## 🔌 Interfaces

### CSS Variables (runtime theming)

```
:root {
  --color-surface-panel: #F7F8FA;
  --space-lg: 16px;
}

.panel {
  background: var(--color-surface-panel);
  padding: var(--space-lg);
}
```

### Tailwind Extension (build-time)

```
// tailwind.config.js
theme: {
  extend: {
    colors: {
      surface: {
        panel: "var(--color-surface-panel)",
      }
    },
    spacing: {
      lg: "var(--space-lg)"
    }
  }
}
```

---

## 🚨 Failure Modes

| Failure | Impact | Detection |
| --- | --- | --- |
| hardcoded styles | design drift | CI lint rules + PR checks |
| inconsistent spacing | layout inconsistency | design review + snapshot diffs |
| token misuse | UI unpredictability | token naming conventions + docs |

---

## 📈 Observability

<aside>
🔎

Treat token adoption as an **engineering SLO** (measured continuously).

</aside>

Metrics:

- token usage coverage
- hardcoded style detection during CI linting
- number of exceptions (allowed hardcoded values)