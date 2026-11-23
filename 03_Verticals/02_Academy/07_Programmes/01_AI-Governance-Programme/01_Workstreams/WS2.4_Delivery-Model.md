---
title: WS2.4 — Delivery Model
type: workstream-output
status: documented (3 LOCKED + 5 PROPOSED)
canon_version: v1.0
last_updated: 2026-05-10
owner: Founder + Education Lead
priority: P1-anchor
tags: [workstream, delivery, pedagogy, FDP, trainer-certification, LSW, capstone, QA, locked, proposed]
related:
  - "[[01_Academy-Blueprint]]"
  - "[[03_Three-Layer-Canon-Composition]]"
  - "[[04_SMART-Gatekeeping-Methodology]]"
  - "[[05_Five-Year-Operating-Arc]]"
  - "[[Canon-Decisions-Log]]"
  - "[[Open-Questions-Register]]"
---

# Workstream 2.4 — Delivery Model

> **Purpose:** Defines HOW the MindFleet Academy Canon is delivered to achieve Stanford/Oxford-comparable pedagogical outcomes in Indian Tier-2/3 colleges. Eight decisions across session architecture, practitioner-led delivery, co-teaching, trainer certification, FDP, Live System Walkthroughs, capstone mentorship, and quality assurance.
>
> **Status:** Documented per Mode A operating discipline. 3 decisions LOCKED at v1.0 (atomic, downstream-cascading). 5 decisions PROPOSED at v1.0 (operational refinements that benefit from execution-informed iteration).

---

## 1. STRATEGIC FRAMING

### The structural tension WS2.4 resolves

MindFleet Academy must construct a hybrid delivery model that solves four problems simultaneously:

| Problem | Source | Constraint |
|---|---|---|
| Canonical-grade pedagogical substance | Stanford / Oxford / MIT bar | Case method + project-based + interdisciplinary required |
| Indian Tier-2/3 operational reality | SIASC + 61% untrained Tier-2 faculty data | FDP must bridge AI literacy gap; cannot assume baseline |
| Faculty multiplier scalability | Wadhwani Foundation pattern | Cascade Master Trainer → Faculty → Students |
| Practitioner-led authenticity | Quintuple's locked positioning | Engineers/operators anchor; cannot be subcontracted |

No reference model resolves all four. The MindFleet Academy delivery model is built from first principles around the intersection.

### Research grounding — six findings

| # | Source | Finding |
|---|---|---|
| F1 | Stanford HAI + MIT SERC | Case-study method + capstone projects + interdisciplinary teaching are dominant in elite AI governance education. Peer-reviewed cases open-access, CC-licensed |
| F2 | Wadhwani Foundation | Cascading multiplier: 8-15 Master Trainers per university train 70-110 students; faculty are universities' own; eContent + tracking platform provided; ToT cycles 2-6 days virtual + physical |
| F3 | Naan Mudhalvan EoI 2026-27 | 45-60 hrs offline in-person, credit-embedded, 5-day FDP free, LMS API-integrated, mandatory hackathon, weekly AMA, outcome-based payment |
| F4 | AI Governance pedagogy literature (arxiv 2509.06176) | Five proven principles: Integrated Ethics / Stakeholder Engagement / Breadth of Content / Pedagogical Diversity / Policy and Governance practical exercises |
| F5 | Anthropic Academy | 13 courses, self-paced, video + interactive + quizzes, certificate on completion, CC-licensed, "AI Fluency" framework co-developed with academic partners |
| F6 | Indian Tier-2/3 reality (Varthana 2024, AI4India report 2026) | 61% of Tier-2 college faculty teach without specialised training; infrastructure gaps + digital divide + faculty upskilling are structural constraints |

**The single most important finding:** F6. The 61% statistic changes the FDP design problem. FDP must build AI literacy AND certify on Academy content in 6 days, not assume baseline.

---

## 2. THE EIGHT DELIVERY MODEL DECISIONS

```mermaid
graph BT
    F[Delivery Model Foundation] --> Q1[Q1 Session Structure<br/>LOCKED]
    F --> Q2[Q2 Practitioner-Led<br/>PROPOSED]
    F --> Q3[Q3 Co-Teaching<br/>PROPOSED]
    F --> Q4[Q4 Trainer Cert<br/>LOCKED]
    F --> Q5[Q5 FDP Architecture<br/>LOCKED]
    F --> Q6[Q6 LSW Scope<br/>PROPOSED]
    F --> Q7[Q7 Capstone Mentorship<br/>PROPOSED]
    F --> Q8[Q8 QA Mechanisms<br/>PROPOSED]

    Q1 --> Canon[Wave 3 Chapter Authoring]
    Q4 --> Canon
    Q5 --> Canon
    Q2 --> Ops[Year 1 SIASC Execution]
    Q3 --> Ops
    Q6 --> Ops
    Q7 --> Ops
    Q8 --> Ops

    style F fill:#FFD700,stroke:#000,stroke-width:3px
    style Q1 fill:#90EE90,stroke:#000,stroke-width:2px
    style Q4 fill:#90EE90,stroke:#000,stroke-width:2px
    style Q5 fill:#90EE90,stroke:#000,stroke-width:2px
    style Q2 fill:#FFE4B5,stroke:#000,stroke-width:2px
    style Q3 fill:#FFE4B5,stroke:#000,stroke-width:2px
    style Q6 fill:#FFE4B5,stroke:#000,stroke-width:2px
    style Q7 fill:#FFE4B5,stroke:#000,stroke-width:2px
    style Q8 fill:#FFE4B5,stroke:#000,stroke-width:2px
    style Canon fill:#FFB6C1,stroke:#000,stroke-width:2px
    style Ops fill:#FFB6C1,stroke:#000,stroke-width:2px
```

**Legend:** 🟢 LOCKED v1.0 (atomic, cannot be PROPOSED without breaking downstream work) · 🟡 PROPOSED v1.0 (benefits from execution-informed iteration)

---

## 3. Q1 — CANONICAL SESSION STRUCTURE (🟢 LOCKED D-WS2.4-1)

### Decision

**The Hybrid Triptych — Concept / Workshop-or-Case / Capstone Progression.**

Every MindFleet Academy session follows a three-hour Triptych structure:

```mermaid
graph BT
    Open[Session Open<br/>10 min<br/>Recap + framing] --> H1[Hour 1: Concept Establishment<br/>50 min lecture + structured Q&A]
    H1 --> Break1[Break: 10 min]
    Break1 --> H2[Hour 2: Workshop OR Case Analysis<br/>60 min<br/>alternates by chapter design]
    H2 --> Break2[Break: 10 min]
    Break2 --> H3[Hour 3: Capstone Progression Artefact<br/>50 min production + peer review]
    H3 --> Close[Session Close<br/>10 min<br/>NPS quiz + assignment + reflection]

    style Open fill:#E0E0FF,stroke:#000,stroke-width:2px
    style H1 fill:#90EE90,stroke:#000,stroke-width:2px
    style H2 fill:#87CEEB,stroke:#000,stroke-width:2px
    style H3 fill:#FFB6C1,stroke:#000,stroke-width:2px
    style Close fill:#FFD700,stroke:#000,stroke-width:2px
```

### Structure breakdown

| Segment | Duration | Pedagogical mode | Output |
|---|---|---|---|
| Session Open | 10 min | Recap + chapter framing | Anchor student attention |
| Hour 1 — Concept | 50 min | Lecture with structured Q&A pauses every 12-15 min | Conceptual mastery foundation |
| Break 1 | 10 min | — | — |
| Hour 2 — Workshop OR Case | 60 min | Workshop (production) OR Case Analysis (Socratic) | Applied skill OR judgement |
| Break 2 | 10 min | — | — |
| Hour 3 — Capstone Progression | 50 min | Artefact production + structured peer review | Capstone building block |
| Session Close | 10 min | NPS + comprehension quiz + reflective journal + next-session assignment | Quality data + assignment |
| **Total** | **180 min (3 hours)** | | |

### Hour 2 mode assignment by chapter type

| Chapter type | Hour 2 mode | Example chapters |
|---|---|---|
| Architecture chapters (Layer C) | Workshop — students apply framework | 2.4.2 (8-Layer Architecture), 2.4.5 (Persona Mesh) |
| Risk taxonomy chapters | Case Analysis — Socratic dissection of real AI failure | 1.1.1 (AI Risk Periodic Table), 1.2.1 (OWASP Top 10 LLM) |
| Governance framework chapters | Hybrid — workshop first half, case discussion second half | 2.2.1 (NIST AI RMF), 2.4.3 (6-Stage Governance Cycle) |
| Regulatory chapters | Case Analysis — regulatory dilemma scenarios | 2.3.1 (Seven Sutras), 3.3.1 (DPDPA) |
| Vendor governance chapters | Comparative Case Analysis | 2.5.1 (Frontier Vendor Comparative) |
| Data governance chapters | Workshop — students design data governance artefact | 3.1.1 (8 Pillars), 3.2.3 (AIBOM) |

### Rationale

**Why not Lecture-Heavy (TCS iON / Naan Mudhalvan default):** Operationally cheap, scalable, low-prep trainer compatible. Fails canonical authority claim. Fails capstone integration. Reinforces passive learning. Not viable for the Hybrid IP Doctrine moat.

**Why not Pure Workshop (Wadhwani):** Higher engagement; trainer-skill-intensive; difficult at 1:50 ratio. Compatible with experiential learning principles but loses the canonical depth.

**Why not Pure Case Method (MIT Schwarzman SERC):** Highest cognitive engagement; high-prep trainer + prepared cases required; case-only delivery weak for chapters where students must produce artefacts.

**Why Hybrid Triptych:** Combines Concept establishment (Hour 1) with Workshop/Case alternation (Hour 2) and Capstone Progression (Hour 3). Every session produces a measurable artefact. Compatible with co-teaching when chapter warrants. Solves canonical authority + capstone integration + Indian operational reality simultaneously.

### Implication for chapter authoring (Wave 3)

Every chapter MD file must specify:
- Hour 2 mode (Workshop / Case / Hybrid)
- Workshop activity specification (if applicable) OR Case material (if applicable)
- Hour 3 capstone progression artefact (what students produce, rubric, peer review prompt)

This adds ~1-2 hours per chapter to authoring estimates. [[Authoring-Workload-Tracker]] updated to reflect.

### Status: 🟢 LOCKED v1.0

This decision is structurally atomic. Wave 3 chapter authoring cannot begin without this locked.

---

## 4. Q2 — PRACTITIONER-LED DELIVERY OPERATIONAL MODEL (🟡 PROPOSED D-WS2.4-2)

### Decision

**Model 2 — Practitioner-Anchored, Faculty-Delivered.**

Practitioner anchors first session of each chapter (1 hr Live System Walkthrough or strategic context-setting), faculty co-teaches sessions 2-3 of chapter (when chapter has multiple sessions), practitioner returns for capstone milestones.

### Operational model spectrum analysed

```
Model 1 — Pure Founder/Practitioner Delivery
  ↓ Founder + senior engineer hours per session
  ↓ Trainer-student ratio: 1:50
  ↓ Scales to: 1 college, 1-2 cohorts/year
  ↓ Quality: 10/10 · Scalability: 1/10

Model 2 — Practitioner-Anchored, Faculty-Delivered ← RECOMMENDED
  ↓ Practitioner anchors 1 hr per chapter
  ↓ Faculty co-teaches subsequent sessions
  ↓ Practitioner returns for capstone milestones
  ↓ Trainer-student ratio: 1:30 (with faculty pair)
  ↓ Scales to: 5-10 colleges
  ↓ Quality: 8/10 · Scalability: 7/10

Model 3 — Practitioner-Recorded, Faculty-Delivered
  ↓ Practitioner records anchor segments
  ↓ Faculty delivers all live sessions
  ↓ Practitioner participates in monthly AMA only
  ↓ Trainer-student ratio: 1:50
  ↓ Scales to: 25+ colleges
  ↓ Quality: 6/10 · Scalability: 10/10
```

### Tier-specific application

| Tier | Year 1 (SIASC) | Year 2 | Year 3+ |
|---|---|---|---|
| Tier 1 (30 hrs, 10 sessions) | Model 2 — Practitioner anchors 3-4 of 10 sessions | Model 2 | Model 3 + monthly practitioner AMA |
| Tier 2 (45 hrs, 15 sessions) | Model 2 — Practitioner anchors 6-8 of 15 sessions | Model 2 | Model 2 (capstone mentorship retains practitioner load) |
| Tier 3 (10-12 weeks Builder Cohort) | Model 1 — Pure practitioner delivery | Model 1 | Model 1 |

### Founder time implication

- SIASC Year 1: ~30-40 founder + senior engineer hours over Year 1 cohort delivery
- Distributed across academic year: averages ~1 hr/week founder Academy time during delivery
- Within 8 hr/week founder cap with margin for curriculum maintenance + strategic Academy work

### Status: 🟡 PROPOSED v1.0

This is operational architecture. Year 1 SIASC delivery will reveal whether Model 2 ratios and anchoring frequency are right; v2.0 may calibrate.

---

## 5. Q3 — CO-TEACHING PAIRING PROTOCOL (🟡 PROPOSED D-WS2.4-3)

### Decision

**Four-Pairing protocol with chapter-type-to-pairing assignment.**

D4 in [[Canon-Decisions-Log]] locked co-teaching for flagship Tier 2 chapters. This WS extends that into an operational pairing matrix.

### The four pairings

| Pairing | Composition | Used for | Frequency Year 1 SIASC |
|---|---|---|---|
| **A — Engineer × Operations Practitioner** | Both Quintuple internal staff | Layer C architectural chapters (2.4.x) | 4-5 sessions across Tier 2 |
| **B — Engineer × Domain Expert** | Quintuple engineer + external lawyer / ex-regulator / sector expert | Layer B Indian regulatory chapters (2.3.x, 3.3.1) | 3-4 sessions across Tier 2 |
| **C — Engineer × Faculty Co-Trainer** | Practitioner + FDP-certified SIASC faculty | Routine Tier 1 + Tier 2 chapters | All other sessions |
| **D — Founder × Educator** | Founder + Sharmila/Education Lead | Cohort introduction (Session 1) + Capstone defence panels | 2 sessions per cohort |

### Budget implication

Pairing B requires external domain experts. Year 1 estimate:
- 3-4 sessions × ~₹15,000-25,000 per session × 1 cohort (SIASC) = ₹60,000 – ₹1,00,000 Year 1
- With possible second domain expert (e.g., lawyer for DPDPA + ex-RBI for FREE-AI sessions): ₹2-2.5 lakhs Year 1 ceiling

This is a new line item not contemplated in original Academy Blueprint financial planning. Add to Year 1 budget under "External Domain Expert Engagement" category.

### Status: 🟡 PROPOSED v1.0

Pairing matrix is architectural design; assignment specifics for individual chapters will refine during Wave 3 chapter authoring. Budget item flagged for Year 1 financial planning.

---

## 6. Q4 — QUINTUPLE CERTIFIED AI GOVERNANCE TRAINER ARCHITECTURE (🟢 LOCKED D-WS2.4-4)

### Decision

**Three-Phase Trainer Certification Programme** — 2 weeks pre-certification + 2 weeks intensive bootcamp + 3 months probationary delivery.

### Programme architecture

```mermaid
graph BT
    Start[Trainer Candidate Recruited] --> P1[Phase 1: Pre-Certification<br/>2 weeks self-paced]
    P1 --> P1A[Tier 1 + Tier 2 canon as learner]
    P1A --> P1B[Chapter-by-chapter SMART<br/>outcomes mastery test 75% pass]
    P1B --> P1C[Trainer produces own<br/>AI Risk Register capstone]
    P1C --> Gate1{Phase 1<br/>Pass Gate}
    Gate1 -->|Pass| P2[Phase 2: Live Bootcamp<br/>2 weeks intensive]
    Gate1 -->|Fail| Remediation1[Remediation Pathway]
    Remediation1 --> P1

    P2 --> P2W1[Week 1: Pedagogy Bootcamp]
    P2W1 --> P2W1A[Day 1: SMART Learning Outcome design]
    P2W1A --> P2W1B[Day 2: Hybrid Triptych delivery]
    P2W1B --> P2W1C[Day 3: Case method facilitation]
    P2W1C --> P2W1D[Day 4: Workshop facilitation]
    P2W1D --> P2W1E[Day 5: Live System Walkthrough delivery]
    P2W1E --> P2W2[Week 2: Canon delivery practice]
    P2W2 --> P2W2A[Trainer teaches 2 sessions to peer cohort - recorded]
    P2W2A --> P2W2B[Panel review: Founder + Sharmila + Master Trainer]
    P2W2B --> Gate2{Phase 2<br/>Pass Gate}
    Gate2 -->|Pass| P3[Phase 3: Probationary Delivery<br/>3 months]
    Gate2 -->|Fail| Remediation2[Remediation Pathway]
    Remediation2 --> P2W2

    P3 --> P3A[Co-deliver with Master Trainer<br/>first 6-8 sessions]
    P3A --> P3B[Master Trainer signs off<br/>after 6 sessions]
    P3B --> P3C[Full delivery duty<br/>+ monthly supervision]
    P3C --> Cert[Quintuple Certified<br/>AI Governance Trainer]

    style Start fill:#E0E0FF,stroke:#000,stroke-width:2px
    style P1 fill:#90EE90,stroke:#000,stroke-width:2px
    style P2 fill:#87CEEB,stroke:#000,stroke-width:2px
    style P3 fill:#FFB6C1,stroke:#000,stroke-width:2px
    style Cert fill:#FFD700,stroke:#000,stroke-width:3px
    style Gate1 fill:#FF6B6B,stroke:#000,stroke-width:2px
    style Gate2 fill:#FF6B6B,stroke:#000,stroke-width:2px
```

### Phase detail

**Phase 1 — Pre-Certification (2 weeks self-paced):**
- Tier 1 + Tier 2 canon as learner
- Required pass: Chapter-by-chapter SMART outcomes mastery test (75%+)
- Required artefact: Trainer's own AI Risk Register capstone
- Year 1 implementation: In-person with Sharmila/founder for SIASC trainers (Anthropic-Academy-style asynchronous content is Year 2+ deliverable)

**Phase 2 — Live Certification Bootcamp (2 weeks intensive):**
- Week 1 — Pedagogy bootcamp (5 days, 1 day each):
  1. SMART Learning Outcome design
  2. Hybrid Triptych session structure delivery
  3. Case method discussion facilitation
  4. Workshop activity facilitation
  5. Live System Walkthrough delivery + assessment
- Week 2 — Canon delivery practice:
  - Each trainer-candidate teaches 2 sessions to peer cohort, recorded
  - Founder + Sharmila + Master Trainer panel review
  - Pass/fail assessment with mandatory remediation pathway

**Phase 3 — Probationary Delivery (3 months):**
- New trainer co-delivers with Master Trainer for first 6-8 sessions
- Master Trainer signs off after 6 sessions
- Trainer enters full delivery duty with continued monthly supervision

### Programme economics

- **Total duration:** ~4 weeks intensive + 3 months probation = ~4 months start-to-certification
- **Per-trainer certification cost (Quintuple investment):** ~₹40,000-60,000 (founder + Sharmila + Master Trainer time)
- **Trainer retention compensation:** ₹25,000-40,000/month base + per-session delivery rate
- **Year 1 target:** 5-8 certified trainers (SIASC + ramping)
- **Year 2 target:** 20 certified trainers
- **Year 3 target:** 50+ certified trainers (faculty multiplier active)

### Strategic significance

Per [[Canon-Decisions-Log]] Conviction 3 (Session Summary): **The Trainer Pipeline IS the Empanelment Moat.** TNSDC's 20+ qualified trainers requirement (2+ years post-graduation experience, English+Tamil fluency, on direct payroll) is the operational bottleneck that defeats most aspiring empanelment candidates. The structured Quintuple AI Governance Trainer Certification programme is the asset that closes this gap and creates competitive separation.

### Status: 🟢 LOCKED v1.0

This decision is the moat per Conviction 3. Cannot be PROPOSED without breaking the long-term Naan Mudhalvan empanelment positioning. Downstream operational decisions (trainer recruitment, compensation, retention) all cascade from this architecture.

---

## 7. Q5 — FACULTY DEVELOPMENT PROGRAMME (FDP) ARCHITECTURE (🟢 LOCKED D-WS2.4-5)

### Decision

**6-Day FDP — 4 Days Canon Coverage + 2 Days Master Assessor Training, with explicit Day 1 AI literacy bridging.**

Per F6 finding (61% of Tier-2 college faculty teach without specialised training), FDP design cannot assume AI literacy baseline. Day 1 is structurally dedicated to bridging that gap before canon content begins.

### FDP day-by-day architecture

```mermaid
graph BT
    Start[FDP Day 1 Begins] --> D1[Day 1: AI Foundations for Educators<br/>Bridging the literacy gap]
    D1 --> D1AM[Morning: How AI actually works<br/>90 min lecture + Q&A]
    D1AM --> D1PM[Afternoon: Hands-on with Claude + ChatGPT +<br/>MindFleet LSW demo · 90 min workshop]
    D1PM --> D1Eve[Evening: Reflective journal<br/>30 min]
    D1Eve --> D2[Day 2: Vertical 1 AI Risk Literacy]
    D2 --> D2AM[Morning: AI Risk Periodic Table<br/>+ classification workshop · 3 hrs]
    D2AM --> D2PM[Afternoon: OWASP Top 10 LLM<br/>walkthrough + workshop · 3 hrs]
    D2PM --> D3[Day 3: Vertical 2 AI Governance Architecture]
    D3 --> D3AM[Morning: 8-Layer Architecture<br/>+ LCM walkthrough · 3 hrs]
    D3AM --> D3PM[Afternoon: Quintuple AI Governance<br/>Framework + 6-Stage Governance Cycle · 3 hrs]
    D3PM --> D4[Day 4: Vertical 3 + Pedagogical Methods]
    D4 --> D4AM[Morning: 8 Pillars of Data Governance<br/>+ DPDPA · 3 hrs]
    D4AM --> D4PM[Afternoon: Hybrid Triptych +<br/>co-teaching + SMART LO design · 3 hrs]
    D4PM --> D5[Day 5: Master Assessor Training I]
    D5 --> D5Full[Capstone artefact assessment<br/>rubric design + practice · 6 hrs]
    D5Full --> D6[Day 6: Master Assessor Training II]
    D6 --> D6AM[Morning: Hackathon design + delivery + assessment<br/>4 hrs]
    D6AM --> D6PM[Afternoon: Live System Walkthrough<br/>delivery practice · 2 hrs]
    D6PM --> PostFDP[Post-FDP Probationary Period<br/>4 sessions co-delivery with practitioner]
    PostFDP --> Cert[FDP Certified · Co-Delivery Ready]

    style Start fill:#E0E0FF,stroke:#000,stroke-width:2px
    style D1 fill:#FFD700,stroke:#000,stroke-width:3px
    style D2 fill:#90EE90,stroke:#000,stroke-width:2px
    style D3 fill:#90EE90,stroke:#000,stroke-width:2px
    style D4 fill:#90EE90,stroke:#000,stroke-width:2px
    style D5 fill:#87CEEB,stroke:#000,stroke-width:2px
    style D6 fill:#87CEEB,stroke:#000,stroke-width:2px
    style Cert fill:#FFD700,stroke:#000,stroke-width:3px
```

### Day-by-day learning outcomes

| Day | Theme | Outcome |
|---|---|---|
| Day 1 | AI Foundations for Educators | Faculty have base AI literacy + hands-on AI tool exposure + understanding of how MindFleet's deployed system relates to course content |
| Day 2 | Vertical 1: AI Risk Literacy | Faculty have working knowledge of AI Risk Periodic Table + OWASP Top 10 LLM applied to enterprise scenarios |
| Day 3 | Vertical 2: AI Governance Architecture | Faculty have working knowledge of 8-Layer Architecture + LCM + Quintuple AI Governance Framework + 6-Stage Governance Cycle |
| Day 4 | Vertical 3 + Pedagogy | Faculty have working knowledge of 8 Pillars of Data Governance + DPDPA + Hybrid Triptych delivery + co-teaching protocols + SMART LO design |
| Day 5 | Master Assessor I | Faculty can assess Tier 1 + Tier 2 capstones with reliable inter-rater agreement (calibrated against Master Trainer scoring) |
| Day 6 | Master Assessor II | Faculty can co-anchor Live System Walkthrough + co-design and deliver hackathon |

### Critical caveat — FDP outcome status

**FDP-certified faculty are CO-DELIVERY-READY, not LEAD-DELIVERY-READY.**

Faculty who pass FDP can:
- ✅ Co-deliver Tier 1 sessions with FDP-certified peer or Quintuple trainer
- ✅ Co-deliver Tier 2 sessions with Quintuple practitioner anchor
- ✅ Assess Tier 1 + Tier 2 capstones with inter-rater calibration
- ✅ Co-anchor Live System Walkthroughs (with recorded backup)
- ✅ Co-design and deliver hackathons

Faculty who pass FDP cannot:
- ❌ Lead-deliver Tier 1 or Tier 2 sessions independently
- ❌ Be the sole assessor for capstones requiring multi-rater scoring
- ❌ Anchor Live System Walkthroughs without recorded backup
- ❌ Replace Quintuple Certified AI Governance Trainer

**Lead-deliver capability requires full Quintuple Certified AI Governance Trainer programme (Phase 1 + Phase 2 + Phase 3 per Q4).** This is the moat: the trainer credential cannot be acquired in 6 days.

### SIASC Year 1 specific implication

Per Year 1 Foundation gate 1-C in [[05_Five-Year-Operating-Arc]]: "FDP delivery to SIASC faculty · ≥ 6 SIASC faculty certified."

This is achievable but means 6 faculty are co-delivery-ready, not lead-delivery-ready, by end of Year 1. Year 2 expansion will require some Year 1 FDP-certified faculty to enter Trainer Certification Programme for full lead capability.

### Status: 🟢 LOCKED v1.0

FDP architecture is locked because SIASC pitch deck commits FDP delivery at no cost. The 6-day structure with explicit co-delivery vs lead-delivery distinction must hold for SIASC MoU integrity.

---

## 8. Q6 — LIVE SYSTEM WALKTHROUGH (LSW) OPERATIONAL & IP SCOPE (🟡 PROPOSED D-WS2.4-6)

### Decision

**LSW scope matrix locked. Format 1 (Recorded LSW from sanitised demo environment) is Year 1 baseline.** MYLK Factory consent for production data references is a deferred operational task — not a current blocker, as Year 1 LSWs operate from sanitised demo environment that does not require MYLK Factory consent.

> **Note per founder direction (2026-05-10):** MYLK consent negotiation is captured as a future operational dependency in [[Open-Questions-Register]], not a present blocker. SIASC MoU + theoretical classes don't begin until July 2026; LSW production using MYLK Factory data flow patterns can be scoped later in Year 1 timeline.

### LSW scope matrix

| Element | LSW shows? | Justification |
|---|---|---|
| MindFleet architecture diagrams (8-layer, persona registry) | ✅ Yes | Already in canon as Layer C content; visual reproduction with logo retention |
| Sanitised dashboard screenshots (Thaarai operations view) | ✅ Yes | Anonymised tenant data; no PII; demonstrates governance UI |
| Real audit logs with anonymised event data | ✅ Yes | Real format, anonymised content; demonstrates 6-Stage Governance Cycle in production |
| Real governance approval flows from MYLK Factory | ⚠️ Conditional | Process flow shown; data anonymised; requires MYLK Factory consent (deferred operational task) |
| Source code excerpts (TAP, AGORA, A2A implementations) | ⚠️ Selective | Pseudocode + interface signatures only; not full implementation |
| RLS policy structure (71 policies anonymised) | ✅ Yes | Schema patterns shown; teaches data governance discipline |
| Database schema (22 DB tables structure) | ✅ Yes | Schema teaches Persona Mesh + governance design |
| Live debugging / live decision-making in production | ❌ No | Operational risk + tenant confidentiality |
| Quintuple's full deployment infrastructure config | ❌ No | Not pedagogically necessary; commercial sensitivity |

### LSW delivery formats

**Format 1 — Recorded LSW (Year 1 baseline):**
- Pre-recorded screen captures of sanitised demo environment
- Founder/senior engineer narrates architectural decisions and design rationale
- 30-60 min per LSW; 4-6 LSWs across Tier 2 cohort
- Operationally low-risk; pedagogically strong; no live-deployment exposure
- **No MYLK Factory consent required for sanitised demo environment**

**Format 2 — Live LSW (Year 2 selective):**
- Founder/senior engineer logs into sanitised demo environment live during session
- Students can request specific exploration directions
- 60-90 min; 2-3 LSWs per cohort; bookended with Format 1 recorded LSWs for foundation
- Reserved for Tier 3 Builder Cohort engagement

**Format 3 — Sandboxed Hands-on (Year 3+ Master Phase 2):**
- Students get read-only sandbox accounts to MindFleet demo environment
- Guided exploration tasks with structured output requirements
- Requires platform engineering investment; deferred to Master Phase 2

### Operational sequence Year 1

| Phase | Action | Owner | Timeline |
|---|---|---|---|
| 1 | Build sanitised demo environment | Senior engineer + founder | Q3 2026 (post G1/G2/G3 authoring) |
| 2 | Produce Format 1 LSW recordings | Founder + senior engineer + Sharmila | Q3 2026 |
| 3 | LSW first deployment in Tier 2 cohort | Practitioner anchor sessions | Q3 2026 onward as Tier 2 advances |
| 4 | MYLK Factory consent negotiation (if Format 1 needs MYLK-specific case) | Founder + Sharmila + MYLK Factory | Q4 2026 (4-6 week lead time) |

### Status: 🟡 PROPOSED v1.0

LSW scope matrix is documented architectural design. Sanitised demo environment build is straightforward engineering. MYLK consent negotiation is deferred operational task per founder direction. Format 1 Year 1 baseline does not require MYLK consent — therefore LSW deployment is not blocked.

---

## 9. Q7 — CAPSTONE MENTORSHIP OPERATIONAL MODEL (🟡 PROPOSED D-WS2.4-7)

### Decision

**Team-based capstones (3-5 students per group) + Four-Tier Mentor Architecture for Year 1.**

### Capstone artefact recap

Per [[03_Three-Layer-Canon-Composition]] capstone-readiness checkpoints (Approval 6-B):
- V1 capstone artefact: AI Risk Register
- V2 capstone artefact: Governance Architecture Specification
- V3 capstone artefact: Data Governance Specification
- Final Tier 2 Capstone: integrated artefact for student-chosen real business problem

### Capstone cycle structure (12 weeks)

```mermaid
graph BT
    W12[Week 12: Portfolio packaging + Capstone publication] --> W11[Week 11: Capstone defence panel oral]
    W11 --> W10[Week 10: Integrated capstone synthesis]
    W10 --> W9[Week 9: V3 Data Governance Specification draft - review - refine - lock]
    W9 --> W8[Week 8: V3 Data Governance Specification draft - review - refine - lock]
    W8 --> W7[Week 7: V2 Governance Architecture Specification draft - review - refine - lock]
    W7 --> W6[Week 6: V2 Governance Architecture Specification draft - review - refine - lock]
    W6 --> W5[Week 5: V1 AI Risk Register draft - review - refine - lock]
    W5 --> W4[Week 4: V1 AI Risk Register draft - review - refine - lock]
    W4 --> W3[Week 3: Capstone problem selection + scoping]
    W3 --> W2[Week 2: Capstone problem selection + scoping]
    W2 --> W1[Week 1: Cohort introduction + capstone framing]

    style W1 fill:#E0E0FF,stroke:#000,stroke-width:2px
    style W3 fill:#90EE90,stroke:#000,stroke-width:2px
    style W5 fill:#90EE90,stroke:#000,stroke-width:2px
    style W7 fill:#87CEEB,stroke:#000,stroke-width:2px
    style W9 fill:#FFB6C1,stroke:#000,stroke-width:2px
    style W10 fill:#FFB6C1,stroke:#000,stroke-width:2px
    style W11 fill:#FFD700,stroke:#000,stroke-width:2px
    style W12 fill:#FFD700,stroke:#000,stroke-width:3px
```

### Four-tier mentor architecture

| Mentorship layer | Who | Frequency |
|---|---|---|
| **Capstone supervisor (formal)** | Co-trainer (faculty + practitioner) | Weekly 30-min review per student group |
| **Peer mentor** | William A + Builder Cohort alumni (Year 2+) | Weekly informal check-in |
| **Practitioner mentor** | Founder / senior engineer | Mid-cycle (1×) + defence (1×) per group |
| **Domain expert** | External per Pairing B | Cycle-relevant only (e.g., DPDPA-themed capstone reviewed by lawyer) |

### Mentor capacity math (Tier 2 SIASC Year 1)

**Why teams of 3-5, not individuals:**
- 800 Tier 2 students at 1:30 ratio = ~27 student groups
- Team size 4: 800 / 4 = 200 capstone teams
- Per-team capstone supervisor time: 30 min/week × 12 weeks = 6 hrs per team
- Total supervisor time: 200 × 6 = 1,200 supervisor hours over 12 weeks
- Distributed across 5-6 trainer-supervisors = ~40 hrs/trainer/week dedicated to capstone supervision

This is the operational ceiling. Individual capstones would require 4,800 supervisor hours (~160 hrs/trainer/week) — operationally infeasible.

### Founder time during capstone cycle

- 200 capstones × 30 min mid-cycle review × ~25% sampling = ~25 hrs founder time over 12 weeks
- Defence panel participation: 200 capstone defences over 2 weeks; founder attends ~25% = ~25 hrs founder time
- **Total founder capstone time Year 1: ~50 hrs over 12-week cycle = ~4 hrs/week**

Combined with Q2 practitioner anchor session time (~30-40 hrs across Year 1), total founder Academy time during peak weeks reaches **7-8 hrs/week** — within 8 hr/week cap per Academy Blueprint.

> **Decision per founder direction:** Reduce founder mentor sampling from initial proposed 50% to 25%. This keeps founder time within 8 hr/week cap during peak weeks without requiring breach approval.

### Status: 🟡 PROPOSED v1.0

Team-based capstone size (3-5) and four-tier mentor architecture are operational architecture. Year 1 SIASC delivery will reveal whether 4-student team size produces capstone quality at scale; v2.0 may calibrate team size based on observed quality variance.

---

## 10. Q8 — QUALITY ASSURANCE MECHANISMS (🟡 PROPOSED D-WS2.4-8)

### Decision

**Six-Mechanism QA Framework** — Pre-delivery / In-delivery / Post-session / Cohort-level / Inter-college / Annual refresh.

### QA framework

```mermaid
graph BT
    F[Quality Floor: Canonical Authority] --> M1[M1 · Pre-delivery<br/>Trainer Certification]
    F --> M2[M2 · In-delivery<br/>Master Trainer Observation]
    F --> M3[M3 · Post-session<br/>Student NPS + Comprehension]
    F --> M4[M4 · Cohort-level<br/>Capstone Quality Review]
    F --> M5[M5 · Inter-college<br/>Cross-cohort Calibration]
    F --> M6[M6 · Annual<br/>Canon Refresh + Recertification]

    M1 --> Output[Stanford/Oxford Quality Bar Maintained]
    M2 --> Output
    M3 --> Output
    M4 --> Output
    M5 --> Output
    M6 --> Output

    style F fill:#FFD700,stroke:#000,stroke-width:3px
    style Output fill:#90EE90,stroke:#000,stroke-width:3px
```

### Mechanism detail

| Mechanism | What it does | Cadence | Owner |
|---|---|---|---|
| **M1 — Pre-delivery Trainer Certification** | No trainer enters classroom without certification per Q4 | Per trainer onboarding | Sharmila + Master Trainer |
| **M2 — Master Trainer Observation** | Master Trainer observes 1 of every 5 sessions live in first cohort, 1 of every 10 thereafter | Continuous | Master Trainer (Sharmila Year 1) |
| **M3 — Post-session Student NPS + Comprehension Quiz** | 5-question NPS + 5-question comprehension quiz at session end | Every session | Faculty (data flows to Sharmila) |
| **M4 — Cohort-level Capstone Quality Review** | Random sample (10%) of capstones reviewed by Founder + external reviewer | Per cohort completion | Founder + external reviewer |
| **M5 — Inter-college Cross-cohort Calibration** | When ≥ 2 colleges active, sample assessments cross-graded for inter-rater reliability | Per academic term | Sharmila |
| **M6 — Annual Canon Refresh + Trainer Recertification** | Trainers recertify on canon v1.x → v2.0 changes; canon refreshed twice yearly per [[Version-Control-Discipline]] | Annual | Founder + Sharmila |

### Quality thresholds

| Metric | Target |
|---|---|
| Session NPS | ≥ 8 (per Year 1 unlock gate) |
| Comprehension quiz pass rate | ≥ 75% per session |
| Capstone quality | 70% achieve "publishable as case study" tier |
| Trainer probationary pass | 4 of 6 first sessions ≥ 8 NPS |
| Inter-rater reliability (M5) | ≥ 0.75 Cohen's kappa |

### QA data flow

```
Session-level NPS + comprehension (M3) → Master Trainer (M2) → 
Cohort capstone review (M4) → Inter-college calibration (M5) → 
Annual canon refresh (M6) → Trainer recertification → Next cohort
```

This is a closed-loop quality discipline. Every cohort's data feeds canon refinement; canon refinement feeds trainer recertification; recertification feeds quality of next cohort.

### Status: 🟡 PROPOSED v1.0

QA framework is documented quality discipline architecture. Specific thresholds may calibrate based on Year 1 SIASC data; v2.0 may refine.

---

## 11. CROSS-CUTTING OBSERVATIONS

### OBS-1 — 61% untrained Tier-2 faculty changes FDP assumptions
F6 finding embedded in FDP Day 1 design (AI Foundations for Educators bridging segment). Without this, FDP would fail because faculty lack baseline. Resolved through Day 1 dedicated bridging time.

### OBS-2 — Founder time discipline during peak weeks
Combined Q2 + Q7 founder time at 25% sampling stays within 8 hr/week cap. If sampling increases to 50%, peak weeks breach. Founder discretion required during execution.

### OBS-3 — External Pairing B domain expert budget (~₹1-2.5L Year 1)
New budget line not in original Academy Blueprint financial planning. Flagged for Year 1 budget reconciliation.

### OBS-4 — Sanitised demo environment is structural Year 1 build
Format 1 LSW depends on sanitised demo environment. This is engineering work that must be sequenced into Q2/Q3 2026 alongside G1/G2/G3 framework authoring. Founder + senior engineer estimated 20-30 hours.

### OBS-5 — Hour 2 mode assignment changes Wave 3 chapter authoring
Every Wave 3 chapter must specify Workshop or Case material. Adds ~1-2 hours per chapter. [[Authoring-Workload-Tracker]] updated to reflect additional ~30-50 hours across 27 chapters.

---

## 12. INTEGRATION WITH OTHER WORKSTREAMS

| Workstream | Dependency direction | Integration point |
|---|---|---|
| WS2.5 — Competitive Landscape | WS2.4 → WS2.5 | Pedagogical differentiation (Hybrid Triptych, Trainer Certification, FDP architecture) feeds competitive positioning narrative |
| WS2.6 — Platform Hooks | WS2.4 → WS2.6 | Master Phase 2 platform must support: LSW Format 1/2/3 progression, asynchronous Phase 1 pre-cert content, capstone artefact submission/review, trainer/student tracking |
| Wave 3 — Chapter Content | WS2.4 → Wave 3 | Q1 Hybrid Triptych structure + Q4 Trainer Certification + Q5 FDP architecture all constrain Wave 3 chapter design |
| WS3 — Artefact Architecture | WS2.4 → WS3 | Q7 capstone team size + four-tier mentor architecture defines capstone artefact specification scope |
| Naan Mudhalvan empanelment | WS2.4 → Year 2/3 strategy | Trainer Certification meets TNSDC 20+ qualified trainers requirement; FDP architecture mirrors TNSDC 5-day FDP commitment |

---

## 13. DECISION LOG SUMMARY

| ID | Decision | Status |
|---|---|---|
| **D-WS2.4-1** | Hybrid Triptych session structure (Concept-Workshop/Case-Capstone) | 🟢 LOCKED v1.0 |
| **D-WS2.4-2** | Practitioner-Anchored, Faculty-Delivered (Model 2) for Year 1 with tier-specific application | 🟡 PROPOSED v1.0 |
| **D-WS2.4-3** | Four-Pairing co-teaching protocol + ₹1-2.5L Year 1 external expert budget | 🟡 PROPOSED v1.0 |
| **D-WS2.4-4** | Three-Phase Trainer Certification (2 wk pre-cert + 2 wk bootcamp + 3 mo probation) | 🟢 LOCKED v1.0 |
| **D-WS2.4-5** | 6-Day FDP with Day 1 AI literacy bridging + co-delivery-ready outcome | 🟢 LOCKED v1.0 |
| **D-WS2.4-6** | LSW scope matrix + Format 1 baseline + MYLK consent deferred operational | 🟡 PROPOSED v1.0 |
| **D-WS2.4-7** | Team-based capstones (3-5) + Four-tier mentor + 25% founder sampling | 🟡 PROPOSED v1.0 |
| **D-WS2.4-8** | Six-mechanism QA framework with quality thresholds | 🟡 PROPOSED v1.0 |

---

## 14. CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-05-10 | Initial WS2.4 output documented per Mode A operating discipline. 3 LOCKED + 5 PROPOSED decisions. Research grounded in 6 strands (Stanford HAI, MIT SERC, Wadhwani Foundation, Naan Mudhalvan EoI, AI Governance pedagogy literature, Anthropic Academy, Indian Tier-2/3 faculty reality). MYLK Factory consent deferred per founder direction. | Foundation team |

---

> **End of WS2.4 — Delivery Model.** This workstream answers HOW the canon is delivered. Cross-reference [[03_Three-Layer-Canon-Composition]] for WHAT is delivered, [[04_SMART-Gatekeeping-Methodology]] for chapter inclusion + learning outcome design discipline, and [[WS2.5_Competitive-Landscape]] for differentiation narrative based on this delivery model.
