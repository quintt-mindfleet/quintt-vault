# WS3.6.D2 — Capstone Selection Pathways
> **Version:** 1.0 LOCKED
> **Wave:** 3.6 Batch 7 — Option D Capstone Architecture Deep Dive
> **Document type:** Operational Synthesis — Selection and Assignment Architecture
> **Author:** MindFleet Academy Chief Education Strategist
> **Integrates with:** WS3.6.D1 (Capstone Integration Architecture), WS3.6.D3 (Examiner Training), WS3.6.D4 (Defence Protocol)
> **Status:** Canonical reference for pathway selection, mentor assignment, and cohort management
> **Last updated:** May 2026

---

## DOCUMENT PURPOSE

WS3.6.D1 established what the four pathways are and how they compose the capstone system. This document establishes the operational mechanics of how students enter pathways, how mentors are assigned, how pathway cohorts are managed at scale, and how pathway performance feeds forward into Tier 3 Builder Cohort selection.

Three audiences for this document:

1. **Sharmila (Education Lead)** — primary operational owner of pathway logistics, mentor assignment, and cohort management
2. **Trainers and pathway mentors** — understand the selection criteria, student profile expectations, and mentor assignment rationale
3. **SIASC faculty SPOC** — coordinate room allocation, student communication, and academic calendar integration

---

## SECTION 1 — PATHWAY SELECTION PROCESS

### 1.1 When selection happens

Pathway selection occurs at the end of **Session 9** — the final session of Phase 1 (T2.G2 Governance Cycle, Session 3). This is the correct point because:

- Students have completed 27 hours of Tier 2 foundation content (V1.1.1 Risk + V3.1.1 Data Governance + G2 Governance Cycle)
- Students have enough framework exposure to make an informed pathway choice
- Selection at Session 9 gives 1 week of administrative processing time before Session 10 begins
- Selecting earlier (Session 1–6) is premature — students have insufficient context to choose meaningfully
- Selecting later (Session 10+) collapses the pathway differentiation window

### 1.2 Selection mechanism

**Step 1 — Pathway Orientation (Session 9, final 45 minutes)**

At the end of Session 9, the trainer delivers a structured Pathway Orientation:
- 10 minutes: Four pathways introduced (names, chapter composition, capstone brief summary, career relevance)
- 15 minutes: Pathway-stream fit matrix presented (recommended and alternative pathways per stream)
- 10 minutes: Q&A — students ask clarifying questions about pathway content and capstone expectations
- 10 minutes: Students complete the Pathway Selection Form (Appendix A of this document)

**Step 2 — Pathway Selection Form submission**

Students submit the Pathway Selection Form at the end of Session 9. The form captures:
- First choice pathway
- Second choice pathway (in case first choice is oversubscribed or not available)
- Rationale for choice (2–3 sentences)
- Acknowledgement of trainer profile required for each pathway

Forms submitted to Sharmila (or designated college SPOC) immediately after Session 9.

**Step 3 — Pathway assignment confirmation (within 48 hours of Session 9)**

Sharmila reviews all forms and confirms pathway assignments. Assignment logic:
- First choice honoured unless pathway is unavailable (trainer not yet confirmed) or student is clearly misaligned (see Section 1.3 below)
- If Pathway 2 BFSI trainer not confirmed for Year 1: all Pathway 2 first-choice students offered Pathway 1 as primary alternative, with BFSI depth integrated as supplementary reading
- No pathway is forced — if a student's first and second choice are both unavailable, Sharmila holds a 10-minute conversation with the student to agree an alternative

**Step 4 — Pathway assignment communicated**

Pathway assignment communicated to students and college SPOC no later than 72 hours after Session 9. Communication includes: assigned pathway, room number for Session 10, trainer name, and a one-paragraph summary of what Session 10 will cover.

### 1.3 Pathway misalignment check

Sharmila applies a lightweight misalignment check before confirming assignments. Flag for conversation (not automatic re-direction) if:

| Signal | Likely misalignment | Conversation trigger |
|---|---|---|
| Commerce student selects Pathway 3 (AI Operations) | May not have technical architecture vocabulary for G1/G3 content | Ask: "What draws you to this pathway? Have you reviewed the capstone brief for Pathway 3?" |
| BCA/CS student selects Pathway 4 (Strategy) exclusively | May benefit from Pathway 3 technical depth before strategy framing | Ask: "Are you interested in the business strategy or the technical architecture angle? Both are valuable — let's confirm the right fit." |
| Any student selects a pathway without completing the rationale field | Uninformed selection | Ask: "Tell me more about why this pathway interests you — that helps us confirm it's the right fit." |
| Large skew toward one pathway (>60% in single pathway) | Herd behaviour, not genuine interest distribution | Check whether the pathway orientation gave adequate information about all four pathways. If needed, re-deliver Pathway 2 and Pathway 3 descriptions with more context before confirming assignments. |

**Hard stop (only two conditions warrant automatic re-direction):**
1. Student has no measurable foundation in either Phase 1 content or pathway Phase 2 content (e.g., persistent non-attendance across multiple sessions) — defer capstone participation, no certificate issued until foundation completed
2. The pathway trainer is confirmed unavailable and no qualified alternative exists — in this case Sharmila must hold a group conversation with all affected students and offer alternatives transparently

---

## SECTION 2 — PATHWAY SELECTION CRITERIA (DETAILED)

### 2.1 Pathway 1 — AI Governance Foundations

**Ideal student profile:**
- Stream: Sciences, Arts, Humanities, or any stream with analytical curiosity
- Career interest: AI governance roles, policy, compliance, consulting, product management, operations management
- Characteristic: Comfortable reasoning about abstract systems; not necessarily technical but able to follow logical frameworks; willing to engage with regulatory language at a working level

**What the capstone will demand:**
- Multi-framework synthesis across four chapters (V1.1.1 + V3.1.1 + G2 + V3.2.1)
- Structured written reasoning (15–25 page professional document)
- Ability to reason about what a business does not yet know — the artefact must document uncertainty honestly, not fabricate certainty
- Understanding of DPDPA 2023 at operational (not legal citation) depth

**Red flags — student unlikely to succeed in this pathway without intervention:**
- Cannot articulate what a governance framework is after Session 9 (may need Tier 1 remediation before Tier 2 progression)
- Expects the capstone to be a summary of frameworks rather than an applied analysis of a specific business context

**Recommended cohort size for SIASC Year 1:** 30–40% of Tier 2 cohort. This is the broadest pathway — accessible to all streams. If Arts and Sciences departments are large, this pathway absorbs most of those students.

---

### 2.2 Pathway 2 — BFSI Governance

**Ideal student profile:**
- Stream: B.Com, BBA, MBA, or BCA/BSc CS students with fintech or regulatory technology interest
- Career interest: Banking, NBFC, insurance, regulatory consulting, compliance, audit, risk management
- Characteristic: Interested in how financial services actually operates; not intimidated by regulatory language; able to connect compliance requirements to operational decisions

**What the capstone will demand:**
- Understanding of RBI Master Direction on IT Governance and/or IRDAI Information and Cyber Security Guidelines at working depth (not legal expert level — practitioner level)
- Ability to construct a compliance programme that is operationally realistic, not theoretically complete
- Sector-contextualised risk classification (understanding that a credit risk AI failure has different consequence than a dispatch AI failure)
- Inspection-readiness thinking: documenting evidence as if a regulator might request it

**Red flags — student unlikely to succeed without intervention:**
- No baseline understanding of what a bank, NBFC, or insurance company does operationally (can be remediated with a 30-minute pre-reading assignment before Session 10)
- Selects this pathway for perceived difficulty/prestige rather than genuine interest in BFSI context

**Trainer dependency:** This pathway is only available for SIASC Year 1 if a DPO/CISO/regulatory consulting profile trainer is confirmed. If not confirmed, Sharmila escalates to founder 8 weeks before Session 10. The founder makes the final call on whether to proceed with Pathway 2 or convert affected students to Pathway 1.

**Recommended cohort size for SIASC Year 1:** 20–30% of Tier 2 cohort. Commerce and BBA departments are the primary source. BCA students with fintech interest may also select this pathway.

---

### 2.3 Pathway 3 — AI Operations & Infrastructure

**Ideal student profile:**
- Stream: BCA, BSc CS, BSc IT
- Career interest: AI engineering, systems architecture, AI infrastructure, technical governance, AI product management
- Characteristic: Thinks in systems; comfortable with the idea of designed authority boundaries; curious about how AI agents interact and fail; able to hold multiple technical constraints simultaneously

**What the capstone will demand:**
- Architecture-level thinking (not implementation coding — design and specification)
- Ability to reason about failure modes in a multi-agent system — anticipating how and where the system breaks before it breaks
- Understanding of the Quintuple Persona Mesh and Protocol Stack at operational depth (the most technically demanding content in the entire Tier 2 programme)
- A capstone artefact that specifies — not just describes — the agent architecture: authority bounds, protocol selections, governance gates, with explicit reasoning for each choice

**Red flags — student unlikely to succeed without intervention:**
- No exposure to systems thinking or architecture concepts after Session 9 (architecture thinking can be developed but requires mentor investment)
- Expects to write code as part of the capstone (this is a governance and specification exercise, not an implementation exercise — clarify early)

**Trainer dependency:** Phase 2 Sessions 10–12 (G1 + G3 content) require Quintuple deployment experience. Founder or Sharmila must be physically present. For SIASC Year 1, this is non-negotiable. No qualified external trainer can deliver this content without live deployment experience.

**Tier 3 signal:** This pathway has the highest correlation with Tier 3 Builder Cohort readiness. Students who score in the top 10–15% of Pathway 3 capstone defences are the primary Tier 3 candidate pool. This should be communicated to students at Session 9 orientation — it is a legitimate draw for technically ambitious students.

**Recommended cohort size for SIASC Year 1:** 15–25% of Tier 2 cohort. BCA and BSc CS/IT are the primary source. Keep the group to a manageable size — 60–80 students maximum for Year 1 given the Quintuple deployment experience trainer constraint. If BCA and BSc CS departments are large, use a merit-based selection (Session 1–9 performance) to cap Pathway 3 at 80 students in Year 1.

---

### 2.4 Pathway 4 — Enterprise AI Strategy

**Ideal student profile:**
- Stream: BBA, MBA, BA Economics, BA Sociology, B.Com, or technically inclined BCA/CS students who want business strategy exposure
- Career interest: Strategy consulting, entrepreneurship, business development, AI product strategy, policy, senior management
- Characteristic: Thinks about business models and competitive advantage; comfortable making arguments under uncertainty; interested in the 'why' of AI adoption, not just the 'how'

**What the capstone will demand:**
- Construction of a strategic argument — not just a description of what Autonomous Enterprise means, but a reasoned case for why a specific business should pursue it
- Familiarity with the twelve canonical skeptic questions from T2.V2.4.1 — the defence panel will use at least six of these as probing questions
- Executive communication quality — the capstone artefact section 6 (executive brief) must be written as if it will be read by a board or investor, not a professor
- The student must be able to hold the strategic argument under direct challenge at the defence panel — this pathway's defence is the most adversarial of the four

**Red flags — student unlikely to succeed without intervention:**
- Cannot articulate what competitive advantage means after Session 9
- Selects this pathway as a default because "it seems like the most general" — this pathway requires genuine strategic ambition; a student without that orientation will produce a generic summary document that fails the defence

**Trainer dependency:** Framework-operational trainer sufficient. However, the trainer must be deeply fluent in Quintuple's category vocabulary (Autonomous Enterprise, LCM, 8-Layer Architecture, I=MC²) and able to represent it with conviction. A trainer who cannot field the twelve canonical skeptic questions from a student's perspective will not be able to prepare students for the defence panel.

**Recommended cohort size for SIASC Year 1:** 15–25% of Tier 2 cohort. BBA and MBA are the primary source. Open to BA streams — the public sector variant of the capstone brief is designed for Arts and Social Sciences students.

---

## SECTION 3 — MENTOR ASSIGNMENT ARCHITECTURE

### 3.1 Mentor profiles required

Four distinct mentor profiles correspond to the four pathways:

| Profile | Pathway(s) | Competency requirement | Recruitment source |
|---|---|---|---|
| **Profile A — Framework-Operational** | P1 Governance Foundations, P4 Strategy | Deep fluency in MindFleet Academy canon (V1.1.1, V3.1.1, G2, V2.4.1); experience applying governance frameworks in business or consulting contexts | Recent graduates with 2–3 years consulting/governance experience; Quintuple AI Governance Trainer Certification programme completers |
| **Profile B — Sector-Operational BFSI** | P2 BFSI Governance | Working experience as DPO, CISO, regulatory compliance officer, or risk consultant in a BFSI organisation; familiarity with RBI and IRDAI regulatory frameworks | LinkedIn targeted outreach to DPO/CISO/risk consulting community; professional associations (ISACA, ICA India, banking compliance networks) |
| **Profile C — Quintuple Deployment-Experienced** | P3 AI Operations, Phase 1 Sessions 7–9 (all pathways) | Has worked directly with MindFleet deployment — understands G1 Persona Mesh, G2 Governance Cycle, G3 Protocol Stack from operational experience | Founder (Anand Ganesan), Sharmila, Quintuple engineering team members trained by founder |
| **Profile D — Co-facilitator (College Faculty)** | All pathways (supporting role) | Completed 6-day Faculty Development Programme; familiar with all three Phase 1 chapters at Tier 1 depth; comfortable managing classroom logistics for pathway group sessions | SIASC faculty assigned as FDP completers |

### 3.2 Mentor-to-student ratios

| Phase | Ratio | Rationale |
|---|---|---|
| Phase 1 (Sessions 1–9) — all students together | 1:50 (lead trainer) + 1 faculty co-facilitator | Standard Tier 2 ratio; Phase 1 is instructor-led content delivery with case study discussion |
| Phase 2 (Sessions 10–12) — pathway groups | 1:30 per pathway group | Premium Tier 2 ratio; differentiated content requires more active facilitation |
| Phase 3 (Sessions 13–14) — capstone development | 1:20 per pathway group | Mentorship-intensive; individual scoping review and draft feedback requires reduced ratio |
| Phase 4 (Session 15) — defence panel | 2 examiners per 5–6 students (per 3-hour slot) | Panel composition: 1 Quintuple representative + 1 faculty co-examiner |

### 3.3 Mentor assignment logic

**Rule 1 — Pathway ownership.** Each pathway has a designated lead mentor. The lead mentor is present for all Phase 2 and Phase 3 sessions for that pathway group. The lead mentor is also a primary examiner at the defence panel. Mentor consistency across Phases 2–4 is non-negotiable — students must not encounter a different mentor at their defence than the one who supervised their capstone development.

**Rule 2 — Profile match.** Lead mentor for each pathway must meet the minimum profile requirement for that pathway. No exceptions. If a Profile B mentor cannot be confirmed for Pathway 2, Pathway 2 is either not offered or simplified to remove RBI/IRDAI depth (as specified in WS3.6.D1 Section 6.1 fallback).

**Rule 3 — Quintuple representative continuity.** The Quintuple representative assigned to Phase 1 Sessions 7–9 (G2 delivery) should ideally be the same person who delivers Phase 2 for Pathway 3. This ensures the live system reference points used in G2 are the same reference points used in G1 and G3 — continuity of the deployment narrative matters. For SIASC Year 1, this person is the founder.

**Rule 4 — Faculty co-facilitator role.** SIASC faculty FDP completers serve as co-facilitators, not lead trainers, in Year 1. Their role in Phase 2 and Phase 3 is: classroom management, student attendance tracking, escalation of student difficulties to lead mentor, and co-examiner role at defence (scored dimension: professional presentation quality only — not framework content, which is scored by the Quintuple representative).

**Rule 5 — Mentor briefing before each phase.** Lead mentors receive a formal briefing from Sharmila before Phase 2 begins and before Phase 3 begins. The briefing covers: pathway group composition, students flagged for academic difficulty in Phase 1, capstone brief details, and known boundary conditions for the pathway's content. This briefing is 60–90 minutes, in person or video call. No mentor enters Phase 2 without a confirmed briefing.

### 3.4 Mentor assignment for SIASC Year 1 (specific)

| Pathway | Lead mentor | Profile | Confirmed? |
|---|---|---|---|
| P1 — AI Governance Foundations | Profile A trainer (to be recruited) | Framework-operational | Pending — Sharmila recruitment priority |
| P2 — BFSI Governance | Profile B trainer (DPO/CISO profile) | Sector-operational BFSI | Pending — binding risk; escalate to founder if not confirmed 8 weeks before Session 10 |
| P3 — AI Operations | Anand Ganesan (founder) + Sharmila (co-facilitator) | Quintuple deployment-experienced | Confirmed — founder commitment |
| P4 — Enterprise AI Strategy | Profile A trainer (may be same as P1 if cohort size allows) | Framework-operational | Pending — Sharmila recruitment priority |
| Phase 1 Sessions 7–9 (all) | Anand Ganesan (founder) | Quintuple deployment-experienced | Confirmed — founder commitment |

**Sharmila action items from this table:**
1. Recruit minimum 2 Profile A trainers for P1 and P4 (may share if cohort size for each is under 60)
2. Recruit 1 Profile B trainer for P2 — this is the single highest-risk recruitment gap
3. Confirm SIASC faculty FDP completers for co-facilitator roles in all pathways
4. Brief all trainers using mentor briefing protocol before Phase 2 begins

---

## SECTION 4 — COHORT MANAGEMENT AT SIASC SCALE

### 4.1 Projected pathway distribution for 800-student Tier 2 cohort

Based on SIASC's department composition (22 departments, mix of Arts & Science, Commerce, BCA/BSc CS/IT):

| Pathway | Projected % | Projected student count | Mentor groups needed |
|---|---|---|---|
| P1 — AI Governance Foundations | 35% | ~280 students | 5–6 groups of ~50 |
| P2 — BFSI Governance | 25% | ~200 students | 4 groups of ~50 |
| P3 — AI Operations | 20% | ~160 students (Year 1 cap: 80) | 3 groups of ~30 (capped) |
| P4 — Enterprise AI Strategy | 20% | ~160 students | 3–4 groups of ~40–50 |

**Note on Pathway 3 cap:** If BCA and BSc CS/IT departments represent 20%+ of the cohort and all select Pathway 3, and the Quintuple deployment-experienced trainer constraint limits Pathway 3 to 80 students in Year 1, the overflow students (beyond 80) should be offered Pathway 1 or Pathway 4 as alternatives, with an explicit explanation to students that Pathway 3 capacity is limited in Year 1 and will expand in Year 2.

### 4.2 Room allocation requirements

| Phase | P1 | P2 | P3 | P4 |
|---|---|---|---|---|
| Sessions 1–9 (Phase 1) | All students together — large auditorium or combined rooms | — | — | — |
| Sessions 10–12 (Phase 2) | 5–6 rooms of 50 | 4 rooms of 50 | 3 rooms of ~27 (capped) | 3–4 rooms of 40–50 |
| Sessions 13–14 (Phase 3) | 5–6 rooms | 4 rooms | 3 rooms | 3–4 rooms |
| Session 15 (Phase 4 defence) | Multiple defence rooms — see WS3.6.D4 | — | — | — |

College SPOC must confirm room availability at minimum 3 weeks before Session 10. Sharmila owns the room allocation communication.

### 4.3 Student progress tracking

Sharmila maintains a cohort tracking register from Session 1. The register tracks:

| Column | Data | Updated |
|---|---|---|
| Student name, roll number, department | Static | Session 1 |
| Pathway assigned | Static (after Session 9) | After Session 9 |
| Phase 1 attendance (Sessions 1–9) | Per session | Each session |
| Phase 2 attendance (Sessions 10–12) | Per session | Each session |
| Capstone Scoping Template — status | Pending / Submitted / Approved / Revision requested | Session 13 |
| Draft submission — status | Pending / Submitted | 24h before Session 15 |
| Defence slot | Date, time, room, panel | 2 weeks before Session 15 |
| Defence result | Pass / Deferred / Distinction | Session 15 |
| Certificate eligibility | Yes / Deferred | Post-defence |

This register is the operational backbone of Academy delivery. It is also the Naan Mudhalvan-aligned documentation record. Sharmila owns it. College SPOC has read access. Founder reviews it at the end of Phase 2 and before Session 15.

### 4.4 Handling dropouts and deferrals

**Dropout during Phase 1 (Sessions 1–9):** Student does not continue to Phase 2. No certificate issued. Attendance data retained for Naan Mudhalvan documentation. No make-up pathway sessions offered — Phase 1 must be completed in sequence.

**Dropout after Phase 2 (Sessions 10–12) but before Phase 3:** Student does not continue to Phase 3. No certificate issued. Student may apply for the following year's cohort and request pathway credit for Phase 2 content completed (at Sharmila's discretion).

**Capstone non-submission (missed Session 14 draft or Session 15 defence):** Student is deferred, not failed. A deferred student has one opportunity to complete the capstone in the following semester. Deferred students are not eligible for Tier 3 consideration until the capstone is completed and passed.

**Failed defence:** A student who attends the defence but does not meet the pass threshold (see WS3.6.D4) is offered one remediation opportunity. Remediation: revised artefact submitted within 4 weeks; defence repeated with the original panel or equivalent. Failed remediation = no certificate for this cohort year.

---

## SECTION 5 — PATHWAY-TO-TIER 3 PIPELINE

### 5.1 Tier 3 Builder Cohort selection signal

The Tier 3 Builder Cohort selects the top 10–15% of Tier 2 completers. Pathway capstone performance is the primary selection signal, but pathway is not a disqualifier — a Pathway 4 Strategy student who demonstrates exceptional reasoning capability is a stronger Tier 3 candidate than a Pathway 3 Operations student who passed but did not excel.

**Primary Tier 3 signals by pathway:**

| Pathway | Primary Tier 3 signal | Secondary signal |
|---|---|---|
| P3 — AI Operations | Capstone artefact demonstrates architecture-level thinking across G1 + G3 + G2 integration; defence panel notes exceptional systems reasoning | Phase 2 session participation quality (as noted by lead mentor in mentor briefing notes) |
| P1 — AI Governance Foundations | Capstone demonstrates integrative mastery — student synthesised all four chapters into a coherent governance brief without prompting | Defence adversarial question handling — how the student reasons under challenge |
| P4 — Enterprise AI Strategy | Student constructs an original strategic argument, not a framework summary; can handle all 12 canonical skeptic questions under direct challenge | Quality of the executive brief (Section 6 of the capstone artefact) |
| P2 — BFSI Governance | Student demonstrates operational depth — the compliance programme is implementable, not theoretical | Evidence quality — documented evidence requirements are realistic and sector-specific |

### 5.2 Tier 3 selection process

**Step 1:** After Session 15 defences are complete (all pathways), Sharmila compiles the full cohort defence scores from all examiner panels.

**Step 2:** Founder reviews the top 20% of scorers across all pathways. This review focuses on the examiner panel's qualitative notes, not just the numerical score.

**Step 3:** Founder selects the Tier 3 cohort (target: top 10–15%) and communicates offers within 2 weeks of the final defence session.

**Step 4:** Tier 3 offer includes: Builder Cohort Certificate pathway, paid internship timeline, direct Quintuple engineering team contact, and expectations for the 6–8 week engagement.

**Step 5:** Students who decline the Tier 3 offer are thanked and documented. Their capstone artefacts are retained as portfolio evidence for placement support.

### 5.3 Pathway 3 priority for Tier 3

For SIASC Year 1, Pathway 3 (AI Operations) students who demonstrate architecture-level thinking in their capstone are the highest-priority Tier 3 candidates. The rationale: Quintuple's immediate engineering needs are most directly served by students who have demonstrated governance-first systems thinking about multi-agent AI deployment. Pathway 4 Strategy students are the second priority for future business development roles.

This priority should not be communicated to students explicitly as a hierarchy — all pathways have equal certificate value. But the founder should apply this priority filter when reviewing the top 20% during the Tier 3 selection step.

---

## SECTION 6 — PATHWAY SELECTION FORM (APPENDIX A)

To be distributed at end of Session 9 and collected before students leave.

```
MINDFLEET ACADEMY — TIER 2 PATHWAY SELECTION FORM

Academic Year: 2026-27
Institution: SIASC, Tiruvannamalai
Session completed: Session 9 (T2.G2 Governance Cycle — Session 3)

Student details:
Name:
Roll number:
Department / stream:
Year of study:

PATHWAY SELECTION

First choice pathway (circle one):
   Pathway 1 — AI Governance Foundations
   Pathway 2 — BFSI Governance
   Pathway 3 — AI Operations & Infrastructure
   Pathway 4 — Enterprise AI Strategy

Second choice pathway (circle one, in case first choice is unavailable):
   Pathway 1 — AI Governance Foundations
   Pathway 2 — BFSI Governance
   Pathway 3 — AI Operations & Infrastructure
   Pathway 4 — Enterprise AI Strategy

Why I am choosing my first choice pathway (2–3 sentences):



What I hope to demonstrate in my capstone artefact:



Career areas this pathway connects to for me:



I confirm that I have attended at least 7 of 9 Phase 1 sessions and am ready to proceed to
Phase 2: Yes / No (circle one)

Student signature:
Date:

--- FOR ADMINISTRATIVE USE ---
Assignment confirmed by (Sharmila / Education Lead):
Date confirmed:
Any misalignment flag raised: Yes / No
If yes — conversation held on (date):
Outcome of conversation:
Final pathway assigned:
```

---

## APPENDIX B — PATHWAY ORIENTATION SCRIPT (Session 9 final 45 minutes)

For use by lead trainer at Session 9. Not a word-for-word script — a structured outline.

**[0:00–0:10] — Four pathways introduced**

"You have now completed 27 hours of Tier 2 content — Risk, Data Governance, and the Governance Cycle. In the next six sessions, we go deeper. But where you go deeper depends on which direction matters most to you. Let me show you four pathways."

[Present each pathway — name, 2-sentence description, capstone brief summary, one sentence on career relevance. Keep it crisp — this is orientation, not selling.]

**[0:10–0:25] — Pathway-stream fit matrix presented**

"Here is where most students from each stream tend to find the strongest fit — but it is not a rule. It is a starting point for your own thinking."

[Present the stream-to-pathway recommendation table from WS3.6.D1 Section 2.3.]

"The question to ask yourself is not 'which pathway is easiest' — they are all demanding. The question is 'which business context in the capstone brief do I want to spend the next six weeks working inside?'"

**[0:25–0:35] — Q&A**

Take questions. Common questions anticipated:

Q: "Can I switch pathways after Session 10?"
A: "No. Pathway assignment is confirmed before Session 10 and cannot be changed after Phase 2 begins. The capstone brief is pathway-specific and sessions build on each other."

Q: "Which pathway is best for placement?"
A: "All four pathways carry the same co-branded certificate. Placement is determined by how well you perform in your chosen pathway, not which pathway you chose. Choose the one where you will do your best work."

Q: "Is Pathway 3 only for BCA students?"
A: "Pathway 3 is recommended for BCA and BSc CS/IT students because it has the most technical architecture content. But if a student from another stream has genuine interest and has shown strong analytical performance in Sessions 1–9, they can select it. The mentor will assess fit at Session 10."

Q: "What is the Tier 3 Builder Cohort?"
A: "The top 10–15% of all Tier 2 capstone scores are invited to join the Quintuple Builder Cohort — a 6–8 week paid engagement where you work directly on the MindFleet platform. Certificate, professional reference, and a paid internship pathway. Any pathway can qualify. The quality of your capstone artefact and your performance in the defence panel determines your candidacy."

**[0:35–0:45] — Form distribution and collection**

"Take the next 10 minutes to complete the Pathway Selection Form. Be honest about your reasoning — this helps us match you to the right mentor and confirm your place in the right group. If you are genuinely undecided between two pathways, mark both and write that in the rationale section. We will follow up with you."

Collect all forms before students leave Session 9.

---

> **Document status:** v1.0 LOCKED
> **Integrates with:** WS3.6.D1 (Capstone Integration Architecture), WS3.6.D3 (Examiner Training), WS3.6.D4 (Defence Protocol)
> **Next document:** WS3.6.D3 Examiner Training Material
