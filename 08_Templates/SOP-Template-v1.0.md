---
title: SOP Template v1.0
type: template
status: locked
version: v1.0
canon_version: v1.0
last_updated: 2026-05-27
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - pmopod
  - ctopod
related:
  - "[[Vault-Master-Architecture-v1.2]]"
  - "[[Persona-Charter-Template-v1.0]]"
  - "[[Quintuple-HR-Foundation-Blueprint-v1.2]]"
vault_path: Quintuple-KB/08_Templates/SOP-Template-v1.0.md
tags: [template, sop, framework, standard-operating-procedure, structural-standard, v1.0]
---

# SOP Template v1.0

> **The structural standard for Standard Operating Procedures and operational Frameworks in the Quintuple-KB.**
> v1.0 LOCKED · 2026-05-27. Analogous to [[Persona-Charter-Template-v1.0]] for charters and
> [[Quintuple-HR-Foundation-Blueprint-v1.2]] for function blueprints. Documents typed `sop`, `framework`,
> `playbook`, `protocol`, `handbook`, or `operational-runbook` follow this structure. No SOP may deviate
> without explicit Founder direction and a version increment to this template.

---

## HOW TO USE THIS TEMPLATE

1. Copy to the target folder (per the parent blueprint's §6 child-gate path), named `[doc-name]-v1.0.md`.
2. Replace every `[PLACEHOLDER]`. Where a value is an assumed default not yet ratified by the function owner, tag it `[RATIFY: <value>]` so the assumption is visible for later one-line correction.
3. Delete all authoring-guidance notes (lines beginning with `>`).
4. Set `type` to the precise value (`sop` / `framework` / `playbook` / `protocol` / `handbook` / `operational-runbook`) per [[Vault-Master-Architecture-v1.2]] §8.1.
5. Verify all wikilinks resolve before locking.
6. Name the parent blueprint in §1; an SOP without a parent is an orphan and is rejected at review.

---

## §1 — PURPOSE & PARENT

> 2–3 sentences. What operational problem does this document govern? Which function blueprint is its parent?
> When this document conflicts with its parent blueprint, the parent wins.

**Purpose:** [PLACEHOLDER]
**Parent blueprint:** `[[PLACEHOLDER-Blueprint-v1.0]]` (this document is a §6 child gate of the parent)
**Owner:** [PLACEHOLDER — function owner + persona]

---

## §2 — SCOPE

### 2.1 In Scope
> Numbered, specific. Binary: an action is governed by this SOP or it is not.
1. [PLACEHOLDER]

### 2.2 Out of Scope
> What this SOP does NOT govern, especially adjacent areas owned by another SOP or persona.
1. [PLACEHOLDER] — governed by [[PLACEHOLDER]]

---

## §3 — DEFINITIONS & STANDARDS

> The substantive core. The rules, standards, conventions, or procedures this document codifies.
> Use tables where a standard has discrete values. Each standard is a hard rule, not a guideline,
> unless explicitly marked as guidance. Tag unratified stack-specific values `[RATIFY: <value>]`.

[PLACEHOLDER — the codified standards/procedures]

---

## §4 — PROCEDURE / OPERATING SEQUENCE

> The step-by-step, where applicable (SOPs and runbooks). Frameworks may replace this with a
> decision model or classification scheme. Each step: actor, action, output, gate (if any).

[PLACEHOLDER — numbered procedure or framework model]

---

## §5 — ROLES & HITL

> Who executes, who reviews, who approves. Reference the v1.0 universal HITL constraint where an
> AI persona is involved ([[MindFleet-Architecture-Rules-v1.0]] Rule 2). Name the human approver.

[PLACEHOLDER]

---

## §6 — COMPLIANCE & EXCEPTIONS

> How adherence is verified; how an exception is requested and authorised; what is logged.
> Reference the audit-log requirement ([[MindFleet-Architecture-Rules-v1.0]] Rule 1) where applicable.

[PLACEHOLDER]

---

## §7 — VERSION CONTROL & AMENDMENT

| Increment | Trigger |
|---|---|
| **Minor (v1.x)** | [PLACEHOLDER — routine standard/procedure refinement] |
| **Major (v2.0+)** | [PLACEHOLDER — structural change to the governed process] |

**Amendment authority:** [PLACEHOLDER — owner per section; Founder for structural].
**Archive discipline:** superseded versions to `09_Archive/Superseded-Versions/` per [[Vault-Master-Architecture-v1.2]]; never deleted.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | [PLACEHOLDER — lock date] | Initial document authored against SOP-Template-v1.0. | [PLACEHOLDER] |

---

*An SOP follows the one structural standard. When it conflicts with its parent blueprint, the parent wins.*
