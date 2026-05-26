# WS-T1-DT-00 — Tier 1 Delivery Toolkit: Master Programme Architecture
> **Document type:** Operational — Trainer Reference Master
> **Version:** 1.0 LOCKED
> **Vault path:** `MindFleet-Academy/06_Delivery-Toolkit/Tier1/WS-T1-DT-00_Master-Programme-Architecture.md`
> **Integrates with:** All 10 Tier 1 session facilitation guides (WS-T1-S01 through WS-T1-S10)
> **Trainer profile required:** Framework-operational (Profile A). Quintuple deployment experience not required.
> **Last updated:** May 2026

---

## DOCUMENT PURPOSE

This is the master reference for every trainer delivering Tier 1 of MindFleet Academy. Read this before reading any individual session guide. It establishes the programme's design logic, the 10-session architecture and why sessions are sequenced the way they are, the trainer operating standards, the assessment approach, and the non-negotiables that no trainer may override.

---

## PART 1 — PROGRAMME PHILOSOPHY

### What Tier 1 is

Tier 1 is a 30-hour foundational programme in AI Governance for first-year students across all streams — BCA, BSc CS/IT, B.Com, BBA, BA, BSc Sciences. No prior knowledge is assumed. The only prerequisite is curiosity.

Tier 1 does not teach students to build AI. It teaches students to see AI the way the people who govern it see it — as a system with risks, data dependencies, lifecycle requirements, accountability structures, and societal implications. By the end of Tier 1, every student can read an enterprise AI deployment and identify what governance challenges it creates.

### What Tier 1 is not

Tier 1 is not a Python course. It is not a machine learning bootcamp. It is not prompt engineering. Every module taught in every college across India covers those things. MindFleet Academy Tier 1 teaches the substrate underneath — the governance, risk, and data architecture that determines whether AI systems actually work inside real organisations.

### The three-horizon structure

Tier 1 is designed in three horizons:

**Horizon 1 — The Problem (Sessions 1–3):** What is wrong with how AI graduates are trained today, and what do enterprises actually need? Introduces the AI Risk Periodic Table — the foundational risk classification framework.

**Horizon 2 — The Foundation (Sessions 4–7):** What makes AI systems trustworthy? Data governance, the AI governance lifecycle, and India's regulatory context. These four sessions give students the structural vocabulary they need for any AI governance conversation.

**Horizon 3 — The World and the Path (Sessions 8–10):** Where is AI governance going globally? What does the Autonomous Enterprise mean for careers? How does everything connect? Closes with the Tier 1 assessment.

### The Quintuple differentiation — how to use it in every session

At least once in every session, the trainer draws a live connection to how Quintuple's MindFleet platform addresses the concept being taught. This is not a sales pitch — it is proof that the concepts being taught are not theoretical. It is the reason MindFleet Academy is different from every other AI education programme in India.

The connection is always: "This isn't a framework someone wrote in a textbook. This is how a company in Chennai built their AI system to handle exactly this problem."

---

## PART 2 — THE 10-SESSION MAP

### Overview table

| Session | Title | Primary Chapter(s) | Duration | Horizon |
|---|---|---|---|---|
| S01 | AI in the Real World — What You Were Not Taught | V2.4.1 Autonomous Enterprise (intro) + programme framing | 3 hours | 1 |
| S02 | The AI Risk Periodic Table — Part 1 | V1.1.1 (Strategic, Governance, Data, Model risks) | 3 hours | 1 |
| S03 | The AI Risk Periodic Table — Part 2 | V1.1.1 (Technology, Human, Operational, External + severity) | 3 hours | 1 |
| S04 | Data — The Foundation of Every AI System | V3.1.1 (Pillars 1–4: Catalog, Lineage, Quality, Security) | 3 hours | 2 |
| S05 | Data Governance in Practice | V3.1.1 (Pillars 5–8: Access Control, Metadata, Compliance, Audit) | 3 hours | 2 |
| S06 | How AI Moves from Idea to Production | V2.2.1 NIST AI RMF (intro) + G2 Governance Cycle (Tier 1 depth) | 3 hours | 2 |
| S07 | India's AI Regulatory Landscape | V3.2.1 DPDPA + V2.3.1 Indian AI Policy + V3.2.6 Sector Summary (overview) | 3 hours | 2 |
| S08 | AI Governance Around the World | V2.2.2 EU AI Act (intro) + V1.2.1 OWASP (intro) + global landscape | 3 hours | 3 |
| S09 | The Autonomous Enterprise — Where AI is Taking Business | V2.4.1 Autonomous Enterprise (full) + career pathways | 3 hours | 3 |
| S10 | Integration, Career Paths, and Tier 1 Assessment | Synthesis across all sessions + Tier 1 assessment | 3 hours | 3 |

**Total:** 30 hours across 10 sessions.

### Session sequencing rationale

**S01 before everything else:** Students arrive with a mental model that AI = Python + ML + ChatGPT. S01 breaks that model first and replaces it with the governance-first frame. Without this, every subsequent session lands on soil that hasn't been prepared.

**S02–S03 before data governance:** Risk literacy is the lens through which everything else is understood. Students who can classify AI risks will understand why data governance matters (it prevents data risks). Students who haven't had risk literacy yet will hear data governance as abstract bureaucracy.

**S04–S05 before governance lifecycle:** You can't teach how AI is governed through its lifecycle (S06) without students understanding what data governance is — because every stage of the lifecycle has a data governance component.

**S06 before regulatory context:** The governance lifecycle is the operating model. Once students have the operating model, regulatory frameworks (DPDPA, RBI, EU AI Act) make sense as external requirements that the lifecycle must satisfy. Without the operating model, regulation sounds like a list of rules.

**S07 (India) before S08 (World):** Indian students need to see their own regulatory context before they can meaningfully contextualise global frameworks. The reverse order produces international frameworks that feel irrelevant.

**S09 near the end:** The Autonomous Enterprise is the most conceptually ambitious session. It requires students to have the vocabulary from S01–S08 before they can engage with the category argument. Placed too early, it reads as hyperbole. Placed after eight sessions of substantive content, it reads as synthesis.

**S10 last:** Assessment closes the programme, not opens it. Students are assessed on integration across all sessions — not just recall of individual sessions.

---

## PART 3 — CHAPTER-TO-SESSION MAPPING

### What each Tier 1 chapter covers vs. what gets taught in which session

The canon has 13 Tier 1 chapters. Not all 13 are given full dedicated sessions in the 30-hour programme. Some chapters are taught in depth; some are introduced at overview level. The following table makes this explicit.

| Chapter | Session(s) | Coverage level |
|---|---|---|
| V1.1.1 AI Risk Periodic Table | S02 + S03 | Full Tier 1 depth — 2 sessions |
| V1.2.1 OWASP Top 10 LLM | S08 | Introduction only — 30 minutes |
| V2.2.1 NIST AI RMF | S06 | Framework introduction — 45 minutes |
| V2.2.2 EU AI Act | S08 | Introduction + risk classification overview — 45 minutes |
| V2.3.1 Indian AI Policy | S07 | Principles + trajectory — 45 minutes |
| V2.4.1 Autonomous Enterprise | S01 (intro) + S09 (full) | Introduced S01, full delivery S09 |
| V3.1.1 Eight Pillars Data Governance | S04 + S05 | Full Tier 1 depth — 2 sessions |
| V3.2.1 DPDPA 2023 | S07 | Full Tier 1 depth — 75 minutes |
| V3.2.2 RBI Master Direction | S07 (mention) | Overview mention — 10 minutes |
| V3.2.3 IRDAI Guidelines | S07 (mention) | Overview mention — 10 minutes |
| V3.2.4 SEBI AI Governance | S07 (mention) | Overview mention — 5 minutes |
| V3.2.5 Companies Act | S07 (mention) | Overview mention — 5 minutes |
| V3.2.6 Indian Regulatory Sector Summary | S07 (synthesis frame) | Framework for understanding the landscape |
| G1 Persona Mesh | Not in Tier 1 | Tier 2 only |
| G2 Governance Cycle | S06 | Tier 1 introduction — 45 minutes |
| G3 Protocol Stack | Not in Tier 1 | Tier 2 only |

**Trainer note:** Layer B chapters (V3.2.2 through V3.2.5) are introduced by name and single-sentence description in S07 to give students the landscape map. They are not taught at chapter depth in Tier 1. Any student who asks for more depth on RBI or IRDAI is directed to Tier 2 — this is a deliberate programme design choice, not a knowledge gap.

---

## PART 4 — TRAINER OPERATING STANDARDS

### Non-negotiables

These apply to every session, every trainer, every institution. They are not suggestions.

**1. No departure from the session structure without Education Lead approval.** The session guides are prescriptive for good reason. A trainer who improvises extensively is not delivering MindFleet Academy — they are delivering their own programme under the Academy name. That damages brand consistency and Naan Mudhalvan documentation.

**2. The Quintuple connection is made in every session.** At minimum one point in every session connects the content to how Quintuple's MindFleet platform addresses it. This is the brand differentiator. A session without this connection is a generic AI workshop.

**3. No disparagement of other AI education programmes.** Do not say "TCS iON teaches Python — we teach the real thing." The correct framing is: "This programme teaches what most AI education programmes do not yet cover." Positive differentiation only.

**4. Student questions are always respected.** If a student asks a question the trainer cannot answer, the correct response is: "Good question — I'll research that and come back to you at the next session." Never improvise an answer to a governance or regulatory question. Wrong information about DPDPA or AI risk is worse than no information.

**5. Attendance documentation is non-negotiable.** Signed attendance sheets at every session. Geo-tagged photograph of the room at session start. These are the foundation of the Naan Mudhalvan empanelment file.

**6. Assessment integrity.** The Tier 1 assessment questions (Session 10) are Closed IP — trade secrets under Quintuple's IP Doctrine. They must not be shared with students before the assessment or retained by students after it. Paper-based assessment sheets are collected at the end of Session 10.

### Quality floor

Every session must achieve:
- Students can articulate the session's core concept in one sentence at the close
- At least one activity per session where students apply a framework to a real example
- At least one question taken from the floor and answered substantively
- Session delivery log submitted to Education Lead within 24 hours

### Language and accessibility

Tier 1 is taught in **English with Tamil explanations available**. The trainer may explain concepts in Tamil where a student is struggling, but all framework vocabulary (AI Risk Periodic Table, Eight Pillars, etc.) must be stated in English — these are the terms students will encounter in professional contexts.

---

## PART 5 — MATERIALS AND EQUIPMENT

### Per-session standard kit

| Item | Source | Notes |
|---|---|---|
| Projector / display screen | Institution provides | Minimum 80-inch display or projector |
| Session slide deck | Quintuple provides (Closed IP) | Sharmila distributes per session; not left with institution |
| Student workbook (Tier 1) | Quintuple prints | Provided to students at S01; used across all sessions |
| Attendance sheet (printed) | Sharmila's template | One sheet per session; collected at end |
| Whiteboard / flipchart | Institution provides | For live exercises |
| Timer (trainer's device) | Trainer brings | For keeping timed blocks on schedule |

### Student workbook

The Tier 1 Student Workbook is a separate production item (to be authored as part of the Delivery Toolkit backlog). Until produced, trainers use printed one-page exercise sheets per session.

---

## PART 6 — ASSESSMENT ARCHITECTURE

### Tier 1 assessment (Session 10)

**Format:** 60-minute written assessment in the final session.

**Structure:**
- Section A — 10 short-answer questions (2 marks each = 20 marks). One question per session topic.
- Section B — 2 case study questions (15 marks each = 30 marks). Students apply one framework from S02–S05 and one from S06–S09 to a provided scenario.
- Total: 50 marks.

**Pass mark:** 25/50 (50%).

**Certificate eligibility:** Pass (25+) + 80% attendance across 10 sessions.

### Comprehension checks (Sessions 1–9)

Each session guide includes a **3-question verbal comprehension check** in the final 10 minutes of the session. These are not graded — they confirm understanding before the next session builds on the current one. Trainers note any student who cannot answer the comprehension check and follow up at the start of the next session.

---

## PART 7 — HOW TO USE THE SESSION GUIDES

Each session guide (WS-T1-S01 through WS-T1-S10) follows a consistent structure:

| Section | Content |
|---|---|
| **Session at a glance** | Title, chapter source, duration, objectives, materials, trainer prep |
| **Opening hook** | First 10–15 minutes — designed to capture attention before content begins |
| **Content blocks** | Timed segments with key points, what to say, transitions between blocks |
| **Activities** | Structured exercises with exact instructions, timing, and debrief guidance |
| **Comprehension check** | 3 questions to verify understanding before close |
| **Session close and bridge** | How to end the session and set up the next one |
| **Trainer notes** | Common student questions and canonical answers; things that typically go wrong |

**Reading the guides:** Read the full guide at least 24 hours before the session. Do not read it for the first time on the day of delivery. The content blocks are meant to be internalised — trainers should present naturally, not read from the guide.

**Adapting the guides:** Minor adaptations are permitted — changing an example to a more local one, adjusting the pace of an activity if students are particularly engaged. Major structural changes (removing a content block, replacing an activity with an unstructured discussion) require Education Lead approval. When in doubt: deliver as written.

---

> **Document status:** v1.0 LOCKED
> **Vault path:** `MindFleet-Academy/06_Delivery-Toolkit/Tier1/WS-T1-DT-00_Master-Programme-Architecture.md`
> **Next documents:** WS-T1-S01 through WS-T1-S10 (individual session facilitation guides)
