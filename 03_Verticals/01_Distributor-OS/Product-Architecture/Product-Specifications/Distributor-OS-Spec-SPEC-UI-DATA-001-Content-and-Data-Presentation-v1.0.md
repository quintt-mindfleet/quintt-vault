---
title: Content & Data Presentation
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Product-Specifications/Distributor-OS-Spec-SPEC-UI-DATA-001-Content-and-Data-Presentation-v1.0.md
tags: [distributor-os, spec, migrated-from-notion]
---
# Content & Data Presentation

AI summary: The document outlines data presentation standards for operational data, emphasizing clarity and rapid comprehension. Key areas include KPI formatting, table presentation rules, numeric and date formatting, and handling empty states. It also addresses failure modes and observability metrics to ensure effective operator actions and reduce confusion. Specific formatting rules are provided for currency, quantities, and timestamps, along with guidelines for table usability and alert management.
Changelog: v1.0 (Approved): Defined data formatting standards, table interaction rules, empty state/alert patterns, failure modes, and observability metrics.
Component: Frontend Component Library (../../Architecture/System%20Components/Frontend%20Component%20Library%2031b76485bdd680ff9a4dfd6d31ffaf3d.md), Frontend Layout System (../../Architecture/System%20Components/Frontend%20Layout%20System%2031b76485bdd680d0ae3af26618f6fd43.md)
Created time: March 7, 2026 1:31 AM
Doc ID: SPEC-UI-DATA-001
Effective Date: March 7, 2026
Last edited time: March 7, 2026 6:51 PM
Owner: Quintuple Technology
Reviewers: Quintuple Technology
Status: Approved
Type: Product Specification
Version: 1.0

## 🎯 Intent

<aside>
📊

**Design goal:** operators should understand the state of the business in seconds (not minutes).

</aside>

Define how **operational data is displayed** in the interface.

MindFleet users rely heavily on numbers and lists, so presentation must prioritize **clarity and scanability**.

---

## Scope

Includes:

- KPI formatting
- table presentation rules
- number formatting
- currency display
- timestamp display
- empty states
- alert messages

---

## 🏗️ Architecture

Data presentation must emphasize **rapid comprehension**.

### 🔁 Data → Format → Comprehension (pipeline)

```mermaid
flowchart LR
	RAW["Raw operational data"] --> RULES["Presentation rules\n(format + labeling + density)"]
	RULES --> UI["UI components\n(KPI cards, tables, alerts)"]
	UI --> OUT["Operator actions\n(approve, dispatch, reorder)"]
	OUT --> MET["Metrics\n(TTC proxy, error correction)"]
```

---

## 🔢 Numeric Formatting

<aside>
🔢

Use **Indian digit grouping** for currency (lakh/crore style commas) and avoid unnecessary decimals.

</aside>

| Type | Format | Rule | Example |
| --- | --- | --- | --- |
| Currency (INR) | ₹1,25,000 | 0 decimals unless paise required | ₹12,50,000 |
| Quantity | 1,200 units | thousands separators; show unit | 2,450 crates |
| Percentage | 85% | no decimals by default; 1 decimal for tight deltas | 12.4% |
| Rates | ₹/km, units/hr | always include denominator | ₹18.2/km |

### 📈 Mini KPI Trend (illustrative)

```mermaid
xychart-beta
	title "On-time dispatch rate (weekly)"
	x-axis [W1, W2, W3, W4]
	y-axis "%" 0 --> 100
	line [88, 90, 86, 92]
```

---

## 🕒 Date & Time

<aside>
🕒

Always show **local timezone** for operational timestamps and use a consistent 24-hour format.

</aside>

Standard format:

```
DD MMM YYYY HH:mm
```

Example:

```
07 Mar 2026 09:45
```

### Timestamp Rules

- use 24h time (HH:mm)
- include date for anything not “today”
- when ambiguity exists, include timezone (e.g., IST)

---

## 🧾 Table Rules

<aside>
🧾

Tables are the primary operator surface. Optimize for **scan → sort → act**.

</aside>

- header always visible
- row hover highlight
- sortable columns
- pagination for large datasets
- virtualization beyond threshold

### ✅ Recommended Defaults

- right-align numeric columns
- freeze first column for entity name/id
- show units in column headers (e.g., `Amount (₹)`)
- use muted secondary text for metadata

---

## 🫙 Empty States

<aside>
🫙

Empty states must reduce anxiety: clearly state what’s missing and what to do next.

</aside>

Example:

```
"No dispatch runs scheduled today."
```

### Pattern

- What happened (state)
- Why it might be happening (context)
- Primary action (create/import/refresh)

---

## 🚨 Failure Modes

| Failure | Impact | Mitigation |
| --- | --- | --- |
| inconsistent formatting | confusion | central formatting utilities + UI lint rules |
| overly dense tables | poor readability | progressive disclosure; sensible defaults; column picker |
| missing units / context | wrong decisions | units in headers + tooltips |
| alert fatigue | ignored issues | severity tiers + deduplication + clear actions |

---

## 📈 Observability

<aside>
📡

Measure whether the UI helps operators reach the correct action faster.

</aside>

Metrics:

- time-to-comprehension proxy
- user error correction rate
- table interaction depth (sort/filter usage)
- alert acknowledgment latency (p95)