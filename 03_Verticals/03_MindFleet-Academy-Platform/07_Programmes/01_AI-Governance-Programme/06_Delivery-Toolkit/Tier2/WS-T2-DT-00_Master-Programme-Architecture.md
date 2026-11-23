# WS-T2-DT-00 — Tier 2 Delivery Toolkit: Master Programme Architecture
> **Document type:** Operational — Trainer Reference Master
> **Status:** locked
> **Version:** 1.0 LOCKED — Locked 2026-05-22 per Founder decisions D1 (Option A) and D2 (Path B)
> **Locked date:** 2026-05-22
> **Locked by:** Anand Ganesan (Founder & MD)
> **Vault path:** `MindFleet-Academy/06_Delivery-Toolkit/Tier2/WS-T2-DT-00_Master-Programme-Architecture.md`
> **Integrates with:** All 15 Tier 2 session facilitation guides (WS-T2-S01 through WS-T2-S15)
> **Co-authoritative with:** [[WS3.6.D1_Tier-2-Capstone-Integration-Architecture]] (institutional cohorts ≥150 students)
> **Trainer profile required:** Mixed — see Part 4. Sessions 1–3 (Quintuple frameworks) require deployment-experienced facilitation (Founder + Sharmila co-facilitation is the canonical SIASC pattern, applied here for B2C Cohort 1). Sessions 4–13 require framework-operational facilitation. Sessions 14–15 are Founder-facilitated.
> **Cohort context:** B2C Cohort 1 — live online delivery (Zoom/Meet), 45–50 students, July 2026 commencement
> **Last updated:** 2026-05-22

---

## DOCUMENT PURPOSE

This is the master reference for every trainer delivering Tier 2 of MindFleet Academy. Read this before reading any individual session guide. It establishes the programme's design logic, the 15-session architecture and why sessions are sequenced the way they are, the trainer operating standards adapted for live online delivery, the three-artefact capstone architecture and assessment approach, and the non-negotiables that no trainer may override.

Tier 1 students who pass the Tier 1 assessment and elect to continue arrive in Tier 2 with the foundational vocabulary (AI Risk Periodic Table, Eight Pillars, AI governance lifecycle, India regulatory landscape). Tier 2 builds applied competence on that foundation: students complete the programme not just understanding AI governance, but able to produce defensible governance artefacts — an AI Risk Register, a Governance Architecture Specification, and a Data Governance Specification — that could credibly appear in a business or regulatory context.

---

## STRUCTURAL RECONCILIATION NOTE (Founder Review Required)

> **⚠️ For Founder attention before this document is locked.**
>
> [[WS3.6.D1_Tier-2-Capstone-Integration-Architecture]] (v1.0 LOCKED, May 2026) specifies a **4-phase pathway-structured architecture** for Tier 2: Phase 1 universal (Sessions 1–9 covering V1.1.1 + V3.1.1 + G2 only at depth); Phase 2 pathway-differentiated (Sessions 10–12 — one of four pathways: AI Governance Foundations / BFSI / AI Operations / Enterprise Strategy); Phase 3 capstone development (Sessions 13–14); Phase 4 panel defence (Session 15). It self-declares as "canonical reference for SIASC October 2026 Tier 2 delivery and **all subsequent cohorts**."
>
> The Cowork brief authorising this document (Cowork-T2-Session-Guide-Brief-v1.0, dated 2026-05-22) specifies a **linear session-per-chapter architecture** across 15 sessions, with every Tier 2 canon chapter receiving a dedicated session and no pathway differentiation. This is the structure authored below.
>
> The two are mutually exclusive operating designs. The brief is targeted to B2C Cohort 1 (45–50 students, online, July 2026). WS3.6.D1 is targeted to institutional cohorts (800 students, in-person, SIASC October 2026). The B2C cohort size and self-selection profile may legitimately not require pathway differentiation. However, WS3.6.D1's "all subsequent cohorts" language needs revision if the linear-session model below is canonical for B2C deliveries.
>
> **Recommended resolution before this DT-00 is locked:** either (a) amend WS3.6.D1 to scope its canonical authority to institutional cohorts ≥150 students, and confirm the linear-session model in this document as canonical for B2C cohorts; or (b) revise the brief and rebuild this document against the pathway-structured architecture. **This DT-00 is authored against option (a)** because the brief is the most recent direction and is explicitly scoped to B2C Cohort 1.

---

## PART 1 — PROGRAMME PHILOSOPHY

### What Tier 2 is

Tier 2 is a 45-hour applied AI Governance programme delivered as 15 three-hour live online sessions across a 15-week cohort cycle. It is the second stage of the MindFleet Academy AI Governance Practitioner Programme. Tier 1 establishes vocabulary and risk literacy; Tier 2 builds the applied capability to operate inside that vocabulary — to produce governance artefacts that survive professional scrutiny, defend reasoning under examination, and integrate frameworks rather than recite them.

Tier 2 is taught to **adult B2C learners** — students, early-career practitioners, and mid-career professionals who have chosen this programme and paid for it. They are not captive institutional students. The pedagogy must respect this: every session must justify the three hours of working time it consumes, and every framework must connect to a deployment context the learner can act on.

### What Tier 2 is not

Tier 2 is not a survey course. Every chapter is taught at applied depth, not summary level. A student who completes Tier 2 should be able to produce a working AI risk register for a real deployment context, specify a governance architecture against a specific business problem, and design a data governance programme that satisfies DPDPA, RBI, and IRDAI requirements simultaneously where the deployment context requires it.

Tier 2 is not a certification factory. The capstone defence in Session 15 is the certification gate. Students who do not produce defensible artefacts do not receive the Tier 2 certificate. The credential is meaningful because the gate is real.

Tier 2 is not Tier 3. The Tier 3 Builder Cohort — Quintuple deployment internship pathway — is a separate programme accessed by Tier 2 graduates who demonstrate exceptional capstone work. Tier 2 itself does not promise a build pathway; it promises applied governance competence and a defended artefact portfolio.

### The three-artefact capstone architecture

Tier 2 is the only Academy tier that produces a **portfolio**, not a single output. Three capstone artefacts run as parallel tracks through the 15 sessions, building incrementally:

| Capstone artefact | Anchor sessions | What the student produces |
|---|---|---|
| **V1 — AI Risk Register** | Anchored S04–S05; refined throughout | A risk-classified register for a specified AI deployment context, drawing on the AI Risk Periodic Table (full 8 categories with severity) and OWASP Top 10 for LLMs |
| **V2 — Governance Architecture Specification** | Anchored S01–S03 and S06–S09; refined throughout | A complete governance architecture for the same deployment context, integrating the Quintuple Persona Mesh / Governance Cycle / Protocol Stack with NIST AI RMF, EU AI Act risk classification, Indian AI policy principles, and the Autonomous Enterprise category positioning |
| **V3 — Data Governance Specification** | Anchored S10–S13; refined throughout | A data governance programme satisfying Eight Pillars architecture, DPDPA 2023 obligations, and sector-specific RBI / IRDAI requirements where applicable |

**The integration discipline:** the three artefacts describe one consistent deployment context. A student who picks "AI-assisted credit scoring at a mid-size NBFC" for V1 uses the same business context for V2 and V3. The three artefacts are not three separate projects — they are three governance lenses on one deployment problem. This is the test of integrative mastery the certificate stands behind.

### The four-horizon structure

Tier 2's 15 sessions are designed in four horizons aligned to the three-artefact capstone build:

**Horizon 1 — The Quintuple Operating Architecture (Sessions 1–3):** G1 Persona Mesh, G2 Governance Cycle, G3 Protocol Stack. Quintuple's own integrative frameworks. This horizon teaches students the architectural vocabulary they will use across V2 (Governance Architecture Specification) for the rest of the programme. Front-loaded because every subsequent session is contextualised against this architecture.

**Horizon 2 — Risk Architecture Deep Dive (Sessions 4–5):** AI Risk Periodic Table at Tier 2 depth + OWASP Top 10 for LLMs. Anchors V1 (AI Risk Register). Students leave Session 5 with a working risk register draft against their chosen deployment context.

**Horizon 3 — Global and National Governance Standards (Sessions 6–9):** NIST AI RMF, EU AI Act, Indian AI Governance Policy, Autonomous Enterprise Applied. The global-then-national-then-strategic sequence builds V2 (Governance Architecture Specification) iteratively. Each session adds a new governance dimension that students integrate into their V2 draft.

**Horizon 4 — Indian Data Governance and Regulatory Frameworks (Sessions 10–13):** Eight Pillars of Data Governance + DPDPA 2023 + RBI Master Direction + IRDAI Guidelines. Anchors V3 (Data Governance Specification). These four sessions are the most India-specific and the most sector-applied in the programme.

**Capstone Closing (Sessions 14–15):** Integration session (S14) where all three artefacts are reviewed together for consistency, gaps, and cross-references; Final Assessment + Certificate Showcase (S15) with examiner panel defence.

### The Quintuple differentiation — how to use it in every session

At least once in every session, the trainer draws a live connection to how Quintuple's MindFleet platform addresses the concept being taught. This is not a sales pitch — it is proof that the concepts being taught are not theoretical. It is the reason MindFleet Academy is different from every other AI governance programme available to Indian learners.

The connection is always: "This isn't a framework someone wrote in a textbook. This is how a company in Chennai built — and is operating — its AI governance architecture to handle exactly this problem."

For Tier 2 specifically, the Quintuple differentiation is more concrete than in Tier 1. The Quintuple Operating Architecture (G1 Persona Mesh + G2 Governance Cycle + G3 Protocol Stack, Sessions 1–3) **is** the live MindFleet architecture. Sessions 1–3 walk students through the actual deployed system. This is the most consequential pedagogical asset MindFleet Academy holds — no other Indian AI governance programme can offer a live, audit-trailed, governance-first AI system as the teaching anchor. Use it.

**Cohort-type authority (confirmed 2026-05-22):** This document is the canonical Tier 2 programme architecture for **B2C direct-enrolment cohorts of 50 students or fewer**. It governs MindFleet Academy Cohort 1 (July 2026) and all subsequent B2C cohorts below this threshold. For institutional cohorts of 150 or more students, the canonical reference is [[WS3.6.D1_Tier-2-Capstone-Integration-Architecture]]. Both documents are co-authoritative for their respective cohort types.

---

## PART 2 — THE 15-SESSION MAP

### Overview table

| Session | Title | Primary Chapter(s) | Duration | Horizon | Capstone artefact built |
|---|---|---|---|---|---|
| S01 | Quintuple Persona Mesh Architecture | G1 + T2.G1 | 3 hours | 1 | V2 |
| S02 | Quintuple Governance Cycle | G2 + T2.G2 | 3 hours | 1 | V2 |
| S03 | Quintuple Protocol Stack | G3 + T2.G3 | 3 hours | 1 | V2 |
| S04 | AI Risk Periodic Table — Deep Dive | V1.1.1 + T2.V1.1.1 | 3 hours | 2 | V1 |
| S05 | OWASP Top 10 for LLMs | V1.2.1 + T2.V1.2.1 | 3 hours | 2 | V1 |
| S06 | NIST AI Risk Management Framework | V2.2.1 + T2.V2.2.1 | 3 hours | 3 | V2 |
| S07 | EU AI Act | V2.2.2 + T2.V2.2.2 | 3 hours | 3 | V2 |
| S08 | Indian AI Governance Policy Framework | V2.3.1 + T2.V2.3.1 | 3 hours | 3 | V2 |
| S09 | Autonomous Enterprise — Applied | V2.4.1 + T2.V2.4.1 | 3 hours | 3 | V2 |
| S10 | Eight Pillars of Data Governance | V3.1.1 + T2.V3.1.1 | 3 hours | 4 | V3 |
| S11 | DPDPA 2023 — Applied | V3.2.1 + T2.V3.2.1 | 3 hours | 4 | V3 |
| S12 | RBI Master Direction on IT | V3.2.2 + T2.V3.2.2 | 3 hours | 4 | V3 |
| S13 | IRDAI Information & Cyber Security Guidelines | V3.2.3 + T2.V3.2.3 | 3 hours | 4 | V3 |
| S14 | Capstone Integration Session | WS3.6.D1 + WS3.6.D2 | 3 hours | Closing | V1 + V2 + V3 integrated |
| S15 | Final Assessment + Certificate Showcase | All capstone artefacts | 3 hours | Closing | All three defended |

**Total:** 45 hours across 15 sessions, delivered over 15 weeks (1 session per week, ideally same day and time each week to support cohort rhythm).

### Session sequencing rationale

**Sessions 1–3 before everything else (Quintuple frameworks first):** This is the most architecturally consequential sequencing decision in Tier 2. The Quintuple Persona Mesh, Governance Cycle, and Protocol Stack are taught at Tier 2 depth in Sessions 1–3 precisely because every subsequent session references them. A student who has internalised the Quintuple architecture by Session 4 reads every later framework (NIST, EU AI Act, DPDPA) through the operational lens of how a governance cycle actually runs. Reversing this — teaching regulations first and Quintuple's architecture last — produces students who have memorised frameworks without an operating model.

**S04–S05 (Risk and OWASP) before global governance:** Students cannot meaningfully engage with NIST AI RMF (Session 6) without a working AI Risk Periodic Table fluency. NIST is a governance framework for managing risk; if the student does not have risk fluency, NIST sounds like a vocabulary list. S04–S05 establish risk fluency at Tier 2 depth (categories, severity, real deployment examples) before S06 introduces NIST as the structured way to govern risk.

**S06–S09 (global → European → national → strategic):** This is the global-to-national sequence. NIST establishes the universal governance framework. EU AI Act introduces risk-tiered regulation with extraterritorial implications. Indian AI policy contextualises Quintuple's home regulatory environment. Autonomous Enterprise (S09) is the strategic synthesis — what does all of this mean for the business model of the company adopting AI? S09 is where Tier 2 differs most sharply from generic AI governance programmes: students leave S09 with a defensible position on category positioning, not just a recitation of standards.

**S10–S13 (Eight Pillars → DPDPA → RBI → IRDAI):** Data governance fundamentals first; then DPDPA (the universal Indian data protection law); then sector-specific overlays (RBI for BFSI, IRDAI for insurance). The sequence builds V3 (Data Governance Specification) cumulatively. By S13, a student whose chosen deployment context is, say, an AI-assisted insurance claims system, has built a V3 that satisfies Eight Pillars architecture, DPDPA obligations, and IRDAI Information Security requirements simultaneously.

**S14 before S15:** Capstone Integration (S14) is the rehearsal. Students review their three artefacts together, identify inconsistencies (e.g., V1 risk register mentions a risk that V2 governance architecture does not address; V3 data governance specifies a retention policy that V1 risk register did not flag as a risk), and refine before defence. S15 is the formal defence — examiner panel format. Without S14 as the integration rehearsal, S15 defences expose cross-artefact inconsistencies that the student would have caught and fixed with one week's notice.

### Why no pathways in this cohort

The brief does not specify pathway differentiation for B2C Cohort 1. This is consistent with cohort scale (45–50 students) and self-selection: every B2C student elected to take this programme, so the pathway-differentiation logic that protects mixed-stream institutional cohorts (BCA vs. Commerce vs. Sciences) from misaligned content does not apply with the same force. The integrated 15-session universal programme is the design choice for B2C Cohort 1.

**For Founder review:** if subsequent B2C cohorts grow beyond ~80 students or attract substantially mixed prior backgrounds (e.g., a balance of technical and non-technical learners), pathway differentiation per WS3.6.D1 should be reconsidered. The 4-pathway model in WS3.6.D1 is a strong design and should not be abandoned permanently — only deferred for the B2C 45–50 cohort.

---

## PART 3 — CHAPTER-TO-SESSION MAPPING

### What each Tier 2 canon chapter covers vs. what gets taught in which session

The Tier 2 canon library has 13 chapter pairs (each with a foundational canon document and a `T2.` Tier-2 expansion document) plus capstone architecture documents. Every chapter pair is taught at full Tier 2 depth in a dedicated session — this is the principal difference from Tier 1, where some chapters are covered at overview level only.

| Chapter (canon) | Chapter (Tier 2 expansion) | Session | Coverage level |
|---|---|---|---|
| G1 Quintuple Persona Mesh Architecture | T2.G1 Persona Mesh Tier-2 | S01 | Full Tier 2 depth — 3 hours |
| G2 Quintuple Governance Cycle | T2.G2 Governance Cycle Tier-2 | S02 | Full Tier 2 depth — 3 hours |
| G3 Quintuple Protocol Stack | T2.G3 Protocol Stack Tier-2 | S03 | Full Tier 2 depth — 3 hours |
| V1.1.1 AI Risk Periodic Table | T2.V1.1.1 Tier-2 | S04 | Full Tier 2 depth — 3 hours (builds on Tier 1 S02–S03 foundation) |
| V1.2.1 OWASP Top 10 LLM | T2.V1.2.1 Tier-2 | S05 | Full Tier 2 depth — 3 hours |
| V2.2.1 NIST AI RMF | T2.V2.2.1 Tier-2 | S06 | Full Tier 2 depth — 3 hours |
| V2.2.2 EU AI Act | T2.V2.2.2 Tier-2 | S07 | Full Tier 2 depth — 3 hours |
| V2.3.1 Indian AI Governance Policy | T2.V2.3.1 Tier-2 | S08 | Full Tier 2 depth — 3 hours |
| V2.4.1 Autonomous Enterprise | T2.V2.4.1 Tier-2 | S09 | Full Tier 2 depth — 3 hours |
| V3.1.1 Eight Pillars Data Governance | T2.V3.1.1 Tier-2 | S10 | Full Tier 2 depth — 3 hours (builds on Tier 1 S04–S05 foundation) |
| V3.2.1 DPDPA 2023 | T2.V3.2.1 Tier-2 | S11 | Full Tier 2 depth — 3 hours (builds on Tier 1 S07 introduction) |
| V3.2.2 RBI Master Direction | T2.V3.2.2 Tier-2 | S12 | Full Tier 2 depth — 3 hours |
| V3.2.3 IRDAI Guidelines | T2.V3.2.3 Tier-2 | S13 | Full Tier 2 depth — 3 hours |
| WS3.6.D1 Capstone Integration Architecture + WS3.6.D2 Selection Pathways | — | S14 | Integration session — 3 hours |
| All three capstone artefacts + assessment | — | S15 | Defence + showcase — 3 hours |

**Out of Tier 2 scope (intentionally):** V3.2.4 SEBI AI Governance, V3.2.5 Companies Act AI Governance, V3.2.6 Indian Regulatory Sector Summary. These exist in the canon library and may be relevant to specific capstone deployment contexts (a student whose chosen context is a listed company would reference V3.2.5; a student whose context is a securities-market intermediary would reference V3.2.4). The trainer surfaces these as supplementary reading for specific student capstone scopes during Sessions 13–14, but they are not delivered as dedicated sessions.

**Trainer note on canon-vs-expansion sequencing within each session:** Every Tier 2 session is built on two source documents — the foundational canon chapter (which Tier 1 may have introduced or skipped) and the Tier 2 expansion document (which is the depth cut that Tier 2 alone provides). Hour 1 of each session establishes the foundational canon at Tier 2 depth. Hour 2 (workshop or case analysis) applies the Tier 2 expansion material. Hour 3 (capstone progression) integrates the session's contribution into the student's relevant capstone artefact (V1, V2, or V3).

---

## PART 4 — TRAINER OPERATING STANDARDS

### Trainer profile per session

| Sessions | Trainer profile required | Notes |
|---|---|---|
| S01–S03 (Quintuple Frameworks) | **Quintuple deployment-experienced** | Per T2.G2 authoring specification — Founder + Sharmila co-facilitation is the canonical pattern. For B2C Cohort 1, this is non-negotiable. These sessions teach Quintuple's actual deployed architecture; trainers without production-system exposure cannot facilitate authentically. |
| S04–S13 (Frameworks and Regulatory) | **Framework-operational** | Trainers familiar with the canon, the Tier 2 expansion material, and the integration with capstone artefacts. No deployment experience required for these sessions. |
| S12 (RBI) and S13 (IRDAI) | **Sector-operational preferred** | If a DPO / CISO / regulatory consulting profile trainer is available, prioritise them for S12 and S13. If unavailable, framework-operational trainer delivers with explicit acknowledgement that students seeking sector-specific deep depth are referred to Tier 3 Builder Cohort or external sector certifications. |
| S14 (Capstone Integration) | **Founder-facilitated** | Integration session requires the architectural eye that authored the three-artefact capstone design. Founder facilitates; Sharmila co-facilitates. |
| S15 (Final Assessment + Showcase) | **Examiner panel** | 1 Quintuple representative (Founder) + 1 external co-examiner per defence panel. For B2C Cohort 1 with 45–50 students and a single defence day, the panel structure is: 2 panels running in parallel × ~25 students per panel × ~7 minutes per student defence = approximately 3 hours total. |

### Non-negotiables

These apply to every session, every trainer. They are not suggestions.

**1. No departure from the session structure without Education Lead approval.** Session guides are prescriptive for good reason — they have been calibrated against the three-artefact capstone progression. A trainer who improvises extensively decouples a session from its V1 / V2 / V3 artefact contribution, which damages the capstone integrity at S14–S15.

**2. The Quintuple connection is made in every session.** Tier 2 makes this even more concrete than Tier 1 — Sessions 1–3 are literally about the deployed Quintuple architecture. Sessions 4–13 each reference how Quintuple's operating architecture (taught in S01–S03) addresses the concept being explored in that session.

**3. No disparagement of other AI education programmes.** Positive differentiation only. The correct framing is: "This programme teaches applied AI governance at a depth most programmes do not yet cover."

**4. Student questions are always respected.** If a student asks a question the trainer cannot answer, the correct response is: "Good question — I'll research that and come back to you in the chat after the session, or at the start of next session." Wrong information about DPDPA, RBI, IRDAI, EU AI Act, or NIST is materially worse than no information. Tier 2 students may be working professionals who will act on what they hear in the session.

**5. Attendance documentation is non-negotiable.** Zoom/Meet attendance log captured at every session. Screen-capture of the participant list at session start and session close. These are the foundation of the certificate eligibility check at S15 (80% attendance minimum + capstone defence pass).

**6. Capstone artefact integrity.** Capstone artefacts must be the student's own reasoning. Trainers and mentors review and provide structured feedback; trainers do not draft student artefacts. Submitted artefacts are run through similarity checks before defence. A student found to have produced an artefact substantially generated by another party (including by AI tools without disclosure) is failed without re-defence opportunity — this is a credentialling integrity issue, not a pedagogical one.

**7. Tier 2 final assessment integrity.** S15 assessment is Closed IP — defence questions and scoring rubric are not shared with students before the assessment, and student responses are retained by the Quintuple Education Lead, not by students or co-examiners.

### Quality floor

Every session must achieve:

- Students can articulate the session's core concept in one sentence at the close (verbal comprehension check in chat — every student types one sentence; trainer reviews after session)
- At least one capstone-progression activity per session that contributes a specific element to the student's V1 / V2 / V3 artefact
- At least three questions taken from the chat and answered substantively during the session
- Session delivery log submitted to Education Lead within 24 hours, including: attendance count at start / mid / end, three example student questions, any framework misconception observed in the cohort, any operational issues

### Language and accessibility

Tier 2 is taught in **English only**, unlike Tier 1's bilingual model. B2C learners have self-selected at an English-language programme commitment. Trainers may answer a specific student question in Hindi or Tamil if the student initiates in that language, but session delivery is in English. Framework vocabulary (AI Risk Periodic Table, Eight Pillars, Persona Mesh, Governance Cycle, Protocol Stack) is always stated in English regardless of conversational language used in chat replies.

### S12 and S13 Trainer Note — Cohort 1 Design Decision (2026-05-22)

Sessions 12 (RBI Master Direction on IT) and 13 (IRDAI Information and Cyber Security Guidelines) are delivered at **framework-operational depth** in Cohort 1 (July 2026) by the primary practitioner (Anand Ganesan, Founder & MD, Quintuple Technology).

This is a deliberate, documented design choice. At framework-operational depth, the practitioner teaches the structure, intent, compliance obligations, and governance implications of each framework accurately and competently. Sector-specific operational depth — drawing on live RBI audit experience, IRDAI compliance deployment history, or BFSI implementation practice — is not claimed for Cohort 1 and is explicitly referred to the Tier 3 Builder Cohort context where sector practitioners are engaged.

**From Cohort 2 onwards:** A sector-operational guest trainer (profile: DPO, CISO, or regulatory consultant with active BFSI deployment experience) is a stated programme requirement for S12 and S13. Sharmila is responsible for recruiting this profile no later than 60 days before Cohort 2 commencement. This requirement is non-negotiable from Cohort 2 — repeated framework-only delivery erodes the certificate's BFSI defensibility over time.

Decision authority: Anand Ganesan (Founder & MD). Session 5, MindFleet for Quintuple Build, 2026-05-22.

---

## PART 5 — MATERIALS AND EQUIPMENT (LIVE ONLINE DELIVERY)

Tier 2 is delivered as **live online cohort sessions** via Zoom or Google Meet. The Tier 1 in-person delivery toolkit does not apply directly. The operational standard for Tier 2 online delivery is below.

### Per-session standard kit — trainer side

| Item | Source | Notes |
|---|---|---|
| Zoom / Google Meet account (host) | Quintuple-issued | Enterprise account with breakout room and recording capability |
| Slide deck (per session) | Quintuple Education Lead | Delivered to trainer 72 hours before session; not redistributed to students |
| Slide casting via screen-share | Trainer setup | Trainer's primary screen casts slides; second screen recommended for chat monitoring |
| Recording enabled | Mandatory | Every session is recorded. Recording stored in Education Lead's Google Drive with restricted access. Made available to students for catch-up only with Founder approval per session basis. |
| Reliable internet | Trainer-side | Minimum 50 Mbps symmetric for stable cohort delivery. Wired ethernet preferred over Wi-Fi during session. |
| Backup device | Trainer-side | Secondary laptop or phone available for chat monitoring or backup connection |

### Per-session standard kit — student side

| Item | Source | Notes |
|---|---|---|
| Zoom / Meet client | Student-installed | Joining link distributed by Education Lead 24 hours before each session |
| Webcam | Student-provided | Camera-on policy applies during Hour 3 (capstone progression) only; Hour 1 and Hour 2 are camera-optional to reduce social pressure |
| Microphone | Student-provided | Microphones default to mute; students unmute only when called on |
| Capstone working document | Student-created | Each student maintains their own Google Doc per capstone artefact (V1, V2, V3 = three working documents); document shared with Education Lead at S14 |

### Interaction patterns

The Tier 1 toolkit assumed in-person interaction. Tier 2 online format requires explicit interaction-pattern adaptations:

**Hour 1 (Concept Establishment, 50 minutes):** Slides shared via screen-share. Q&A via Zoom chat, not verbal — at 45–50 students, verbal Q&A produces chaos and time loss. Trainer reads chat every 10 minutes and responds to top 3 questions. Trainer's secondary screen displays chat continuously. Camera-optional for students; camera-on for trainer.

**Hour 2 (Workshop OR Case Analysis, 60 minutes):**

- *Workshop mode (small-group structured exercise):* Breakout rooms of 4–5 students. Each breakout room provided with a Google Doc or Jamboard link in chat at room creation. Structure: 20 min in breakout rooms (group works on assigned task) + 20 min plenary share (each group designates a spokesperson; group spokespersons report back; trainer captures key points on shared screen) + 20 min consolidation (trainer synthesises group outputs and connects to capstone artefact).
- *Case analysis mode (full-group Socratic):* No breakouts. Full group together. Trainer presents case scenario via slides. Socratic question sequence delivered by trainer; students respond in chat (not verbally). Trainer reads chat responses live, surfaces 3–5 representative student responses on screen, follows up on the strongest reasoning. Concludes by mapping the case analysis back to the relevant capstone artefact.
- *Hybrid mode:* 30 min workshop (single breakout round) + 30 min case discussion (full group).

**Hour 3 (Capstone Progression, 50 minutes):** Individual work, **camera on**, microphone muted (silent working time). Each student works on their own V1 / V2 / V3 capstone Google Doc. Trainer remains available for questions via chat. Students may ask 1:1 questions in private chat to trainer. Trainer circulates among students by occasionally calling on a student to share their screen briefly (with prior consent) so the cohort can see one strong example. Artefact contribution from this session is committed to the student's Google Doc at session end; commit timestamp is the attendance verification for Hour 3.

**Session close (10 minutes):** 1-question NPS poll via Zoom poll function; comprehension check (every student types their one-sentence summary in chat); assignment for before next session; preview of next session.

### Cohort communication infrastructure

| Channel | Purpose | Owner |
|---|---|---|
| WhatsApp group (read-only broadcast from Education Lead) | Pre-session reminders, joining links, post-session summaries | Sharmila |
| Slack workspace OR Google Chat space | Asynchronous student questions between sessions; peer discussion | Education Lead moderates; trainer joins during their session week |
| Capstone Google Drive folder (shared) | Student artefact submissions, mentor feedback | Per-student folder structure; Education Lead has master access |
| Office hours (1 hour per week, optional attendance) | Asynchronous trainer support between sessions; capstone scoping help | Trainer hosts; Education Lead coordinates calendar |

### Online-delivery non-negotiables

- **Camera-on policy stated upfront:** Hour 3 requires camera-on for every student. Students unable to comply must request exemption from Education Lead before Session 1. Hour 1 and Hour 2 are camera-optional.
- **No recording redistribution by students.** All session recordings are Quintuple IP. Students may not record, screenshot, or redistribute session content. This is enforced via the Academy Enrollment Agreement.
- **No off-platform conversations during sessions.** Side conversations on WhatsApp during session time degrade engagement. Students are reminded at S01 that the cohort communication channel for in-session interaction is the Zoom chat, not external messaging.

---

## PART 6 — ASSESSMENT ARCHITECTURE

### The Tier 2 assessment is the capstone defence

Unlike Tier 1 (which uses a written 60-minute final assessment), Tier 2's assessment is the capstone defence in Session 15. There is no separate written assessment. The three capstone artefacts (V1 AI Risk Register, V2 Governance Architecture Specification, V3 Data Governance Specification), defended before an examiner panel, are the assessment.

This design choice reflects Tier 2's applied pedagogy: a graduate of Tier 2 should be able to defend governance reasoning under examination — that is the test that matters. A written recall assessment of frameworks would not demonstrate applied competence.

### The three capstone artefacts — specifications

**Common requirements across all three artefacts:**

| Requirement | Specification |
|---|---|
| Shared business context | All three artefacts describe one consistent AI deployment context. Student selects the context at Session 4 (latest) with Education Lead approval. Examples: AI-assisted credit scoring at a mid-size NBFC; AI customer service agent at a B2B SaaS company; AI medical-history summarisation tool at a multi-specialty hospital. |
| Length | 10–15 pages per artefact (excluding appendices). Three artefacts × 10–15 pages = 30–45 pages total portfolio. |
| Format | Structured professional document with section headers, tables where appropriate, no filler prose. PDF submission. |
| Framework citations | Every framework claim must cite the canonical MindFleet Academy chapter (e.g., "Per the AI Risk Periodic Table [V1.1.1], this deployment is classified as Model Risk Category 3 at Severity Level 4..."). |
| Honest uncertainty | Where the student does not have information to make a definitive determination, they must document their reasoning approach and state what additional data they would require — not fabricate a conclusion. |
| Examiner defensibility | The artefact must be the student's own reasoning. Panel examiners probe the reasoning process, not the conclusion. A correct conclusion that the student cannot defend will receive lower marks than a defensible conclusion that is directionally correct. |

**V1 — AI Risk Register specification:**
1. Business context summary (1 page; shared across V1 / V2 / V3)
2. AI deployment scope description (1–2 pages — the system, its users, its data, its decisions)
3. Risk register table (minimum 20 risks classified across all 8 AI Risk Periodic Table categories with severity scores; OWASP Top 10 for LLM risks integrated where the deployment is LLM-based)
4. Top 5 priority risks deep dive (1 page per priority risk — root cause analysis, mitigation approach, residual risk after mitigation)
5. Risk register executive summary (1 page — board-level digest of top risks and their treatment status)

**V2 — Governance Architecture Specification:**
1. Business context summary (1 page; shared)
2. Persona Mesh specification for the deployment (which personas govern the AI system; their authority boundaries; their escalation paths — per T2.G1 methodology)
3. Governance Cycle implementation map (each stage of the AI lifecycle from ideation through deployment to decommissioning, with human oversight gates specified — per T2.G2 methodology)
4. Protocol Stack design (which protocols govern which interactions in the AI system; failure mode safeguards — per T2.G3 methodology)
5. NIST AI RMF mapping (how the architecture satisfies Govern / Map / Measure / Manage functions)
6. EU AI Act risk classification (which risk tier the deployment falls into; what obligations apply if marketed in the EU)
7. Indian AI Governance Policy alignment (how the architecture satisfies the principles in V2.3.1)
8. Autonomous Enterprise category positioning (1–2 pages — is this deployment a step toward Autonomous Enterprise transformation for the organisation? If yes, defend the claim. If no, articulate why.)
9. Architecture executive summary (1 page)

**V3 — Data Governance Specification:**
1. Business context summary (1 page; shared)
2. Eight Pillars maturity assessment (current-state assessment + target-state specification + gap analysis)
3. DPDPA 2023 obligation register (applicable obligations identified, mapped to implementation actions, consent basis documented per data category)
4. Sector regulatory overlay (if applicable):
   - BFSI deployment: RBI Master Direction obligations mapped to controls
   - Insurance deployment: IRDAI Information & Cyber Security Guidelines obligations mapped to controls
   - Other sectors: brief acknowledgment of sector-specific obligations beyond DPDPA + identification of additional research required
5. Data lifecycle architecture (retention, archival, erasure, audit trail specifications)
6. Data governance executive summary (1 page)

### Capstone progression cadence

The three artefacts build incrementally across the 15 sessions. The cadence:

| Session | V1 contribution | V2 contribution | V3 contribution |
|---|---|---|---|
| S01–S03 | — | Persona Mesh + Governance Cycle + Protocol Stack drafts | — |
| S04 | Initial risk register draft (full 8 categories, severity) | — | — |
| S05 | OWASP Top 10 LLM risks integrated into register | — | — |
| S06 | — | NIST AI RMF mapping added | — |
| S07 | — | EU AI Act classification added | — |
| S08 | — | Indian AI Policy alignment added | — |
| S09 | — | Autonomous Enterprise positioning added | — |
| S10 | — | — | Eight Pillars maturity assessment added |
| S11 | — | — | DPDPA obligation register added |
| S12 | — | — | RBI overlay added (if applicable to student's chosen sector) |
| S13 | — | — | IRDAI overlay added (if applicable to student's chosen sector) |
| S14 | Integration review across V1 / V2 / V3; cross-references checked; gaps identified and addressed | | |
| S15 | Defence | Defence | Defence |

**Submission deadlines:**
- All three artefacts must be in the student's shared Google Drive folder by **48 hours before Session 15** for examiner review.
- Late submission results in deferred defence to the next cohort's S15 (not failure). Repeated late submission (across cohorts) results in programme exit.

### Defence format (Session 15)

Each student receives a **~7-minute defence slot** per artefact (3 artefacts × 7 min = 21 min per student). For B2C Cohort 1 (45–50 students), two parallel panels run in S15:

- Panel 1: 25 students, Founder + external co-examiner
- Panel 2: 25 students, Sharmila + external co-examiner (with Founder available for cross-panel calibration)

Each student defence: 2-minute student opening summary (selects one artefact to highlight) + 5 minutes of panel questions probing reasoning across the three artefacts. Panel deliberates 2 minutes per student between defences.

**Scoring rubric (per artefact, applied uniformly across panels):**

| Dimension | Weight | What examiners assess |
|---|---|---|
| Framework application accuracy | 25% | Are frameworks applied correctly? Are citations to canonical chapters accurate? |
| Integration across frameworks | 25% | Does the artefact demonstrate integrative reasoning, or is it a recitation of separate frameworks? |
| Business context fit | 20% | Does the analysis fit the chosen business context, or is it generic boilerplate that could apply anywhere? |
| Defensibility under examination | 20% | Can the student defend their reasoning when probed by the panel, including handling unexpected counterquestions? |
| Honest uncertainty handling | 10% | Does the student acknowledge what they don't know? Or do they fabricate confidence? |

**Total per artefact:** 100 marks. Total portfolio: 300 marks.

**Certificate eligibility:**
- Minimum 50% (150/300) total + 50% on each individual artefact (no single artefact below 50 marks)
- Plus 80% attendance across the 15 sessions
- Plus Quintuple Education Lead confirmation of academic integrity (no detected artefact fabrication)

### Comprehension checks (Sessions 1–14)

Each session includes a **1-sentence-in-chat comprehension check** at session close. Every student types one sentence summarising the session's core concept. Trainer reviews after session. Students who cannot articulate the concept at the end of three consecutive sessions trigger an Education Lead conversation — this is a learning-support trigger, not a punitive measure.

---

## PART 7 — HOW TO USE THE SESSION GUIDES

Each session guide (WS-T2-S01 through WS-T2-S15) follows a consistent structure mandated by the Cowork brief §4:

| Section | Content |
|---|---|
| **YAML frontmatter** | Standard MindFleet Academy frontmatter, T2-adapted |
| **Session overview table** | Session number, block (Tier 2 — Applied AI Governance), duration (3 hours), Hour 2 mode, capstone artefact link, key frameworks |
| **Learning objectives** | 3–5 SMART objectives at knowledge / application / synthesis levels |
| **Hour 1 — Concept Establishment** (50 min) | 4–6 teaching blocks of 8–10 minutes each. Each block: concept → explanation → real-world MindFleet connection → structured chat-Q&A pause. |
| **Hour 2 — Workshop / Case Analysis / Hybrid** (60 min) | Full activity specification per mode (workshop = breakout room task, input, process, output, time breakdown; case analysis = case scenario, Socratic question sequence, discussion arc; hybrid = 30+30 split) |
| **Hour 3 — Capstone Progression** (50 min) | Specific contribution to V1, V2, or V3 artefact. Rubric for what a complete contribution looks like. Peer review prompt (where applicable for B2C cohort scale). Submission instruction. |
| **Session close** (10 min) | NPS poll, comprehension check (1-sentence-in-chat), assignment for before next session, preview of next session |
| **Trainer notes** | Common misconceptions; energy management for 3-hour online sessions; timing adjustments; common student questions and suggested answers |
| **Vault cross-references** | Wikilinks to all source canon documents and Tier 2 expansion documents used in the session |

### Reading the guides

Read the full guide at least 72 hours before the session — Tier 2 online delivery demands more preparation than in-person Tier 1 because the medium is less forgiving of trainer hesitation. The capstone-progression integration (Hour 3) requires the trainer to have internalised which V1 / V2 / V3 contribution this session unlocks, not just the canon content.

### Adapting the guides

Minor adaptations are permitted: changing a workshop example to a more contemporary case, adjusting timing if cohort engagement runs hot or cold in a particular block, replacing a teaching example with one closer to a current cohort's collective business context. **Major structural changes (removing a teaching block, replacing a workshop with unstructured discussion, skipping the capstone progression hour) require Education Lead approval.** When in doubt: deliver as written.

### The capstone progression discipline

The single most important Tier 2 trainer discipline is **Hour 3 capstone progression**. Trainers under time pressure are tempted to compress Hour 3 to recover Hour 1 or Hour 2 overruns. This is a structural error. Hour 3 is what differentiates Tier 2 from a series of standalone lectures — it is the session where the student does the work of building the certificate-eligible artefact. Compressing Hour 3 means the artefact does not get built at this session, which means it must be built outside session time, which means the student arrives at S14 with cumulative debt across multiple sessions. The cohort that arrives at S14 with V1 / V2 / V3 substantially complete is the cohort that produces defensible artefacts at S15. The cohort that arrives at S14 with capstone debt is the cohort that defends weak artefacts. Hour 3 is non-negotiable.

---

## APPENDIX A — CAPSTONE BUSINESS CONTEXT SELECTION

To be completed by each student at Session 4 (latest) and approved by Education Lead before Session 5.

```
MINDFLEET ACADEMY — TIER 2 CAPSTONE BUSINESS CONTEXT SELECTION

Student name:
Cohort:

PART 1 — BUSINESS CONTEXT
Organisation type (sector + size):
Organisation name (fictitious; or real with Education Lead approval):
AI deployment to be governed (1–2 sentence description):

PART 2 — SECTOR-SPECIFIC REGULATORY OVERLAY (FOR V3)
Will your context require:
[ ] RBI Master Direction overlay (BFSI deployment)
[ ] IRDAI Guidelines overlay (insurance deployment)
[ ] Neither — DPDPA only is sufficient
[ ] Other sector (specify) — additional research required

PART 3 — WHY THIS BUSINESS CONTEXT?
What makes it credible and interesting for the three-artefact analysis?
What specific challenges do you anticipate in V1 (Risk Register), V2 (Governance Architecture),
and V3 (Data Governance) for this context?

EDUCATION LEAD SIGN-OFF:
Approved / Requires revision (circle one)
Revision instructions (if applicable):
Education Lead name:
Date:
```

---

## APPENDIX B — COHORT CALENDAR TEMPLATE

For scheduling use by Education Lead. Populate with actual B2C Cohort 1 dates.

| Session | Date (TBC) | Time (TBC) | Content | Trainer required | Founder required |
|---|---|---|---|---|---|
| 1 | Week 1 | | G1 Quintuple Persona Mesh | **Deployment-experienced + Founder** | **YES** |
| 2 | Week 2 | | G2 Quintuple Governance Cycle | **Deployment-experienced + Founder** | **YES** |
| 3 | Week 3 | | G3 Quintuple Protocol Stack | **Deployment-experienced + Founder** | **YES** |
| 4 | Week 4 | | V1.1.1 AI Risk Periodic Table — Deep Dive | Framework-operational | No |
| 5 | Week 5 | | V1.2.1 OWASP Top 10 for LLMs | Framework-operational | No |
| 6 | Week 6 | | V2.2.1 NIST AI Risk Management Framework | Framework-operational | No |
| 7 | Week 7 | | V2.2.2 EU AI Act | Framework-operational | No |
| 8 | Week 8 | | V2.3.1 Indian AI Governance Policy Framework | Framework-operational | No |
| 9 | Week 9 | | V2.4.1 Autonomous Enterprise — Applied | Framework-operational + Founder for category defence section | Recommended |
| 10 | Week 10 | | V3.1.1 Eight Pillars of Data Governance | Framework-operational | No |
| 11 | Week 11 | | V3.2.1 DPDPA 2023 — Applied | Framework-operational (Sector-operational preferred) | No |
| 12 | Week 12 | | V3.2.2 RBI Master Direction on IT | Sector-operational preferred (Framework-operational acceptable) | No |
| 13 | Week 13 | | V3.2.3 IRDAI Information & Cyber Security Guidelines | Sector-operational preferred (Framework-operational acceptable) | No |
| 14 | Week 14 | | Capstone Integration Session | **Founder + Sharmila** | **YES** |
| 15 | Week 15 | | Final Assessment + Certificate Showcase (Panel Defence) | **Examiner Panel** | **YES (Panel Member)** |

**Founder time commitment for B2C Cohort 1:** Sessions 1–3 (9 hours) + Session 9 (recommended, ~1.5 hours in category defence segment) + Session 14 (3 hours) + Session 15 (3 hours as panel member) = **~16.5 hours over 15 weeks**. At 1 session per week, this averages ~1.1 hours per week — within the 8-hour-per-week Founder Academy cap.

**Trainer time commitment:** Sessions 4–13 (10 sessions × 3 hours = 30 hours) for the lead framework-operational trainer. Sector-operational trainer required for S12 and S13 (6 hours total).

---

## APPENDIX C — KEY OPERATIONAL CONSTRAINTS FOR B2C COHORT 1

| Constraint | Impact | Mitigation |
|---|---|---|
| **Founder availability for S01–S03 + S14 + S15** | Sessions 1, 2, 3, 14, 15 require Founder presence — concentrated at start and end of programme. | Lock these dates in the Founder calendar before cohort enrolment opens. Communicate to enrolled students at enrolment confirmation. |
| **Sector-operational trainer for S12 + S13** | RBI and IRDAI sessions are best delivered by a DPO / CISO / regulatory consultant profile trainer. If unavailable for B2C Cohort 1, framework-operational trainer delivers with explicit acknowledgement that students seeking sector-specific deep depth are referred to Tier 3 Builder Cohort. | Sharmila trainer recruitment to prioritise this profile within 30 days of this document lock. |
| **Capstone artefact quality variance** | At a 45–50 student cohort, individual student capability variance is wider than in institutional cohorts (where stream selection narrows variance). Some students will produce defence-ready artefacts by S13; others will need substantial S14 catch-up. | Education Lead schedules optional office hours from Week 6 onwards (1 hour/week) for capstone support. Hour 3 of every session must be honoured (no compression) — this is the primary defence against accumulated capstone debt. |
| **Defence panel logistics for S15** | 45–50 students × ~25 min per student = ~20 hours of panel time. Two parallel panels of ~25 students each running ~10 hours each — feasible in a single intensive day but exhausting. | Recommend splitting S15 across **two consecutive days** for B2C Cohort 1. Day 1: Panel A morning (12 students) + Panel B morning (12 students); Day 2: Panel A morning (13 students) + Panel B morning (13 students). Reduces examiner fatigue and improves scoring consistency. |
| **Online format engagement decay over 3 hours** | Live online sessions at 3 hours produce attention decay around the 90-minute mark. The Hour 2 break and Hour 3 mode shift (silent individual work) are designed against this. | Trainers must enforce the 10-minute mid-session break (after Hour 2). Hour 3's camera-on individual-work format is the engagement re-anchor — do not skip it. |
| **Recording IP protection** | Session recordings contain Tier 2 canon material and Quintuple's deployed architecture (in S01–S03). Unauthorised redistribution by students is a brand and IP risk. | Academy Enrollment Agreement (P0 document — must be live before enrolment) includes IP protection clauses with specific penalty provisions for recording redistribution. Recordings stored in Education Lead's Drive with student access disabled by default; access granted on per-session, per-student request only. |

---

> **Document status:** v1.0 LOCKED — Locked 2026-05-22 per Founder decisions D1 (Option A) and D2 (Path B)
> **Vault path:** `MindFleet-Academy/06_Delivery-Toolkit/Tier2/WS-T2-DT-00_Master-Programme-Architecture.md`
> **Next documents:** WS-T2-S01 through WS-T2-S15 (individual session facilitation guides — to be authored in the MindFleet Academy project per scope-boundary recommendation in Cowork session 2026-05-22)
> **Reconciliation resolved:** Founder Decision D1 (Option A), 2026-05-22 — this document and [[WS3.6.D1_Tier-2-Capstone-Integration-Architecture]] are co-authoritative for their respective cohort types (B2C ≤50 / institutional ≥150). See STRUCTURAL RECONCILIATION NOTE above for the question that was resolved.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 LOCKED | 2026-05-22 | Document locked. §1 amended: cohort-type authority statement added (B2C ≤50 students). Trainer Standards amended: Path B decision for S12/S13 Cohort 1 documented with Cohort 2 recruitment requirement. Status changed from DRAFT to LOCKED. Founder decisions D1 (Option A) + D2 (Path B), Session 5. | Cowork |
| v1.0 DRAFT | 2026-05-22 | Initial document authored by Cowork from Cowork-T2-Session-Guide-Brief-v1.0.md. Pending Founder review. | Cowork |
