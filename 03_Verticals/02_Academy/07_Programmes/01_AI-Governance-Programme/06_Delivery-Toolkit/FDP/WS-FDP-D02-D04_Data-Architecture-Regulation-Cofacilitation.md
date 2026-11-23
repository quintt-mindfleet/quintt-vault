# WS-FDP-D02-D04 — FDP Days 2–4: Data, Architecture, Regulation, and Co-facilitation
> **Days:** 2, 3, and 4 of 6
> **Vault path:** `MindFleet-Academy/06_Delivery-Toolkit/FDP/WS-FDP-D02-D04_Data-Architecture-Regulation-Cofacilitation.md`

---

# DAY 2 — DATA GOVERNANCE AND AI ARCHITECTURE
> **Duration:** 7 hours | **Led by:** Founder

## Day Objectives

By end of Day 2, faculty can:
1. Name and describe all 8 pillars of data governance
2. Assess an organisation's data governance maturity using the 4-level scale
3. Name the 5 stages of the AI governance lifecycle and describe the key governance activity at each
4. Connect specific data risk categories (from Day 1) to specific pillars that address them
5. Identify governance cycle stage failures in a given deployment narrative

## Day Structure

| Segment | Content | Duration |
|---|---|---|
| Day 1 consolidation | Quick recall + risk register review | 30 min |
| Session A | Eight Pillars of Data Governance — Pillars 1–4 | 60 min |
| Session B | Eight Pillars — Pillars 5–8 | 60 min |
| *Break* | | 15 min |
| Workshop 1 | Full 8-pillar maturity assessment exercise | 45 min |
| *Lunch* | | 60 min |
| Session C | The AI Governance Lifecycle — 5 stages | 60 min |
| Workshop 2 | Lifecycle gap analysis — two deployment scenarios | 45 min |
| Session D | Risk-Pillar-Lifecycle integration | 30 min |
| Day close + preview | | 15 min |
| **Total** | | **420 min** |

---

## SESSION GUIDES

### Day 1 Consolidation (30 min)

Quick recall: go around the room. Each faculty member names one pillar (they don't know the pillars yet — this is a setup). Take blank answers as expected. Then:

> *"You can name risk categories now. By end of today, you'll be able to name all eight pillars of data governance. The connection between them is: risk categories tell you what can go wrong; pillars tell you what architecture prevents it."*

Review 2–3 risk registers from Workshop 2 (Day 1) as a group — brief, focused on precision of categorisation. Not grades — calibration.

---

### Session A — Eight Pillars of Data Governance: Pillars 1–4 (60 min)

**Delivered at professional pace — approximately 12 min per pillar including examples and faculty-specific framing.**

**Pillar 1 — Data Catalog (12 min)**
Definition, elements (inventory, classification, ownership, usage registry), consequence of absence. Faculty framing: *"For your departments that do any research using data — student records, survey data, institutional metrics — a Data Catalog is the governance structure that makes that data usable and auditable. Ask your IT department whether one exists. The answer will be informative."*

**Pillar 2 — Data Lineage (12 min)**
Definition, what lineage documents, why it is the audit prerequisite for AI, consequence of absence. Real example: undocumented data transformation scripts — one person's knowledge, single point of failure. Faculty framing: *"Your students will encounter data lineage requirements in their first data governance roles. Being able to explain what lineage is and why regulators require it is a direct skill they will use."*

**Pillar 3 — Data Quality Checks (12 min)**
Definition, five dimensions (completeness, accuracy, consistency, timeliness, validity), connection to bias detection, consequence of absence. Faculty framing: The academic research parallel is useful — research data quality is a concept every academic understands. Enterprise data quality is the same rigour applied at operational scale.

**Pillar 4 — Data Security (12 min)**
Definition, encryption/de-identification/access minimisation/breach detection, DPDPA obligation connection. Faculty framing: *"Under DPDPA 2023, any institution processing student personal data — which every college does — has security safeguard obligations. Pillar 4 is directly relevant to your institution's own compliance posture, not just your students' future employers."*

**Exercise A-1 (12 min):** Four scenarios — identify which of the four pillars is most critically absent and what the consequence is.

---

### Session B — Eight Pillars: Pillars 5–8 (60 min)

Same format as Session A.

**Pillar 5 — Access Control (12 min)**
Definition, role-based access, least privilege principle, access review cadence. The 71 RLS policies in MindFleet as a concrete production example.

**Pillar 6 — Metadata Management (12 min)**
Definition, discovery, interpretation, compliance classification. The "invisible failure" framing — metadata absence doesn't announce itself; it creates silent misuse.

**Pillar 7 — Compliance Tracking (20 min)**
Definition, processing records under DPDPA, regulatory change monitoring, consent management. Slightly more time here because DPDPA compliance tracking connects directly to Day 3's regulatory content. This is the integration point.

**Pillar 8 — Audit Logs (16 min)**
Definition, what logs must capture for AI systems, why Pillar 8 is architecturally distinct (proves rather than does), retention requirements. Connection to Layer 8 of MindFleet's 8-Layer Architecture.

**Exercise B-1 (embedded, 15 min within 60 min):** After Pillar 6 — risk register from Day 1 mapped to pillar responses. Each faculty member takes their Day 1 risk register and identifies which pillar would address each data-related risk. This is the integration exercise that connects Days 1 and 2.

---

### Workshop 1 — Full 8-Pillar Maturity Assessment (45 min)

Faculty assess a mid-complexity organisation against all 8 pillars using the 4-level maturity scale (Absent / Informal / Documented / Validated).

**Organisation profile provided:** A state government department running an AI-powered scholarship eligibility system processing 50,000+ student applications annually. The profile provides enough detail to assess 6 of the 8 pillars definitively; 2 pillars have ambiguous evidence.

**Output expected:** Maturity assessment table (4 levels per pillar with 1-sentence justification) + highest-priority remediation recommendation with reason.

**Debrief focus:** Highlight the two ambiguous pillars — this teaches faculty how to handle incomplete information in a governance assessment, which is the real-world condition they will teach students in Tier 2.

---

### Session C — AI Governance Lifecycle: 5 Stages (60 min)

**Format:** Narrative + diagram + application at professional pace.

**Deliver in order:** Plan → Build → Deploy → Operate → Review. For each stage: what governance activities happen here (10 min), what governance gate exists at the end of this stage (2 min), and what happens when this stage is skipped or weakened (3 min).

**The continuous cycle emphasis:**
> *"The stage that most enterprise AI deployments skip is Review. Plan and Build get attention because they are exciting. Deploy gets attention because it is risky. Operate gets attention when things break. Review gets deferred because it requires acknowledging that the system may need to change — and change is uncomfortable. The result is AI systems that drift, degrade, and eventually fail in ways that a regular Review would have caught."*

**NIST AI RMF alignment (10 min at end of Session C):**
Map GOVERN → MAP → MEASURE → MANAGE to the governance lifecycle stages. The alignment table from WS-T1-S06 is the reference. Faculty should be able to explain this alignment to a student who asks: "Is this framework the same as NIST?"

---

### Workshop 2 — Lifecycle Gap Analysis (45 min)

Two deployment narratives — one for each half of the room. Faculty identify governance stage failures and recommendations.

**Narrative 1 (for half the room):** A fintech company deploys a credit risk AI in 10 weeks from concept to production. Test data and production data are from different demographic contexts. No performance monitoring is active. First external audit is requested by RBI 6 months after deployment.

**Narrative 2 (for other half):** A healthcare NGO deploys a field-worker AI tool. Good Plan and Build stages. Deployed successfully. Field workers report accuracy concerns after 4 months. No reporting mechanism exists. No Review is scheduled.

Both groups present their gap analysis to each other (5 min per group). Cross-group learning: Narrative 1 fails at Plan and Build; Narrative 2 fails at Operate and Review. Both failure patterns are equally dangerous and equally common.

---

### Session D — Integration: Risk, Pillars, Lifecycle (30 min)

Close the day by showing the three frameworks as one system:

**Risk Periodic Table** identifies what can go wrong.
**Eight Pillars** provide the data infrastructure that prevents data-category risks.
**Governance Lifecycle** is the operational process that makes both the Pillars and the risk assessment continuous rather than one-time.

Draw the integration diagram on the whiteboard (same as WS-T1-S10 synthesis). Faculty should leave able to explain this integration to a student.

**Final exercise (15 min):** A student asks: "Why do I need to learn all three frameworks? Can't I just learn one?" Faculty write a 3-sentence response. Share 3–4 responses. This is the first rehearsal of an explanation they will actually need to give.

---

### Day 2 Close (15 min)

Consolidation recap. Day 3 preview: regulatory landscape.

> *"Days 1 and 2 gave you the frameworks. Day 3 gives you the legal context: what Indian regulators require, what DPDPA obliges, where global regulation is heading. This is the content your students will most often ask real questions about — because it connects directly to their future careers."*

---

# DAY 3 — INDIA'S REGULATORY LANDSCAPE AND GLOBAL FRAMEWORKS
> **Duration:** 7 hours | **Led by:** Founder (Sessions A–B) + Sharmila (Sessions C–D and Workshop 2)

## Day Objectives

By end of Day 3, faculty can:
1. State the core DPDPA 2023 obligations relevant to AI deployments
2. Explain the Data Fiduciary / Data Processor distinction with an AI example
3. Name four Indian sector regulators and state one AI governance obligation for each
4. Describe the EU AI Act's risk classification approach at overview level
5. Apply DPDPA obligations to a given AI deployment scenario

## Day Structure

| Segment | Content | Duration |
|---|---|---|
| Day 2 consolidation | Pillar recall + lifecycle stage recall | 20 min |
| Session A | DPDPA 2023 — core obligations in depth | 80 min |
| Session B | India's sector regulators — landscape + each sector 15 min | 60 min |
| *Break* | | 15 min |
| Workshop 1 | DPDPA application exercise | 40 min |
| *Lunch* | | 60 min |
| Session C | Global frameworks — EU AI Act + NIST + OWASP overview | 60 min |
| Workshop 2 | Regulatory mapping exercise | 40 min |
| Session D | India's policy trajectory and what it means for the programme | 30 min |
| Day close | | 15 min |
| **Total** | | **420 min** |

---

## SESSION GUIDES

### Session A — DPDPA 2023 (80 min)

This is the most regulatory-intensive session in the FDP. Faculty do not need to be legal experts — they need to be operationally fluent. The goal is: faculty can explain DPDPA obligations to a student who asks, and can connect DPDPA requirements to the Eight Pillars they learned on Day 2.

**Deliver the seven core obligations** (same structure as WS-T1-S07 Block 2, but faster — 8 min per obligation rather than 3.5 min). For each obligation: state it, give an AI-specific example, connect it to a Pillar where applicable.

**The Fiduciary/Processor distinction (15 min):** Extended treatment for faculty. They will encounter this distinction in multiple student questions. Go through the distinction, the example (Quintuple as Processor / client as Fiduciary), and the governance implication.

**Consent architecture (15 min):** The operational challenge most Indian companies have not resolved. Faculty from Commerce and Management departments will find this particularly relevant — their students are entering organisations where DPDPA consent architecture is active work.

**Exercise A-1 (15 min):** Three AI deployment scenarios — faculty identify Fiduciary vs Processor, applicable obligations, and one specific governance gap in each scenario.

---

### Session B — India's Sector Regulators (60 min)

Same content as WS-T1-S07 Block 3 but delivered at full professional depth — 15 min per regulator (vs. 5 min in the student programme).

**RBI (15 min):** Full Master Direction overview — board accountability, audit trail requirement, explainability, model validation. Why BFSI is the highest-demand sector for AI governance professionals.

**IRDAI (15 min):** ISC Committee requirement, information security framework, third-party vendor governance. Insurance sector growth and AI adoption pace.

**SEBI (15 min):** Algorithmic governance history (2008 onwards), 2021 AI/ML circular, kill switch mandate, explainability for investment recommendations. Capital markets as the most experienced AI governance regulator in India.

**Companies Act (15 min):** Director accountability under Section 166, board report obligations under Section 134, CSR pathway (Section 135 Schedule VII — the MindFleet Academy funding mechanism), listed company LODR Risk Management Committee. Why this applies to all companies, not just BFSI.

---

### Workshop 1 — DPDPA Application Exercise (40 min)

Faculty work in pairs on a substantial scenario — an Indian health-tech company processing patient data for an AI diagnostic tool, expanding from Tamil Nadu to five states.

**Faculty produce:**
1. A DPDPA compliance checklist (which obligations apply and evidence of current compliance or gap)
2. Three highest-priority DPDPA remediations
3. One Data Processor requirement for the company's AI software vendor

**Debrief (10 min):** Emphasis on the consent architecture gap — the most common real-world failure.

---

### Session C — Global Frameworks Overview (60 min)

**EU AI Act (30 min):** Full four-tier risk classification at professional depth. High-risk Annex III categories (mapped to Indian industry sectors). High-risk governance requirements table (connected to Days 1–2 frameworks). Extraterritorial scope — why Indian companies exporting to EU or serving EU clients are in scope.

**NIST AI RMF (10 min):** Four functions recap (GOVERN, MAP, MEASURE, MANAGE). Connection to Governance Cycle. Why NIST matters for Indian professionals working with US-origin enterprises.

**OWASP Top 10 LLM (10 min):** All 10 vulnerabilities at brief-description level. Connection to Technology and Human Risk categories from Day 1.

**India's trajectory relative to global frameworks (10 min):** The convergence argument — India's emerging AI framework mirrors EU risk classification, NIST's functional structure, and OWASP's operational security concerns. Faculty who understand all three have the full picture of where Indian regulation is heading.

---

### Workshop 2 — Regulatory Mapping Exercise (40 min)

Six organisations (diverse sectors) — faculty produce a regulatory applicability matrix: which framework applies, what the primary obligation is, and what governance gap is most likely.

**Debrief (10 min):** The near-universal applicability of DPDPA and Companies Act. The sector-specific layer. The global overlay for internationally operating organisations.

---

### Session D — India's Policy Trajectory (30 min)

Sharmila delivers or supports. Content: NITI Aayog Responsible AI principles, proposed Digital India Act direction, MeitY's developing framework, and the practical question: what governance architectures built today will satisfy India's likely future requirements?

**Faculty framing:**
> *"Your students will graduate into a regulatory environment that is more comprehensive than today's. The AI governance literacy this programme builds — drawn from international frameworks and India's current obligations — positions them for that environment. This is why teaching this now, before full national AI regulation exists, is the right timing."*

---

### Day 3 Close (15 min)

Consolidation. Day 4 preview: curriculum orientation and co-facilitation skills.

> *"The first three days gave you the content — risk, data governance, lifecycle, regulation. Day 4 is where you become a co-facilitator. We walk through the Tier 1 curriculum structure, you observe a live session delivery, and you practice the co-facilitator role. Days 5 and 6 build on that with the assessor training."*

---

# DAY 4 — CURRICULUM ORIENTATION AND CO-FACILITATION SKILLS
> **Duration:** 7 hours | **Led by:** Sharmila (primary) + Founder (Session A and live observation debrief)

## Day Objectives

By end of Day 4, faculty can:
1. Describe the Tier 1 programme's 10-session structure and the content of each session at overview level
2. State the co-facilitator's role and scope precisely — what they do and what they do not do
3. Demonstrate the comprehension check process for a Tier 1 session
4. Facilitate a small-group discussion exercise from the Tier 1 programme
5. Handle at least five common student questions with the canonical responses

## Day Structure

| Segment | Content | Duration |
|---|---|---|
| Days 1–3 consolidation | Brief Q&A on any unresolved content questions | 30 min |
| Session A | Tier 1 curriculum walk-through — 10 sessions in 90 min | 90 min |
| *Break* | | 15 min |
| Session B | The co-facilitator role: scope, responsibilities, non-scope | 45 min |
| Session C | Live session observation (Founder delivers S02 or S06 sample segment) | 60 min |
| *Lunch* | | 60 min |
| Workshop 1 | Co-facilitation role rehearsal — small group exercises | 60 min |
| Workshop 2 | Student question handling — 15 common questions with canonical answers | 45 min |
| Session D | Administrative and documentation responsibilities | 20 min |
| Day close + Day 5–6 preview | | 15 min |
| **Total** | | **420 min** |

---

## SESSION GUIDES

### Session A — Tier 1 Curriculum Walk-Through (90 min)

Sharmila (with Founder available for specific sessions) walks faculty through the 10-session Tier 1 programme. For each session: title, primary content covered, key activity, comprehension check question, and what co-facilitators specifically do.

**Format:** One slide per session. 7–8 minutes per session. No deep content delivery — faculty already know the content from Days 1–3. This is orientation: what happens in each session, what is the co-facilitator's role within it, what are the common student friction points.

**Sessions 6 and 7 specifically:** Flag these as the sessions where co-facilitator content fluency is most tested. Session 6 (Governance Lifecycle) connects to what faculty learned on Day 2. Session 7 (DPDPA and Indian regulation) connects to what faculty learned on Day 3. Students will ask regulatory questions in Session 7 that require the co-facilitator to accurately steer them — not answer authoritatively.

**The canonical steer for hard student questions:**
> *"That's exactly the kind of depth we go into in Tier 2. In Tier 1, the frame we're using is [state the Tier 1 frame]. The deeper regulatory context comes later."*
Faculty must be able to deliver this steer naturally, without making the student feel dismissed.

---

### Session B — The Co-facilitator Role (45 min)

Sharmila delivers. Content: the five co-facilitator responsibilities (classroom management, small-group facilitation, attendance, student-lead liaison, comprehension check delivery). The five things co-facilitators do not do (lead independently, answer content questions beyond their scope, modify session structure, grade framework content dimensions).

**IP access reminder:** Co-facilitators have access to student-facing materials for the sessions they co-facilitate. They do not have access to: the full trainer guide, answer keys, or assessment instruments. The student-facing materials are what they need to support the session.

**The boundary conversation:**
> *"You are the institutional anchor — the person students trust because you are their faculty. That trust is valuable. Your role is to channel that trust toward engagement with the programme, not to insert your own content. If a student comes to you with a question you cannot answer, the correct response is: 'Speak to the trainer about that — it's a good question.' Never improvise an AI governance answer beyond your FDP certification scope."*

---

### Session C — Live Session Observation (60 min)

Founder delivers a 45-minute sample of either WS-T1-S02 (Risk Periodic Table, the opening hook and Blocks 2–3) or WS-T1-S06 (Governance Lifecycle, Block 2 and Activity 1). Faculty observe — not as students, but as future co-facilitators.

**Observation brief given before the sample session:**

Faculty observe four specific things:
1. How the trainer uses the whiteboard alongside the slides
2. How activities are introduced, managed, and debriefed
3. When the trainer pauses for group responses — and how long the pause is
4. What the comprehension check looks and sounds like

**Debrief (15 min after sample):** Faculty share one observation each. Founder responds to each observation — confirming correct observations, correcting misreads, and connecting the observed behaviour to the co-facilitator's role in supporting it.

---

### Workshop 1 — Co-facilitation Role Rehearsal (60 min)

Faculty work in groups of 3. Each group selects one Tier 1 session activity from the Activity Library (a set of 5 activities drawn from WS-T1-S02, S04, S06 — student-facing content only, not full session guides).

**Each group:**
1. Reads the activity instructions (5 min)
2. One faculty member plays the lead trainer; others play students (10 min of the activity)
3. The other two faculty members play co-facilitators — managing the room, circulating, noting where students appear confused, ready to escalate
4. Debrief: what did the co-facilitator do well? what should they have done differently? (10 min per group)

Rotate so each faculty member has one practice in the co-facilitator role.

**Sharmila circulates and notes:** Which faculty members are confident and natural in the co-facilitator role. Which are hesitant or over-reaching (trying to lead rather than support). Flag for targeted feedback before Day 5.

---

### Workshop 2 — Student Question Handling (45 min)

Sharmila presents 15 common student questions drawn from Tier 1 sessions. Faculty write a response for each, then compare and discuss.

**15 questions (selected from Trainer Notes across WS-T1-S01 through S10):**

1. "Is this programme only for CS/IT students?"
2. "Will we learn Python or coding in this programme?"
3. "The DPDPA only applies to big companies, right?"
4. "My company uses ChatGPT — is that the kind of AI you're talking about?"
5. "What jobs does this open up that Python courses don't?"
6. "Is the certificate government-recognised?"
7. "How is data governance different from data science?"
8. "The EU AI Act is for Europe — why should we learn it?"
9. "Can AI make mistakes? How do we catch them?"
10. "Who is accountable when an AI makes a wrong decision?"
11. "Is Quintuple Technology a training company?"
12. "What is Tier 2 and who should do it?"
13. "Our professor says AI is going to take all jobs. Is that true?"
14. "How is the Governance Cycle different from an SDLC?"
15. "I don't understand why a risk register is necessary — can't we just fix problems as they come up?"

**Canonical answers for co-facilitators** — Sharmila distributes after faculty have attempted their own answers. Key principle: canonical answers are starting points, not scripts. Faculty adapt to context. The canonical answer ensures the key point is not missed.

---

### Session D — Administrative and Documentation Responsibilities (20 min)

Sharmila covers the operational layer:

- How to complete and submit the signed attendance sheet (format, deadline: within 24 hours of each session)
- The geo-tagged photograph requirement (one per session, minimum — how to take and where to submit)
- Student difficulty escalation process (when to escalate to the lead trainer vs. when to handle directly)
- The post-session delivery log (what co-facilitators note and submit — attendance count, any student questions that required escalation)
- Certificate eligibility tracking (who tracks it, when it is updated, how co-facilitators receive updates)

---

### Day 4 Close + Days 5–6 Preview (15 min)

> *"Days 1–4 gave you the content and the role. Days 5 and 6 complete the FDP with assessor training — specifically the capstone defence co-examiner role. You will learn the scoring rubric, calibrate your scoring against examples, and practice the co-examiner role in a mock defence. Day 6 ends with the certification assessment."*

---

## DAYS 1–4 CUMULATIVE QUALITY CHECK

Before Day 5, Sharmila reviews her notes from Days 1–4 and produces a brief faculty readiness assessment:

| Faculty member | Content fluency (D1–D3) | Co-facilitator role (D4) | Any concerns |
|---|---|---|---|
| [Name] | Strong / Adequate / Needs support | Natural / Hesitant / Over-reaching | [Note] |

Flag to Founder: any faculty member with significant concerns in both dimensions. These individuals may need additional targeted support before Days 5–6, or may not be on track to certify.

---

> **Document status:** v1.0 LOCKED | **Days:** 2, 3, 4 of 6
> **Vault path:** `MindFleet-Academy/06_Delivery-Toolkit/FDP/WS-FDP-D02-D04_Data-Architecture-Regulation-Cofacilitation.md`
