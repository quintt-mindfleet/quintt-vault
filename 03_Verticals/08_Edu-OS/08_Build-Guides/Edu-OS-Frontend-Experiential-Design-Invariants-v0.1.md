---
title: "Edu OS — Frontend Experiential Design Invariants"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-07-01
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [ctopod, masterpod]
related:
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0.1]]"
  - "[[Edu-OS-Frontend-Design-and-Spec-Inventory-v0.1]]"
  - "[[Edu-OS-SPEC-P003-Learning-Experience-and-Progression-v0.1]]"
  - "[[Edu-OS-SPEC-P002-Tutor-Retrieval-Corpus-v0.1]]"
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]"
  - "[[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]]"
  - "[[Edu-OS-ADR-P004-B2C-Surface-Excision-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/08_Build-Guides/Edu-OS-Frontend-Experiential-Design-Invariants-v0.1.md
tags: [edu-os, frontend, design-invariants, cinematic, component-contract, emergent, governance-rendered, stage-3]
---

# Edu OS — Frontend Experiential Design Invariants

> The locked design principles that govern EVERY Edu OS frontend surface and brief the
> Emergent visual pass. These do not drift. Each invariant inherits its authority from an
> already-locked parent (SPEC-P003, SPEC-P002, ADR-P001/P002/P004); this register
> consolidates them into the frontend-governing set and adds the three founder rulings of
> S-46 (full-6-built product target, the Emergent credit-budget discipline, the
> component-contract firewall). The companion living register R40 (Frontend Design & Spec
> Inventory) tracks per-surface build-state AGAINST these invariants; this doc is the
> constitution, R40 is the ledger.

## §1 — Status & Placement
LOCKED (v0.1). Authored Stage-3 Phase-6, S-46, per amendment discipline: execution surfaced
a genuine frontend-design layer the vault lacked (the cinematic/storyboard UX philosophy and
the Emergent build-workflow), and a founder vision-expansion (all six role-views built as the
product target, the demo a filtered subset). These are design decisions, authored to the vault
before the build consumes them — not resolved downstream in code. This register governs the
`edu-os-frontend` app; it does not re-author any locked parent, and where an invariant derives
from a locked source that source remains authoritative.

## §2 — The Seven Invariants

### A1 — Cinematic-for-comprehension, NEVER for engagement (load-bearing)
The UX may be cinematic, self-narrating, and motion-rich SOLELY to remove interface-friction so
that all of a learner's cognition goes to learning. It must NEVER manufacture stickiness,
attention-capture, streak-guilt, or any engagement-maximising mechanic. Efficacy is measured by
aggregate concept-mastery, never by engagement or time-on-app.
- **Parent authority:** Locked #2 (comprehension-only line, ADR-P001 §5); the Deep-Research
  finding "efficacy measured by aggregate concept-mastery, never engagement."
- **Why load-bearing:** a government auditor examining a minor-facing product will probe whether
  the UI is built to educate or to capture. The design must be structurally, visibly "educate."
  Cinematic-for-clarity survives that audit; cinematic-for-stickiness fails it and breaches the
  minor-protection line.
- **Founder ruling (S-46):** ratified — the cinematic experience is the delivery vehicle for the
  pedagogy; it is never the product's goal.

### A2 — Self-narrating flow (zero interface-cognition)
At every state, the next action is obvious without the user reasoning about the interface.
Contextual tooltips, inline guidance, teaching empty-states, progressive disclosure, and the
onboarding tour system extended beyond first-run into every surface. The user never wonders
"what do I do next"; the interface tells the story.
- **Seed:** the existing `tour/` system (10-step onboarding) is the substrate to extend.

### A3 — Motion-as-meaning (the storyboard)
Frame transitions, segment reveals, the mastery-flip, and the re-teach loop are narrative beats,
not decoration. The learning journey is a sequence of scenes. Animation carries pedagogy.
- **Parent authority:** maps onto the lesson template (SPEC-P003 §3:
  HookBlock → [ContentBlock + ActivityBlock]×N → SessionCloser → Assessment). Each block is a scene with
  entrance, hold, and transition.

### A4 — Invisible pacing (NO visible timer, ever)
Soft-gate timing is expressed as directorial rhythm — content reveals at reading pace and the
"continue" affordance appears when a block's minimum time is met. A countdown timer, a
time-pressure indicator, or a "you're behind" nudge is NEVER shown.
- **Parent authority (verbatim, SPEC-P003 §4):** "no countdown timer is ever shown — the student
  is engaged, not policed." Time-on-task is an operational pacing signal only; it never feeds
  behavioural or predictive inference about a minor (Locked #2).
- **Testable:** a countdown timer or time-pressure element rendered on any learner surface = FAIL.

### A5 — Component-contract discipline (the firewall)
Every swappable UI unit is a PURE PRESENTATIONAL component behind a stable, typed prop/event
contract. Data-fetching, endpoint calls, state, and governance logic live in OpenCode-owned
CONTAINERS — never in the swappable leaf. Emergent replaces leaf presentation ONLY; the
prop/event signature is the firewall. Every Emergent pass is followed by an OpenCode
contract-diff reconciliation before integration: if the returned component honours the exact
signature, it is dropped in; if Emergent drifted the interface, OpenCode reconciles it back to
the contract first. Reuse follows by construction: one contracted component, many containers.
- **Founder ruling (S-46):** ratified as the frontend's structural rule. This is the mechanism
  that makes A1–A4 buildable and the A6 budget survivable — the boundary is drawn in OpenCode
  BEFORE Emergent runs, or the "logic untouched" guarantee fails on contact.
- **Structural expression:** `routes/` and `containers/` are OpenCode-sovereign;
  `components/presentational/` is the Emergent-swap zone. The tree enforces the boundary.

### A6 — Emergent credit-budget discipline (capital)
The Emergent design budget for the ENTIRE product is 400 credits (4 company accounts × 100).
This is scarce and treated as scarce from day one. Skeleton, structure, routing, real
data-wiring, and governance-component placement are authored in OpenCode first (zero credits).
Emergent is invoked ONLY to polish the visual/UX of an already-structured, already-wired
surface. Per-surface credit allocation is decided before spend, so all six views receive design
attention rather than the budget draining on the first two.
- **Founder ruling (S-46):** ratified. Emergent produces design, not governed/wired/type-safe/
  DD-surviving code; whatever it generates returns through OpenCode for integration, type-fixing,
  real-API wiring, governance-component insertion, and the A5 contract-diff. Emergent makes it
  look right; OpenCode makes it work and survive DD.

### A7 — Governance is rendered, not hidden
Governance-first means governance is VISIBLE on the surface: abstention blocks, citation chips,
confidence badges, the certification gate, consent state, the teacher escalation queue,
audit-logged action confirmations, and the explicit distinction between AI-generated
illustration and certified curriculum. A governed backend with an ungoverned-looking surface
fails the "governance-first" claim.
- **Parent authority:** ADR-P001 (data-fiduciary), ADR-P002 (authz), SPEC-P002 (abstention/
  citation), R34/R35 (AI-generated-vs-certified distinction).
- **Surface grain rules that bind the UI (not just the backend):** P4 Management is
  aggregate-only — no view may resolve to an individual student/faculty row (an individual row
  on screen is a breach). The Parent/guardian surface is comprehension-only BY CONSTRUCTION —
  it reaches progress/mastery/certificates only, never signals, and no inference column exists to
  surface. The government/minister aggregate surface reads only the two k-floored, de-identified
  release functions.

## §3 — The Founder Vision Rulings (S-46, recorded here as the durable source)

### V1 — Full-6-built is the product target; the demo is a filtered subset
The product target is all six role-views BUILT and real: Student (P1), Teacher (P2),
School (P3 Compliance + P4 Management + P5 Admissions), Minister (government channel),
Parent (guardian), and Quintuple-internal (ops). This is a founder vision-expansion beyond the
vault's prior demo-tiering (R33 v1.20 UI-led-tiered fork), recorded as an explicit ruling. It
does NOT re-decide R33's execution sequencing; it sets the completion horizon that sequencing
serves. The demo shows a filtered subset of the built set (R40 Part C / the demo-filter).

### V2 — The Emergent workflow is OpenCode-foundation-first
See A5 + A6. Recorded as vision because it governs how design capital is spent and how the
build/design lanes divide.

### V3 — Quintuple-internal is not a product-DD surface
The Quintuple-internal view is internal ops/observability (platform health, monitoring),
lowest rigor, likely a separate observability surface rather than part of the governed
`edu-os-frontend` app. Built last; outside the government-DD envelope.

## §4 — Relationship to R33 and R40
- **R33** (Tech PMO & Execution Register) remains THE PLAN — the Phase-6 rows and their
  sequencing. This register does not duplicate or re-decide R33's UI-led-tiered fork (v1.20);
  it sits above R33 as the design constitution the rows build toward.
- **R40** (Frontend Design & Spec Inventory) is THE LEDGER — the living per-surface inventory
  tracking build-state against these invariants, and the home of the demo live-vs-stubbed filter.
- Neither R33 nor R40 may weaken an invariant here; a build need beyond these invariants is a
  design question routed back to this register (amendment discipline), never resolved in code.

## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-07-02 | **§A3 reconcile (same-day, S-50 corrective batch) — no invariant change.** A3 parent-authority reference updated from the retired fixed-four-block lesson model to the SPEC-P003 v0.1.3 template (Hook×1 → [Content+Activity]×N → Closer×1 → Assessment×1). The motion-as-meaning invariant is unchanged; only the lesson-structure reference is reconciled. Corrects same-day. | Founder (AG) — with Chief Product Architect |
| v0.1 | 2026-07-01 | Initial authoring (S-46, LOCKED). Consolidates the seven frontend experiential design invariants (A1 cinematic-for-comprehension-never-engagement · A2 self-narrating · A3 motion-as-meaning · A4 invisible-pacing/no-timer · A5 component-contract firewall · A6 Emergent 400-credit discipline · A7 governance-rendered), each inheriting authority from a locked parent. Records the three S-46 founder vision rulings (V1 full-6-built product target vs demo subset; V2 OpenCode-foundation-first Emergent workflow; V3 Quintuple-internal out of DD envelope). Companion to the living R40 inventory. Authored per amendment discipline before the Phase-6 frontend build consumes it. | Founder (AG) — with Chief Product Architect |
