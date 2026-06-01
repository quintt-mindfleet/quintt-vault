---
title: Research Cadence and Outputs v1.0
type: protocol
status: locked
version: v1.0.1
canon_version: v1.0.1
last_updated: 2026-05-27
owner: researchpod (Founder-held until Edu OS Researcher in seat)
classification: Hybrid IP
access: full-read-all-team
priority: P0
persona_routing:
  - researchpod
  - masterpod
parent_document:
  - "[[Research-and-Intelligence-Blueprint-v1.0]]"
related:
  - "[[Research-and-Intelligence-Blueprint-v1.0]]"
  - "[[Standing-Index-Registry-v1.0]]"
  - "[[researchpod-Scope-v1.0]]"
  - "[[Research-Briefing-Template-v1.0]]"
  - "[[Strategic-Initiative-Protocol-v1.0]]"
vault_path: Quintuple-KB/02_Functions/02_Research-and-Intelligence/Research-Cadence-and-Outputs-v1.0.md
tags: [protocol, research-intelligence, researchpod, commissioning, cadence, briefings, p0]
---
# Research Cadence and Outputs v1.0
> The operating protocol for how research is commissioned, prioritised, scheduled, and delivered. It turns researchpod from an ad-hoc Founder activity into a function with a queue, a cadence, and a quality gate.
## Table of Contents
1. [Purpose](#1--purpose)
2. [Commissioning Protocol (Model B)](#2--commissioning-protocol-model-b)
3. [Cadence Briefing Calendar](#3--cadence-briefing-calendar)
4. [Event-Triggered Briefings](#4--event-triggered-briefings)
5. [Output Quality Gate](#5--output-quality-gate)
6. [Version Control & Amendment](#6--version-control--amendment)
---
## §1 — PURPOSE
This protocol operationalises three things the [[Research-and-Intelligence-Blueprint-v1.0]] establishes but does not detail: the commissioning protocol (§5.1), the briefing calendar (§5.3), and the briefing content architecture (§3B Output Type 1). It also defines the event-triggered briefing criteria the Blueprint defers here.
The protocol exists to prevent the two failure modes that destroy service functions: every commission treated as urgent (the queue collapses), or commissioner-by-commissioner negotiation (researchpod's time is absorbed in triage rather than research). The commissioning model below is the load-bearing mechanism against both.
Where this protocol conflicts with the Blueprint, the Blueprint wins and this protocol re-aligns.
---
## §2 — COMMISSIONING PROTOCOL (MODEL B)
**Model B = priority tiers + weekly capacity declaration + Founder override.**
### 2.1 Priority Tiers
| Tier | Commissioners | Response window |
|---|---|---|
| **Tier 1** | Founder, [[masterpod]] | Immediate |
| **Tier 2** | [[cfopod]], [[legalpod]], [[ctopod]] | Within 48 hours |
| **Tier 3** | [[salespod]], [[cmopod]], [[pmopod]], [[supportpod]], [[designpod]] | Queued to next capacity window |
Rationale (per Blueprint §5.1): Tier 1 is strategic and capital-bearing — delay imposes systemic cost. Tier 2 covers compliance, capital ops, and engineering risk — 48 hours balances urgency against researcher protection. Tier 3 is function-execution intelligence that benefits from depth but rarely fails on day-of timing.
### 2.2 The Standard Research Commission
Every commission is submitted with these fields. An under-specified commission is returned for completion before it enters the queue — this protects researchpod from absorbing triage cost.
| Field | Purpose |
|---|---|
| Commissioner | Who is asking (determines tier automatically) |
| Domain(s) | Which of the seven intelligence domains |
| The question | Specific and answerable — not "tell me about X" |
| Decision it informs | Why this matters — **calibrates the depth and length of the answer** |
| Deadline / urgency | Hard date if any; otherwise tier-default window |
| Output expected | Initiative Package · quick answer · Standing Index update |
| Constraints / priority sources | Any sources to prioritise or avoid; scope bounds |
This mirrors the Standard Initiative Brief pattern in [[Strategic-Initiative-Protocol-v1.0]] for cross-function consistency.
### 2.3 Weekly Capacity Declaration
At the start of each week (Monday, alongside the weekly briefing), researchpod publishes its delivery commitment to `06_Research/_Briefings/`:
- **In flight** — what is currently being worked
- **Committed this week** — what will be delivered this week
- **Queued** — what is waiting, in tier order
- **Remaining capacity** — honest assessment of headroom
New Tier 2 / Tier 3 commissions queue to the next week unless a Tier 1 override intervenes. The capacity declaration is what makes the queue visible and the function's load auditable.
### 2.4 Founder Override
The Founder override supersedes all tier logic; reprioritisation is immediate. Every override is logged in the Decision-Log (`07_Operations/Decision-Log/`) so the displacement is auditable. **If Tier 2 / Tier 3 work is consistently displaced, the function's capacity is structurally undersized and a hiring decision is triggered** — the displacement record is the evidence for that decision.
### 2.5 Commission Lifecycle
`Commissioned → Acknowledged (tier + ETA confirmed) → Queued / In-flight → Delivered → [Quality gate]`
If a delivered output fails the §5 quality gate, the commissioning persona returns it for sharpening **before acting on it**. Acting on unsourced or unlabelled intelligence is a defect at both the producer and the consumer.
---
## §3 — CADENCE BRIEFING CALENDAR
Cadence Briefings are produced on a fixed calendar regardless of other demands. The cadence is the commitment; missing it is a function defect (Blueprint §1.5).
### 3.1 The Calendar
| Briefing | Schedule | Primary route |
|---|---|---|
| **Weekly** | Every Monday (or first working day) — covers the prior week | [[masterpod]] |
| **Monthly** | Last working day of the month | [[masterpod]] |
| **Quarterly** | End of Q2 2026 (first instance), then Q3, Q4, Q1 2027 | [[masterpod]] + [[cfopod]] |
| **Event-triggered** | Ad hoc — criteria in §4 | Founder + relevant consumer |
### 3.2 Content Per Briefing
| Briefing | Content |
|---|---|
| Weekly | Market-signals scan — new competitive moves, regulatory developments, customer-intelligence updates, ctopod handoff status (Domain 6), and Standing Index maintenance status (which indexes are current, which are overdue per [[Standing-Index-Registry-v1.0]] §4.3) |
| Monthly | Cross-domain synthesis — what changed across all seven domains; Standing Index update status; flag-level summary of Academic & Technical signals; Founder briefing |
| Quarterly | Strategic intelligence review — trend lines, pattern shifts, domain-health assessment, capital-context intelligence for Series A |
### 3.3 Where Committed + Naming
All briefings are committed to `06_Research/_Briefings/` with date-stamped filenames per [[Vault-Master-Architecture-v1.2]] naming conventions (e.g., `research-briefing-weekly-2026-06-01.md`). A briefing that is produced but not committed to the vault does not count as delivered — the vault is the record.
### 3.4 Format
Every briefing follows [[Research-Briefing-Template-v1.0]] (P0 child). Facts separated from hypotheses; sources cited and dated; recommendation explicit where warranted; confidence declared per §5.
---
## §4 — EVENT-TRIGGERED BRIEFINGS
Beyond the routine calendar, researchpod produces an event-triggered briefing when a signal is **both material and time-sensitive** — its strategic, capital, compliance, or pipeline cost would be unacceptable if it waited for the next weekly cycle.
### 4.1 Trigger Criteria by Domain
| Domain | Event that triggers an immediate briefing |
|---|---|
| 1 — Market | A competitor's material move (funding round, product launch, category claim) that directly affects Quintuple's positioning or category-creation narrative |
| 2 — Regulatory | A regulatory development with immediate compliance or narrative implication — DPDPA enforcement action, new MeitY/AI policy, anything touching the Governance-First positioning or Series A diligence |
| 3 — Vertical | A signal that materially changes a vertical-activation assessment (per [[Strategic-Initiative-Protocol-v1.0]] / Strategy Domain 2) |
| 4 — Customer | A target-customer development — a target college issues an RFP, a competitor wins a target account, a mapped decision-maker changes |
| 5 — Edu-OS | A government Edu-OS opportunity with a closing window (tender, policy announcement, sponsorship cycle) |
| 6 — Technical | An **Act**-level technical signal — handled via the ctopod flag protocol (Blueprint §5.6), delivered as an immediate handoff rather than a standing briefing |
| 7 — Organisational | A critical pattern from a retrospective with immediate cross-function implication (rare) |
### 4.2 Threshold Test
Before raising an event-triggered briefing, researchpod applies a two-part test: **(a) Material** — does this change a decision, a posture, or a risk? **(b) Time-sensitive** — does waiting until the next weekly briefing impose real cost? Both must be true. A signal that is interesting but neither material nor time-sensitive is logged into the relevant Standing Index and surfaced in the weekly briefing — not escalated.
### 4.3 Format
An event-triggered briefing is abbreviated: the signal, why it is material, why it cannot wait, the recommended action (with the alternative), and sources. It routes immediately to the Founder and the most-affected consumer, and is committed to `06_Research/_Briefings/` like any other briefing.
---
## §5 — OUTPUT QUALITY GATE
Every researchpod output — Cadence Briefing, Standing Index update, Initiative Package, or event-triggered briefing — must satisfy all five standards (Blueprint §5.4):
1. **Facts separated from hypotheses** — every claim labelled.
2. **Cite and date every source** — unsourced assertions are invalid by construction.
3. **Declare confidence** — High / Medium / Low on every non-trivial claim.
4. **State a recommendation** where one is warranted, including the alternative considered.
5. **Calibrate length** to what the content and the informed decision justify — not padded, not truncated.
An output that fails any of the five is returned for sharpening before the commissioner acts on it (§2.5).
---
## §6 — VERSION CONTROL & AMENDMENT
### 6.1 Amendment Authority
Founder only, consistent with [[Research-and-Intelligence-Blueprint-v1.0]] §7.
### 6.2 Increment Triggers
| Increment | Trigger |
|---|---|
| **Minor (v1.x)** | New event-trigger criterion; commission-field refinement; capacity-declaration format change; calendar adjustment within the existing cadence set. |
| **Major (v2.0+)** | Change to the tier structure or commissioner-to-tier mapping; change to the briefing cadence set; relaxation of the quality gate. |
### 6.3 Companion Synchronisation
The tier table (§2.1) and the calendar (§3.1) must stay synchronised with Blueprint §5.1 and §5.3. On divergence, the Blueprint is the authority and this protocol re-aligns. The briefing format defers to [[Research-Briefing-Template-v1.0]].
---
## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v1.0.1 | 2026-05-27 | Repoint VMA wikilink v1.0→v1.1 (hygiene; locked-file patch). | Founder |
| v1.0 | 2026-05-26 | Initial authoring. Operationalises the commissioning protocol (Model B — three priority tiers, the Standard Research Commission format, weekly capacity declaration, Founder override with displacement-to-hiring-signal logging, and the commission lifecycle with quality gate); codifies the Cadence Briefing calendar with per-briefing content, commit location, and naming (§3); defines the event-triggered briefing criteria per domain with the material-and-time-sensitive threshold test (§4 — the net-new content the Blueprint defers here); restates the five-part output quality gate (§5); sets Founder-only amendment authority and companion synchronisation with Blueprint §5.1/§5.3 and [[Research-Briefing-Template-v1.0]] (§6). Sourced from [[Research-and-Intelligence-Blueprint-v1.0]] §5.1, §5.3, §3B. status: draft pending Founder review. | Founder (Anand Ganesan) — co-authored with the AI Chief Architect |
---
*The protocol that gives researchpod a queue, a cadence, and a quality gate. When this conflicts with [[Research-and-Intelligence-Blueprint-v1.0]], the Blueprint wins.*
