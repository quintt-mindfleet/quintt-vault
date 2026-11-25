# WS3.6.D1 — Tier 2 Capstone Integration Architecture
> **Version:** 1.1
> **Wave:** 3.6 Batch 7 — Option D Capstone Architecture Deep Dive
> **Document type:** Operational Synthesis — Integration Architecture
> **Author:** MindFleet Academy Chief Education Strategist
> **Integrates with:** WS2.5 Capstone Architecture, all 9 Tier 2 chapter capstone specifications
> **Status:** Canonical reference for institutional cohorts ≥150 students (SIASC October 2026 and subsequent institutional deployments). B2C cohorts ≤50 students governed by [[WS-T2-DT-00_Master-Programme-Architecture]].
> **Last updated:** 2026-05-22
> **Amended by:** Cowork per Founder Decision D1 Option A 2026-05-22

---

## DOCUMENT PURPOSE

This document solves one specific problem: **nine Tier 2 chapters have been authored, each with its own capstone specification, and they do not compose automatically into a coherent cohort capstone experience.**

A student cannot complete nine capstones in a 45-hour programme. An examiner panel cannot assess nine distinct artefact types against nine distinct rubrics in a single cohort defence. A trainer cannot mentor students simultaneously across nine divergent project scopes within the same classroom.

This document establishes the integration architecture that converts nine isolated capstone specifications into a single, cohesive, pathway-structured capstone system — designed for operational delivery at SIASC October 2026 and portable to every subsequent MindFleet Academy cohort.

**Cohort-type authority scope (amended 2026-05-22):** This document is the canonical Tier 2 capstone architecture for **institutional cohorts of 150 or more students**, including the SIASC October 2026 delivery and all subsequent institutional partner deployments. For B2C direct-enrolment cohorts of 50 students or fewer, the canonical reference is [[WS-T2-DT-00_Master-Programme-Architecture]]. The two documents are co-authoritative for their respective cohort types and do not conflict.

---

## SECTION 1 — THE COMPOSITION PROBLEM

### 1.1 What the nine chapter capstones specify

| Chapter | Capstone artefact specified |
|---|---|
| T2.V1.1.1 AI Risk Periodic Table | Risk Register for Real AI Deployment |
| T2.V2.4.1 Autonomous Enterprise | Category Positioning Defence Document |
| T2.V3.1.1 Eight Pillars of Data Governance | Data Governance Implementation Specification |
| T2.V3.2.1 DPDPA 2023 | DPDPA Operational Compliance Programme |
| T2.V3.2.2 RBI Master Direction | Banking IT Governance Programme |
| T2.V3.2.3 IRDAI Guidelines | Insurance Information Security Programme |
| T2.G2 Quintuple Governance Cycle | Complete Governance Cycle Operationalisation |
| T2.G3 Quintuple Protocol Stack | Complete Protocol Stack Operationalisation |
| T2.G1 Quintuple Persona Mesh | Complete Persona Mesh Specification |

### 1.2 Why these do not compose without integration architecture

**The volume problem.** Nine capstones at 9 hours of Tier 2 content each = 81 hours of content. Tier 2 is 45 hours. Even if content was compressed to fit 45 hours, students cannot produce nine portfolio-grade artefacts during a single academic programme.

**The coherence problem.** Each chapter capstone is self-contained. A student producing a Risk Register (V1.1.1) and separately producing a DPDPA Compliance Programme (V3.2.1) has produced two isolated artefacts. Neither demonstrates integrative mastery — the ability to reason across frameworks simultaneously, which is precisely what enterprise AI governance requires.

**The trainer bandwidth problem.** Mentoring nine distinct project types simultaneously across a cohort of 200–800 students (SIASC scale) requires nine distinct mentor competency profiles active simultaneously. This is operationally impossible in Year 1.

**The assessment consistency problem.** Nine chapter rubrics have been authored with broadly consistent structure (5-dimension rubric per chapter) but with chapter-specific content criteria. Without a unified scoring calibration, two examiners from different chapters will apply different implicit standards when scoring. The co-branded certificate loses credibility if cohort-wide grading consistency cannot be defended.

**The diversity problem.** SIASC's Tier 2 cohort spans BCA, BSc CS/IT, Commerce, Business Administration, Sciences, and Arts streams. A capstone artefact designed for BCA technical depth is inaccessible to a Commerce student. A capstone designed for Commerce accessibility is insufficiently rigorous for a BCA student. Without pathway differentiation, the programme either under-serves technical students or excludes non-technical students.

### 1.3 The integration architecture solution

A single-capstone, pathway-structured system:

1. **Each student completes one integrated capstone** — not nine, not one per chapter. One.
2. **Each capstone is pathway-defined** — the pathway determines which 3–4 chapters the capstone synthesises.
3. **Each pathway has a unified capstone brief** — one problem context that requires frameworks from all pathway chapters to address.
4. **The brief has stream adaptations** — the same pathway brief is rendered in a technical variant and a business/strategy variant, ensuring stream-appropriate access without compromising rigour.
5. **Assessment uses a unified 5-dimension rubric** — pathway-specific content criteria nested within a consistent scoring architecture.

---

## SECTION 2 — COHORT CAPSTONE EXPERIENCE DESIGN

### 2.1 The 15-session Tier 2 programme structure for SIASC October 2026

The 45-hour Tier 2 programme (15 sessions × 3 hours) is structured in four phases:

| Phase | Sessions | Hours | Mode | Purpose |
|---|---|---|---|---|
| **Phase 1 — Common Tier 2 Foundation** | 1–9 | 27 hours | All students together | Deliver 3 core chapters at Tier 2 depth universally |
| **Phase 2 — Pathway Differentiation** | 10–12 | 9 hours | Students split by pathway | Deliver pathway-specific Tier 2 content |
| **Phase 3 — Capstone Development** | 13–14 | 6 hours | Pathway groups with mentors | Scoping, drafting, mentor review |
| **Phase 4 — Capstone Defence** | 15 | 3 hours | Examiner panel | Formal defence and scoring |

**Total:** 45 hours across 15 sessions.

### 2.2 Phase 1 — Common Tier 2 Foundation (Sessions 1–9)

All students attend together. Three chapters delivered at full Tier 2 depth.

**Why these three chapters are universal:**

| Chapter | Rationale for universal delivery |
|---|---|
| **T2.V1.1.1 AI Risk Periodic Table** (Sessions 1–3) | Risk literacy is the foundation every AI practitioner needs regardless of sector or role. Accessible to all streams at Tier 2 depth. Directly links to every pathway's capstone. |
| **T2.V3.1.1 Eight Pillars of Data Governance** (Sessions 4–6) | Data governance is the prerequisite infrastructure for all AI systems. The Eight Pillars framework is accessible, concrete, and directly applicable to all capstone briefs. |
| **T2.G2 Quintuple Governance Cycle** (Sessions 7–9) | The Governance Cycle is MindFleet Academy's proprietary integrative framework. It connects risk, data, and AI operations into one coherent operating model. All four pathways reference it in their capstone briefs. Anchors the live system walkthrough. |

**Trainer note:** Sessions 7–9 (G2 Governance Cycle) require Quintuple deployment-experienced facilitation. Per T2.G2 authoring specification, founder + Sharmila co-facilitation is the canonical approach for SIASC October 2026. This is non-negotiable for Phase 1 integrity.

**Pedagogical sequence logic:** Phase 1 delivers in dependency order — Risk literacy → Data foundations → Governance operating model. A student who completes Phase 1 can reason about AI deployment risks (what can go wrong), assess data governance maturity (what the AI system is built on), and understand how a governance cycle manages the full AI lifecycle (how it all operates in practice). Phase 2 and the capstone build on this foundation.

### 2.3 Phase 2 — Pathway Differentiation (Sessions 10–12)

Students select their pathway at the end of Session 9. Pathway groups separate for Sessions 10–12.

Each pathway receives 3 sessions × 3 hours = 9 hours of pathway-specific Tier 2 content.

**Pathway content assignments:**

| Pathway | Sessions 10–12 content | Chapter(s) delivered |
|---|---|---|
| **Pathway 1: AI Governance Foundations** | DPDPA 2023 operational depth | T2.V3.2.1 (3 sessions) |
| **Pathway 2: BFSI Governance** | RBI Master Direction (2 sessions) + IRDAI Guidelines overview (1 session) | T2.V3.2.2 primary + T2.V3.2.3 introduction |
| **Pathway 3: AI Operations & Infrastructure** | Persona Mesh (1.5 sessions) + Protocol Stack (1.5 sessions) | T2.G1 + T2.G3 combined |
| **Pathway 4: Enterprise AI Strategy** | Autonomous Enterprise category architecture and defence | T2.V2.4.1 (3 sessions) |

**Trainer note:** Pathway 2 (BFSI) requires sector-operational experience (DPO/CISO/regulatory consulting profile). Pathway 3 (AI Operations) requires Quintuple deployment experience. Pathway 1 and Pathway 4 can be delivered by framework-operational profile trainers.

**Pathway assignment guidance for SIASC (recommended, not mandatory):**

| Stream | Recommended pathway | Rationale |
|---|---|---|
| BCA / BSc CS / BSc IT | Pathway 3 (AI Operations) | Technical architecture content accessible; most direct career relevance |
| B.Com / BBA / MBA | Pathway 2 (BFSI) or Pathway 4 (Strategy) | Business-contextualised regulatory and strategic content |
| BSc Sciences | Pathway 1 (AI Governance Foundations) or Pathway 4 | Analytical rigour applied to governance; sector-neutral |
| BA / Humanities | Pathway 1 (AI Governance Foundations) or Pathway 4 | Accessible frameworks; societal/ethical framing available |

Students may choose against the recommended pathway if they can demonstrate rationale. Mandatory re-direction only if the student lacks prerequisite literacy (e.g., a student with no quantitative background attempting Pathway 2 RBI content without foundation).

### 2.4 Phase 3 — Capstone Development (Sessions 13–14)

**Session 13 (3 hours): Capstone Scoping and Methodology Design**

All pathway groups work simultaneously but in separate areas of the room (or in separate rooms if available).

Structure per pathway group:
- 0:00–0:30 — Pathway capstone brief presented and clarified by mentor
- 0:30–1:30 — Students read the brief, select their business context (from provided menu or propose own), and complete the Capstone Scoping Template (Appendix A)
- 1:30–2:30 — Mentor reviews scoping templates; group identifies methodology choices and documents reasoning
- 2:30–3:00 — Mentor feedback session; each student leaves with a confirmed scope and a 1-page methodology note

**Deliverable from Session 13:** Completed Capstone Scoping Template (approved by pathway mentor). No scope may proceed to Session 14 without mentor sign-off.

**Session 14 (3 hours): Draft Development and Mentor Review**

Structure per pathway group:
- 0:00–1:30 — Structured drafting time (students work on their capstone artefact; mentor circulates)
- 1:30–2:30 — Structured mentor review: each student presents draft to mentor in a 5-minute standing review; mentor provides written notes on two required improvements and one extension opportunity
- 2:30–3:00 — Students refine draft based on mentor notes; confirm defence slot and final artefact submission time

**Deliverable from Session 14:** Working draft of capstone artefact + mentor review notes. Final artefact submitted 24 hours before Session 15 (defence). Late submission results in deferred defence (not failure).

### 2.5 Phase 4 — Capstone Defence (Session 15)

Session 15 runs as a panel defence. Details in WS3.6.D4 (Capstone Defence Protocol).

Structure summary:
- Duration: 3 hours total
- Format: 25-minute defence per student (20-minute presentation + Q&A, 5-minute panel deliberation)
- Panel: 1 Quintuple representative + 1 college faculty co-examiner
- Grouping: 5–6 students per 3-hour slot, grouped by pathway
- Large cohorts: multiple simultaneous rooms with separate panels

**Operational constraint for SIASC:** If cohort size is 800 students and all defences run in Session 15, the college needs 6–8 simultaneous defence rooms (5–6 students per room × 3 hours = 5–6 students per panel per 3-hour session). This requires 6–8 Quintuple representatives + 6–8 faculty co-examiners simultaneously available. For SIASC Year 1, the recommendation is to stagger defences across 2–3 days around Session 15 timing. Examiner bandwidth is the binding constraint — plan ahead.

---

## SECTION 3 — PATHWAY ARCHITECTURE

### 3.1 Pathway 1: AI Governance Foundations

**Designed for:** All streams. The universal pathway. Recommended for Sciences, Arts, and mixed-stream cohorts.

**Chapter composition:**
- Phase 1 common: T2.V1.1.1 + T2.V3.1.1 + T2.G2 (universally delivered)
- Phase 2 specific: T2.V3.2.1 DPDPA 2023

**Integrated learning outcome:** The student can assess AI deployment risk across a business context, evaluate the data governance foundations required, map the deployment against the Quintuple Governance Cycle, and identify DPDPA obligations that apply — producing a coherent governance brief that connects all four frameworks.

**Capstone brief (unified):** Design a Governance-First AI Deployment Plan for [specified business context]. Your plan must demonstrate: (a) a risk-classified AI risk register drawn from the AI Risk Periodic Table, (b) a data governance readiness assessment using the Eight Pillars, (c) a Governance Cycle implementation map specifying gates at each stage, and (d) a DPDPA compliance obligation register with implementation actions.

**Stream adaptations:**
- *Technical variant (BCA/CS):* Business context is a tech-enabled startup deploying a customer-facing AI system. Technical architecture references expected in data governance and governance cycle sections.
- *Business variant (Commerce/BBA):* Business context is a mid-size FMCG or distribution company considering AI for operations. Financial risk and compliance cost framing expected.
- *Applied variant (Sciences/Arts):* Business context is a healthcare NGO or public service organisation considering AI for beneficiary management. Societal risk and ethical governance framing expected.

**Prerequisite check:** Students must have completed Phase 1 (Sessions 1–9). No additional prerequisites.

**Mentor profile required:** Framework-operational experience trainer. Quintuple deployment experience not required for this pathway.

---

### 3.2 Pathway 2: BFSI Governance

**Designed for:** Commerce, BBA, B.Com, MBA streams. Secondary: BCA/CS students interested in fintech or regulatory technology.

**Chapter composition:**
- Phase 1 common: T2.V1.1.1 + T2.V3.1.1 + T2.G2
- Phase 2 specific: T2.V3.2.2 RBI Master Direction (primary) + T2.V3.2.3 IRDAI Guidelines (introduced)

**Integrated learning outcome:** The student can classify AI risk in a BFSI context, assess data governance requirements under RBI and IRDAI expectations, apply the Governance Cycle to a regulated AI deployment, and produce a compliance programme that could withstand regulatory inspection.

**Capstone brief (unified):** Design an AI Governance Compliance Programme for [specified BFSI organisation type — bank, NBFC, or insurance company]. Your programme must demonstrate: (a) an AI risk register with BFSI-specific risk classifications, (b) data governance controls mapped against RBI/IRDAI requirements, (c) a governance lifecycle map with regulatory reporting triggers at each stage, and (d) an inspection-readiness assessment with documented evidence requirements.

**Stream adaptations:**
- *Banking variant:* Organisation is a mid-size private sector bank deploying AI for credit risk scoring. RBI Master Direction on IT Governance is the primary regulatory anchor.
- *Insurance variant:* Organisation is a general insurance company deploying AI for claims processing. IRDAI Information and Cyber Security Guidelines is the primary regulatory anchor.
- *NBFC/Fintech variant:* Organisation is a licensed NBFC deploying an AI-assisted collections system. RBI + DPDPA dual compliance is the regulatory anchor.

**Prerequisite check:** Students must have completed Phase 1 (Sessions 1–9). Familiarity with basic financial services operations is helpful but not required — the capstone brief provides context.

**Mentor profile required:** Sector-operational experience trainer (DPO, CISO, regulatory consulting). This is the most constrained trainer profile. For SIASC Year 1, the founder must personally review the trainer assigned to this pathway before SIASC engagement begins.

---

### 3.3 Pathway 3: AI Operations & Infrastructure

**Designed for:** BCA, BSc CS, BSc IT streams. The most technically demanding pathway.

**Chapter composition:**
- Phase 1 common: T2.V1.1.1 + T2.V3.1.1 + T2.G2
- Phase 2 specific: T2.G1 Quintuple Persona Mesh (1.5 sessions) + T2.G3 Quintuple Protocol Stack (1.5 sessions)

**Integrated learning outcome:** The student can classify operational risk in a multi-agent AI deployment, assess data architecture requirements for a governed AI system, apply the Governance Cycle to a live multi-persona deployment, specify persona authority boundaries and coordination architecture, and design a protocol stack that prevents governance failure modes.

**Capstone brief (unified):** Design a Governance-First AI Agent Architecture for [specified enterprise deployment context]. Your architecture must demonstrate: (a) a risk register identifying failure modes across the agent stack, (b) data governance requirements for the agent's operational data environment, (c) a Governance Cycle implementation map with human oversight gates, (d) a persona authority specification with boundary conditions and escalation paths, and (e) a protocol stack specification with failure mode safeguards.

**Stream adaptations:**
- *Distribution/operations variant:* Enterprise is a B2B distributor deploying an AI COO persona for dispatch and inventory governance. (Direct MindFleet/Thaarai analogue — use with MYLK Factory anonymisation.)
- *Healthcare variant:* Enterprise is a hospital group deploying an AI scheduling and resource allocation agent. Governance complexity in patient safety context.
- *Retail variant:* Enterprise is a retail chain deploying an AI demand forecasting and procurement agent. Multi-system integration and data quality challenges.

**Prerequisite check:** Students must have completed Phase 1 (Sessions 1–9) including G2 Governance Cycle. Phase 2 Sessions 10–12 (G1 + G3 content) must be completed before capstone scoping. No formal coding requirement — architecture thinking, not implementation.

**Mentor profile required:** Quintuple deployment experience. For SIASC October 2026: founder + Sharmila co-facilitation. This is non-negotiable. The G1 and G3 case studies are deployment-anchored and cannot be authentically facilitated without production system exposure.

**Important note for SIASC Year 1:** This pathway requires two trainer profiles — framework-operational for Phase 1 and Quintuple deployment-experienced for Phase 2. Ensure the Quintuple representative is physically present for all Phase 2 sessions for this pathway group. Scheduling this is the critical operational constraint for this pathway.

---

### 3.4 Pathway 4: Enterprise AI Strategy

**Designed for:** Commerce, BA, BBA, MBA, and mixed-stream students interested in business strategy, consulting, or entrepreneurship. Also suitable for technically inclined students who want to build business strategy skills alongside technical depth.

**Chapter composition:**
- Phase 1 common: T2.V1.1.1 + T2.V3.1.1 + T2.G2
- Phase 2 specific: T2.V2.4.1 Autonomous Enterprise (3 sessions)

**Integrated learning outcome:** The student can analyse an enterprise's AI readiness through a risk and governance lens, construct a strategic case for Governance-First AI adoption, apply the Autonomous Enterprise category framework to a real business context, and produce a transformation brief that a senior leadership team could act on.

**Capstone brief (unified):** Construct and defend an Autonomous Enterprise Transformation Brief for [specified business context]. Your brief must demonstrate: (a) an AI readiness risk assessment using the AI Risk Periodic Table, (b) a data governance current-state gap analysis using the Eight Pillars, (c) a Governance Cycle implementation roadmap for the transformation, and (d) a strategic positioning argument for why Governance-First AI adoption produces competitive advantage for this specific business — including a category claim defence against twelve canonical skeptic questions.

**Stream adaptations:**
- *Business transformation variant (Commerce/BBA):* Business context is a traditional manufacturing or distribution business considering AI-led operational transformation. Financial business case required.
- *Startup/entrepreneurship variant:* Business context is a founder building a new AI-native enterprise in a specified sector. Investor narrative framing expected.
- *Public sector variant (Arts/Social Sciences):* Business context is a government department or public institution considering AI adoption. Policy rationale and public interest governance framing expected.

**Prerequisite check:** Students must have completed Phase 1 (Sessions 1–9) and Phase 2 Pathway 4 sessions (V2.4.1 Autonomous Enterprise). The twelve canonical skeptic questions (from T2.V2.4.1) are the adversarial framework for the capstone defence — students must be familiar with them before their defence.

**Mentor profile required:** Framework-operational experience trainer. The Autonomous Enterprise chapter requires familiarity with Quintuple's category vocabulary (LCM, 8-Layer Architecture, Governance-First positioning) — trainer must have studied the Quintuple canon and be able to represent it credibly, but does not require live deployment experience.

---

## SECTION 4 — CAPSTONE ARTEFACT SPECIFICATIONS

### 4.1 The integrated capstone artefact

Each pathway produces one capstone artefact. The artefact is a professional document produced to a standard that could credibly appear in a business or regulatory context.

**Common artefact requirements across all pathways:**

| Requirement | Specification |
|---|---|
| Length | 15–25 pages (excluding appendices) |
| Format | Structured professional document with section headers, tables where appropriate, no filler prose |
| Business context | Named fictitious organisation (or real organisation with mentor approval) with specified sector, size, and AI deployment scenario |
| Framework citations | Every framework claim must cite the canonical MindFleet Academy chapter (e.g., "Per the AI Risk Periodic Table [V1.1.1], this deployment is classified as Model Risk Category 3 at Severity Level 4...") |
| Honest uncertainty | Where the student does not have information to make a definitive determination, they must document their reasoning approach and state what additional data they would require — not fabricate a conclusion |
| Examiner defensibility | The artefact must be the student's own reasoning. Panel examiners will probe the reasoning process, not the conclusion. A correct conclusion that the student cannot defend will receive lower marks than a defensible conclusion that is directionally correct. |

### 4.2 Artefact components by pathway

**Pathway 1 — AI Governance Foundations:**
1. Business context description (1–2 pages)
2. AI Risk Register (table format, minimum 15 risks, classified by category and severity)
3. Eight Pillars maturity assessment (current-state assessment + gap analysis)
4. Governance Cycle implementation map (stage-by-stage with governance gates and human oversight points specified)
5. DPDPA obligation register (applicable obligations identified, mapped to implementation actions)
6. Integrated governance brief (executive summary synthesising all four sections into an actionable recommendation — 2–3 pages)

**Pathway 2 — BFSI Governance:**
1. BFSI business context description (1–2 pages)
2. AI risk register (minimum 15 risks, with BFSI-specific risk categories emphasised)
3. Data governance controls mapping (Eight Pillars mapped against RBI/IRDAI requirements)
4. Governance lifecycle map with regulatory triggers (which regulatory reporting obligations activate at which governance stage)
5. Inspection readiness assessment (documented evidence requirements per regulatory standard)
6. Compliance programme executive summary (actionable programme structure — 2–3 pages)

**Pathway 3 — AI Operations & Infrastructure:**
1. Enterprise deployment context (1–2 pages — agent architecture design problem specified)
2. Agent failure mode risk register (minimum 15 failure modes across agent stack, risk-classified)
3. Data architecture specification (what governed data environment the agent requires — Eight Pillars applied)
4. Governance Cycle implementation map (human oversight gates at each stage of agent lifecycle)
5. Persona authority specification (authority boundaries, edge cases, escalation paths — per T2.G1 methodology)
6. Protocol stack specification (which protocols govern which agent interactions, and failure mode safeguards)
7. Architecture brief (integrated recommendation — 2–3 pages)

**Pathway 4 — Enterprise AI Strategy:**
1. Business context description (1–2 pages)
2. AI readiness risk assessment (minimum 15 risks, categorised by transformation readiness impact)
3. Eight Pillars current-state gap analysis (gap scored, prioritised, sequenced)
4. Governance Cycle transformation roadmap (stage-by-stage transformation with governance gates)
5. Autonomous Enterprise category claim (structured argument for why this business can legitimately claim an Autonomous Enterprise transformation trajectory — with pre-empted responses to 6 of the 12 canonical skeptic questions)
6. Executive transformation brief (investor/board-ready narrative — 2–3 pages)

---

## SECTION 5 — INTEGRATION WITH WS2.5 CAPSTONE ARCHITECTURE

This document supersedes the general capstone design in WS2.5 for Tier 2. WS2.5 remains canonical for:
- Tier 1 capstone experience design (not addressed here)
- Tier 3 Builder Cohort capstone design (not yet authored — Wave 3.7+)
- General principles of capstone pedagogy referenced in WS2.5

**The specific integration points:**

| WS2.5 element | Status in WS3.6.D1 |
|---|---|
| Capstone as portfolio-grade artefact | Confirmed and operationalised across all 4 pathways |
| Quintuple engineer mentorship | Operationalised in Phase 3 mentor model; Quintuple representative requirement specified per pathway |
| Co-branded certification gate | Capstone defence is the certification gate — pass at defence = certificate eligibility |
| Live system access hook | Pathway 3 (AI Operations) explicitly anchors to MindFleet architecture; Pathway 1 and 4 reference Governance Cycle from MindFleet operational experience |
| Capstone as internship eligibility signal | Pathway 3 capstone scores are the primary signal for Tier 3 Builder Cohort selection at SIASC; Pathway 2 BFSI scores are secondary signal |

---

## SECTION 6 — OPERATIONAL CONSTRAINTS AND RISK REGISTER

### 6.1 Binding operational constraints for SIASC October 2026

| Constraint | Impact | Mitigation |
|---|---|---|
| **Examiner bandwidth** — 800 students × 25 min = 20,000 examiner-minutes = 333 examiner-hours. If defences run over 3 days (6 hours/day of panel time), need 18+ examiner-days. At 2 examiners per panel = 36 examiner-days minimum. | Severe if underestimated. | Stagger defences across 5–7 working days. Plan examiner roster 6 weeks before Session 15. Begin examiner recruitment/training in parallel with Session 1 delivery. |
| **Quintuple deployment-experienced facilitation** — Phase 1 Sessions 7–9 (G2) and Phase 2 Pathway 3 (G1 + G3) require founder or Sharmila presence. This represents founder time of 9 hours (Phase 1 G2 delivery for all students) + 9 hours (Pathway 3 differentiation) = 18 hours per SIASC cohort. This is above the 8 hours/week cap if compressed into a single week. | Moderate if scheduled correctly; severe if compressed. | Spread G2 delivery across 3 weeks minimum. Schedule Pathway 3 Phase 2 delivery across 2 weeks. Total founder commitment is 18 hours spread over 5–7 weeks — within budget. |
| **Trainer qualification gap** — Pathway 2 BFSI requires sector-operational trainer not yet confirmed in pipeline. | High risk for SIASC October 2026 if not resolved. | Sharmila trainer recruitment to prioritise DPO/CISO/regulatory consulting profile within 60 days. If not resolved, Pathway 2 BFSI becomes Pathway 2 Governance-first (using DPDPA only, not RBI/IRDAI depth) for Year 1. |
| **Cohort pathway splitting** — physical logistics of splitting 800 students into 4 pathway groups for Sessions 10–12 requires 4 simultaneous rooms + 4 trainer teams. | Manageable with advance planning. | Pathway assignment completed at end of Session 9. Room allocation communicated 1 week before Session 10. College SPOC owns logistics. |
| **Capstone scope quality** — Session 13 is the first point where individual student quality variance becomes visible. Low-quality scoping (too vague, too ambitious, wrong framework application) must be caught and corrected in Session 13, not Session 14. | Moderate — recoverable if mentor is disciplined in Session 13. | Session 13 mentor must approve each scoping template before student proceeds. No exceptions. The Capstone Scoping Template (Appendix A below) is the quality gate instrument. |

### 6.2 Risk register

| Risk | Probability | Severity | Trigger | Mitigation |
|---|---|---|---|---|
| Trainer for Pathway 2 not qualified | High (Year 1) | High | Pathway 2 offered without DPO/CISO trainer confirmed | Pathway 2 defaults to Pathway 1 variant for Year 1; BFSI depth deferred to Year 2 when trained trainer available |
| Defence examiner shortage | Medium | High | Cohort of 800 with insufficient examiner roster | Examiner training (WS3.6.D3) completed 4 weeks before Session 14; roster of trained examiners confirmed 2 weeks before Session 14 |
| Student selects wrong pathway | Low | Medium | BCA student selects Pathway 4 Strategy; Commerce student selects Pathway 3 Operations | Pathway recommendation communicated clearly at Session 9; mandatory mentor check-in within first 30 minutes of Session 10 to confirm fit |
| Capstone scope too narrow | Medium | Medium | Student scopes a capstone that only requires one framework, not integrated synthesis | Session 13 mentor approval gate; scoping template requires evidence of multi-framework integration at scoping stage |
| Founder time overrun | Medium | High | G2 delivery + Pathway 3 facilitation + defence examiner roles compress into insufficient calendar time | Schedule G2 delivery (Sessions 7–9) across 3 separate weeks; Pathway 3 facilitation (Sessions 10–12) across 2 separate weeks; Quintuple representatives other than founder trained for examiner role |

---

## APPENDIX A — CAPSTONE SCOPING TEMPLATE

To be completed by student at Session 13. Mentor sign-off required before student proceeds.

```
MINDFLEET ACADEMY — TIER 2 CAPSTONE SCOPING TEMPLATE

Student name:
Department / stream:
Pathway selected:

PART 1 — BUSINESS CONTEXT

Organisation name (fictitious or real with mentor approval):
Sector:
Size (approximate — employees, revenue range, geography):
AI deployment being governed (describe in 2–3 sentences):
Why this business context? (What makes it credible and interesting for this analysis?):

PART 2 — FRAMEWORK MAPPING

For each chapter in your pathway, state how it will apply to your chosen context:
[ Chapter 1 — e.g., V1.1.1 AI Risk Periodic Table ]: How will you apply this framework to your business context?
[ Chapter 2 — e.g., V3.1.1 Eight Pillars ]: How will you apply this framework?
[ Chapter 3 — e.g., G2 Governance Cycle ]: How will you apply this framework?
[ Chapter 4 — pathway-specific ]: How will you apply this framework?

PART 3 — CAPSTONE ARTEFACT STRUCTURE

Which sections of the pathway capstone brief will you produce?
(List each section and confirm you understand what it requires):

PART 4 — HONEST UNCERTAINTY DECLARATION

What aspects of your chosen context are you uncertain about?
What information would you need to verify before making a definitive determination?
How will you handle this uncertainty in your artefact? (State your approach — do not hide it):

PART 5 — EXTENSION OPPORTUNITY

If your capstone demonstrates all required elements, what additional depth or cross-framework analysis would you want to attempt?

MENTOR SIGN-OFF:
Approved / Requires revision (circle one)
Revision instructions (if applicable):
Mentor name:
Date:
```

---

## APPENDIX B — COHORT CALENDAR TEMPLATE

For scheduling use by college SPOC and Sharmila. Populate with actual SIASC academic calendar dates.

| Session | Phase | Content | Mode | Trainer required | Founder required |
|---|---|---|---|---|---|
| 1 | Phase 1 | T2.V1.1.1 Session 1 — Multi-Risk Assessment Under Ambiguity | All students | Framework-operational | No |
| 2 | Phase 1 | T2.V1.1.1 Session 2 — Risk Prioritisation Under Stakeholder Pressure | All students | Framework-operational | No |
| 3 | Phase 1 | T2.V1.1.1 Session 3 — Audit-Grade Risk Artefact Production | All students | Framework-operational | No |
| 4 | Phase 1 | T2.V3.1.1 Session 1 — Pillar Implementation Choices Under Constraint | All students | Framework-operational | No |
| 5 | Phase 1 | T2.V3.1.1 Session 2 — Pillar Integration and Interaction Effects | All students | Framework-operational | No |
| 6 | Phase 1 | T2.V3.1.1 Session 3 — Implementation Specification for Engineering | All students | Framework-operational | No |
| 7 | Phase 1 | T2.G2 Session 1 — Stage 1–2 Operational Mastery | All students | **Deployment-experienced + Founder** | **YES** |
| 8 | Phase 1 | T2.G2 Session 2 — Stage 3–4 Operational Mastery | All students | **Deployment-experienced + Founder** | **YES** |
| 9 | Phase 1 | T2.G2 Session 3 — Stage 5 and Cross-Stage Integration + Pathway assignment | All students | **Deployment-experienced + Founder** | **YES** |
| 10 | Phase 2 | Pathway-specific differentiation (Session 1 of 3) | Pathway groups | Pathway-specific trainer | P3 only |
| 11 | Phase 2 | Pathway-specific differentiation (Session 2 of 3) | Pathway groups | Pathway-specific trainer | P3 only |
| 12 | Phase 2 | Pathway-specific differentiation (Session 3 of 3) | Pathway groups | Pathway-specific trainer | P3 only |
| 13 | Phase 3 | Capstone scoping and methodology design | Pathway groups | Pathway mentor | P3 only |
| 14 | Phase 3 | Draft development and mentor review | Pathway groups | Pathway mentor | P3 only |
| 15 | Phase 4 | Capstone defence (panel) | Pathway groups | Examiner panel | Panel member |

*Note: For large cohorts (800+ students), Session 15 defences stagger across multiple days. Calendar template to be expanded accordingly.*

---

> **Document status:** v1.1 LOCKED
> **Integrates with:** WS2.5 (Capstone Architecture), WS3.6.D2 (Pathways), WS3.6.D3 (Examiner Training), WS3.6.D4 (Defence Protocol)
> **Co-authoritative with:** [[WS-T2-DT-00_Master-Programme-Architecture]] (B2C cohorts ≤50 students)
> **Next document:** WS3.6.D2 Capstone Selection Pathways (pending quality gate confirmation)

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.1 | 2026-05-22 | §1 amended: cohort-type authority scope added. This document now explicitly governs institutional cohorts ≥150 students. B2C cohorts ≤50 students governed by [[WS-T2-DT-00_Master-Programme-Architecture]]. Decision: Founder (AG), Session 5, MindFleet for Quintuple Build. | Cowork |
| v1.0 | May 2026 | Initial locked version. Canonical Tier 2 capstone integration architecture authored for SIASC October 2026 delivery. | MindFleet Academy Chief Education Strategist |
