---
title: Domain Intelligence Council — Master Architecture
type: architectural-decision-record
status: locked
version: v1.0.1
canon_version: v1.0.1
last_updated: 2026-05-26
owner: Anand Ganesan, Founder & MD
classification: Hybrid
source_ddr: DDR-001
layer: B — Internal Quintuple Build
persona_routing:
  - masterpod
  - ethicspod
related:
  - "[[masterpod-Scope-v1.0]]"
  - "[[cfopod-Scope-v1.0]]"
  - "[[legalpod-Scope-v1.0]]"
  - "[[chropod-Scope-v1.0]]"
  - "[[ethicspod-Scope-v1.0]]"
  - "[[Finance-and-Capital-Operations-Blueprint-v1.0]]"
  - "[[Legal-and-Governance-Blueprint-v1.0]]"
  - "[[Quintuple-HR-Foundation-Blueprint-v1.2]]"
vault_path: Quintuple-KB/04_Personas/Domain-Intelligence-Council-v1.0.md
tags: [architecture, persona-governance, domain-council, hitl, ddr-001, locked]
---

# Domain Intelligence Council — Master Architecture
## Internal Governance Oversight Framework for MindFleet for Quintuple

> **Source decision:** DDR-001 — locked 2026-05-20
> **Layer:** B — Internal Quintuple Build only
> **Status:** LOCKED v1.0 | 2026-05-22
> **Owner:** Anand Ganesan, Founder & MD
>
> **Layer B framing:** In this internal context, the Domain Intelligence Council
> is not an external advisory board. It is the defined Human-in-the-Loop (HITL)
> authority structure that governs each persona's output in high-consequence,
> low-validatability, or regulated domains. The "council" for internal Quintuple
> operations is the designated human authority who must review and approve outputs
> before consequential actions execute.

---

## §1 — PURPOSE

When MindFleet personas operate in domains where the human principal cannot easily
self-validate AI output — financial decisions, legal outputs, HR determinations,
ethics and compliance — a structural oversight layer is required. Without it, the
autonomous enterprise has no trust architecture.

The Domain Intelligence Council (DIC) framework establishes:
1. A scoring model that classifies each persona by oversight requirement
2. Defined HITL authority for each mandatory-classified persona
3. Product architecture requirements (confidence calibration, escalation signals,
   audit trail, no blind action) that apply to all mandatory personas
4. The Expert Paradox principle — the people who most need expert AI intelligence
   are least equipped to evaluate whether the AI is right

---

## §2 — SCORING FRAMEWORK

Three variables determine each persona's oversight classification.

| Variable | Definition | Scale |
|---|---|---|
| **A — Consequence Severity** | Worst-case outcome if persona output is wrong | 1 = recoverable; 2 = significant; 3 = financial, legal, or personal harm |
| **B — Validation Opacity** | Can the human principal evaluate output without domain expertise? | 1 = self-validatable; 2 = partially; 3 = cannot self-validate |
| **C — Regulatory Exposure** | Does the domain carry professional licensing, legal liability, or statutory accountability? | 1 = none; 2 = indirect; 3 = direct / licensed profession |

**Classification thresholds:**
- Score 7–9 → **MANDATORY** — HITL authority defined; activation gate enforced
- Score 5–6 → **RECOMMENDED** — HITL authority defined; scaling gate enforced
- Score 3–4 → **OPTIONAL** — Standard HITL; no additional gate

---

## §3 — FULL PERSONA CLASSIFICATION

| Persona | A | B | C | Score | Classification | Internal HITL Authority |
|---|---|---|---|---|---|---|
| [[cfopod-Scope-v1.0\|cfopod]] | 3 | 3 | 3 | **9** | **MANDATORY** | Founder (sole authority) |
| [[legalpod-Scope-v1.0\|legalpod]] | 3 | 3 | 3 | **9** | **MANDATORY** | Founder + External Legal Counsel |
| [[chropod-Scope-v1.0\|chropod]] | 3 | 2 | 3 | **8** | **MANDATORY** | Founder + Sharmila (joint) |
| [[ethicspod-Scope-v1.0\|ethicspod]] | 2 | 3 | 3 | **8** | **MANDATORY** | Founder (sole until dedicated owner) |
| [[masterpod-Scope-v1.0\|masterpod]] | 2 | 2 | 1 | **5** | RECOMMENDED | Founder (inherent; already built in) |
| [[ctopod-Scope-v1.0\|ctopod]] | 2 | 2 | 1 | **5** | RECOMMENDED | Mano, Engineering Architect |
| [[cmopod-Scope-v1.0\|cmopod]] | 2 | 1 | 1 | **4** | RECOMMENDED | Founder (interim) + Founder |
| [[salespod-Scope-v1.0\|salespod]] | 2 | 1 | 1 | **4** | RECOMMENDED | Founder (interim) |
| [[researchpod-Scope-v1.0\|researchpod]] | 1 | 2 | 1 | **4** | RECOMMENDED | Founder |
| [[pmopod-Scope-v1.0\|pmopod]] | 1 | 1 | 1 | **3** | OPTIONAL | Standard HITL |
| [[supportpod-Scope-v1.0\|supportpod]] | 1 | 1 | 1 | **3** | OPTIONAL | Standard HITL |
| [[designpod-Scope-v1.0\|designpod]] | 1 | 1 | 1 | **3** | OPTIONAL | Standard HITL |

---

## §4 — MANDATORY PERSONA HITL SPECIFICATIONS

### 4.1 cfopod — Financial Intelligence

| Element | Specification |
|---|---|
| HITL authority | Founder (Anand Ganesan) — sole authority |
| Output review threshold | All outputs that recommend or inform any transaction >₹10,000 require Founder explicit approval before action |
| Consequential actions blocked | Payments, transfers, vendor commitments, budget allocations — none execute without Founder sign-off |
| Confidence tagging | Every output tagged: HIGH / MEDIUM / REVIEW REQUIRED |
| Plain language requirement | Every recommendation in plain language alongside technical framing |
| Activation gate | cfopod does not operate autonomously until HITL protocol is confirmed active |

### 4.2 legalpod — Legal Intelligence

| Element | Specification |
|---|---|
| HITL authority | Founder + External Legal Counsel (joint) |
| Hard constraint | legalpod produces legal intelligence — not legal advice. This distinction is non-negotiable and must appear on every legalpod output |
| Consequential actions blocked | Contract execution, statutory filings, regulatory submissions — none execute without Founder + Legal Counsel confirmation |
| Escalation trigger | Any output approaching legal advice triggers mandatory human counsel escalation |
| Confidence tagging | Every output tagged: LEGAL INTELLIGENCE / REQUIRES COUNSEL REVIEW |
| Activation gate | legalpod does not produce client-facing outputs without disclaimer architecture reviewed by legal counsel |

### 4.3 chropod — People Intelligence

| Element | Specification |
|---|---|
| HITL authority | Founder + Sharmila — joint authority |
| Termination and disciplinary outputs | Locked behind joint Founder + Sharmila review before any action |
| Mandatory escalation | Harassment, discrimination, mental health scenarios → immediate human escalation; no AI resolution attempted |
| Jurisdiction flag | Every employment-related output must flag geographic jurisdiction context (Tamil Nadu Labour Law, India Labour Code 2020) |
| Confidence tagging | Every output tagged: STANDARD / SENSITIVE / ESCALATE |
| Activation gate | chropod operates in advisory mode only until Sharmila confirms HITL protocol active |

### 4.4 ethicspod — Ethics and Governance

| Element | Specification |
|---|---|
| HITL authority | Founder (sole authority until a dedicated ethicspod human owner is appointed) |
| Dual function | (1) Validates ethics persona outputs against compliance standards; (2) Serves as platform-level AI governance authority for MindFleet for Quintuple itself |
| All outputs | Advisory only — no ethics or compliance determination executes without Founder review |
| Regulatory scope | DPDPA 2023, India AI Policy Framework, sector-specific guidelines (RBI, IRDAI, SEBI as applicable) |
| Activation gate | ethicspod operates in advisory mode only; no autonomous governance decisions |

---

## §5 — PRODUCT ARCHITECTURE REQUIREMENTS (THE EXPERT PARADOX)

The Expert Paradox: the people who most need expert AI intelligence are least equipped
to evaluate whether the AI is right. This applies internally as much as externally.

The following are non-negotiable design requirements for all MANDATORY-classified personas.
They must be built into each persona's agent architecture specification (Phase 5).

| Requirement | Description | Applies to |
|---|---|---|
| **Confidence Calibration** | Every output tagged with confidence level: HIGH / MEDIUM / REVIEW REQUIRED | All mandatory personas |
| **Plain Language Layer** | Every recommendation in non-expert language alongside technical output | cfopod, legalpod, chropod |
| **Escalation Signals** | System explicitly flags when a decision requires human expert review | All mandatory personas |
| **Audit Trail** | Every recommendation, acceptance, override, and rejection logged | All personas |
| **No Blind Action** | Mandatory personas cannot trigger consequential actions without human approval | cfopod, legalpod, chropod |
| **Jurisdiction Awareness** | Employment, legal, and compliance outputs flag applicable jurisdiction | legalpod, chropod |

---

## §6 — RECOMMENDED PERSONA HITL REQUIREMENTS

Recommended-classified personas (masterpod, ctopod, cmopod, salespod, researchpod)
follow standard HITL protocols already defined in their scope documents. No additional
activation gate is enforced. HITL scaling requirements apply before autonomous
operation is enabled at scale.

---

## §7 — VERSION CONTROL

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0.1 | 2026-09-16 | BATCH 1.5 — mechanical Akram-reference removal (fictional pre-governance name per D-2026-08-21/D-2026-08-28). Changelog-only; no version bump. §3 cmopod and salespod owner cells: "Akram (CBO)" → "Founder (interim)". | Cowork per Founder direction |
| v1.0 | 2026-05-22 | Initial DIC Master Architecture authored for Layer B (internal Quintuple KB). Adapted from DDR-001 (locked 2026-05-20). External advisory board elements not applicable to internal context. Full scoring framework, HITL specifications for 4 mandatory personas, and product architecture requirements documented. | Cowork per Founder direction |
| v1.0.1 | 2026-05-26 | File renamed `00_Domain-Intelligence-Council.md` → `Domain-Intelligence-Council-v1.0.md` for VMA §7/§8 compliance (dropped the `00_` ordering prefix, added the version suffix). Updated `vault_path`. Fixed broken `related:` link from `[[HR-Foundation-Blueprint-v1.2]]` to `[[Quintuple-HR-Foundation-Blueprint-v1.2]]`. No canon content change; classification, scoring, and HITL specifications unchanged. | Cowork per Founder direction |
