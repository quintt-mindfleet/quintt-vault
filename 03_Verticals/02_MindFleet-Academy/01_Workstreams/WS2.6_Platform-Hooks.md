---
title: WS2.6 — Platform Phase 2 Strategic Hooks
type: workstream-output
status: documented (all PROPOSED v1.0; soft consideration per D5)
canon_version: v1.0
last_updated: 2026-05-10
owner: Founder
priority: P3-strategic-hook
tags: [workstream, platform, master-phase-2, hooks, edu-os, soft-consideration, proposed]
related:
  - "[[01_Academy-Blueprint]]"
  - "[[WS2.4_Delivery-Model]]"
  - "[[Canon-Decisions-Log]]"
  - "[[Open-Questions-Register]]"
---

# Workstream 2.6 — Platform Phase 2 Strategic Hooks

> **Purpose:** Light-touch curriculum-platform compatibility decisions. Defines how Wave 3 chapter content should be authored to preserve future Master Phase 2 platform evolution options without forcing premature platform engineering investment.
>
> **Status:** All decisions PROPOSED v1.0 per Mode A operating discipline. Per [[Canon-Decisions-Log]] D5: Multi-modal anticipation is SOFT CONSIDERATION, not hard requirement. Curriculum integrity stays primary.

---

## 1. STRATEGIC FRAMING

### Why platform hooks matter — the strategic tension

MindFleet Academy in Year 1 is a structured in-person education programme with the canon as primary substance. The Year 2+ trajectory anticipates platform evolution:

- **Master Phase 1 (Year 1):** Canon authoring + structured in-person delivery — no platform
- **Master Phase 2.1 (Year 2):** Structured guided-task system with pre-built scenarios — light platform
- **Master Phase 2.2 (Year 3):** Content + video portal with embedded MindFleet sandbox — medium platform
- **Master Phase 2.3 (Year 4+):** Full sandboxed MindFleet environment students operate — deep platform
- **Master Phase 3 (Year 5+):** MindFleet Edu OS as Phase 2 product vertical — separate product

The tension: **chapter content designed without thinking about platform evolution may have to be rewritten later when platform features are built. Chapter content over-engineered for platform features that may never be built wastes Year 1 authoring effort.**

The resolution per D5: **Soft consideration — note multi-modal extensibility in chapter design but do not force every chapter into a multi-modal template.**

This WS2.6 operationalises that soft consideration.

---

## 2. THE PLATFORM EVOLUTION ARC

```mermaid
graph BT
    P0[Master Phase 0<br/>Wave 1 Foundation Docs<br/>2026 Q2] --> P1[Master Phase 1<br/>Canon + In-Person Delivery<br/>2026-27]
    P1 --> P21[Master Phase 2.1<br/>Structured Guided-Task System<br/>2027-28]
    P21 --> P22[Master Phase 2.2<br/>Content + Video Portal + MindFleet Sandbox Embed<br/>2028-29]
    P22 --> P23[Master Phase 2.3<br/>Full Sandboxed MindFleet Environment<br/>2029-30]
    P23 --> P3[Master Phase 3<br/>MindFleet Edu OS Product Vertical<br/>2030+]

    style P0 fill:#E0E0FF,stroke:#000,stroke-width:2px
    style P1 fill:#90EE90,stroke:#000,stroke-width:2px
    style P21 fill:#87CEEB,stroke:#000,stroke-width:2px
    style P22 fill:#FFB6C1,stroke:#000,stroke-width:2px
    style P23 fill:#FFE4B5,stroke:#000,stroke-width:2px
    style P3 fill:#FFD700,stroke:#000,stroke-width:3px
```

| Phase | Period | Scope | Capital implications |
|---|---|---|---|
| Master Phase 0 | 2026 Q2 | Wave 1 foundation documents (vault infrastructure) | Founder + Sharmila time |
| Master Phase 1 | 2026-27 (Year 1) | Canon authoring + structured in-person delivery + SIASC partnership | Per [[Authoring-Workload-Tracker]] 230-287 hrs |
| Master Phase 2.1 | 2027-28 (Year 2) | Structured guided-task system: pre-built scenarios + LMS basics + trainer/student tracking | ₹15-25 lakhs engineering investment |
| Master Phase 2.2 | 2028-29 (Year 3) | Content + video portal + embedded MindFleet sandbox demos | ₹50-75 lakhs engineering investment |
| Master Phase 2.3 | 2029-30 (Year 4) | Full sandboxed MindFleet environment for student operation | ₹1-2 Cr engineering investment |
| Master Phase 3 | 2030+ (Year 5+) | MindFleet Edu OS as Phase 2 product vertical | Series B / Edu OS-specific fundraise |

---

## 3. THE FIVE PLATFORM HOOK DECISIONS

```mermaid
graph BT
    F[WS2.6 Platform Hooks] --> H1[H1: Multi-modal Content<br/>Soft Consideration]
    F --> H2[H2: LMS Compatibility<br/>API-Ready Authoring]
    F --> H3[H3: Sandbox Compatibility<br/>Capstone Artefact Specification]
    F --> H4[H4: Edu OS Data Hooks<br/>Discovery Research Substrate]
    F --> H5[H5: AI Assessment Hooks<br/>Comprehension Quiz Format]

    H1 --> Wave3[Wave 3 Chapter Authoring Discipline]
    H2 --> Wave3
    H3 --> Wave3
    H4 --> Discovery[Edu OS Discovery Research]
    H5 --> Wave3

    style F fill:#FFD700,stroke:#000,stroke-width:3px
    style H1 fill:#FFE4B5,stroke:#000,stroke-width:2px
    style H2 fill:#FFE4B5,stroke:#000,stroke-width:2px
    style H3 fill:#FFE4B5,stroke:#000,stroke-width:2px
    style H4 fill:#FFE4B5,stroke:#000,stroke-width:2px
    style H5 fill:#FFE4B5,stroke:#000,stroke-width:2px
```

---

## 4. H1 — MULTI-MODAL CONTENT (🟡 PROPOSED D-WS2.6-1)

### Decision

**Wave 3 chapter authoring includes a soft "multi-modal extensibility note" without forcing every chapter into a multi-modal template.**

### What this means operationally

Every chapter MD file YAML frontmatter includes optional fields:

```yaml
multi_modal_extensibility:
  video_script_ready: true | false
  scenario_compatible: true | false
  live_anchor_required: true | false
  capstone_artefact_compatible: true | false
```

Where:
- **video_script_ready** — Hour 1 concept content is structured for future video recording (clear segments, no in-room interactivity dependencies)
- **scenario_compatible** — Hour 2 workshop or case is structured as a scenario that can be ported to platform-based delivery
- **live_anchor_required** — Chapter requires practitioner live presence (cannot be fully async)
- **capstone_artefact_compatible** — Chapter's capstone-readiness checkpoint produces an artefact suitable for platform-based submission

### Authoring discipline

Author each chapter primarily for live Hybrid Triptych delivery (Q1 in [[WS2.4_Delivery-Model]]). After chapter is complete, take 10-15 minutes to assess multi-modal extensibility and populate frontmatter fields.

**Cost:** Negligible per chapter. Total Wave 3 addition: ~5-7 hours across 27 chapters.

### What this enables

- **Master Phase 2.1 (Year 2):** Identify which chapters are ready for guided-task system port
- **Master Phase 2.2 (Year 3):** Identify which chapters have video-script-ready content
- **Master Phase 2.3 (Year 4):** Identify which chapters can be sandboxed without live anchor

### Status: 🟡 PROPOSED v1.0

Soft consideration. Year 1 chapter authoring proceeds with this light-touch metadata addition; Year 2+ platform decisions inform whether deeper refactoring is required.

---

## 5. H2 — LMS COMPATIBILITY (🟡 PROPOSED D-WS2.6-2)

### Decision

**Chapter content authored as Markdown with API-ready metadata structure.** No Master Phase 1 LMS commitment, but content is structured so Year 2 LMS integration is straightforward.

### Why this matters

Per [[WS2.5_Competitive-Landscape]] research on Naan Mudhalvan: TNSDC empanelment requires LMS API-integrated with Naan Mudhalvan portal. Future empanelment (2027-28 / 2028-29 target) requires API-compatible content delivery.

### Authoring discipline

Chapter MD file YAML frontmatter includes LMS-compatible metadata:

```yaml
lms_metadata:
  chapter_id: "1.1.1"
  vertical_id: "V1"
  subject_id: "S1.1"
  tier_1_session_count: 1
  tier_2_session_count: 3
  tier_3_extension: true
  prerequisites: ["2.1.1", "2.1.2"]
  estimated_hours: 9
  capstone_checkpoint: "V1.AI-Risk-Register"
  assessment_artefact_count: 4
```

This metadata is consumable by any LMS via JSON parsing of MD frontmatter (standard library available across LMS platforms).

### Content structure discipline

- Hour 1 Concept: Self-contained explanation that can be rendered as video script or static reading
- Hour 2 Workshop/Case: Structured as discrete activity with input + steps + output
- Hour 3 Capstone Progression: Discrete artefact with rubric

These structural disciplines align with how any LMS expects content. Authoring for live delivery + LMS-ready is the same discipline — no additional cost.

### Status: 🟡 PROPOSED v1.0

LMS compatibility is a near-zero-cost authoring discipline. Implementing now preserves Year 2-3 platform options without forcing Year 1 LMS engineering.

---

## 6. H3 — SANDBOX COMPATIBILITY (🟡 PROPOSED D-WS2.6-3)

### Decision

**Capstone artefact specifications (WS3 — pending) are designed as data structures, not free-form documents.** This enables future platform-based capstone submission, peer review, and assessment.

### Why this matters

Master Phase 2.2 / 2.3 (Year 3 / Year 4) will introduce platform-based student artefact submission. If V1/V2/V3 capstone artefacts are designed as data structures, they port to platform submission with minimal refactoring. If designed as free-form essays, they require structured-form rewriting.

### Data structure approach (illustrative)

**V1 Capstone — AI Risk Register (Year 1 Word/PDF form / Year 3+ structured form):**

```yaml
ai_risk_register:
  organization_name: "..."
  ai_system_name: "..."
  ai_system_description: "..."
  risks:
    - risk_id: "R001"
      category: "Strategic | Governance | Data | Model | Technology | Human | Operational | External"
      severity: "1 | 2 | 3 | 4 | 5"
      description: "..."
      likelihood: "..."
      impact: "..."
      mitigation: "..."
      owner: "..."
      review_date: "..."
    # ... up to 40 risks across 8 categories
```

**V2 Capstone — Governance Architecture Specification (similar structured approach)**
**V3 Capstone — Data Governance Specification (similar structured approach)**

### Year 1 implementation

Year 1 capstones are produced as Word/PDF documents — but per a Quintuple-published template that mirrors the data structure schema. Year 3+ platform port becomes form-fill of the same schema.

### Authoring discipline

WS3 (Artefact Architecture) — pending — must produce:
- Capstone schema specification (YAML/JSON)
- Word/PDF template that mirrors schema
- Rubric per schema field
- Assessment criteria per schema completion + quality

### Status: 🟡 PROPOSED v1.0

Capstone data-structure approach is a forward-compatibility decision. Year 1 deliverable is Word/PDF; Year 3+ deliverable is platform-form. Same underlying schema.

---

## 7. H4 — EDU OS DISCOVERY DATA HOOKS (🟡 PROPOSED D-WS2.6-4)

### Decision

**Operational data captured during MindFleet Academy delivery is structurally separated from Edu OS discovery research data.**

Per [[Open-Questions-Register]] OQ-5 and [[Canon-Decisions-Log]] D6 Conviction: Edu OS discovery is operationally separated from Academy delivery. The data flow design must enforce this.

### Two data streams

**Stream 1 — Academy Operational Data (Sharmila + Education Lead team):**
- Session attendance + NPS + comprehension quiz scores
- Trainer performance + observation outcomes
- Capstone artefact production data
- College SPOC communications + MoU compliance
- Hackathon outcomes
- Placement outcomes

**Purpose:** Operational delivery quality + Naan Mudhalvan compliance + college relationship management.

**Stream 2 — Edu OS Discovery Data (Dedicated Researcher, operationally separate):**
- Placement governance workflow observations
- Attendance compliance friction points
- NAAC documentation burden mapping
- Examination workflow observations
- Fee collection process observations
- Student lifecycle gap analysis
- Faculty workflow observations

**Purpose:** Edu OS market thesis input → Phase 2 product vertical decision.

### Operational separation enforcement

- Stream 1 data flows: SIASC SPOC → Sharmila → Founder (Academy operational reports)
- Stream 2 data flows: Researcher → Founder direct (Edu OS thesis updates, NOT routed through Education Lead)
- Researcher has read access to Stream 1 anonymised data for context; does not participate in operational decisions
- Education Lead does not participate in Edu OS discovery scoping

### Why this matters

If Edu OS researcher becomes operationally entangled in Academy delivery, two failure modes activate:
1. Edu OS discovery becomes biased toward problems Academy delivery encounters, missing broader institutional pain points
2. Academy delivery quality degrades if researcher is pulled into operational firefighting

The separation is structural per [[01_Academy-Blueprint]] Pillar 6 risk mitigation.

### Status: 🟡 PROPOSED v1.0

Operational separation discipline locked. Specific researcher hire + onboarding sequenced per [[Open-Questions-Register]] OQ-5 timeline (June 2026 researcher embed; June 2027 thesis output).

---

## 8. H5 — AI ASSESSMENT HOOKS (🟡 PROPOSED D-WS2.6-5)

### Decision

**Post-session comprehension quizzes designed as MCQ + short-answer with AI-assistable assessment.**

### Why this matters

Per Q8 in [[WS2.4_Delivery-Model]] (Six-Mechanism QA Framework), every session ends with 5-question NPS + 5-question comprehension quiz. With 800 Tier 2 students × 15 sessions × 5 questions = 60,000 quiz responses per cohort. This is operationally impossible to grade manually.

Two structural design choices enable scalable assessment:
- **Multiple Choice (MCQ) questions** — auto-gradeable; no AI required
- **Short-answer questions** — AI-assistable grading using Quintuple's own MindFleet personas (CHRO-style cognitive assessment using Brain/Eyes/Hands LCM pattern)

### Question design discipline

Each chapter's authoring includes 5 MCQ + 5 short-answer questions per Hour 1 / Hour 2 / Hour 3 segment. Total per chapter: 15 MCQ + 15 short-answer questions in the question bank.

Per session (selecting from chapter question bank):
- 3 MCQs (auto-graded)
- 2 short-answer questions (AI-graded with human Master Trainer sample audit)

### AI assessment quality discipline

- Initial AI grading uses MindFleet persona prompt + canonical answer key
- Master Trainer audits 5% sample of AI-graded responses for inter-rater reliability
- If inter-rater reliability drops below 0.75 Cohen's kappa, AI grading paused, manual grading triggered, prompt + rubric refined

This is itself a teaching moment for AI Governance students — they experience AI-assisted assessment within the canon they're learning, demonstrating Layer C frameworks (Brain/Eyes/Hands, 6-Stage Governance Cycle) in operational use.

### Master Phase 2 implications

Year 2 platform should support:
- Question bank with MCQ + short-answer structure
- Auto-grade MCQ
- AI grade short-answer with Master Trainer audit workflow
- NPS aggregation
- Comprehension quiz aggregation per chapter / session / cohort

### Status: 🟡 PROPOSED v1.0

AI assessment hook is a Year 2+ platform requirement, but Year 1 chapter authoring should produce question banks in MCQ + short-answer format so Year 2 port is structural, not refactoring.

---

## 9. PLATFORM HOOK SUMMARY

| Hook | Wave 3 Authoring Implication | Master Phase 2 Activation |
|---|---|---|
| **H1 — Multi-modal Content** | Add 10-15 min per chapter for extensibility note in YAML frontmatter | Phase 2.1 (Year 2) — identify guided-task ports; Phase 2.2 (Year 3) — identify video-ready chapters |
| **H2 — LMS Compatibility** | Structure content + frontmatter for LMS metadata; no extra cost (alignment with live delivery discipline) | Phase 2.1 (Year 2) — LMS API integration straightforward |
| **H3 — Sandbox Compatibility** | WS3 capstone schema as data structures; Year 1 Word/PDF templates mirror schema | Phase 2.2 (Year 3) — platform-form capstone submission |
| **H4 — Edu OS Discovery Data Hooks** | Stream 1 / Stream 2 data flow discipline; researcher operationally separated | Phase 3 (Year 5+) — Edu OS product vertical decision input |
| **H5 — AI Assessment Hooks** | 15 MCQ + 15 short-answer questions per chapter; question bank format | Phase 2.1 (Year 2) — AI-graded assessment workflow |

---

## 10. INTEGRATION WITH OTHER WORKSTREAMS

| Workstream | Integration point |
|---|---|
| WS2.4 — Delivery Model | Q1 Hybrid Triptych and Q8 QA framework feed H5 AI Assessment Hook; Q7 capstone mentorship feeds H3 Sandbox Compatibility |
| WS3 — Artefact Architecture (pending) | WS3 must produce capstone schema per H3; question banks per H5 |
| Wave 3 Chapter Authoring | Every chapter MD file includes H1 extensibility note + H2 LMS metadata + H3 capstone schema + H5 question bank |
| Edu OS Discovery | H4 enforces operational separation between Academy operational data and Edu OS thesis data |

---

## 11. CAPITAL TRAJECTORY ACROSS PLATFORM EVOLUTION

| Master Phase | Engineering investment | Source of funding |
|---|---|---|
| Phase 0 / Phase 1 | Negligible | Founder time + Sharmila operational expense |
| Phase 2.1 (Year 2) | ₹15-25 lakhs | Academy revenue (Year 1 ₹35-60 lakhs covers this) |
| Phase 2.2 (Year 3) | ₹50-75 lakhs | Academy revenue (Year 2 ₹1-1.6 Cr covers this) |
| Phase 2.3 (Year 4) | ₹1-2 Cr | Academy revenue (Year 3 ₹4-6 Cr covers this) + Edu OS Phase 1 build absorbed |
| Phase 3 (Year 5+) | Edu OS-specific fundraise or Series B allocation | Quintuple Series B / Edu OS Series A |

**Strategic property:** Each platform phase self-funds from the preceding year's Academy revenue. No external funding required for Master Phase 2.x progression; Edu OS Phase 3 may require dedicated capital.

---

## 12. DECISION LOG SUMMARY

| ID | Decision | Status |
|---|---|---|
| **D-WS2.6-1** | Multi-modal content soft consideration in chapter YAML frontmatter | 🟡 PROPOSED v1.0 |
| **D-WS2.6-2** | LMS compatibility metadata in chapter authoring (API-ready) | 🟡 PROPOSED v1.0 |
| **D-WS2.6-3** | Capstone artefacts designed as data structures (Year 1 Word/PDF mirrors schema) | 🟡 PROPOSED v1.0 |
| **D-WS2.6-4** | Operational separation between Stream 1 (Academy delivery) and Stream 2 (Edu OS discovery) data flows | 🟡 PROPOSED v1.0 |
| **D-WS2.6-5** | AI assessment hooks — 15 MCQ + 15 short-answer per chapter question bank | 🟡 PROPOSED v1.0 |

---

## 13. CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-05-10 | Initial WS2.6 Platform Hooks documented per Mode A. Five hook decisions across Multi-modal Content, LMS Compatibility, Sandbox Compatibility, Edu OS Discovery Data Hooks, AI Assessment Hooks. Soft consideration discipline per D5 — chapter authoring proceeds for live delivery primarily, platform compatibility metadata added at minimal cost. | Foundation team |

---

> **End of WS2.6 — Platform Hooks.** This workstream defines HOW Wave 3 chapter authoring preserves Master Phase 2 evolution options without forcing premature platform engineering. Cross-reference [[WS2.4_Delivery-Model]] for Year 1 delivery primary architecture, [[01_Academy-Blueprint]] Pillar 5 for Master Phase 2 evolution arc, and [[Open-Questions-Register]] OQ-5 for Edu OS discovery scope.
