# WS-TC-01 — Anchor Paper Specification
## Examiner Calibration Instrument — Authoring Guide for Founder

> **Version:** 1.0 LOCKED
> **Type:** Operational — Founder-authored instrument specification
> **Owner:** Founder — authoring authority; Sharmila — storage, distribution, rotation
> **Classification:** CLOSED IP — Trade Secret. Anchor papers themselves are classified at the highest protection level. This specification document is Closed IP. The authored anchor papers are Trade Secrets.
> **Vault path:** `MindFleet-Academy/06_Delivery-Toolkit/Trainer-Certification/WS-TC-01_Anchor-Paper-Specification.md`
> **Last updated:** May 2026

---

## WHAT THIS DOCUMENT IS

This document is the specification for the 8 anchor papers the Founder must author before the first SIASC capstone defence period begins. It defines exactly what each anchor paper must contain, how it is structured, what the calibrated target scores are, and how it is used in examiner calibration sessions.

The anchor papers themselves are not in this document — they are authored by the Founder using this specification as the guide. The authored anchor papers are stored separately (Closed IP — Trade Secret, Founder-controlled access).

**When the Founder authors each paper:** minimum 4 weeks before the calibration session for that pathway's defence period. For SIASC October 2026, all 8 papers should be authored by August 2026.

---

## WHAT AN ANCHOR PAPER IS

An anchor paper is a composite extract from a mock Tier 2 capstone artefact — 2–3 pages of a fictional student's work — plus a 1-paragraph description of how that student performed in their mock defence Q&A. The anchor paper represents a specific performance level that examiners calibrate against.

Two anchor papers per pathway. Each pathway needs:
- **Anchor Paper A:** A Merit-level performance (target weighted score: 72–78%)
- **Anchor Paper B:** A Pass-level performance (target weighted score: 58–64%)

Four pathways × 2 papers = **8 anchor papers total.**

The examiner calibration session (per WS3.6.D3 Section 5) uses these papers: examiners score both independently, compare, discuss divergences, and reach calibrated agreement. The target score for each paper is the benchmark — examiners must converge within 1.5 weighted score points of each other after discussion.

---

## WHY THE FOUNDER MUST AUTHOR THESE

Anchor papers cannot be authored by a trainer or by Sharmila. They require:

1. **Pathway-specific content depth.** The papers must contain realistic governance analysis at the correct depth level for each pathway. A BFSI Governance anchor paper must contain defensible RBI/IRDAI compliance analysis that a DPO/CISO/regulatory examiner would recognise as either Merit or Pass quality. A Pathway 3 AI Operations anchor paper must contain agent architecture specifications that a Quintuple-deployment-experienced examiner recognises as correct-but-not-distinguished versus clearly adequate.

2. **Calibrated target scores.** The target score for each paper is set by the person with the deepest understanding of what Merit and Pass mean in this programme's context — the person who designed the rubric and the assessment architecture. That is the Founder.

3. **IP protection.** Anchor papers contain enough capstone content to be useful — which means they could be used by students to prepare fraudulently if leaked. They must remain Founder-controlled.

---

## THE 8 ANCHOR PAPERS TO AUTHOR

### PATHWAY 1 — AI Governance Foundations

**P1-A: Merit (target 72–78%)**

The student has designed a Governance-First AI Deployment Plan for a specified business context (suggested: a regional hospital deploying an AI-assisted medication management system). The extract should contain:

- 2 pages: a risk register section (showing 8–12 risks, correctly categorised across V1.1.1 categories, with severity assessments that are broadly correct but include 1–2 calibration questions — e.g., one risk slightly over-assessed, one slightly under-assessed)
- Eight Pillars maturity assessment (all 8 pillars assessed with justifications — mostly accurate, 1–2 pillars with shallow or imprecise justification)
- Half a page: the student's integration observation connecting the risk register to the pillar assessment — present but surface-level (this is the Merit-vs-Distinction gap: Merit students connect the frameworks; Distinction students identify how one framework's finding changes the other's)

- 1 paragraph: Q&A performance description — "Student answered 3 of 4 questions directly and confidently. One question about production drift detection produced a technically correct but generic response (described drift without connecting it to the specific deployment context). Professional presentation was clear and assured."

**P1-B: Pass (target 58–64%)**

Same business context as P1-A (recommended for comparability) but with:
- Risk register: 8 risks, 2–3 miscategorised (e.g., a Data Sovereignty risk categorised as Governance Risk; an Operational Risk categorised as External). Severity assessments present but several lack justification.
- Eight Pillars: 6 of 8 pillars assessed; 2 missing; justifications are correct in principle but generic — not connected to the specific deployment.
- Integration observation: absent or is a restatement of each framework's section heading without synthesis.

- 1 paragraph: Q&A performance description — "Student presented clearly but relied on notes for several responses. When asked a follow-up question about how a specific data quality gap would affect the governance cycle implementation, student gave a general answer about data quality importance rather than tracing the specific implication. Scenario question was handled adequately."

---

### PATHWAY 2 — BFSI Governance

**P2-A: Merit (target 72–78%)**

The student has designed an AI Governance Compliance Programme for a private sector bank deploying AI for credit risk scoring. The extract should contain:

- 2 pages: AI risk register (8–10 risks, with BFSI-specific risk classifications — Model Risk including explainability failure, Governance Risk including board accountability gap, Data Risk including training data bias in credit context)
- Data governance controls mapping (6 of 8 pillars mapped against RBI requirements — accurately mapped, but 2 pillars' RBI connections are described in general terms rather than citing specific RBI Master Direction provisions)
- 1 paragraph: governance lifecycle map (RBI reporting triggers at each stage — present and mostly correct; one reporting trigger placed at the wrong stage)

- 1 paragraph: Q&A performance — "Student demonstrated working knowledge of RBI IT governance requirements. When asked which specific RBI provision governs AI explainability, student correctly identified the general requirement but could not cite the specific section. Scenario question (NBFC variant) handled confidently."

**P2-B: Pass (target 58–64%)**

Same context. Risk register correct in category but shallow — lacks BFSI-specific framing (risks described generically rather than in banking operational context). Pillar-to-RBI mapping has 3–4 errors (pillars mapped to wrong RBI obligations or RBI obligations described inaccurately). Governance lifecycle map covers Stages 1–3 but is thin on Stages 4–5 (Operate and Review — which are where regulatory compliance most critically applies in an ongoing BFSI deployment).

---

### PATHWAY 3 — AI Operations & Infrastructure

**P3-A: Merit (target 72–78%)**

The student has designed a Governance-First AI Agent Architecture for a distribution company deploying an AI COO persona for dispatch and inventory governance (MYLK Factory-anonymised context). The extract should contain:

- Agent failure mode risk register (10–12 risks — Excessive Agency, Indirect Prompt Injection, Budget Runaway, and 7–9 others correctly categorised at appropriate severity)
- Data architecture specification (6 of 8 pillars applied to the agent's operational data environment — accurate but Pillar 2 lineage specification is incomplete for the agent's multi-source data intake)
- Persona authority specification (authority boundaries defined for 3 action categories; edge cases identified for 2 of 3; escalation paths present but one escalation path has an ambiguous trigger condition)

- 1 paragraph: Q&A — "Student demonstrated strong systems thinking. When asked about the compound effect of two simultaneous tool protocol failures, student identified the primary failure mode but did not trace the second-order system state consequence. Architecture reasoning was generally sound."

**P3-B: Pass (target 58–64%)**

Risk register correct in identifying Excessive Agency as highest risk but thin on protocol stack failure modes (LLM07 Insecure Plugin Design and budget governance failure absent). Data architecture specification covers Pillars 4 and 5 (Security and Access Control) in detail but largely skips Pillar 2 (Lineage) and Pillar 8 (Audit Logs) — the two pillars most critical for agent governance. Persona authority specification identifies boundaries but has no edge case analysis and no escalation path design.

---

### PATHWAY 4 — Enterprise AI Strategy

**P4-A: Merit (target 72–78%)**

The student has constructed an Autonomous Enterprise Transformation Brief for a mid-size FMCG company considering AI-led operational transformation. The extract should contain:

- AI readiness risk assessment (10 risks — correct categorisation, FMCG-contextualised, severity assessments broadly correct with 1–2 calibration questions)
- Eight Pillars current-state gap analysis (all 8 pillars assessed; prioritisation present and mostly defensible; sequencing logical)
- Autonomous Enterprise category claim (structured argument — 3 paragraphs — that makes a credible case for transformation trajectory but has one undefended assumption that a skeptic would challenge immediately)
- Pre-empted responses to 4 of 12 canonical skeptic questions — responses are present and reasonable but one response deflects rather than addresses the challenge

- 1 paragraph: Q&A — "Student constructed a convincing strategic argument. When challenged with the 'governance theatre' skeptic question, student acknowledged the risk but did not propose a specific mechanism to prevent it. Executive brief section was well-written and board-appropriate."

**P4-B: Pass (target 58–64%)**

Risk assessment generic (risks not FMCG-contextualised — could be any industry). Eight Pillars gap analysis present but not sequenced or prioritised. Autonomous Enterprise category claim is a description of what the category means rather than an argument for why this specific company can claim it. Skeptic question pre-emptions: 2 present, both addressing the easiest skeptic questions (data dependency and regulatory risk) rather than the harder ones (governance theatre, capability overstatement).

---

## ANCHOR PAPER FORMAT SPECIFICATION

Each anchor paper is a single document structured as follows:

```
MINDFLEET ACADEMY — ANCHOR PAPER [PATHWAY CODE]-[A or B]
Pathway: [Name]
Target performance level: [Merit / Pass]
Target weighted score: [XX–XX%]
Calibration use: Examiner calibration session — [Pathway] defence period

--- ARTEFACT EXTRACT (2–3 pages) ---

[Student's capstone artefact excerpt — written as if authored by a student.
Not labelled "good example" or "error here" — examiners must assess it.
Written in first person from the student's perspective.]

--- DEFENCE PERFORMANCE SUMMARY (1 paragraph) ---

[1-paragraph description of how this student performed in their mock
defence Q&A. Written in third person. Describes: how they handled
the primary examiner's questions, one specific strong moment, one
specific weakness or gap. Does not reveal the target score.]

--- CALIBRATED SCORE (Sealed — opened after examiner scoring) ---
D1 Framework Application: [X/5]
D2 Analytical Reasoning: [X/5]
D3 Integration and Synthesis: [X/5]
D4 Artefact Quality: [X/5]
D5 Professional Presentation: [X/5]
Weighted total: [XX%]
[Note: For calibration sessions, D5 is scored by the faculty co-examiner
component only. The D1–D4 scores are for primary examiner calibration.]
```

---

## CALIBRATED SCORE DETERMINATION

The Founder determines the calibrated scores for each anchor paper during authoring — not after examiners have scored. The calibrated score is the benchmark the calibration session is calibrating toward.

**Method:** The Founder scores each anchor paper using the rubric at the time of authoring, following the same process an examiner would follow. The Founder's scores are the calibration benchmark. If any Quintuple representative who reviewed the paper independently scores it within 1.5 weighted points of the Founder's score, the calibrated score is confirmed. If not, the Founder and the independent reviewer discuss and agree a consensus score.

This two-person confirmation ensures the anchor paper is not an outlier — it genuinely represents the target performance level, not the Founder's idiosyncratic assessment.

---

## STORAGE AND ROTATION PROTOCOL

**Storage:** Anchor papers are stored by the Founder in a password-protected document (not in the general vault). Sharmila has access to the sealed copies for distribution at calibration sessions — not to the calibrated scores before calibration.

**Distribution:** Sharmila distributes anchor papers (without the calibrated scores section) to all examiners at the calibration session. After scoring, the calibrated score section is revealed.

**Rotation:** New anchor papers should be authored for each new cohort year — not because the existing papers are compromised, but because leaked papers from one year cannot be used by students in the next year if papers are rotated. Rotation cadence: new P3-A and P3-B each year (highest IP risk, as they reference MindFleet architecture); other pathways every 2 years.

---

## FOUNDER AUTHORING CHECKLIST

Before releasing any anchor paper for use in a calibration session, confirm:

- [ ] Artefact extract is 2–3 pages — not longer (examiner reads 2 papers before the calibration session; longer papers increase prep burden and reduce calibration session efficiency)
- [ ] Defence performance summary is 1 paragraph — exactly
- [ ] Target performance level is internally consistent throughout (Merit paper has Merit-level strengths and Merit-level gaps — not Distinction-level content with one obvious error)
- [ ] No single dimension's score should be more than 2 levels away from any other (a paper scoring 5 on D4 quality but 1 on D1 framework application is not a realistic student — revise for internal consistency)
- [ ] Business context is realistic and India-relevant
- [ ] For P3 papers: no identifiable MYLK Factory specifics — use anonymised distribution company context
- [ ] Calibrated score is independently confirmed by a second Quintuple reviewer before use
- [ ] Paper is stored sealed (calibrated score section not visible until after examiner scoring)

---

> **Document status:** v1.0 LOCKED
> **Vault path:** `MindFleet-Academy/06_Delivery-Toolkit/Trainer-Certification/WS-TC-01_Anchor-Paper-Specification.md`
> **Action for Founder:** Author all 8 anchor papers by August 2026 (4 weeks before first SIASC Tier 2 defence calibration session)
