---
title: SMART Gatekeeping Methodology
type: foundation-document
status: locked
version: v1.0.1
canon_version: v1.0
last_updated: 2026-06-02
owner: Founder + Education Lead
priority: P1-anchor
tags: [foundation, methodology, SMART, gatekeeping, learning-outcomes, locked]
related:
  - "[[01_Academy-Blueprint]]"
  - "[[03_Three-Layer-Canon-Composition]]"
  - "[[Authoring-Workload-Tracker]]"
---

# SMART Gatekeeping Methodology

> **Purpose:** Defines the SMART discipline applied at two distinct levels of canon design — (1) chapter inclusion gatekeeping (which frameworks survive into v1.0), and (2) learning outcome design (every chapter, every tier, every session).
>
> **Status:** LOCKED v1.0. The methodology is locked. Application to specific chapters and learning outcomes happens during Wave 3 chapter content production.

---

## 1. WHY SMART, AND WHY GATEKEEPING

### The problem SMART solves
AI Governance is a content-explosion field. New frameworks, regulations, vendor publications, and academic papers appear weekly. Without explicit filtering discipline, any curriculum becomes either (a) overcomprehensive — too dense to teach, too broad to assess, or (b) over-narrow — missing critical content that students actually need.

The Stanford and Oxford curriculum traditions filter through institutional faculty consensus over decades. MindFleet Academy does not have decades. We need an explicit, replicable filter that produces canonical-quality decisions in 60 days.

### The two levels of SMART application

```mermaid
graph BT
    F[SMART Methodology<br/>Foundation Discipline] --> L1[Level 1<br/>Chapter Inclusion Gatekeeping<br/>WS2.2 Application]
    F --> L2[Level 2<br/>Learning Outcome Design<br/>Per Chapter, Per Tier]

    L1 --> R1[Result: 27 chapters survive<br/>+ 3 reserve for Tier 3]
    L2 --> R2[Result: SMART learning outcomes<br/>per chapter for each tier]

    R1 --> Canon[Canon v1.0]
    R2 --> Canon

    style F fill:#FFD700,stroke:#000,stroke-width:3px
    style L1 fill:#90EE90,stroke:#000,stroke-width:2px
    style L2 fill:#90EE90,stroke:#000,stroke-width:2px
    style Canon fill:#FFB6C1,stroke:#000,stroke-width:2px
```

**Level 1 — Chapter Inclusion Gatekeeping:** Applied during Workstream 2.2. Filters candidate frameworks (from WS2.1 source material inventory) into v1.0 canon chapters. Already executed; outcome documented in [[WS2.2_SMART-Gatekeeping-Application]] and [[WS2.3_Canon-Map-v1.0]].

**Level 2 — Learning Outcome Design:** Applied during Wave 3 chapter content production. Every chapter must produce SMART learning outcomes for Tier 1, Tier 2, and (if applicable) Tier 3.

---

## 2. THE SMART CRITERIA — DEFINITIONS

| Criterion | Definition for chapter inclusion (Level 1) | Definition for learning outcomes (Level 2) |
|---|---|---|
| **S — Specific** | Does this framework address a specific, named risk / governance gap / data discipline? Vague frameworks fail. | Does this learning outcome name the specific knowledge, skill, or artefact the student produces? Vague outcomes ("understand X") fail. |
| **M — Measurable** | Can student mastery of this framework be assessed? Frameworks that resist assessment fail. | Does this learning outcome specify how mastery is measured? Verb + measurable condition required. |
| **A — Accurate** | Is this framework current, factually correct, and represents established practice? Speculative or outdated content fails. | Does this learning outcome reflect what the chapter actually teaches? Outcomes that overpromise fail. |
| **R — Relevant** | Does this framework matter for the canon's audience (Indian college students preparing for Indian-deployed AI work)? Frameworks irrelevant to audience fail. | Does this learning outcome connect to capstone-readiness or employability? Decorative outcomes fail. |
| **T — Time-bound** | Can this framework be taught within the chapter's hour budget? Frameworks requiring more time than allocated fail. | Does this learning outcome specify when mastery is assessed (end of session, end of chapter, capstone)? |

---

## 3. LEVEL 1 — CHAPTER INCLUSION GATEKEEPING (WS2.2 APPLICATION)

The SMART criteria filtered candidate frameworks from the WS2.1 source material inventory into v1.0 canon chapters. Documented here as the methodology used; specific chapter-level decisions are in [[WS2.2_SMART-Gatekeeping-Application]] and [[WS2.3_Canon-Map-v1.0]].

### Gatekeeping decisions made via SMART application

| Decision | Result | SMART criterion that filtered |
|---|---|---|
| Frontier vendor governance (Anthropic RSP / OpenAI Preparedness / Google SAIF / Microsoft RAI / IBM AI Ethics) | Merged into single comparative chapter (2.5.1) — H1 | **R — Relevance.** Indian students will work primarily at AI-deploying organisations, not vendor labs. Comparative literacy is sufficient; deep mastery of each is over-investment. |
| Indian sector regulators (RBI / SEBI / IRDAI / TRAI / CERT-In) | Single synthesis chapter (2.3.4) — F4-B | **T — Time-bound.** Sector regulators evolve fast; per-regulator chapters go stale within 12 months. Single synthesis is more maintainable. |
| Tier 3 reserve content (Three-Layer Context Model / Balloon Principle / Founder Risk Model) | Reserved for Builder Cohort only — H2 | **R — Relevance.** Founder-cognitive frameworks risk irrelevance for first-job employees in Tier 1/2. Builder Cohort selection makes them an attractor. |
| DPI-Anchored AI Governance authorship (G7) | Deferred to canon v2.0 — F5 | **A — Accuracy.** Quintuple does not yet have direct DPI deployment experience to author from authentically. |
| Priority 2 frameworks (G4 Decision Lineage / G5 Anomaly Governance / G6 Persona Architecture) | Deferred to canon v2.0 | **T — Time-bound.** Cannot author in 60-day intensive window without compromising G1/G2/G3 quality. |
| Sub-components of 19-item proprietary inventory (4-Layer product architecture / Cap-and-credit governance / MasterPod-CTOpod-PMOpod) | Treated as embedded sub-components, not elevated to standalone chapters — Approval-1 | **R — Relevance.** Pedagogical clarity favours fewer, deeper chapters over more, shallower fragments. |

### Chapter inclusion test (template for future canon decisions)

When considering whether to add or modify a chapter in future canon versions, apply this test:

```
Candidate chapter: [Name]
Source: [Layer A / B / C origin]
Proposed vertical: [V1 / V2 / V3]
Proposed tier coverage: [Tier 1 / Tier 2 / Tier 3]

Specific:
  Does this chapter address a specific named risk, framework, or discipline?
  [Yes / No / Partially — explain]

Measurable:
  Can student mastery of this chapter content be assessed via SMART learning outcomes?
  [Yes / No — explain assessment design]

Accurate:
  Is the source material current (within 12 months) and factually correct?
  [Yes / No / Stale — explain freshness]

Relevant:
  Does this chapter matter for Indian college students preparing for Indian-deployed AI work?
  [Yes / No / Tangentially — explain audience fit]

Time-bound:
  Can this chapter be taught within proposed hour budget?
  [Yes / No / Requires expansion — explain]

Decision:
  [INCLUDE in canon vX.X / DEFER to canon vX.X+1 / REJECT / MERGE with chapter X.X.X]
```

---

## 4. LEVEL 2 — LEARNING OUTCOME DESIGN

Every chapter in canon v1.0 must produce SMART learning outcomes for each tier where it appears.

### The three-tier learning outcome architecture

```mermaid
graph BT
    Chapter[Single Chapter Content] --> T1LO[Tier 1 Learning Outcomes<br/>Foundation Literacy]
    Chapter --> T2LO[Tier 2 Learning Outcomes<br/>Applied Mastery]
    Chapter --> T3LO[Tier 3 Learning Outcomes<br/>Architectural Specification]

    T1LO --> T1A[Tier 1 Assessment<br/>Multiple choice + short answer]
    T2LO --> T2A[Tier 2 Assessment<br/>Capstone-readiness checkpoint]
    T3LO --> T3A[Tier 3 Assessment<br/>Production-grade artefact]

    style Chapter fill:#FFD700,stroke:#000,stroke-width:3px
    style T1LO fill:#90EE90,stroke:#000,stroke-width:2px
    style T2LO fill:#87CEEB,stroke:#000,stroke-width:2px
    style T3LO fill:#FFB6C1,stroke:#000,stroke-width:2px
```

### Bloom's taxonomy alignment per tier

| Tier | Cognitive level (Bloom's taxonomy) | Verbs to use in learning outcomes |
|---|---|---|
| **Tier 1 — Foundation Literacy** | Remember + Understand + Apply (basic) | identify, describe, classify, list, recognise, summarise, recall |
| **Tier 2 — Applied Mastery** | Apply + Analyse + Evaluate | apply, analyse, compare, evaluate, select, prioritise, design, propose |
| **Tier 3 — Architectural Specification** | Evaluate + Create | architect, specify, defend, optimise, integrate, deploy, audit |

### SMART learning outcome template

Every learning outcome must include:
- **Verb** (from Bloom's per tier)
- **Object** (what knowledge / skill / artefact)
- **Condition** (under what circumstances / using what tools / for what audience)
- **Standard** (how mastery is measured)

**Example — Tier 1 outcome for Chapter 1.1.1 (MindFleet AI Risk Periodic Table):**
> By the end of Tier 1 Session 2, students will [identify] [the 8 categories of AI risk in the MindFleet AI Risk Periodic Table] [given a set of 10 real-world AI deployment scenarios] [with at least 80% classification accuracy].

**Example — Tier 2 outcome for Chapter 2.4.3 (Quintuple Governance Cycle™):**
> By the end of Tier 2 Session 8, students will [apply] [the Quintuple Governance Cycle™ to a real business AI deployment scenario] [using the chapter's worked-example template] [producing a documented governance flow covering the five canonical stages (Draft, Approve, Execute & Monitor, Audit, Learn), with the Audit stage treatment including rollback decision analysis where the action is reversible, evaluated against the chapter rubric].

**Example — Tier 3 outcome for Chapter 2.4.5 (Persona Mesh Architecture):**
> By the end of Tier 3 Week 6, students will [architect] [a persona mesh for a sample organisation with 5+ business processes] [using the MindFleet Persona Mesh Architecture framework + A2A protocol] [with documented persona registry, lead/specialist hierarchy, and inter-persona coordination flows, defended in a 30-minute oral review].

### Number of learning outcomes per chapter per tier

| Tier | Outcomes per chapter | Rationale |
|---|---|---|
| **Tier 1** | 2-4 outcomes | Foundation literacy — limited depth per chapter |
| **Tier 2** | 4-6 outcomes | Applied mastery — broader skill coverage |
| **Tier 3** | 6-10 outcomes | Architectural specification — deep, multi-dimensional |

---

## 5. ANTI-PATTERNS — LEARNING OUTCOMES THAT FAIL SMART

The following are common AI Governance learning outcomes that fail SMART. They will be rejected during chapter content review.

| Anti-pattern | Why it fails | Corrected version |
|---|---|---|
| "Students will understand AI ethics" | Specific (no), Measurable (no), Time-bound (no) | "By end of Session 3, students will identify the 5 principles of trustworthy AI from NIST AI RMF and apply them to 3 case scenarios with 80% accuracy" |
| "Students will be aware of AI risks" | Specific (no), Measurable (no) | "By end of Session 2, students will classify 10 AI deployment scenarios into the 8 MindFleet Risk Categories with at least 80% classification accuracy" |
| "Students will explore the 8-Layer Architecture" | Measurable (no), Standard (no) | "By end of Session 6, students will diagram the 8-Layer Architecture identifying each layer's primary function and dependency relationships, scored against the chapter rubric" |
| "Students will be familiar with DPDPA" | Specific (no), Measurable (no), Standard (no) | "By end of Session 9, students will identify which DPDPA provisions apply to a sample AI system handling Indian personal data, citing specific sections, with at least 75% provision-mapping accuracy" |
| "Students will discuss AI governance frameworks" | Specific (no), Measurable (no), Time-bound (no) | "By end of Session 7, students will compare NIST AI RMF, EU AI Act, and India AI Governance Guidelines on 5 named dimensions (risk taxonomy, mandatory requirements, enforcement mechanisms, sector applicability, implementation timeline), producing a comparative matrix" |

**Discipline rule:** Verbs like "understand," "be aware of," "explore," "be familiar with," "discuss" are red flags for SMART failure. They appear in chapter authoring drafts and must be rewritten before chapter lock.

---

## 6. ASSESSMENT DESIGN ALIGNMENT

SMART learning outcomes drive assessment design. Each outcome must have a corresponding assessment artefact:

| Tier | Outcome verb level | Assessment design |
|---|---|---|
| **Tier 1** | Identify, classify, describe | Multiple choice (10-15 questions) + short-answer (2-3 questions) per chapter |
| **Tier 2** | Apply, analyse, evaluate | Worked-example exercises + capstone-readiness checkpoint per chapter |
| **Tier 3** | Architect, specify, defend | Production-grade artefact + oral defence + portfolio integration |

**Capstone-readiness checkpoints (per Approval 6-B):** Each Tier 2 chapter embeds a checkpoint that connects to the vertical's capstone artefact:
- V1 chapters → AI Risk Register
- V2 chapters → Governance Architecture Specification
- V3 chapters → Data Governance Specification

The checkpoint is a small artefact produced during the chapter that becomes a building block of the final capstone.

---

## 7. CHAPTER AUTHORING WORKFLOW (How SMART Discipline Applies)

When Wave 3 chapter content authoring begins, every chapter MD file is produced via this workflow:

```mermaid
graph BT
    Start[Chapter Authoring Begins] --> Step1[Step 1: Confirm SMART Test Pass<br/>at chapter inclusion level]
    Step1 --> Step2[Step 2: Draft Tier 1 Learning Outcomes<br/>2-4 outcomes per Bloom's level]
    Step2 --> Step3[Step 3: Draft Tier 2 Learning Outcomes<br/>4-6 outcomes per Bloom's level]
    Step3 --> Step4[Step 4: Draft Tier 3 Outcomes if applicable<br/>6-10 outcomes per Bloom's level]
    Step4 --> Step5[Step 5: Anti-Pattern Check<br/>Reject vague verbs]
    Step5 --> Step6[Step 6: Assessment Alignment<br/>Each LO has assessment artefact]
    Step6 --> Step7[Step 7: Capstone Checkpoint<br/>For Tier 2 chapters]
    Step7 --> Step8[Step 8: Founder Review<br/>Sign-off before chapter lock]
    Step8 --> Lock[Chapter Locked at v1.0]

    style Start fill:#90EE90,stroke:#000,stroke-width:2px
    style Lock fill:#FFD700,stroke:#000,stroke-width:3px
```

**Per [[Authoring-Workload-Tracker]]:** Sharmila drafts; Founder reviews within 7 days. Chapters do not enter `status: locked` until SMART discipline confirmed.

---

## 8. SMART DISCIPLINE IN VAULT FILE TEMPLATES

Per the standard MD template approved during Wave 1, every chapter file includes an explicit SMART Test Pass Record section:

```markdown
## SMART Test Pass Record
- **Specific:** [How this chapter is specific]
- **Measurable:** [How chapter mastery is measured]
- **Accurate:** [Source material currency and factual basis]
- **Relevant:** [Connection to audience and capstone]
- **Time-bound:** [Hour budget compatibility]
```

This is non-decorative. It is the operational discipline checkpoint. A chapter without a completed SMART Test Pass Record cannot enter `status: locked`.

---

## 9. APPLICATION TO QUINTUPLE PROPRIETARY FRAMEWORKS (Layer C)

Layer C frameworks (8-Layer Architecture, LCM, Persona Mesh, etc.) face a specific SMART discipline challenge: they are foundational to Quintuple's company identity, but pedagogically must be teachable to students with no prior context.

**SMART discipline applied to Layer C authoring:**

- **Specific:** Each Quintuple framework must have a single, declarative one-paragraph statement of what it is. "MindFleet 8-Layer Architecture is the canonical specification of how a Governance-First AI system organises infrastructure, data, models, agents, governance, observability, and operations into 8 stable layers, with each layer's role and dependencies explicitly defined."
- **Measurable:** Each framework must be assessable via student artefact production. If students cannot apply it to a sample scenario, the framework is over-abstract.
- **Accurate:** Each framework reflects production deployment, not aspirational design. Examples drawn from real Quintuple operations (MYLK Factory, Thaarai/CHRO/CFO contracts).
- **Relevant:** Each framework connects to a specific governance, risk, or operational gap students will encounter in real Indian-deployed AI work.
- **Time-bound:** Each framework taught within chapter hour budget — not stretched to fill full course-equivalent depth.

**Failure mode to avoid:** Layer C chapters drifting into "philosophical exposition" territory that is dense, beautiful, but non-pedagogical. Founder authoring + Sharmila pedagogical review is the discipline preventing this.

---

## 10. CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0.1 | 2026-06-02 | Locked-doc amendment — GOV-CYC-5v6 + Founder-ratified 2026-06-02. Example Tier 2 learning outcome for Chapter 2.4.3: "6-Stage Governance Cycle" → "Quintuple Governance Cycle™"; stage list updated from "Draft, Approve, Execute, Monitor, Audit, and Rollback stages" (Rollback incorrectly listed as a stage) → five canonical stages (Draft, Approve, Execute & Monitor, Audit, Learn) with Rollback framed as contingent Audit operation per G2 §4 + §9. Frontmatter: version v1.0 → v1.0.1, last_updated → 2026-06-02. | Founder via Cowork (build-governance engine) |
| v1.0 | 2026-05-10 | Initial SMART Gatekeeping Methodology locked during Wave 1 Foundation Documentation | Foundation team |

---

> **End of SMART Gatekeeping Methodology.** Apply at every chapter authoring step. Reference [[Authoring-Workload-Tracker]] for owner discipline. Reference [[03_Three-Layer-Canon-Composition]] for Layer-specific applications.
