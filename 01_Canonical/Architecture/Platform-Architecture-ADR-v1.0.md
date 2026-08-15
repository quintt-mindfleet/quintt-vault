---
title: Platform Architecture ADR v1.0
type: architectural-decision-record
status: locked
version: v1.0
canon_version: v1.0
last_updated: 2026-05-28
locked_date: 2026-05-28
content_revisions:
  - "2026-05-28-A: §4.2 rescoped from sub-ADR inventory (Phase-5 P1) to Phase-6 deferral rationale. §3.5 reframed from commissioning to governance mechanism. §6.3 gating rewritten — sub-ADR pre-conditioning removed; Phase-5 Engineering P1 items (P1-018 to P1-021) retained. §6.4 explicit boundary expanded with Phase-6 deferral rationale per phase-ordering discipline."
owner: Anand Ganesan (Founder & MD)
co_authors:
  - Mano (Engineering Architect, L3 — functional CTO scope per Engineering Blueprint §4.2)
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - ctopod
  - masterpod
  - ethicspod
related:
  - "[[Engineering-and-Technology-Blueprint-v1.0]]"
  - "[[8-Layer-Architecture]]"
  - "[[LCM-Architecture]]"
  - "[[MindFleet-Architecture-Rules-v1.0]]"
  - "[[Vector-Memory-Architecture-ADR-v1.0]]"
  - "[[Vault-Master-Architecture-v1.2]]"
  - "[[Autonomous-Enterprise]]"
  - "[[I-equals-MC2]]"
  - "[[Strategy-Blueprint-v1.0]]"
  - "[[Session-Summary-MFQ-Build-Architecture-v1.0]]"
vault_path: Quintuple-KB/01_Canonical/Architecture/Platform-Architecture-ADR-v1.0.md
tags: [adr, platform-architecture, shared-core, 8-layer, vertical-configuration, umbrella-adr, canonical]
---

# Platform Architecture ADR v1.0

> **Umbrella architectural decision record governing how Quintuple's shared-core platform is structured, how the 8-Layer-Architecture model is enforced as canonical, how verticals are activated without forking the core, the ADR discipline that governs all subsequent platform decisions, and the inventory of sub-ADRs this umbrella commissions.**
>
> v1.0 DRAFT · 2026-05-27 · Scoped per Engineering Blueprint §3A.1 (Sub-Domain 1 — Platform Architecture). This ADR is the **umbrella**; its specific implementation decisions live in named sub-ADRs (§4). Substantive architectural decisions on data layer, repo topology, legacy disposition, and build methodology are deferred to those sub-ADRs and **not** decided here.

---

## TABLE OF CONTENTS

1. [Status](#1--status)
2. [Context](#2--context)
3. [Decisions](#3--decisions)
4. [Sub-ADRs Governed by This Umbrella](#4--sub-adrs-governed-by-this-umbrella)
5. [Alternatives Considered](#5--alternatives-considered)
6. [Consequences](#6--consequences)
7. [Version Control & Amendment Protocol](#7--version-control--amendment-protocol)
8. [Changelog](#8--changelog)

---

## §1 — STATUS

**Locked** · 2026-05-28.

Ratified by Founder without structural edits after Stage D Corrective rescope (sub-ADR commissioning deferred to Phase 6 per locked Phase-5/6 discipline). This ADR is the canonical reference for every platform-level architectural decision at Quintuple Technology Private Limited and is the gate document for Phase 6 build-enablement work (per [[Engineering-and-Technology-Blueprint-v1.0]] §5.2 — Build-to-Blueprint discipline).

Content is now frozen per [[Vault-Master-Architecture-v1.2]] §8.1. Amendments require a patch-bump or version increment per §7 and a CHANGELOG entry per [[Cowork-Operating-Protocol-v1.0]] A10.

---

## §2 — CONTEXT

### 2.1 The platform architecture problem at Quintuple

Quintuple Technology operates a **multi-vertical AI infrastructure platform**. Three active build streams at lock date per [[Engineering-and-Technology-Blueprint-v1.0]] §2.2:

- **Distributor OS** — in production (MYLK Factory as Tenant 1, Layer A context)
- **MindFleet Academy Platform** — under development
- **MindFleet for Quintuple** — internal AI OS (Layer B, this project's scope)

Strategy locks four additional verticals downstream per [[Strategy-Blueprint-v1.0]] §5.2 (Pharma OS, Logistics OS, Collections OS, Clinic OS), gated to the Vertical Activation Gate owned by masterpod.

The architectural question: **How is this platform structured such that each new vertical activation costs progressively less to deliver, while shared infrastructure stays coherent and governance is auditable end-to-end?**

The answer cannot be reached by accumulation. Without a locked platform architecture, every new vertical risks:

- Adding vertical-specific forks of the core ("just for this one vertical")
- Bypassing the layer model with cross-cutting hacks
- Accumulating per-vertical technical debt that grows non-linearly with vertical count
- Drifting from the [[8-Layer-Architecture]] canonical model into ad-hoc structure
- Creating governance blind spots where one vertical's behaviour is invisible to the platform's audit infrastructure

These are the failure modes the [[Engineering-and-Technology-Blueprint-v1.0]] §1.4 (Compounding Intelligence ratchet) is structurally designed to prevent. This ADR is the document that operationalises that prevention at the platform-architecture layer.

### 2.2 Why this ADR exists now

Engineering & Technology Blueprint §2.5 explicitly catalogues the **Engineering Externalisation Gap**:

> ❌ No Platform Architecture ADR

Without this ADR, Engineering decisions about shared-core boundaries, vertical configuration, and ADR discipline live in Mano's head and in conversational context. They are head-held, head-bounded, and head-resetting — the same pathology this Blueprint was authored to close. The MindFleet for Quintuple build cannot proceed against an unspecified platform architecture; the [[Session-Summary-MFQ-Build-Architecture-v1.0]] established that the 1.0 derailment shape was real product on borrowed architecture.

This ADR closes that gap at the umbrella level. The sub-ADRs in §4 close it at the implementation level.

### 2.3 Inputs grounding this decision

The decisions in §3 are grounded in the following locked canonical inputs (referenced, not restated):

| Input | Provides |
|---|---|
| [[8-Layer-Architecture]] | The canonical eight-layer system taxonomy (Infrastructure → Governance). Layers 2–7 are the engineering implementation of the context-accumulation mechanism of I = MC². |
| [[LCM-Architecture]] | The Large Concept Model architecture — multi-model hybrid per persona pod, governed by per-persona model orchestration. Platform must accommodate this without privileging any one model. |
| [[MindFleet-Architecture-Rules-v1.0]] | Hard rules every MindFleet agent operates under. Rule 1 (immutable audit log) imposes platform-level instrumentation requirements. Platform architecture must make these rules enforceable, not aspirational. |
| [[Vector-Memory-Architecture-ADR-v1.0]] | Already-locked sub-ADR (Qdrant as vector DB, schema conventions for persona pod memory). This ADR ratifies it as the locked precedent for sub-ADR governance. |
| [[I-equals-MC2]] | Intelligence = Models × Context². The platform's job is to maximise C² — context that compounds across verticals. Sharing the core is how C² compounds; forking the core is how C² fragments. |
| [[Autonomous-Enterprise]] | The category Quintuple owns. The category economics work only if vertical-activation cost decreases per vertical. This ADR encodes the architectural discipline that makes those economics hold. |
| [[Engineering-and-Technology-Blueprint-v1.0]] §3A.1 | Defines Sub-Domain 1 (Platform Architecture) ctopod scope. This ADR operationalises that scope. |
| [[Strategy-Blueprint-v1.0]] §5.2 | Vertical Activation Gate. This ADR's shared-core decision is the architectural precondition for that gate to function. |
| [[Session-Summary-MFQ-Build-Architecture-v1.0]] | Architectural brainstorm establishing multi-repo direction, walking-skeleton thinking, and the build-enabling document set. The sub-ADRs in §4 implement that document set. |

---

## §3 — DECISIONS

Five decisions, all locked together as a single umbrella. Each is independently amendable per §7.

### 3.1 Decision 1 — The 8-Layer-Architecture is the canonical layer model

**Decision.** [[8-Layer-Architecture]] is the **single canonical layer model** for the Quintuple platform. Every product feature and every AI OS feature is built **inside** the layer model, not around it, not adjacent to it, and not bypassing any layer.

**What this means operationally:**

1. New components map to existing layers. If a new component does not fit any existing layer, an amendment to [[8-Layer-Architecture]] is required **before** the component is built. No "we'll figure out the layer later" — figuring out the layer is the prerequisite, not the consequence, of building.
2. Layer responsibilities are not duplicated. If functionality belongs to Layer N, it is implemented in Layer N. Cross-layer hacks (e.g., business logic in the Infrastructure layer, or governance enforcement in the Application layer) are platform debt and require an ADR amendment to introduce.
3. Layer-crossing dependencies are explicit. Component A in Layer M cannot depend on Component B in Layer N without an explicit interface and an audit trail. Implicit cross-layer coupling is a defect.

**Authority.** Amendments to the 8-Layer-Architecture model are **Founder-only**, with Mano co-authoring. This ADR's reference to it does not create amendment authority — it ratifies the model as canonical.

### 3.2 Decision 2 — Shared-core platform principle

**Decision.** Quintuple operates **one platform core**. All current and future verticals (Distributor OS, MindFleet Academy, MindFleet for Quintuple, Pharma OS, Logistics OS, Collections OS, Clinic OS, and any later activation) run as configurations of the same core. **No vertical-specific forks of the core are permitted.**

**What this means operationally:**

1. Platform code (Layers 2–6 per [[8-Layer-Architecture]]) is shared across all verticals. There is no "Distributor OS branch" of platform code, no "Academy fork", no per-vertical clone.
2. Vertical-specific concerns are expressed via **configuration**, **schema extension**, **per-vertical UI parameterisation**, and **per-vertical workflow specification** — never via core-platform forks. The mechanism for this is Decision 3.
3. A vertical that "needs a different core" is, by definition, a different platform. Such a request triggers an architectural review at the Vertical Activation Gate ([[Strategy-Blueprint-v1.0]] §5.2). The default disposition is rejection; approval requires Founder-level commitment to operate two platforms.
4. The platform-level technical debt assessment ([[Engineering-and-Technology-Blueprint-v1.0]] §5.5) explicitly classifies any per-vertical core divergence as Tier 1 (must remediate within current sprint) debt.

**Quantification — why this principle is non-negotiable.** Per [[Autonomous-Enterprise]], the category economics require vertical-activation cost to **decrease** as vertical count grows. If each vertical forks the core:

- Vertical 1 cost = C
- Vertical 2 cost = C + (delta for fork maintenance) > C
- Vertical N cost grows non-linearly because every fork must be re-synced for every cross-cutting platform change

With shared core:

- Vertical 1 cost = C (builds the configuration layer for the first time)
- Vertical 2 cost = C × (1 - α) where α is the configuration-layer reuse coefficient
- Vertical N cost approaches the per-vertical configuration cost only, asymptotically excluding platform-build cost

The shared-core principle is what makes Quintuple's unit economics work as a platform company rather than a services bundle. **This decision is the architectural translation of the business model.**

### 3.3 Decision 3 — Vertical configuration layer (no forks)

**Decision.** Verticals are activated by **declarative configuration** of the shared core, **not by code-forking**. A dedicated **vertical configuration layer** is the canonical mechanism for per-vertical parameterisation.

**What this means operationally:**

1. **Configuration registry.** A canonical registry of active and queued verticals lives at a platform-level location (specific path to be set by the Data-Layer + Multi-Tenant Data-Model sub-ADR per §4.2). Each vertical's record carries: vertical identity, status (active / inactive / activation-pending), per-vertical configuration object reference, schema-extension references, UI/UX customisation references, workflow-specification references, and tenancy-scope policy.
2. **Per-vertical schema extensions.** Vertical-specific data fields use a documented schema-extension pattern (specific pattern to be set by the Data-Layer sub-ADR). Extensions do not modify shared-core schemas; they extend them under namespacing that preserves cross-vertical query capability.
3. **Per-vertical UI/UX parameterisation.** Vertical-specific look-and-feel, terminology, and workflow surfaces are expressed via parameterisation of shared UI components. Net-new UI components for one vertical are not built; if they appear necessary, the requirement is reviewed against the shared-core principle.
4. **Per-vertical workflow specification.** Vertical-specific business workflows (e.g., Distributor OS order lifecycle vs Academy cohort lifecycle) are expressed as workflow specifications consumed by shared workflow infrastructure, not as vertical-specific code paths.
5. **Configuration as code.** All vertical configuration is version-controlled, reviewable, and auditable. Configuration changes follow the same review discipline as code changes.

**What this decision does NOT specify.** The exact configuration schema, the storage substrate, the workflow specification format, and the schema-extension pattern are **implementation concerns deferred** to the Data-Layer + Multi-Tenant Data-Model sub-ADR (§4.2). This decision locks the **principle** (configuration-not-fork) and the **canonical mechanism** (a dedicated layer with registry, schema-extension, UI parameterisation, workflow specification). The mechanism's implementation is downstream.

### 3.4 Decision 4 — Platform ADR discipline (when, where, by whom)

**Decision.** Platform-level architectural decisions follow a uniform ADR discipline. This decision codifies that discipline as a meta-protocol governing all subsequent platform ADRs.

**4.1 — When an ADR is required.** An ADR is **required** for any decision that:

1. Affects the platform's layer model or its layer boundaries.
2. Locks in a vendor or technology with platform-wide reach (e.g., vector database, inference runtime, primary data store, repository topology).
3. Affects the tenancy boundary (how verticals or tenants are isolated, how data crosses or does not cross between them).
4. Affects data sovereignty, privacy, or regulatory posture (e.g., DPDPA compliance, audit-log immutability per [[MindFleet-Architecture-Rules-v1.0]] Rule 1).
5. Creates a cross-domain dependency (e.g., a sub-domain decision that constrains another sub-domain's options).
6. Establishes or amends a sub-ADR governed by this umbrella (§4).

An ADR is **not required** for: routine implementation choices within an existing ADR's scope; code-level refactors that preserve interfaces; tool-version upgrades; per-sprint scope decisions.

**4.2 — Where an ADR lives.** Two locations:

- **Canonical ADRs** — cross-cutting platform decisions — live at `01_Canonical/Architecture/`. They are referenced by every function blueprint and every persona charter.
- **Function-level ADRs** — scoped to one function's concerns and not cross-cutting — live at `02_Functions/{function-folder}/`. They reference back to canonical ADRs as parent governance.

This ADR (Platform-Architecture-ADR-v1.0) is canonical. All sub-ADRs in §4 are canonical. Function-specific ADRs (e.g., a Sales-CRM-Vendor-Selection ADR) would be function-level.

**4.3 — Who authors.** Per [[Engineering-and-Technology-Blueprint-v1.0]] §7.2:

| ADR scope | Authority |
|---|---|
| This ADR (Platform Architecture umbrella) — §1, §3.2, §3.4 amendments | **Founder only.** |
| Sub-ADRs governed by this umbrella (§4) | Mano **co-authors**; Founder **approves**. |
| Function-level ADRs | Function owner (L2 architect) **authors**; Founder **approves** for cross-cutting impact, otherwise locks per function blueprint's amendment authority. |
| Implementation choices within an ADR's scope | No ADR required (per §4.1 exclusions). |

**4.4 — Format and naming.** Every platform ADR follows the structure of this document: Status, Context, Decisions, (Sub-ADRs if umbrella), Alternatives Considered, Consequences, Version Control & Amendment Protocol, Changelog. Filenames follow [[Vault-Master-Architecture-v1.2]] §7 conventions. Frontmatter follows §8.1.

**4.5 — How an ADR is amended.** Per [[Vault-Master-Architecture-v1.2]] §8.1, ADRs are `locked` (frozen content); any change is a patch-bump (v1.0 → v1.0.1) or a minor/major version increment per §7.2 of this ADR. Amendments require a CHANGELOG entry and a git commit per [[Cowork-Operating-Protocol-v1.0]] A1 + A10.

### 3.5 Decision 5 — Sub-ADR governance mechanism

**Decision.** This ADR establishes the **governance mechanism** by which sub-ADRs inherit, extend, and are bounded by this umbrella's principles. A sub-ADR cannot contradict any principle locked in §3.1–§3.4; where a sub-ADR appears to require a contradiction, this umbrella is amended first, then the sub-ADR is authored.

The mechanism: sub-ADRs reference this ADR as parent governance; they carry their own Status, Context, Decisions, Alternatives, and Consequences sections per the ADR discipline in §3.4; on lock they are cross-referenced into §4.1 of this umbrella. New sub-ADRs are commissioned by amendment to this umbrella at the time they are scoped — registered in §4.2 at Phase-6 initiation per the deferral rationale in §4.2. The locked precedent for this mechanism is [[Vector-Memory-Architecture-ADR-v1.0]] (§4.1).

---

## §4 — SUB-ADRS GOVERNED BY THIS UMBRELLA

### 4.1 Locked sub-ADRs (precedent)

| Sub-ADR | Status | Scope |
|---|---|---|
| [[Vector-Memory-Architecture-ADR-v1.0]] | **Locked** (v1.0.1) | Qdrant as vector database; schema conventions for persona pod memory; retention and versioning rules. |

[[Vector-Memory-Architecture-ADR-v1.0]] is the locked precedent for sub-ADR governance: scoped independently, authored and locked separately, cross-referenced back into this umbrella. Phase-6 sub-ADRs follow the same format, lock cadence, and cross-referencing discipline — they are commissioned at Phase-6 initiation per §4.2 and appear here (§4.1) only once locked.

### 4.2 Sub-ADR commissioning (Phase 6)

Sub-ADR commissioning is **Phase-6 work**, gated on vault completion and the Phase-5/6 bridge Cowork full-vault scan.

**Why deferral is architecturally correct.** Sub-ADRs for data layer, repo topology, legacy disposition, and build methodology are *implementation decisions* — they must be derived from what the vault actually contains (the full C in I = MC²), not imported from generic industry defaults before the vault is complete. The Phase-5/6 bridge scan will empirically surface cross-cutting patterns, dependencies, and constraints across all nine function blueprints and thirteen persona charters. Those empirical findings are the correct inputs to sub-ADR authoring. Pre-commissioning sub-ADRs against an incomplete vault substitutes assumption for evidence — the exact failure mode I = MC² is designed to prevent.

**Phase ordering:**

```
Phase 5    →  vault completion
                  (nine function blueprints + P0 child documents complete)
               │
Phase 5/6  →  Cowork full-vault scan
  bridge       (empirical cross-cutting evidence extraction)
               │
Phase 6    →  sub-ADR authoring sequence
                  Data-Layer → Repo-Topology → Legacy-Disposition → Build-Methodology
```

**At Phase-6 initiation**, sub-ADRs are commissioned by amendment to this umbrella: §4.2 is replaced with the sub-ADR inventory table at that time (minor version increment per §7.2 — v1.x), and corresponding rows are added to [[Master-P0-P1-P2-Action-Register-v1.0]] at that point. Sub-ADR sequencing at Phase-6 follows the same rationale established in the Stage D authoring session: Data-Layer first (upstream of repo topology), Repo-Topology second (legacy classification depends on target topology), Legacy-Disposition third, Build-Methodology in parallel (independent of the other three).

**The locked sub-ADR precedent** (§4.1 — [[Vector-Memory-Architecture-ADR-v1.0]]) demonstrates the mechanism works. Phase-6 sub-ADRs follow the same format, lock cadence, and cross-referencing discipline.

---

## §5 — ALTERNATIVES CONSIDERED

Five alternatives evaluated and rejected. Each is documented with its rationale for rejection so future Founders, Mano, or successors do not re-litigate without new information.

### 5.1 Reject the 8-Layer-Architecture as the canonical layer model

**Alternative.** Adopt a different layer model (e.g., Clean Architecture, Hexagonal, classic three-tier) or operate without a locked layer model.

**Rejection rationale.** The [[8-Layer-Architecture]] is already locked canon. It was authored specifically to encode the I = MC² mechanism in engineering terms (Layers 2–7 are the implementation of context-accumulation; Layer 8 is governance). Importing a generic industry layer model would force a translation step between Quintuple's cognitive equation and its engineering implementation — translation steps are where drift originates. The decision is not whether to use a layer model (without one is untenable for a multi-vertical platform); the decision is which one. The locked 8-Layer model is already designed-for-purpose.

### 5.2 Per-vertical fork (no shared core)

**Alternative.** Operate Distributor OS, Academy Platform, MFQ, and future verticals as independent codebases. Share nothing but business knowledge.

**Rejection rationale.** This is the architecture Quintuple is structurally a refutation of. The [[Autonomous-Enterprise]] category requires per-vertical cost to decrease; per-vertical forks make per-vertical cost increase. The unit economics that justify Quintuple as a platform company rather than a services bundle do not hold under this alternative. Additionally, this alternative makes Compounding Intelligence (I = MC²) per [[I-equals-MC2]] impossible — context cannot compound across verticals if verticals do not share substrate. This alternative would terminate Quintuple's category claim.

### 5.3 Build vertical-specific UIs and backends (no configuration layer)

**Alternative.** Share infrastructure (database, queue, auth) but build vertical-specific application code for each vertical.

**Rejection rationale.** This is the soft-form of 5.2 — sharing the bottom of the stack but forking the top. It produces the same long-run pathology: each new vertical builds a net-new application from a shared infrastructure base. The configuration-layer approach (§3.3) is what closes the gap. Without it, the marginal cost of vertical N approaches the cost of vertical 1, defeating the platform economics.

### 5.4 Single foundational document instead of umbrella + sub-ADRs

**Alternative.** Author one large platform architecture document covering data model, tenancy, repo topology, legacy disposition, methodology, and ADR discipline in a single ADR.

**Rejection rationale.** Three problems:

1. **Lock atomicity.** A single document locks as one event. The four sub-ADRs naturally lock at different times as their content matures. Forcing them into one document forces premature lock or holds the whole document hostage to the slowest decision.
2. **Amendment granularity.** A sub-decision (e.g., revising the tenancy boundary) would require amending the whole document. The umbrella+sub-ADR pattern lets each sub-decision amend independently.
3. **Reviewability.** A 15,000-word ADR is unreviewable in the practical sense. The umbrella + 4 × ~5000-word sub-ADRs is each reviewable in one sitting.

The umbrella+sub-ADR pattern is also already in motion: [[Vector-Memory-Architecture-ADR-v1.0]] exists as a scoped sub-ADR locked separately. Extending the pattern is consistent.

### 5.5 No platform-level ADR discipline (decisions made ad-hoc)

**Alternative.** Make platform decisions as they arise; document them informally; rely on team memory and code reviews.

**Rejection rationale.** This is the [[Session-Summary-MFQ-Build-Architecture-v1.0]] 1.0 derailment shape. MindFleet 1.0 reached 70% on borrowed architecture without externalised doctrine; the result was drift discovered too late. The cost of ADR discipline (perhaps 2–4 hours per major decision) is dwarfed by the cost of unaudited drift (months of rework). This alternative is rejected on the basis of empirical experience.

---

## §6 — CONSEQUENCES

### 6.1 What gets easier

1. **Vertical activation.** New verticals (Pharma OS, Logistics OS, etc.) activate by configuration, not by build. The activation playbook becomes mechanical once the configuration layer (§3.3) is implemented.
2. **Platform-wide change.** A platform improvement deploys to all verticals at once because all verticals share the core. No per-vertical synchronisation.
3. **Governance and audit.** [[MindFleet-Architecture-Rules-v1.0]] Rule 1 (immutable audit log) is enforced at the platform layer, automatically covering all verticals. No per-vertical audit infrastructure.
4. **Onboarding.** New Engineering hires learn one platform, not N codebases. The Engineering Capability Framework (P1-019) can specify a unified competency model.
5. **Architectural review.** Every platform decision references this ADR plus its sub-ADRs. The doctrine is externalised; review is against a documented baseline rather than against Mano's memory.

### 6.2 What gets harder

1. **First-vertical configuration-layer cost.** Vertical 1 (which is the first vertical to live under the formalised configuration layer — likely MFQ as the internal pilot, given its scope is Layer B and its tolerance for substrate change is highest) carries the build cost of the configuration layer itself. This is a near-term cost; the payoff is per-vertical-thereafter.
2. **Cross-vertical schema changes.** Because the core is shared, a breaking change to a core schema affects every vertical. This requires the migration discipline that the Data-Layer sub-ADR (§4.2) will specify, and the contract-governance discipline that the Repo-Topology sub-ADR will specify.
3. **Vertical-specific edge cases.** A vertical with a genuine architectural divergence (rare, but possible) cannot fork. It must either fit the configuration layer or trigger an architectural review at the Vertical Activation Gate. This raises the bar for accepting such verticals.
4. **ADR authoring overhead.** Every platform-level decision now requires an ADR per the discipline in §3.4. This is overhead. It is also the discipline that prevents 1.0-derailment-shape failures.

### 6.3 What is now gated by this ADR

Once this ADR is locked, the following Phase 5 Engineering P1 work is **gated** on it:

1. **[[AI-ML-Infrastructure-Architecture-v1.0]] (P1-018)** — depends on this umbrella's layer governance for inference runtime placement and shared-core boundary. Does not require sub-ADRs first; can be authored immediately after this ADR locks.
2. **[[Engineering-Capability-Framework-v1.0]] (P1-019)** — specifies Engineering competency model against the locked platform architecture. Requires the canonical layer model (§3.1) and shared-core principle (§3.2) to be locked before competency requirements can be expressed with precision.
3. **[[MindFleet-for-Quintuple-Build-Sequencing-v1.0]] (P1-020)** — cannot meaningfully sequence the build without knowing the locked platform architecture. Phase-5 Engineering sequencing item; authored after this ADR locks.
4. **[[Observability-and-Audit-Infrastructure-v1.0]] (P1-021)** — audit infrastructure requirements derive from the layer model (§3.1) and [[MindFleet-Architecture-Rules-v1.0]] Rule 1 (immutable audit log). Requires this ADR locked to scope the infrastructure correctly against Quintuple's specific layer topology.

Sub-ADR authoring (Phase 6) is **not gated here** — it is gated on vault completion and the Phase-5/6 bridge scan per §4.2. These are sequential gates: this ADR locks → Phase-5 Engineering P1s proceed → vault completion → Phase-5/6 bridge scan → Phase-6 sub-ADR authoring.

### 6.4 What this ADR does NOT decide (explicit boundary)

To prevent scope ambiguity later:

- **The specific data model and tenancy mechanism.** Deferred to Phase 6 — Data-Layer + Multi-Tenant Data-Model sub-ADR (§4.2). The principle is locked (§3.3: configuration-not-fork, schema extension, vertical configuration layer). The mechanism's implementation must be derived from complete vault evidence — specifically how tenancy boundaries manifest across all nine function blueprints and thirteen persona pod contexts.
- **Monorepo vs multi-repo.** Deferred to Phase 6 — Repo-Topology + Contract-Governance sub-ADR (§4.2). [[Session-Summary-MFQ-Build-Architecture-v1.0]] leans multi-repo with contracts kernel; this ADR does not pre-empt that analysis. The topology decision requires empirical vault input: what cross-repo dependency patterns actually exist, how many distinct build surfaces the platform has, what the contracts kernel needs to govern.
- **Legacy MindFleet 1.0 disposition.** Deferred to Phase 6 — Legacy-MindFleet-1.0-Disposition sub-ADR (§4.2). Classification of legacy artefacts (doctrine-source / code-substrate / retire) must be done against the complete vault. Pre-classification against an incomplete vault risks canonising the wrong artefacts.
- **Build methodology lockdown.** Deferred to Phase 6 — Build-Methodology-Decision sub-ADR (§4.2). The chat-validation-gate / Cowork-volume / Cursor-codegen workflow decision and the 9-phase template's operating interpretation require the complete institutional context that only a finished vault provides. This is a vault-scan-input decision.
- **Specific inference runtime, model selection, or hardware-to-model mapping.** Decided in [[AI-ML-Infrastructure-Architecture-v1.0]] (P1-018), not in this ADR. This ADR's layer model accommodates the multi-model-hybrid LCM ([[LCM-Architecture]]); it does not specify the specific models or hardware bindings.
- **Sprint-level engineering practice.** Decided in [[Build-Discipline-Framework-v1.0]] and [[Technical-Standards-and-Practices-v1.0.1]] (both locked, Stage C). Build practice operates under this ADR but is downstream of it.
- **Per-vertical operational concerns.** Owned by the relevant function (e.g., Distributor OS support model is owned by pmopod). This ADR governs the platform substrate, not the per-vertical operational layer.

**The Phase-6 deferral boundary — structural discipline.** Sub-ADR implementation decisions are not Phase-5 work. Phase 5 = vault completion (the C in I = MC²). Phase 6 = build-enablement, initiated after the Cowork full-vault scan extracts empirical evidence across the completed vault. Premature sub-ADR authoring against an incomplete vault would substitute Founder/architect assumption for institutional evidence — exactly the pattern this architecture exists to prevent. The boundary is locked here so it cannot be eroded under delivery pressure.

---

## §7 — VERSION CONTROL & AMENDMENT PROTOCOL

### 7.1 Amendment authority

| Amendment scope | Authority |
|---|---|
| §1 (Status), §3.2 (Shared-core principle), §3.4 (ADR discipline meta-rules) | **Founder only.** |
| §3.1 (8-Layer-Architecture canonicality) | Mirrors authority for amending [[8-Layer-Architecture]] itself — **Founder only.** |
| §3.3 (Vertical configuration layer principle) | Mano **co-authors**; Founder **approves**. |
| §3.5, §4.1, §4.2 (Sub-ADR inventory updates) | Mano amends directly when a sub-ADR is added, locked, or its status changes. Founder notification. |
| §5 (Alternatives Considered) | Append-only — historical rejection rationale; new alternatives may be added without amending prior entries. |
| §6 (Consequences) | Mano co-authors as consequences become observable through actual implementation. Founder approves. |

### 7.2 Version increment rules

| Increment | Trigger |
|---|---|
| **Patch (v1.0.x)** | Sub-ADR status updates in §4 (Queued → Locked). Typo correction. Wikilink hygiene. Append to §5. |
| **Minor (v1.x)** | New sub-ADR commissioned (§4.2 row addition). Consequence updates (§6). Authority clarifications (§7.1). |
| **Major (v2.0+)** | Decision 1, 2, or 3 amended substantively. Decision 4 (ADR discipline) restructured. New umbrella scope (e.g., absorbing or restructuring a sub-ADR's scope). |
| **Foundational (v3.0+)** | Platform architecture model fundamentally restructured (e.g., replacing the 8-Layer-Architecture with a different canonical model). Rare. Triggers cascade amendment of every sub-ADR. |

Per [[Vault-Master-Architecture-v1.2]] §8.1, this ADR is `locked` (status). Any content change is a version increment with CHANGELOG entry.

---

## §8 — CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-05-28 | Status flip: draft → locked. Founder ratified without structural edits. ADR now the canonical reference for platform-level architectural decisions. Phase-6 sub-ADR commissioning gated on vault-completion + Cowork full-vault scan per §4.2. | Founder via Cowork Stage E. |
| v1.0 | 2026-05-28 | Content revision 2026-05-28-A applied: §4.2 rescoped from sub-ADR commissioning table to Phase-6 deferral rationale (Phase-5/6 discipline lock); §3.5 reframed governance-mechanism-not-commissioning; §6.3 gating rewritten (sub-ADR pre-conditioning removed; Phase-5 Engineering P1 items P1-018 to P1-021 retained); §6.4 explicit boundary expanded with per-item Phase-6 deferral logic and structural discipline statement. Umbrella decisions §3.1–§3.4 preserved unchanged. Status: draft (correction on draft, no version bump). | Founder via Cowork Stage D Corrective. |
| v1.0 | 2026-05-27 | Initial Platform Architecture ADR authored as umbrella governing five decisions: (1) [[8-Layer-Architecture]] canonicality, (2) shared-core platform principle, (3) vertical configuration layer principle, (4) platform ADR discipline meta-rules, (5) sub-ADR governance mechanism. Locked precedent: [[Vector-Memory-Architecture-ADR-v1.0]]. Status: draft. | Founder authored via Chief Architect (Chat). |

---

*End of ADR. Status: locked · 2026-05-28. Phase-5 Engineering P1 queue now open (P1-018 through P1-021). Phase-6 sub-ADR authoring gated on vault completion + Phase-5/6 bridge scan per §4.2.*
