---
title: Research & Intelligence Blueprint v1.0
type: function-blueprint
status: superseded
version: v1.0
canon_version: v1.0
last_updated: 2026-05-27
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - researchpod
  - masterpod
related:
  - "[[Vault-Master-Architecture-v1.2]]"
  - "[[Canonical-Facts-v2026-05]]"
  - "[[Quintuple-HR-Foundation-Blueprint-v1.2]]"
  - "[[Strategy-Blueprint-v1.0]]"
  - "[[I-equals-MC2]]"
  - "[[Autonomous-Enterprise]]"
  - "[[AG-Persona-Prompt-v2]]"
vault_path: Quintuple-KB/02_Functions/02_Research-and-Intelligence/Research-and-Intelligence-Blueprint-v1.0.md
tags: [function-blueprint, research, intelligence, researchpod, v1.0]
---

> **SUPERSEDED — 26 December 2026.** Replaced by [[Research-and-Intelligence-Blueprint-v2.0]]. Written for a company with two live acquisition tracks, a live Distributor OS tenant, an incoming researcher and a Series A narrative — none of which are current. The seven-domain architecture and the three output types survive in v2.0; the premises, capacity model and child gates do not. Kept for lineage only.

# Research & Intelligence Blueprint v1.0

> **The Research & Intelligence Function — researchpod as the Service-Layer Builder of Quintuple's Context Asset**
>
> v1.0 DRAFT · 2026-05-21 · The canonical reference for every intelligence activity at Quintuple Technology Private Limited. Locks the seven intelligence domains researchpod owns, the three-output architecture (Cadence Briefings, Standing Indexes, Initiative Packages), the Quintuple Five mapping for research authority, the operational framework that other personas use to commission and consume research, and the child document sequence required to transform Founder-only intelligence activity into a structured, scalable function.

---

## TABLE OF CONTENTS

1. [Foundational Premise](#1--foundational-premise)
2. [Operating Reality at Lock Date](#2--operating-reality-at-lock-date)
3. [Function Architecture](#3--function-architecture)
4. [Quintuple Five Mapping](#4--quintuple-five-mapping)
5. [Operational Framework](#5--operational-framework)
6. [Child Document Gates](#6--child-document-gates)
7. [Version Control & Amendment Protocol](#7--version-control--amendment-protocol)
8. [Appendices](#8--appendices)

---

## §1 — FOUNDATIONAL PREMISE

### 1.1 Why Intelligence is a Distinct Function

Strategy sets direction. Operations executes against direction. **Intelligence feeds direction.**

Every persona's decision quality is rate-limited by the intelligence available to it. masterpod cannot assess vertical activation without market and customer intelligence. legalpod cannot keep compliance current without regulatory monitoring. ctopod cannot make build-vs-buy calls without technical landscape awareness. salespod cannot qualify a lead without customer-profile depth. The quality of every output at Quintuple is downstream of the quality of intelligence it was reasoned against.

Intelligence cannot be embedded inside Strategy because doing so reduces it to strategic research only — legalpod, ctopod, salespod, cmopod, supportpod are left without intelligence support and each ends up building shadow intelligence inside its own function. Intelligence cannot be embedded inside Operations because operational priority always crowds out monitoring activity — what was scheduled as standing scan becomes "we'll get to it after this delivery." A research function that survives both pressures has to sit beside the other functions, not inside them.

Research & Intelligence is therefore a **dedicated function** at Quintuple — doctrine-led by the Founder, operated by dedicated headcount as the function scales, and accountable for the intelligence quality the entire company runs on.

### 1.2 The Service-Function Nature of researchpod

researchpod is a service function. Its purpose is to make every other persona more intelligent. It does not produce intelligence for its own sake, does not own decisions downstream of intelligence, and does not adjudicate disputes between consumers.

Three operating implications:

- **Outputs are routed.** Every researchpod output names its primary consumers explicitly. There is no "general circulation" research — vague routing produces vague utilisation.
- **Quality is measured downstream.** The metric for researchpod is not volume of briefings produced; it is the quality of decisions other personas make using its outputs. A well-cited brief that is never used is a defect.
- **researchpod does not own conclusions outside its remit.** It supplies the intelligence; masterpod (or the relevant function persona) supplies the call. researchpod surfacing a recommendation is permitted and encouraged — but the decision sits with the commissioner, not the researcher.

This is the operating discipline that prevents researchpod from drifting into shadow-strategy or shadow-operations.

### 1.3 The I = MC² Connection — researchpod as Primary Builder of C

Per [[I-equals-MC2]], `Intelligence = Models × Context²`. M is the constant. C is the variable that compounds.

[[Strategy-Blueprint-v1.0]] §1.3 establishes masterpod as the primary **amplifier** of the C layer for strategic reasoning. This Blueprint establishes researchpod as the primary **builder** of the C layer across the entire company.

The distinction is precise. masterpod uses what is in the vault to reason. researchpod is what populates the vault in a structured, sourced, dated, indexed form so that masterpod has more than the Founder's working memory to reason against. Without researchpod, C across the company is whatever the Founder happens to recall in any given session — brittle, resetting, and impossible to audit at Series A diligence. With researchpod, C is an institutional asset that grows on a committed cadence.

The compounding mechanism in [[I-equals-MC2]] applies directly: at Day 1, researchpod has minimal context committed; at Day 90, the seven Standing Indexes have meaningful depth; at Day 365, the corpus is large enough that any persona reasoning against it produces qualitatively different output than the same persona reasoning against the open internet. This is the curve researchpod exists to bend.

### 1.4 Domain-Led Organisation (Vault Master Architecture Principle 3)

researchpod is organised domain-led, not consumer-led. Intelligence lives **once** in its domain folder under `06_Research/`. Consumers retrieve directly from the domain or receive formatted outputs (Cadence Briefings, Initiative Packages). No duplication.

This is consistent with [[Vault-Master-Architecture-v1.2]] Principle 3 — *Linked, not duplicated*. The alternative considered and rejected:

| Organisation | Pattern | Why rejected |
|---|---|---|
| Consumer-led | Intelligence stored within each consumer function's folder (e.g., competitive intelligence inside `02_Functions/06_Business-Sales-and-GTM/`) | Same intelligence asset duplicated across consumers. Versions drift. Source-of-truth question becomes unanswerable. Updates fragment. |
| **Domain-led (this Blueprint)** | Intelligence stored once in `06_Research/<domain>/`. Consumers link to it. Cadence Briefings deliver formatted outputs at scheduled times. | One source of truth per domain. Updates flow to all consumers via link. Maintenance discipline is auditable. |

Domain-led organisation is the structural precondition for Standing Indexes (§1.5) to function.

### 1.5 Standing Indexes as the Compounding Mechanism

A briefing is a snapshot. A **Standing Index is a compounding asset.**

A briefing answers "what changed this week" and is then filed. Its half-life as a useful artefact is days. A Standing Index is a living document that accumulates intelligence within a domain over time — what is true now, when it became true, what changed it, and which sources support each claim. It is updated on a committed cadence rather than on demand. It is the canonical intelligence reference for its domain.

Standing Indexes are the structural difference between a research function and an ad-hoc analyst. An analyst produces briefings. A function produces Standing Indexes **and** briefings, where the briefings document changes against the Indexes.

Maintenance discipline is therefore not optional. If a Standing Index misses its declared cadence, the vault's signal quality degrades — consumers reading the Index get stale state without knowing they are reading stale state. Missed maintenance is flagged in the next weekly briefing and treated as a function defect rather than a minor slip. Three consecutive missed cadences trigger a function review.

This is the mechanism by which researchpod's contribution to C compounds rather than resets. Without it, researchpod is an analyst with a job title. With it, researchpod is a function that produces an asset.

---

## §2 — OPERATING REALITY AT LOCK DATE

State of Quintuple's Research & Intelligence function at the moment this Blueprint locks (2026-05-21). All figures and milestone references are drawn from [[Canonical-Facts-v2026-05]]. Where a figure is not yet established, the placeholder 🟡 TBC is used. Nothing in this Blueprint fabricates values.

### 2.1 The Founder-Only State

The Research & Intelligence function at lock date is structurally identical to the Strategy function at the same date — Founder-only, head-held, externalisation gap wide.

- No researchpod hire on staff
- No structured cadences (no weekly / monthly / quarterly briefings committed to vault)
- No Standing Indexes authored
- No commissioning protocol in operation across personas
- No briefing template, no quality-standard document, no maintenance schedule

researchpod at lock date equals the Founder personally executing intelligence work as needed, in real-time, undocumented. This Blueprint begins the conversion of that activity into a function.

### 2.2 Two Active Customer Acquisition Tracks

Quintuple is currently running two parallel customer acquisition tracks. The intelligence demand from both is operational, not future-state.

| Track | State | Intelligence demand |
|---|---|---|
| **MindFleet Academy** (colleges as high-ticket customers) | Active — sales outreach imminent | College profiling, state-level education landscape, institutional decision-maker mapping, accreditation cycle awareness, CSR-sponsorship channel intelligence |
| **Distributor OS** (parallel sales track) | Active — pipeline forming | Distributor profiling, distribution-sector intelligence, regional market intelligence, regulatory adjacency |

**Best-case first customer in either track: first week of June 2026** (per current operating posture). This places the Academy acquisition intelligence in the most operationally urgent slot of the Research function as of lock date — second only to any researchpod-Scope-v1.0 work required before the Edu OS Researcher is operationalised.

### 2.3 Zero Confirmed Customers — Operational Intelligence Demand

Per [[Canonical-Facts-v2026-05]] §7, Quintuple has **one active tenant** (MYLK Factory) on Distributor OS — a proof tenant in the existing vertical, not a commercially closed paying customer in either of the new acquisition pipelines. Zero confirmed customers in the Academy track. Zero confirmed customers in the new Distributor OS sales pipeline.

This is the structural fact that makes Customer Intelligence (Domain 4) and Edu-OS Reconnaissance (Domain 5) the two most operationally urgent domains at lock date. Research is not preparing for a future sales motion — it is supporting an active one. The Academy College-Customer-Intelligence-Index (P0, §6) is gated to "before Academy sales outreach begins" precisely because outreach is imminent.

### 2.4 Incoming Hire: Edu OS Researcher (Expanded Scope)

The first researchpod operative is incoming as an Edu OS Researcher with expanded scope. The role is expanded beyond the original Academy-Researcher concept in [Edu-OS-Reconnaissance-Methodology](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/_system/Edu-OS-Reconnaissance-Methodology.md) in two ways:

- **Scope extends beyond Academy delivery observation** to active Academy customer-acquisition intelligence (college profiling, decision-maker mapping, state-level landscape).
- **The role is the operational entry point of the researchpod function** — day-to-day operator across Domains 4 (Customer Intelligence — Academy slice) and 5 (Edu-OS Reconnaissance), with progressive ownership of Standing Index maintenance as the function matures.

The operational separation discipline established in [Edu-OS-Reconnaissance-Methodology](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/_system/Edu-OS-Reconnaissance-Methodology.md) §The separation discipline is preserved: the Researcher is not a trainer, not a facilitator, not a SPOC, not part of Academy delivery. That separation is non-negotiable and applies inside the new researchpod function the same way it applied inside the Academy reconnaissance function.

The Founder retains **canonical research authority** — doctrine, domain scope, output quality standards, and final sign-off on Standing Index content remain L1. The Researcher executes operationally, escalates exception-state, and matures into broader researchpod ownership over a 12–18 month horizon (per §4.3).

### 2.5 Existing Vault Artefacts

The Research function at lock date has exactly one canonical artefact in the vault:

- [Edu-OS-Reconnaissance-Methodology](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/_system/Edu-OS-Reconnaissance-Methodology.md) — locked v1.0 (May 2026); currently in `03_Verticals/02_Academy/12_Programmes/01_AI-Governance-Programme/_system/`; **pending migration** to `06_Research/05_Edu-OS-Reconnaissance/` under canonical researchpod ownership. The methodology is operational regardless of current physical location; migration is a §6 P0 housekeeping item.

What does **not** yet exist:

- No Standing Indexes (Domain 1 through Domain 7 — all 🟡 Not yet authored, per Appendix B)
- No briefing cadence committed to vault
- No briefing template (Research-Briefing-Template-v1.0 — P0 child)
- No commissioning protocol document (Research-Cadence-and-Outputs-v1.0 — P0 child)
- No researchpod scope document (researchpod-Scope-v1.0 — P0 child)
- No domain-6 handoff protocol with ctopod
- No domain-7 input protocol with pmopod

### 2.6 What This Blueprint Addresses

This Blueprint does five things at lock date:

1. **Names** the seven intelligence domains researchpod owns (§3A) with explicit ownership boundaries against ctopod (Domain 6) and pmopod (Domain 7).
2. **Locks** the three-output architecture (§3B) — Cadence Briefings, Standing Indexes, Initiative Packages — and asserts that all three are formal commitments of the function, not optional formats.
3. **Codifies** the commissioning protocol (§5.1) so other personas can route requests cleanly under Model B with priority tiers, weekly capacity declaration, and Founder override.
4. **Sets** the Standing Index maintenance discipline (§5.2) so intelligence compounds rather than resets — the structural mechanism by which researchpod's C contribution grows.
5. **Sequences** the child documents (§6) at P0 / P1 / P2 priorities tied to operational triggers — the most urgent being Academy customer intelligence, gated to before sales outreach begins.

This Blueprint does **not** author the child documents themselves. Each child is authored separately, gates against this Blueprint, and references it as parent.

### 2.7 Capital Figures Source Discipline

All capital, revenue, valuation, and headcount figures in this Blueprint and every child document reference [[Canonical-Facts-v2026-05]] only. Gaps are marked 🟡 TBC. Where strategic capital context is required for an Initiative Package (e.g., investor intelligence research feeding Domain 7 of [[Strategy-Blueprint-v1.0]]), the canonical facts document is the source — not the persona prompt and not researchpod's own working memory.

---

## §3 — FUNCTION ARCHITECTURE

### §3A — The Seven Intelligence Domains

researchpod owns exactly seven intelligence domains, organised domain-led. Intelligence lives in its domain folder under `06_Research/`; consumers retrieve directly or receive formatted outputs. No duplication.

For each domain below: scope, what is explicitly out of scope, primary consumers, current state at lock date, and child document gate.

---

**DOMAIN 1 — Market Intelligence**

*Vault folder:* `06_Research/01_Market-Intelligence/`

**Scope.** The AI infrastructure landscape in which Quintuple is building and selling. Governance-First AI competitors. Indian AI ecosystem developments. Global AI trends with India-market relevance. Tracks what is happening in the market Quintuple defends category position in.

**Out of scope.** Pricing intelligence (sits with [[salespod]] / [[cfopod]]). Internal product positioning (sits with [[masterpod]] Domain 3 per [[Strategy-Blueprint-v1.0]]).

**Primary consumers.** [[masterpod]] (primary — competitive posture and category-creation inputs per [[Strategy-Blueprint-v1.0]] Domains 3, 4, 5), [[cmopod]] (competitive positioning narrative), [[salespod]] (objection handling and differentiation).

**Current state at lock date.** Ad hoc scanning by Founder. No structured index. No briefing cadence. Reset on every session.

**Standing Index gate:** Market-Intelligence-Index-v1.0.md
**Initiative Package trigger:** any masterpod-commissioned competitive or market analysis.

---

**DOMAIN 2 — Regulatory Monitoring**

*Vault folder:* `06_Research/02_Regulatory-Monitoring/`

**Scope.** India AI governance (Digital India Act, DPDP Act, AI policy developments from MeitY and adjacent bodies). Sectoral regulations per vertical Quintuple operates or plans (Education, Distribution, Pharma, NBFC/Collections, Healthcare). Global AI regulations with India-applicability (EU AI Act extraterritorial provisions, US export controls on model weights, etc.).

**Out of scope.** Legal opinion on Quintuple's specific compliance posture (sits with [[legalpod]]). Internal compliance operations (sits with legalpod / chropod on POSH and statutory employment).

**Primary consumers.** [[legalpod]] (primary — compliance inputs), [[masterpod]] (regulatory risk to strategy and vertical activation), [[cfopod]] (regulatory risk to capital position and Series A diligence).

**Current state at lock date.** Founder-monitored informally. DPDP Act developments have immediate implications for the Governance-First positioning and the Series A narrative — this is why the India AI Governance Index is the most urgent regulatory Standing Index.

**Standing Index gate:** India-AI-Governance-Index-v1.0.md (most urgent regulatory Index).
**Maintenance cadence:** monthly minimum.

---

**DOMAIN 3 — Vertical Intelligence**

*Vault folder:* `06_Research/03_Vertical-Intelligence/`

**Scope.** Deep intelligence per vertical Quintuple operates or plans to activate, per [[Canonical-Facts-v2026-05]] §7:

| Vertical | State | Vertical Intelligence priority |
|---|---|---|
| Distribution | Live (Distributor OS, Tenant 1: MYLK Factory) | Active — first Vertical Intelligence Index to author |
| Education | Active (Academy track) | Active — overlaps Domain 5 (Edu-OS Reconnaissance) |
| Pharma | Planned (folder reserved) | Triggered on vertical activation decision |
| Collections (NBFC) | Planned (folder reserved) | Triggered on vertical activation decision |
| Logistics | Planned (folder reserved) | Triggered on vertical activation decision |
| Clinic / Healthcare | Planned (folder reserved) | Triggered on vertical activation decision |

**Out of scope.** Vertical operational delivery (sits with the relevant Vertical Architect at L2). Vertical-specific product engineering (sits with [[ctopod]]).

**Primary consumers.** [[masterpod]] (vertical activation assessment per [[Strategy-Blueprint-v1.0]] Domain 2 — researchpod's vertical intelligence is a named input to the vertical activation gate), [[ctopod]] (technical landscape per vertical), [[salespod]] (vertical-specific sales intelligence and customer profiling).

**Current state at lock date.** No Vertical Intelligence Indexes authored. Distribution intelligence held informally; Education intelligence partly captured in [Edu-OS-Reconnaissance-Methodology](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/_system/Edu-OS-Reconnaissance-Methodology.md).

**Standing Index gate:** one Vertical-Intelligence-Index per active or planned vertical.
**Trigger:** authored at each vertical activation decision (Distribution Index gated to Distributor OS first commercial customer per §6).

---

**DOMAIN 4 — Customer Intelligence**

*Vault folder:* `06_Research/04_Customer-Intelligence/`

**Scope.** Two distinct modes.

| Mode | Scope | Active at lock date? |
|---|---|---|
| **Pre-acquisition** | Potential customer profiling. College profiles for Academy track; distributor profiles for Distributor OS track. Decision-maker mapping. Institutional fit assessment. Feeds [[salespod]] with researched, qualified leads. | ✅ Active — Academy track is operationally urgent |
| **Post-acquisition** | Intelligence on acquired clients once onboarded. Usage patterns, expansion signals, churn-risk signals. | ⏸ Inactive (zero confirmed customers in new pipelines at lock date) |

**Out of scope.** Sales execution (sits with [[salespod]]). Customer support intelligence on acquired clients (sits with [[supportpod]] once that function is staffed; researchpod feeds supportpod with profile depth at handover).

**Primary consumers.** [[salespod]] (primary — lead qualification and pipeline depth), [[masterpod]] (customer landscape for strategic decisions, including vertical activation per Domain 2 of [[Strategy-Blueprint-v1.0]]).

**Current state at lock date.** Pre-acquisition mode only. Zero confirmed customers. Academy college profiling is the immediate operational priority.

**P0 child document:** College-Customer-Intelligence-Index-v1.0.md
**Trigger:** before Academy sales outreach begins (imminent).
**P1 child document:** Distributor-Customer-Intelligence-Index-v1.0.md

---

**DOMAIN 5 — Edu-OS Reconnaissance**

*Vault folder:* `06_Research/05_Edu-OS-Reconnaissance/`

**Scope.** State-level education landscape in India. Government education-OS opportunities. Institutional decision-maker mapping for college acquisition. Academy track intelligence in the field. The reconnaissance discipline is already locked in [Edu-OS-Reconnaissance-Methodology](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/_system/Edu-OS-Reconnaissance-Methodology.md) — this domain is the structural home for its continuing execution.

This domain and Domain 4 (Customer Intelligence — college profiling) are the two most operationally urgent domains at lock date given the Academy sales priority described in §2.2.

**Out of scope.** Academy delivery operations (sits with chropod / Director — Education & People per [[Quintuple-HR-Foundation-Blueprint-v1.2]] §6). Academy curriculum (sits with the chropod Academy track).

**Primary consumers.** [[salespod]] (Academy track), [[masterpod]] (category and government partnership assessment, plus Edu OS as a Phase 2 vertical activation candidate), [[chropod]] (Academy staffing implications surfaced from state-level intelligence).

**Incoming hire focus.** The incoming Edu OS Researcher is the day-to-day operator of this domain from day one.

**Standing Index gate:** State-Level-Education-Intelligence-Index-v1.0.md
**Maintenance cadence:** monthly.

---

**DOMAIN 6 — Academic & Technical Research**

*Vault folder:* `06_Research/06_Academic-and-Technical-Research/`

**Scope.** LLM architecture developments. Multi-agent systems. Knowledge graph approaches. Local-inference and on-device-LLM advances. Vector database and retrieval-augmentation developments. Tracks the technology Quintuple builds with and on top of.

**Ownership boundary — researchpod and [[ctopod]]:**

| Activity | Owner |
|---|---|
| Continuous scan of the technical landscape | **researchpod** |
| Structured summary of what shifted and why | **researchpod** |
| Flag-level assessment (Awareness / Assess / Act) | **researchpod** |
| Technical applicability assessment | **ctopod** |
| Build-vs-buy decision | ctopod |
| Architectural action or deferral | ctopod |

researchpod does **not** assess technical applicability — it flags. ctopod does **not** monitor the landscape continuously — researchpod does. This boundary prevents both functions from drifting into each other's remit, which is the failure mode when technology research is unowned.

**Primary consumers.** [[ctopod]] (primary — action assessment), [[masterpod]] (technology risk and opportunity signals).

**Handoff protocol.** researchpod produces a structured summary with a flag level. ctopod reads and responds with action or deferral within 48 hours (per §5.6). Protocol detailed in the P2 child document.

**P2 child document:** Academic-Technical-Research-Protocol-v1.0.md

---

**DOMAIN 7 — Organisational Learning**

*Vault folder:* `06_Research/07_Organisational-Learning/`

**Scope.** Pattern synthesis across Quintuple's internal operational history. Failure modes, near-misses, decisions that worked, decisions that didn't, cross-function dependencies that broke and how they were repaired. The institutional learning layer of the company.

**Ownership boundary — researchpod and [[pmopod]]:**

| Activity | Owner |
|---|---|
| Produce post-mortems | **pmopod** |
| Produce sprint retrospectives | **pmopod** |
| Produce milestone retrospectives | **pmopod** |
| Store retrospective artefacts | pmopod (in `07_Operations/Retrospectives/`) |
| Read pmopod artefacts and synthesise patterns | **researchpod** |
| Maintain the Organisational Pattern Library | **researchpod** |
| Surface patterns with strategic implications | **researchpod → [[masterpod]]** |

researchpod does **not** produce post-mortems or retrospectives — those are pmopod's artefacts. researchpod **reads** them, identifies cross-function patterns, and maintains the Pattern Library as a Standing Index.

**Current state at lock date.** No retrospectives exist yet (no sprint cycles completed). This domain is listed in architecture as active, but activates operationally from the first pmopod retrospective cycle.

**Primary consumers.** [[masterpod]] (institutional learning for strategic decisions), [[pmopod]] (operational pattern recognition feeding back into retro practice).

**Standing Index gate:** Organisational-Pattern-Library-v1.0.md
**Trigger:** after first pmopod retrospective cycle.
**P2 child document:** Organisational-Learning-Synthesis-Protocol-v1.0.md

---

### §3B — Output Architecture

researchpod produces exactly three output types. All three are **formal commitments** of the research function — not optional formats, not house styles. A research function that does not produce all three is incomplete by design.

---

**OUTPUT TYPE 1 — CADENCE BRIEFINGS**

Scheduled intelligence packages produced on a fixed calendar regardless of other demands. The cadence is the commitment; missing it is a function defect (per §1.5).

| Cadence | Content | Primary route |
|---|---|---|
| **Weekly** (every Monday or first working day) | Market signals scan — new competitive moves, regulatory developments, customer intelligence updates, ctopod handoff status (Domain 6), Standing Index maintenance status | [[masterpod]] |
| **Monthly** (last working day of month) | Cross-domain synthesis — what changed across all seven domains; Standing Index update status; flag-level summary of Academic & Technical signals; Founder briefing | [[masterpod]] |
| **Quarterly** (end of Q2 2026 first instance) | Strategic intelligence review — trend lines, pattern shifts, domain health assessment, capital-context intelligence | [[masterpod]] + [[cfopod]] (Series A context) |

**Format.** Structured per the Research-Briefing-Template (P0 child document — see §6), stored under `08_Templates/Research-Briefing-Template-v1.0.md`. Facts separated from hypotheses. Sources cited and dated. Recommendation explicit where warranted. Confidence level declared per §5.4.

**Event-triggered briefings.** Beyond the routine cadences, researchpod produces event-triggered briefings when a signal warrants immediate Founder attention without waiting for the next weekly cycle. Trigger criteria are defined in Research-Cadence-and-Outputs-v1.0 (P0 child).

---

**OUTPUT TYPE 2 — STANDING INDEXES**

Living documents that accumulate intelligence within a domain over time. A Standing Index is **not** a report that gets filed — it is a document that gets updated on a committed cadence and treated as the canonical reference for its domain.

This is the primary mechanism by which researchpod's contribution to the C layer compounds (per §1.5). Briefings are snapshots. Standing Indexes are the compounding asset.

**Maintenance is a commitment.** Each Standing Index has a declared cadence (Appendix B). If a Standing Index misses its maintenance cadence:

- The miss is flagged in the next weekly briefing.
- Two consecutive misses trigger an explicit Founder notification.
- Three consecutive misses trigger a function review under §7 — the function itself is failing, not just a deliverable.

Unmaintained indexes degrade the vault's signal quality because consumers read them assuming current state without knowing the state is stale. This is the failure mode researchpod exists to prevent.

**Standing Index Registry:** Appendix B of this Blueprint. The full registry with cadences and current state at lock date is maintained as the P0 child document Standing-Index-Registry-v1.0.md.

---

**OUTPUT TYPE 3 — INITIATIVE PACKAGES**

On-demand research produced for a specific initiative commissioned via the §5.1 Commissioning Protocol.

**Format.** Targeted intelligence package that answers a specific question. Facts separated from hypotheses (every claim labelled). Sources cited and dated. Recommendation explicit where one is warranted. Confidence level declared per §5.4. Length calibrated to urgency and to what the content justifies — not padded, not truncated.

**Quality gate.** If an Initiative Package does not separate facts from hypotheses or does not cite sources, the commissioning persona returns it for revision **before acting on it**. Acting on unsourced intelligence is a defect at both the producer and the consumer.

**Routing.** Initiative Packages are routed only to the commissioning persona. They are not broadcast. The commissioner decides whether to circulate further.

---

## §4 — QUINTUPLE FIVE MAPPING

Per [[Quintuple-HR-Foundation-Blueprint-v1.2]] §4, every role at Quintuple sits at exactly one layer of the Quintuple Five (Founders → Architects → Builders → Practitioners → Scholars). The Research & Intelligence function maps to those layers as follows.

### 4.1 Layer-by-Layer Research Role

| Layer | Research Role | Authority |
|---|---|---|
| **L1 Founders** | Retain canonical research authority. All research doctrine, domain scope decisions, output quality standards, and Standing Index sign-off are L1. Day-to-day researchpod operator until first hire activates. | Sole authority on research doctrine, domain creation / closure, and quality standards. |
| **L2 Architects** | Future **Research Architect** — first hire arrives as Edu OS Researcher with expanded scope (per §2.4); pathway to L2 Research Architect over 12–18 months as function matures. Owns domain operations and output quality post-elevation. Hiring authority at L4 / L5 with Founder budget approval. | Domain operations. Standing Index maintenance accountability. Briefing cadence delivery. |
| **L3 Builders** | Future Research Leads per domain (when scale justifies — e.g., a dedicated Regulatory Research Lead once Domain 2 volume exceeds single-operator capacity). Not present at lock date. | Domain-level execution within Research Architect's strategy. |
| **L4 Practitioners** | Deep domain intelligence specialists (e.g., a regulatory specialist with sectoral depth in NBFC or Pharma once those verticals activate). Not present at lock date. | Domain mastery. Mentors L5 researchers. No people-management line. |
| **L5 Scholars** | Research interns and junior analysts (per [[Quintuple-HR-Foundation-Blueprint-v1.2]] §4.3 L5 sub-structure — L5.1 probation, L5.2 confirmed). Not present at lock date. | Supervised execution. Standing Index maintenance under L3 / L4 supervision. |

### 4.2 Consumption vs Contribution by Layer

A subtle but operationally important distinction: every layer consumes research outputs, but only L1 and L2 contribute to research doctrine.

| Layer | Consumes research outputs? | Contributes to research doctrine? |
|---|---|---|
| L1 | ✅ Yes — primary consumer via masterpod briefings | ✅ Yes — sole doctrine authority |
| L2 | ✅ Yes — Research Architect (own function); other L2 Architects consume per their function's needs | ✅ Yes (Research Architect only; other L2 Architects consume but do not set research doctrine) |
| L3 | ✅ Yes — within function scope | ❌ No — consumes research direction; escalates feedback to L2 |
| L4 | ✅ Yes — as IC operating context | ❌ No |
| L5 | ✅ Yes — as orientation and learning context | ❌ No |

L3, L4, L5 are consumers of research direction — they do not contribute to research doctrine. Their feedback (e.g., "the College-Customer-Intelligence-Index would be more useful if it captured procurement cycle data") routes upward via their L2 to the Research Architect, who decides whether to amend the Index structure.

### 4.3 Incoming Edu OS Researcher — L3 Entry → L2 Trajectory

The incoming Edu OS Researcher enters at **L3 Builder** (domain operator), not at L2. The mapping reflects [[Quintuple-HR-Foundation-Blueprint-v1.2]] §4.4 promotion gates — L2 elevation requires "vertical/function P&L readiness; demonstrated strategic ownership; Board-confirmed nomination by Founders." The Researcher does not start with research function P&L responsibility; they start as the operator of Domains 4 (Academy slice) and 5.

Trajectory:

- **Months 0–6** — L3 Builder. Operates Domain 5 (Edu-OS Reconnaissance) and Academy slice of Domain 4 (Customer Intelligence). Authors first Standing Indexes under Founder direction.
- **Months 6–12** — L3 Builder with expanded scope. Picks up Domain 1 (Market Intelligence) operational rhythm. Operates the weekly briefing cadence.
- **Months 12–18** — Path to L2 Research Architect — gated to demonstrated cross-domain ownership, Standing Index maintenance track record, briefing cadence reliability, and Founder nomination per HR Blueprint §4.4.

If a second researcher is hired before L2 elevation, the second hire enters at L5.1 or L5.2 depending on experience, and the Edu OS Researcher continues as L3 with mentorship responsibility — not yet L2.

---

## §5 — OPERATIONAL FRAMEWORK

This section codifies the protocols by which the Research & Intelligence function operates day-to-day. Each protocol is a hard rule, not a guideline.

### 5.1 Commissioning Protocol

**Model B with priority tiers + weekly capacity declaration + Founder override.**

This is the protocol other personas use to commission research from researchpod. It exists to prevent the two failure modes that destroy service functions: (a) every commission treated as urgent (queue collapses), or (b) commissioner-by-commissioner negotiation (researchpod's time absorbed in triage rather than research).

**Priority tiers:**

| Tier | Commissioners | Response window |
|---|---|---|
| **Tier 1** | Founder, [[masterpod]] | Immediate |
| **Tier 2** | [[cfopod]], [[legalpod]], [[ctopod]] | Within 48 hours |
| **Tier 3** | [[salespod]], [[cmopod]], [[pmopod]], [[supportpod]], [[designpod]] | Queued to next capacity window |

Rationale: Tier 1 is strategic and capital-bearing — delay imposes systemic cost. Tier 2 covers compliance, capital ops, and engineering risk — 48-hour window balances urgency with researcher protection. Tier 3 covers function-execution intelligence that materially benefits from research depth but rarely fails on day-of timing.

**Weekly capacity declaration.** researchpod publishes its delivery commitment at the start of each week — what is in flight, what is committed for the current week, what is queued. New Tier 2 / Tier 3 commissions queue to the next week unless Tier 1 overrides.

**Founder override.** Supersedes all tier logic. Founder reprioritisation is immediate. The override is logged in the Decision-Log so the displacement is auditable — if Tier 2 / Tier 3 work is consistently displaced, the function's capacity is structurally undersized and a hiring decision is triggered.

**Protocol document:** Research-Cadence-and-Outputs-v1.0.md (P0 child).

### 5.2 Standing Index Maintenance Schedule

Each Standing Index has a declared maintenance cadence. Minimum cadences by domain at lock date:

| Standing Index | Domain | Minimum cadence |
|---|---|---|
| Market-Intelligence-Index | Domain 1 | Monthly |
| India-AI-Governance-Index | Domain 2 | Monthly |
| Vertical-Intelligence-Index (per active vertical) | Domain 3 | Quarterly (monthly when vertical is in active sales motion) |
| College-Customer-Intelligence-Index | Domain 4 | **Weekly during active Academy sales cycle** |
| Distributor-Customer-Intelligence-Index | Domain 4 | Biweekly during active Distributor OS sales |
| State-Level-Education-Intelligence-Index | Domain 5 | Monthly |
| Organisational-Pattern-Library | Domain 7 | After each pmopod retrospective cycle |

Missed maintenance is flagged in the next weekly briefing per §3B Output Type 2 and §1.5. Three consecutive missed cadences trigger a function review under §7.

The cadences above are floors. Active operational urgency raises them — for example, College-Customer-Intelligence-Index moves from monthly to weekly during active Academy sales outreach because the Standing Index is being actively consumed by salespod and stale data costs real pipeline.

### 5.3 Cadence Briefing Calendar

| Briefing | Schedule |
|---|---|
| Weekly | Every Monday (or first working day of week) — covers prior week's signals |
| Monthly | Last working day of each month |
| Quarterly | End of Q2 (June 2026 — first instance), Q3, Q4, Q1 2027 |
| Event-triggered | Ad hoc — triggers defined in Research-Cadence-and-Outputs-v1.0 |

Briefings are committed to `06_Research/_Briefings/` with date-stamped filenames per [[Vault-Master-Architecture-v1.2]] naming conventions.

### 5.4 Output Quality Standards

Every researchpod output — briefing, Standing Index update, or Initiative Package — must satisfy all five:

1. **Facts separated from hypotheses explicitly** (every claim labelled).
2. **Cite and date every source.** Unsourced assertions are invalid.
3. **Declare confidence level** — High / Medium / Low — on every non-trivial claim.
4. **State a recommendation explicitly** where one is warranted, including the alternative considered.
5. **Length calibrated to what the content justifies.** Not padded. Not truncated.

Vague intelligence is returned for sharpening by the commissioning persona. Unsourced assertions are invalid by construction — the rule applies at the producer (researchpod must source) and at the consumer (consumers must refuse to act on unsourced claims).

### 5.5 researchpod → masterpod Feed Protocol

Per [[Strategy-Blueprint-v1.0]] §5.4. Not restated here. Reference only.

### 5.6 Domain 6 Handoff Protocol (Technical Research → [[ctopod]])

researchpod produces, for every Domain 6 signal:

- Structured summary of the development
- Flag level — one of:
  - **Awareness** — no action required; logged for context
  - **Assess** — ctopod technical review requested
  - **Act** — material implication; ctopod action recommended
- Recommended action when flag is Assess or Act
- Source citations and dating per §5.4

ctopod receives the handoff and responds within 48 hours with action decision or deferral (with reasoning). If ctopod does not respond within 48 hours, researchpod escalates to masterpod in the next weekly briefing. Repeated non-response is flagged as a cross-function defect.

Protocol detailed in Academic-Technical-Research-Protocol-v1.0.md (P2 child).

### 5.7 Domain 7 Input Protocol (Organisational Learning ← [[pmopod]])

pmopod commits retrospective artefacts (post-mortems, sprint retros, milestone retros) to `07_Operations/Retrospectives/` per [[Vault-Master-Architecture-v1.2]] structure.

researchpod reads on a monthly synthesis cycle. The Organisational Pattern Library is updated monthly (or after each major retrospective, whichever is first). Patterns with strategic implications are surfaced to masterpod in the monthly briefing per §5.5 and §3B.

Protocol detailed in Organisational-Learning-Synthesis-Protocol-v1.0.md (P2 child).

---

## §6 — CHILD DOCUMENT GATES

The child documents below close the externalisation gap identified in §2.1 and §2.5. Each is gated against a trigger — operational, not calendar-only. P0 / P1 / P2 priorities indicate the latest acceptable authoring window.

| Priority | Document | Trigger | Owner | Vault Path |
|---|---|---|---|---|
| **P0 — within 30 days** | | | | |
| P0 | [[researchpod-Scope-v1.0]] | Before researchpod operative starts | Founder + researchpod | `04_Personas/02_researchpod/` |
| P0 | [[Research-Cadence-and-Outputs-v1.0]] | Before first intelligence cycle begins | Founder + researchpod | `02_Functions/02_Research-and-Intelligence/` | ✅ AUTHORED 2026-05-26 |
| P0 | [[Standing-Index-Registry-v1.0]] | Before first Standing Index is authored | Founder + researchpod | `02_Functions/02_Research-and-Intelligence/` | ✅ AUTHORED 2026-05-26 |
| P0 | [[Research-Briefing-Template-v1.0]] | Before first Cadence Briefing produced | Founder + researchpod | `08_Templates/` | ✅ AUTHORED 2026-05-26 |
| P0 | [[College-Customer-Intelligence-Index-v1.0]] | Before Academy sales outreach begins (imminent) | Founder + researchpod | `06_Research/04_Customer-Intelligence/` | ✅ AUTHORED 2026-05-26 |
| **P1 — within 60–90 days** | | | | |
| P1 | [[Distributor-Customer-Intelligence-Index-v1.0]] | Before Distributor OS sales pipeline formalises | Founder + researchpod | `06_Research/04_Customer-Intelligence/` |
| P1 | [[Competitive-Intelligence-Protocol-v1.0]] | Once researchpod operative is in seat (cross-referenced as P1 in [[Strategy-Blueprint-v1.0]] §6) | Founder + researchpod + masterpod | `02_Functions/02_Research-and-Intelligence/` |
| P1 | [[State-Level-Education-Intelligence-Index-v1.0]] | First month of Edu OS Researcher in seat | Founder + researchpod | `06_Research/05_Edu-OS-Reconnaissance/` |
| P1 | [[Vertical-Intelligence-Index-Distribution-v1.0]] | Distributor OS first commercial customer confirmed | Founder + researchpod | `06_Research/03_Vertical-Intelligence/` |
| **P2 — within 6 months** | | | | |
| P2 | [[Academic-Technical-Research-Protocol-v1.0]] | Before first ctopod technical handoff | Founder + researchpod + ctopod | `02_Functions/02_Research-and-Intelligence/` |
| P2 | [[Organisational-Learning-Synthesis-Protocol-v1.0]] | After first pmopod retrospective cycle | Founder + researchpod + pmopod | `02_Functions/02_Research-and-Intelligence/` |
| P2 | [[Organisational-Pattern-Library-v1.0]] | After first synthesis cycle | Founder + researchpod | `06_Research/07_Organisational-Learning/` |

Each child document gates against this Blueprint as parent. When a child conflicts with this Blueprint, this Blueprint wins. Children are updated to align.

---

## §7 — VERSION CONTROL & AMENDMENT PROTOCOL

### 7.1 Amendment Authority

**Founder only.** No other layer or persona holds amendment authority over this Blueprint, consistent with [[Quintuple-HR-Foundation-Blueprint-v1.2]] §22.3 and [[Strategy-Blueprint-v1.0]] §7.1.

The future Research Architect (L2) holds operational authority over the function — Standing Index maintenance, briefing cadence delivery, commissioning queue — but cannot amend the function's doctrine. Doctrine sits at L1.

### 7.2 Version Increment Triggers

| Increment | Trigger |
|---|---|
| **Minor (v1.x)** | New domain added or a domain split (e.g., Regulatory Monitoring splits into India / Global). Standing Index Registry update. Cadence adjustment. Quality standard refinement. New child document referenced in §6. Commissioning tier roster updated (e.g., supportpod entering Tier 2 after CX function staffs up). |
| **Major (v2.0+)** | Domain model materially changed (e.g., seven domains becomes nine). Output architecture restructured (e.g., Initiative Packages split into typed variants). researchpod operative model changed (e.g., single-operator model becomes multi-researcher with formal sub-function teams). Scope boundary with ctopod (Domain 6) or pmopod (Domain 7) revised. |

### 7.3 Archive Discipline

Superseded versions move to `09_Archive/Superseded-Versions/` per [[Quintuple-HR-Foundation-Blueprint-v1.2]] §22 convention. **Never deleted.** Audit trail is non-negotiable for Series A and beyond.

Every superseded version retains its full content, frontmatter, and Decision-Log links. The supersession metadata adds the reason for amendment and the version that replaced it.

### 7.4 Review Trigger

This Blueprint is reviewed:

- **Annually** during the Q1 strategic-planning session (per [[Strategy-Blueprint-v1.0]] §5.5)
- **When the first Research Architect L2 elevation activates** — to confirm the function's operating model under multi-person staffing
- **When active vertical count exceeds three** — to confirm Domain 3 (Vertical Intelligence) operating capacity
- **On major strategic shift** — Series A close, new domain creation, ctopod or pmopod boundary revision

The default outcome of a review is "reconfirmed" with the review date logged. Amendments require the Founder to invoke them explicitly.

---

## §8 — APPENDICES

### Appendix A — researchpod KB Routing Specification

researchpod's read and write access map across the Quintuple-KB vault.

**Primary folders (standing access — read/write where applicable):**

- `06_Research/*` — own function; authoritative read-write
- `02_Functions/02_Research-and-Intelligence/*` — own blueprint and child documents (read-write)
- `01_Canonical/*` — universal context for all personas (read)

**Secondary folders (as-needed read access):**

- `03_Verticals/*` — vertical-specific intelligence when producing Vertical Intelligence outputs (Domain 3) or Edu-OS Reconnaissance (Domain 5)
- `02_Functions/01_Strategy-and-Capital/*` — strategy context for Initiative Packages commissioned by [[masterpod]]
- `07_Operations/Retrospectives/*` — Domain 7 (Organisational Learning) input from [[pmopod]]
- `07_Operations/Decision-Log/*` — strategic decision history for context-building on Initiative Packages
- All other `02_Functions/` subfolders — as needed per commission domain (e.g., legal context when commissioned by [[legalpod]])

**Restricted folders (no access by default):**

- `05_People/Founders/AG/Biology/*` — Closed IP, Founder-only
- `05_People/Founders/AG/Cognition/Daily-Cognitive-Journal.md` — Closed IP, Founder-only
- Any folder marked `classification: Closed IP` in frontmatter
- `02_Functions/05_Finance-and-Capital-Operations/` cap-table and round-detail subfolders — read access only when commissioned by [[cfopod]] or [[masterpod]] specifically for fundraising intelligence

researchpod's routing footprint is narrower than masterpod's by design — researchpod operates in service to consumers and does not need the cross-function visibility masterpod requires for synthesis.

---

### Appendix B — Standing Index Registry

The canonical registry of Standing Indexes maintained by researchpod. Full registry with detailed maintenance protocols is maintained as the P0 child document [[Standing-Index-Registry-v1.0]].

| Index Name | Domain | Maintenance Cadence | Current Status | Vault Path | Owner |
|---|---|---|---|---|---|
| Market-Intelligence-Index-v1.0 | 1 — Market Intelligence | Monthly | 🟡 Not yet authored | `06_Research/01_Market-Intelligence/` | researchpod |
| India-AI-Governance-Index-v1.0 | 2 — Regulatory Monitoring | Monthly | 🟡 Not yet authored (most urgent regulatory Index) | `06_Research/02_Regulatory-Monitoring/` | researchpod + legalpod (consumer) |
| Vertical-Intelligence-Index — Distribution | 3 — Vertical Intelligence | Quarterly (monthly when active) | 🟡 Not yet authored | `06_Research/03_Vertical-Intelligence/` | researchpod |
| Vertical-Intelligence-Index — Education | 3 — Vertical Intelligence | Quarterly (monthly when active) | 🟡 Not yet authored — partly captured in [Edu-OS-Reconnaissance-Methodology](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/_system/Edu-OS-Reconnaissance-Methodology.md) | `06_Research/03_Vertical-Intelligence/` | researchpod |
| College-Customer-Intelligence-Index-v1.0 | 4 — Customer Intelligence | Weekly (active Academy sales cycle) | 🟡 P0 — gated to before Academy sales outreach | `06_Research/04_Customer-Intelligence/` | researchpod |
| Distributor-Customer-Intelligence-Index-v1.0 | 4 — Customer Intelligence | Biweekly (active Distributor OS sales) | 🟡 P1 | `06_Research/04_Customer-Intelligence/` | researchpod |
| State-Level-Education-Intelligence-Index-v1.0 | 5 — Edu-OS Reconnaissance | Monthly | 🟡 P1 | `06_Research/05_Edu-OS-Reconnaissance/` | researchpod (Edu OS Researcher operationally) |
| Organisational-Pattern-Library-v1.0 | 7 — Organisational Learning | After each pmopod retrospective cycle | 🟡 P2 — gated to first retrospective | `06_Research/07_Organisational-Learning/` | researchpod (synthesises pmopod input) |

Domain 6 (Academic & Technical Research) does not have a Standing Index by design — Domain 6 produces flag-level handoffs to ctopod per §5.6, and the canonical store of decisions on technical adoption sits in `02_Functions/03_Engineering-and-Technology/` rather than in a research Standing Index.

---

### Appendix C — Research Vocabulary Glossary

Definitions as used at Quintuple. Where a term is already defined in [[Quintuple-HR-Foundation-Blueprint-v1.2]] Appendix C, [[Strategy-Blueprint-v1.0]] Appendix C, or [[AG-Persona-Prompt-v2]] §AG's Vocabulary, the canonical definition holds.

| Term | Definition |
|---|---|
| **Standing Index** | A living document that accumulates intelligence within a domain over time. Updated on a committed cadence. The compounding asset of the Research function. Not a report that gets filed. §1.5, §3B Output Type 2. |
| **Cadence Briefing** | A scheduled intelligence package produced on a fixed calendar (weekly / monthly / quarterly) regardless of other demands. §3B Output Type 1. |
| **Initiative Package** | An on-demand research package produced for a specific commission via the §5.1 Commissioning Protocol. §3B Output Type 3. |
| **Domain-Led Model** | researchpod's organising principle. Intelligence lives once in its domain folder under `06_Research/`. Consumers retrieve directly or via formatted outputs. No duplication. §1.4. |
| **Commissioning Protocol** | The Model B + priority tiers + weekly capacity + Founder override mechanism by which other personas route research requests to researchpod. §5.1. |
| **Edu-OS Reconnaissance** | The methodology and intelligence stream for state-level education landscape and government education-OS opportunities. Domain 5. Existing artefact: [Edu-OS-Reconnaissance-Methodology](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/_system/Edu-OS-Reconnaissance-Methodology.md). |
| **Organisational Learning** | Pattern synthesis across Quintuple's internal operational history. researchpod synthesises patterns from pmopod's retrospective artefacts. Domain 7. |
| **Pattern Library** | The Standing Index for Domain 7 — Organisational-Pattern-Library-v1.0. Captures cross-function patterns identified from internal retrospectives. |
| **Intelligence Compounding** | The mechanism by which researchpod's contribution to the C layer of [[I-equals-MC2]] grows over time via Standing Indexes. The structural difference between a research function and an ad-hoc analyst. §1.3, §1.5. |
| **Flag Level** | The researchpod → ctopod Domain 6 handoff classifier. One of: **Awareness** (logged for context, no action), **Assess** (ctopod technical review requested), **Act** (material implication, ctopod action recommended). §5.6. |
| **Confidence Level** | The classifier declared on every non-trivial researchpod claim. One of: **High** (multiple corroborating primary sources), **Medium** (single primary source or strong inference), **Low** (preliminary signal, requires corroboration). §5.4. |
| **researchpod** | The persona that owns the Research & Intelligence function. Service function. Primary builder of the C layer of [[I-equals-MC2]]. |
| **Research Architect** | The L2 role that operationally owns the research function once the Edu OS Researcher elevates from L3. §4.1, §4.3. |

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-05-21 | Initial Research & Intelligence Blueprint authored. Establishes the seven intelligence domains researchpod owns (§3A) with explicit ownership boundaries against [[ctopod]] (Domain 6) and [[pmopod]] (Domain 7); locks the three-output architecture — Cadence Briefings, Standing Indexes, Initiative Packages (§3B); maps the Research function to the Quintuple Five (§4) with the incoming Edu OS Researcher entering at L3 with L2 trajectory over 12–18 months; codifies operational protocols for commissioning (Model B + tiers + capacity + Founder override), Standing Index maintenance, briefing cadence, output quality, technical handoff to ctopod, and organisational learning input from pmopod (§5); sequences twelve child documents at P0 / P1 / P2 priorities (§6) with five P0 documents including the Research Briefing Template and the College Customer Intelligence Index (gated to imminent Academy sales outreach); establishes Founder-only amendment authority (§7); fixes researchpod KB routing footprint (Appendix A) and Standing Index Registry at lock state (Appendix B — all eight Indexes 🟡 Not yet authored). Capital figures sourced exclusively from [[Canonical-Facts-v2026-05]]. Structural template fidelity to [[Quintuple-HR-Foundation-Blueprint-v1.2]] v1.2 and [[Strategy-Blueprint-v1.0]] v1.0. | Founder (Anand Ganesan) — co-authored with the AI Chief Architect function operating as the cognitive layer of Quintuple's Research function design |

---

*The single canonical document that gives birth to every Research & Intelligence artefact at Quintuple Technology Private Limited.*
*When any child conflicts with this Blueprint, this Blueprint wins. Children re-align.*
