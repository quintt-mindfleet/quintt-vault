---
title: Vertical Activation Framework v1.0
type: child-document
status: locked
version: v1.0
canon_version: v1.0
last_updated: 2026-05-25
owner: Anand Ganesan (Founder & MD)
co_owner: masterpod
classification: Hybrid
access: full-read-all-team
parent_blueprint: "[[Strategy-Blueprint-v1.0]]"
parent_section: "§6 Child Document Gates — P0"
persona_routing:
  - masterpod
  - cfopod
  - ctopod
related:
  - "[[Strategy-Blueprint-v1.0]]"
  - "[[masterpod-Scope-v1.0]]"
  - "[[Domain-Intelligence-Council-v1.0]]"
  - "[[Strategic-Initiative-Protocol-v1.0]]"
  - "[[Finance-and-Capital-Operations-Blueprint-v1.0]]"
  - "[[Engineering-and-Technology-Blueprint-v1.0]]"
  - "[[Research-and-Intelligence-Blueprint-v1.0]]"
  - "[[Fundraising-Strategy-Framework-v1.0]]"
  - "[[Canonical-Facts-v2026-05]]"
vault_path: Quintuple-KB/02_Functions/01_Strategy-and-Capital/Vertical-Activation/Vertical-Activation-Framework-v1.0.md
tags: [strategy, vertical-activation, masterpod, p0, child-document, v1.0]
---

# Vertical Activation Framework v1.0

> **P0 child document of [[Strategy-Blueprint-v1.0]] — §6 Child Document Gates**
>
> v1.0 ACTIVE · 2026-05-25 · Governs how Quintuple Technology evaluates, decides,
> and sequences vertical activations. Every Build commitment, every de-activation
> decision, and every capacity gate call is governed by this framework. Activation
> is defined as first revenue. Founder holds sole decision authority on Build
> commitments and de-activations.

---

## §1 — PURPOSE AND AUTHORITY

### 1.1 Why This Framework Exists

Vertical activation is Quintuple's most consequential category of strategic decision.
It determines where engineering capacity is deployed, where capital is committed,
and which markets Quintuple enters or exits. Without a framework, these decisions
are made ad hoc — each one re-deriving the same logic from first principles,
inconsistently, under time pressure.

This framework does three things:

1. **Defines the stages** through which every vertical must pass before first revenue
   is achieved — from reconnaissance through to activation.
2. **Sets the criteria** that gate each stage transition — removing ambiguity about
   what constitutes sufficient signal to commit engineering and capital.
3. **Governs de-activation** — the decision to exit a vertical or end a client
   relationship — with the same rigour as the decision to enter.

A vertical activation decision made without this framework is a defect.
A de-activation decision made without this framework is a defect.

### 1.2 Decision Authority

| Decision | Authority |
|---|---|
| Reconnaissance initiation | masterpod (autonomous — no Founder gate) |
| Signal Validation initiation | Founder decision |
| Build commitment (Phase 1 start) | **Founder only — mandatory gate** |
| Phase advancement (Phase 2+) | Operational milestone — no gate unless scope changes |
| Activation recording | masterpod (records milestone) |
| De-activation | **Founder only — mandatory gate** |

No Build commitment and no de-activation decision occurs without Founder approval.
masterpod produces assessments and recommendations. The Founder decides.

### 1.3 Relationship to masterpod and the Strategic Initiative Protocol

Every vertical activation that reaches Build stage is a Strategic Initiative
per [[Strategic-Initiative-Protocol-v1.0]] §2.3. The Strategic Initiative
Protocol governs the handoff mechanics — brief format, Named Owner, escalation.
This framework governs the strategic gate logic — whether a vertical is ready
for Build at all.

The two frameworks are complementary. This framework answers: *"Should we build?"*
The Strategic Initiative Protocol answers: *"How do we execute the build?"*

---

## §2 — DEFINITIONS

| Term | Definition |
|---|---|
| **Platform Vertical** | An industry-specific configuration of MindFleet deployed as an AI Operating System to paying enterprise clients. Examples: Distributor OS (distribution businesses), Edu OS (educational institutions), Pharma OS (pharmaceutical distributors). |
| **Revenue Stream** | A Quintuple business line that generates cash flow but follows its own activation logic, distinct from the platform vertical cycle. MindFleet Academy is Quintuple's current Revenue Stream. |
| **Activation** | The milestone at which a vertical or revenue stream achieves first revenue from a paying client or student. This is the canonical activation definition. Not first deployment. Not first pilot. First revenue. |
| **Active Vertical** | A vertical or revenue stream that has achieved activation and is currently generating revenue. |
| **Pipeline Vertical** | A vertical with confirmed client pipeline but not yet activated (pre-first-revenue). Distributor OS is a Pipeline Vertical as of v1.0 lock date. |
| **Reconnaissance Vertical** | A vertical in the intelligence-gathering stage. No engineering or capital committed. No client engagement. |
| **De-activated Vertical** | A vertical or client relationship that has been exited by Founder decision. The platform may remain intact; the specific client relationship or vertical focus has ended. |
| **Vertical Champion** | The Founder at all stages through Series A. May be delegated to an L2 Architect post-Series A under explicit Founder direction. |
| **Capacity Gate** | The assessment of whether Founder and engineering capacity is available to activate a new vertical without degrading existing active verticals. The binding constraint for capacity-gated verticals (e.g., Edu OS as of v1.0). |

---

## §3 — VERTICAL INVENTORY

Current state of all Quintuple verticals and revenue streams as of v1.0 lock date
(2026-05-25). This table is the canonical vertical state register. masterpod
updates it following any stage transition, activation milestone, or de-activation
decision.

| Vertical | Type | Stage | Status | Next Gate | Owner |
|---|---|---|---|---|---|
| MindFleet Academy | Revenue Stream | Activated | Active · Cohort 1 July 2026 · 20+ pipeline students | Scale | Sharmila + Founder |
| Distributor OS | Platform Vertical | Phase Gate — Phase 2 | Pipeline · 18+ clients · Phase 1 complete · No active tenant | Phase 2 completion — July 2026 | Mano + Founder |
| Edu OS | Platform Vertical | Reconnaissance | Capacity-constrained · Signal not the constraint | Capacity release → Signal Validation | Founder + researchpod |

**MYLK Factory (de-activated):**

| Vertical | Type | Stage | Status | De-activation Date |
|---|---|---|---|---|
| MYLK Factory | Platform Vertical (first) | De-activated | Relationship ended by Quintuple. Platform and IP retained. | 2026 |

De-activation case study documented in §9.

**Future verticals (not yet in reconnaissance):**

Pharma OS and other verticals are referenced in the Layer C vision.
They do not enter the inventory until Founder explicitly initiates Reconnaissance.
Naming a future vertical is not reconnaissance. Reconnaissance begins with
an explicit masterpod intelligence commission.

---

## §4 — ACTIVATION STAGES

Every platform vertical moves through six stages in sequence. Stage transitions
require the explicit criteria in §5 to be met. Stages cannot be skipped.
MindFleet Academy as a Revenue Stream follows an abbreviated path — noted
at the end of this section.

### Stage 1 — Reconnaissance

**What happens:** researchpod conducts market intelligence per
[[Research-and-Intelligence-Blueprint-v1.0]] Domain 3 (Vertical Intelligence).
Intelligence covers: market size, competitive landscape, regulatory environment,
customer problem severity, technology fit with MindFleet 8-Layer Architecture.

**Resource commitment:** researchpod time only. No engineering. No capital.
No client-facing engagement by Founder or commercial team.

**Who initiates:** Founder decision communicated to masterpod.
masterpod commissions researchpod.

**Deliverable:** Vertical Intelligence Index per
[[Research-and-Intelligence-Blueprint-v1.0]] §3C (Domain 3).

**Exit gate:** researchpod Vertical Intelligence Index delivered.
Founder reviews. Decision: advance to Signal Validation, hold in Reconnaissance,
or abandon. Decision-Log entry required if abandoning.

---

### Stage 2 — Signal Validation

**What happens:** Founder or designated commercial team engages directly
with prospective clients. Minimum three qualified conversations.
"Qualified" means: the prospect is in the target customer profile,
has the problem, and has budget authority or can influence budget allocation.

**Resource commitment:** Founder time + commercial team time.
Still no engineering. Still no capital beyond time cost.

**Minimum signal threshold:** At least two of three qualified prospects confirm:
(a) the problem is real and operationally costly, and (b) they would pay
for a governed AI operating system to solve it. Confirmation may be verbal
commitment, written LOI, or MoU expression — not signed contract.

**Exit gate:** All four activation criteria in §5 are satisfied.
Founder conviction decision to proceed to Build.
Decision-Log entry required.

---

### Stage 3 — Build (Phase 1)

**What happens:** Engineering resources committed. Phase 1 scope defined
and agreed between Founder and ctopod. Engineering sprint begins.

**Resource commitment:** Mano (primary engineering) + Founder oversight.
Capital deployment begins. This is the first point at which external capital
may be required, depending on available runway.

**Capital alignment check:** Before committing to Build, cfopod confirms
remaining Pre-Series A headroom (≤20% dilution / ≤₹4Cr cumulative ceiling
per [[Canonical-Facts-v2026-05]] §3.1). If the Build requires external capital
that would breach the ceiling, Founder must decide: delay build, source F&F
capital within the envelope, or revise the ceiling with an explicit Decision-Log
entry.

**Exit gate:** Phase 1 completion per the defined Phase 1 scope.
Scope is defined in the initiative brief (per [[Strategic-Initiative-Protocol-v1.0]])
at the time of Build commitment — not redefined retroactively.

---

### Stage 4 — Phase Gate (Phase 2 and Beyond)

**What happens:** Additional development phases as required by vertical complexity.
Phase 2 typically adds multi-user capability, integration depth, or governance
layers beyond Phase 1 MVP. Phase 3 typically adds compliance-grade audit trail,
enterprise access controls, or multi-location support.

**Client onboarding gate:** New client onboarding is gated on the phase
completion required for that client's operating complexity. Onboarding a
Governance-tier client (per Distributor OS pricing) before Phase 2 is complete
creates a product-to-client mismatch.

**Current state — Distributor OS:** Phase 2 completion target July 2026.
New client onboarding begins after Phase 2 completion. 18+ pipeline clients
confirmed interest at Command or Governance tier.

**Exit gate:** Phase completion milestone confirmed by ctopod.
Founder notified. Vertical advances to Activated upon first revenue.

---

### Stage 5 — Activated (First Revenue)

**What happens:** First paying client onboarded and first invoice issued or
first subscription charge collected. This is the canonical activation milestone.

**Inventory update:** masterpod updates §3 inventory table — vertical moves
from Pipeline to Active status. Date of activation recorded.

**No decision gate:** Activation is an operational milestone, not a decision point.
The decisions were made at Signal Validation and Build commitment stages.

---

### Stage 6 — Scale

**What happens:** Post-activation growth. Client acquisition, upsell to
higher pricing tiers, add-on module adoption. Governed by salespod (GTM)
and cfopod (unit economics and capital efficiency).

**This framework's scope ends at Activation.** Scale operations are governed
by [[Business-Sales-and-GTM-Blueprint-v1.0]] and [[Finance-and-Capital-Operations-Blueprint-v1.0]].
This framework retains one ongoing role in Scale: monitoring for de-activation
triggers (§9) and maintaining the §3 inventory.

---

### Academy Activation Path (Revenue Stream)

MindFleet Academy follows an abbreviated path. As an education business,
it does not require platform architecture validation (Stage 1 reconnaissance)
or multi-phase engineering build (Stages 3–4). Academy activation logic:

| Stage | Academy Equivalent |
|---|---|
| Signal Validation | Minimum viable cohort (20+ enrolled students) confirmed |
| Build | Programme design + delivery infrastructure ready |
| Activated | First cohort fee collected |

Academy is currently Active. Its Scale operations are governed by the
Academy operational framework (separate from this document).

---

## §5 — ACTIVATION CRITERIA GATES

The following four criteria must ALL be satisfied before a platform vertical
advances from Signal Validation to Build. All four. Not three of four.
A vertical meeting three criteria does not proceed to Build.

Founder override of any criterion is permitted with an explicit Decision-Log
entry explaining which criterion was waived and why.

### Criterion 1 — Platform Fit

**What it means:** The MindFleet 8-Layer Architecture (per [[8-Layer-Architecture]])
can serve the vertical's core use cases without structural modification to the
platform. Feature additions are acceptable. Architectural changes to the platform
core are not — they belong to the Layer A engineering roadmap, not a vertical
activation decision.

**How it is assessed:** ctopod produces a Platform Fit Assessment:
a written declaration that the vertical's three primary use cases can be served
by the current architecture. If architectural changes are required, ctopod
flags the scope and timeline. Founder decides whether to proceed with the
architectural change or re-scope the vertical.

**Assessment owner:** ctopod.

---

### Criterion 2 — Commercial Anchor

**What it means:** A minimum viable commercial signal exists before engineering
resources are committed. The vertical is not built speculatively on the
assumption that clients will emerge after the build.

**Minimum signal:** At least ONE of the following:
- Two qualified prospects have verbally confirmed the problem and intent to pay
- One anchor client has signed an LOI, MoU, or letter of intent
- One anchor client has made a pilot payment (any amount)

**How it is assessed:** Founder confirms signal. masterpod records the
signal evidence in the initiative brief.

**Assessment owner:** Founder.

---

### Criterion 3 — Founder Capacity

**What it means:** The vertical activation can be initiated and managed
through to first revenue without materially reducing the quality, pace,
or governance of existing active verticals and revenue streams.

**How it is assessed:** Founder capacity review. Two dimensions:

| Dimension | Assessment |
|---|---|
| Founder time | Weekly hours available for the new vertical activation, after Academy (8-hour cap) and Distributor OS Phase 2 oversight. Must be ≥ 4 hours/week for a new Build commitment. |
| Engineering capacity | Mano's current sprint load. ctopod confirms whether Phase 2 completion timeline for Distributor OS would be materially delayed by a parallel Build commitment. |

**Current state (2026-05-25):** Edu OS is Capacity-Gated. Distributor OS Phase 2
is the active engineering priority. Edu OS Build cannot begin until Phase 2
ships (July 2026) and capacity releases.

**Assessment owner:** Founder + ctopod (engineering dimension).

---

### Criterion 4 — Capital Efficiency

**What it means:** A directional model shows the vertical reaching
contribution-positive within 18 months of activation (first revenue).
Contribution-positive means: monthly revenue from the vertical exceeds
the direct cost of operating and supporting it, before overhead allocation.

**How it is assessed:** cfopod produces a directional economics model.
Inputs: estimated client acquisition timeline, pricing tier mix (Foundation /
Command / Governance), engineering maintenance cost post-launch, direct
support cost.

**Pre-Series A ceiling check:** cfopod also confirms whether the Build
capital requirement fits within the remaining Pre-Series A headroom
(≤₹4Cr cumulative, ≤20% dilution). If it does not, the vertical
activation is held until either (a) the ceiling is revised by Founder
Decision-Log entry, or (b) a funded round creates new headroom.

**Assessment owner:** cfopod.

---

## §6 — CAPACITY GATE PROTOCOL

Founder and engineering capacity is Quintuple's scarcest resource at this
stage. The capacity gate is the mechanism that prevents parallel vertical
activations from degrading each other.

### 6.1 What Capacity Means

| Resource | Measure | Current constraint |
|---|---|---|
| Founder strategic time | Hours per week available for new vertical activation (signal validation, initiative oversight, decision-making) | Academy 8-hour cap applies. Distributor OS Phase 2 oversight active. Edu OS held. |
| Engineering time | Mano's sprint capacity available beyond Distributor OS Phase 2 | Phase 2 July 2026 = engineering capacity releases August 2026 |
| Commercial time | Commercial lead's capacity for new vertical sales motion | Academy GTM is primary sales focus through Cohort 1 |

### 6.2 Capacity Gate Trigger

A vertical is Capacity-Gated when Criterion 3 (§5) is not satisfied —
the vertical is otherwise ready (signal, platform fit, capital) but
there is insufficient capacity to initiate Build without degrading
existing operations.

Capacity-Gated status does not mean the vertical is abandoned.
It means the vertical waits in Signal Validation (or Reconnaissance
if signal work is also capacity-constrained) until capacity releases.

### 6.3 Capacity Release Signal

masterpod monitors for capacity release signals in the weekly synthesis briefing:
- Distributor OS Phase 2 ships → engineering capacity releases
- Academy Cohort 1 completes → Founder time releases from delivery oversight
- Team hire (new L2 or L3) → capacity envelope expands

On each capacity release signal, masterpod surfaces Capacity-Gated
verticals to the Founder for reassessment against all four criteria (§5).

### 6.4 Current Capacity-Gated Vertical

**Edu OS** — Capacity-Gated as of 2026-05-25.

Capacity release expected: August 2026 (post Distributor OS Phase 2 completion).
At that point, masterpod will surface Edu OS for Founder reassessment.
Signal validation (Criterion 2) work via researchpod can continue in
Reconnaissance during the capacity hold — no engineering commitment required.

---

## §7 — CAPITAL DEPLOYMENT LOGIC

### 7.1 Capital Gate by Stage

| Stage | Capital deployed | Gate |
|---|---|---|
| Reconnaissance | None | No gate |
| Signal Validation | None | No gate |
| Build (Phase 1) | Engineering time + tooling | Founder approval + Pre-Series A ceiling check |
| Phase Gate (Phase 2+) | Continued engineering | Operational — no additional gate |
| Activated → Scale | Sales and GTM | Governed by salespod and cfopod |

### 7.2 Pre-Series A Ceiling Constraint

All vertical Build commitments are evaluated against the Pre-Series A
capital discipline locked in [[Canonical-Facts-v2026-05]] §3.1:

- Maximum dilution pre-Series A: ≤20% cumulative
- Maximum capital raised pre-Series A: ≤₹4 crores cumulative
- Implied pre-money floor: ₹16Cr

A vertical activation that requires external capital is not approved until
cfopod confirms the capital fits within the remaining headroom.
If no headroom remains, the vertical Build is deferred until Series A
or until an Academy or Distributor OS revenue increase reduces the
external capital requirement.

### 7.3 Internal Funding Priority

MindFleet Academy revenue is the primary internal funding mechanism for
Distributor OS Phase 2 and future vertical activations. Academy's cash
flow contribution directly reduces dependence on external capital and
extends the Pre-Series A runway. This is the strategic logic behind
Academy's prioritisation as the primary revenue vehicle.

---

## §8 — MULTI-TENANT CLIENT CONSIDERATIONS

Applicable to platform verticals serving multiple clients in the same
product category and/or geography. Distributor OS is the current context.

### 8.1 Isolation Architecture Principle

Multi-tenancy at MindFleet means architectural client isolation.
Each client's data, workflows, operational intelligence, and compounding
context are fully isolated within the platform. No client's information
is accessible to or shared with any other client on the platform.

The platform is shared. The intelligence is not.

This is a non-negotiable architectural principle, not a configuration option.
Every client onboarded to a multi-tenant vertical is entitled to know
and receives confirmation that isolation is structural.

### 8.2 Sequencing Discipline for Competing Clients

When the pipeline contains direct competitors (same category, same geography):

1. Do not onboard two direct competitors within the same 30-day window.
   Stagger onboarding by at least 30 days per competitor pairing.
2. Before onboarding any client in an already-served category, confirm
   the isolation architecture is documented and can be explained at the
   commercial conversation level — not only at the technical level.
3. The salespod onboarding brief for each client must include
   the isolation assurance as a named section.

### 8.3 Exclusivity — Zero Tolerance Policy

No exclusivity is offered or negotiated at any pricing tier.
The subscription model makes exclusivity structurally void —
any distributor who subscribes gets access.

An exclusivity demand from any client at any stage is an immediate
de-activation trigger (§9 Criterion 1). No negotiation.

**Canonical precedent:** MYLK Factory exclusivity demand, 2026. See §9.

---

## §9 — DE-ACTIVATION PROTOCOL

### 9.1 De-activation Criteria

A vertical or client relationship is considered for de-activation
when any of the following criteria is met:

| # | Criterion | Description |
|---|---|---|
| 1 | **Platform vision misalignment** | Client demands that are structurally incompatible with Quintuple's platform architecture principles (exclusivity, single-tenancy, proprietary lock-in). Non-negotiable. |
| 2 | **Extended revenue absence** | No revenue and no viable pipeline conversion after 12 months from activation milestone. |
| 3 | **Negative contribution** | Engineering maintenance and support cost exceeds revenue contribution from the vertical for three consecutive months. |
| 4 | **Legal or regulatory risk** | A regulatory or legal condition identified that cannot be resolved within 60 days. |
| 5 | **Strategic reallocation** | Founder decision to concentrate resources on higher-priority verticals, with explicit strategic rationale. |

### 9.2 De-activation Procedure

1. **Trigger identified** — by Founder, masterpod synthesis, or cfopod monitoring
2. **masterpod (Synthesis Mode) produces impact assessment** within 48 hours:
   revenue impact, pipeline impact, platform continuity, contractual obligations
3. **Founder decision within 48 hours** of impact assessment delivery
4. **If de-activate:**
   - Named transition owner assigned for client communication and data handling
   - Client data handled per contractual obligations and Legal requirements
   - Platform architecture and IP retained fully by Quintuple
   - All engagement artefacts committed to `09_Archive/Verticals/[vertical-name]/`
   - §3 inventory updated — vertical moved to De-activated row
5. **Decision-Log entry committed** within 5 days of de-activation decision

### 9.3 Case Study — MYLK Factory (Canonical De-activation, 2026)

This case study is Quintuple's canonical reference for de-activation under
Criterion 1 (Platform vision misalignment). It is documented here as
standing precedent, not as a grievance or post-mortem.

**Engagement origin:**
MYLK Factory approached Quintuple for hiring delivery staff.
AG conducted a risk assessment and identified the real operational problem
beneath the stated hiring request — the Architect Mindset value in practice.
MindFleet was built and deployed for MYLK Factory.

**Platform genesis from this engagement:**
Single-tenant to multi-tenant architecture conversion was completed in 5 days.
This conversion produced the repeatable multi-tenant playbook that became
Distributor OS. The MYLK Factory engagement is therefore the founding
deployment case of Distributor OS.

**De-activation trigger (Criterion 1):**
MYLK Factory demanded that Distributor OS remain exclusively deployed
for them — single-tenant — and not made available to other distributors.
This demand was structurally incompatible with the multi-tenant platform
architecture that makes Distributor OS commercially viable.

MYLK Factory offered significant equity stake in their complete business
to retain exclusivity. [NOTE: Specific percentage is Closed IP.
Reference as "significant equity stake" in all written materials.
Disclose specific figure under NDA only.]

**De-activation decision:**
Founder decision to end the relationship. Quintuple chose platform
architecture integrity over a single-client locked relationship.

**What this case established as permanent precedent:**
- Exclusivity demands are a Criterion 1 trigger — automatic, no negotiation
- The revenue foregone in a principled de-activation is recouped through
  the subscription model's multi-client architecture
- A client's exclusivity demand is evidence that the platform creates
  genuine competitive advantage — the demand validates the thesis
- De-activation does not mean the platform failed. It means a specific
  client relationship ended while the platform continued and improved

**Outcome:**
Platform intact. Subscription model launched. 18+ pipeline clients
(direct market competitors of MYLK Factory) confirmed interest.
The MYLK Factory engagement is the origin story of Distributor OS
and a positive proof point in the Series A investor narrative.

---

## §10 — COMPLIANCE AND GOVERNANCE

### 10.1 masterpod HITL Classification

masterpod operates under a RECOMMENDED Human-in-the-Loop classification
per [[Domain-Intelligence-Council-v1.0]] (score 5). Founder is the inherent
HITL authority.

| masterpod action | Gate |
|---|---|
| Commission researchpod for Reconnaissance | No gate — autonomous |
| Produce Vertical Intelligence Index briefing | No gate — autonomous |
| Assess Signal Validation criteria (Synthesis Mode) | No gate — autonomous |
| Recommend Build commitment | No gate — recommendation only |
| **Execute Build commitment (Orchestration Mode)** | **Founder approval — mandatory** |
| Update §3 inventory (milestone recording) | No gate — autonomous |
| Produce de-activation impact assessment | No gate — autonomous |
| **Execute de-activation (Orchestration Mode)** | **Founder approval — mandatory** |

### 10.2 Decision-Log Requirements

The following events generate mandatory Decision-Log entries:

| Event | Log entry required |
|---|---|
| Build commitment (any vertical) | Yes — Founder-authored |
| De-activation decision | Yes — Founder-authored |
| Criterion waiver (any criterion in §5) | Yes — Founder-authored with explicit waiver rationale |
| Capacity-Gated vertical reassessment outcome | Yes — Founder decision recorded |

Decision-Log entries committed to `07_Operations/Decision-Log/`
with naming convention `decision-[YYYY-MM-DD]-[vertical-name]-[event].md`.

### 10.3 Inventory Update Cadence

masterpod reviews and updates the §3 inventory:
- On every stage transition
- On every activation milestone
- On every de-activation decision
- In the monthly masterpod synthesis briefing (as a standing item)

The §3 inventory is the single source of truth for vertical state.
No other document supersedes it.

---

## §11 — CROSS-REFERENCES

| Document | Relationship |
|---|---|
| [[Strategy-Blueprint-v1.0]] | Parent blueprint — this document is a P0 child of §6 |
| [[masterpod-Scope-v1.0]] | Governing persona — Synthesis and Orchestration Mode throughout |
| [[Domain-Intelligence-Council-v1.0]] | HITL classification — masterpod RECOMMENDED, score 5 |
| [[Strategic-Initiative-Protocol-v1.0]] | P0 sibling — governs Build execution after activation decision |
| [[Research-and-Intelligence-Blueprint-v1.0]] | Reconnaissance intelligence governed by researchpod Domain 3 |
| [[Engineering-and-Technology-Blueprint-v1.0]] | Platform Fit Assessment (Criterion 1) and Phase Gate management |
| [[Finance-and-Capital-Operations-Blueprint-v1.0]] | Capital Efficiency model (Criterion 4) and Pre-Series A ceiling |
| [[Business-Sales-and-GTM-Blueprint-v1.0]] | Scale stage governed by salespod — handoff point from this framework |
| [[Fundraising-Strategy-Framework-v1.0]] | Capital ceiling constraints referenced in §7 |
| [[Canonical-Facts-v2026-05]] | Vertical inventory baseline and Pre-Series A ceiling source |
| `07_Operations/Decision-Log/` | Destination for all Build commitment and de-activation entries |
| `09_Archive/Verticals/` | Destination for de-activated vertical artefacts |

---

## §12 — VERSION CONTROL

### 12.1 Amendment Authority

**Founder only.** No other layer or persona holds amendment authority
over this Framework. Consistent with [[Strategy-Blueprint-v1.0]] §7.1.

### 12.2 Version Increment Triggers

| Increment | Trigger |
|---|---|
| **Minor (v1.x)** | §3 inventory update (stage transition, new vertical added). Criterion threshold adjustment. Capacity gate parameter change. New de-activation case study added. |
| **Major (v2.0+)** | Activation definition changes (e.g., from first revenue to first deployment). Fundamental restructure of the six activation stages. Criterion count change (addition or removal). Decision authority change. |

### 12.3 Changelog

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-05-25 | Initial framework authored. Establishes: activation definition (first revenue); six-stage activation path (Reconnaissance → Signal Validation → Build → Phase Gate → Activated → Scale); four activation criteria gates (Platform Fit, Commercial Anchor, Founder Capacity, Capital Efficiency) — all four required; Capacity Gate Protocol with Edu OS as current case; capital deployment logic with Pre-Series A ceiling integration; multi-tenant client considerations with exclusivity zero-tolerance policy; de-activation protocol with five criteria and MYLK Factory canonical case study; masterpod RECOMMENDED HITL compliance and Decision-Log requirements; §3 vertical inventory as of 2026-05-25 (Academy Active, Distributor OS Phase Gate, Edu OS Reconnaissance/Capacity-Gated, MYLK Factory De-activated). | Founder (Anand Ganesan) — co-authored with AI Chief Architect |
