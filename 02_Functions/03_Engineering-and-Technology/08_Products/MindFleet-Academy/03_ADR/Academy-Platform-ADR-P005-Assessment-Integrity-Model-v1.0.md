---
title: "Academy Platform ADR P-005 — Assessment Integrity Model"
doc_type: ADR
id: ADR-P-005
status: Accepted
version: v1.0
date: 2026-06-03
owner: "Quintuple Technology Private Limited"
decision_maker: "Founder (AG) — sole approver"
agent_scope: internal-exclude
governs: "Academy assessment & credentialing model; drives Assessment Engine (3.3.D) + SPEC-DM-001 entities"
related:
  - "[[Assessment-Integrity-Research-2026-06]]"
  - "[[Academy-Platform-Data-Model-and-RLS-v1.0]]"
  - "[[Academy-Platform-Contract-Registry-v1.0]]"
  - "[[Academy-Platform-ADR-P004-Repo-Topology-v1.0]]"
  - "[[Vertical-Core-Docs-Linkage-Registry-v1.0]]"

persona_routing:
  - ctopod
  - masterpod
  - pmopod


> **Programme link (2026-10-30).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 30 October 2026 — hosting, region, DNS, palette, sequence — sits in `02_Functions/03_Engineering-and-Technology/`:
> [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] · [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] · [[AI-Governance-Experience-v1.0]] · [[academy-platform-completion-tracker]] · [[Build-Packets-Index-v1.0]] · [[Vertical-Core-Docs-Linkage-Registry-v1.0]]
> Where this document and those disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.** The join is maintained in [[Vertical-Core-Docs-Linkage-Registry-v1.0]], which records every divergence explicitly rather than editing this document's frozen decisions.

# ADR P-005 — Assessment Integrity Model
## Status
Accepted (v1.0). Founder-ruled 2026-06-03. Research-backed (see Rationale).
## Context
The Academy issues co-branded certificates and targets future Naan Mudhalvan
(TNSDC) empanelment and AICTE/NSDC adjacency. We had to choose an assessment
model for the AI era. The tension: a fluid, AI-allowed learning experience vs.
the certificate's credibility (to employers and empanelment) vs. India's heavy
proctoring norms. The load-bearing risk was whether any regulator MANDATES
proctored summative assessment — which would collide with a fluid model.
## Decision
**Assessment philosophy: fluid learning + capstone/viva credentialing +
documented integrity + proctoring staged-only-on-threshold.**
Concretely:
1. **Formative (learning):** Tutor-led, open, AI-allowed. MCQ/SA are practice +
   the module-mastery PROGRESSION gate (95%, Blueprint D7) — NOT the certificate gate.
2. **Summative (the credential):** two parts — (a) an individual **capstone** on a
   novel governance scenario, AI-permitted with a **mandatory AI-use disclosure**;
   (b) a **recorded oral defense (viva)** scored against a **published rubric**.
3. **Two distinct gates:** module progression (formative MCQ mastery) vs.
   certification (summative capstone + viva).
4. **AI-use policy (locked):** AI is ALLOWED in the capstone with mandatory
   disclosure. Rationale: an AI-Governance programme cannot teach governable AI
   use and then ban AI in its own assessment — governable, disclosed, defended
   use IS the demonstrated competency.
5. **Proctoring:** rejected as default; staged in only if a named threshold appears
   (see Thresholds). FutureSkills Prime shows it can be added later for one narrow
   component without re-architecting.
## Rationale (per the Assessment-Integrity Research, 2026-06)
- **No Indian body — TNSDC/Naan Mudhalvan, AICTE, NSDC, NCVET — mandates proctored
  summative exams.** All explicitly permit project/portfolio/viva/competency assessment.
- The **Naan Mudhalvan 2026-27 model is already project + rubric + hackathon based**
  ("all assessments, test projects must be recorded"; assessment plan + rubrics;
  master-assessor model). A capstone+viva model mirrors it natively.
- **CBME** (mandatory in Indian medical colleges since 2019) uses viva as a core
  summative component — India's strictest regulated credential relies on oral
  defense, not proctored MCQs.
- **Employers** increasingly value demonstrable skills/portfolio over exam scores
  (Indeed-NASSCOM 2026: 40% prefer skills/certs over degrees); credibility = co-
  branding + recognized issuer + demonstrable evidence + placement outcomes.
- **AI-era best practice** is authentic-assessment redesign, not detection/policing
  (detection tools unreliable; ~88% evasion). Viva is AI-resistant ("integrity assured").
- The integrity question shifts from "was the test-taker watched?" to "is there
  auditable evidence the candidate can demonstrably perform?" A recorded viva +
  version-controlled capstone is STRONGER auditable evidence than a proctored score.
## Consequences
- **Data model:** SPEC-DM-001 requires an additive amendment (v1.0.1) adding
  capstone_submissions (+ai_use_disclosure), rubrics, viva_records (recording refs),
  assessor_assignments, placement_outcomes; +is_assessor() helper; ASSESSOR-scoped
  policy class; a migration 0008. Additive — the locked v1.0 core stands.
- **Documented integrity architecture** (the real bar, per research) becomes a
  deliverable: recorded vivas/capstones, published rubrics, certified assessors
  (master-assessor model), the AI-use policy above, a malpractice/grievance
  mechanism. This IS the empanelment file — not overhead.
- **Trainer-pipeline convergence:** viva requires certified assessors → building
  assessor capability IS building the empanelment moat (Conviction 3). The
  assessment model and the moat are the same investment.
- **Curriculum embodiment:** governable, disclosed, defended AI use in the capstone
  is a live demonstration of the curriculum's own subject. On-brand.
- **Open design problem (Assessment Engine + ops):** viva scale — assessor-time per
  student vs the 1:50/1:30 ratios and the 8-hr founder cap. Must be designed
  (live vs recorded-then-reviewed, length, batching, Tutor-assisted rubric pre-screen)
  before scale.
- **Empanelment bar:** Naan Mudhalvan 2026-27 newly requires placement tie-ups with
  ≥10 companies + measurable placement data. Not Phase-1, but now on the empanelment
  critical path and the Series-A narrative.
## Thresholds that would re-open the proctoring decision
(a) a TNSDC/SSC qualification file or RFP NAMING proctoring as mandatory for the
target NOS/role; (b) NCVET assessment-agency empanelment terms requiring third-party
proctored assessment at the credential's NSQF level; (c) an employer-consortium
demand for proctored scores. Absent these, capstone + viva stands.
## Alternatives considered
- Proctored summative (NEET-style / online proctoring): REJECTED — not required by
  any regulator, optimises for obsolete memorisation, carries equity/legal exposure
  in India, and is not what confers employer credibility.
- Pure portfolio, no viva: REJECTED — weaker integrity signal; viva is the AI-
  resistant keystone and the cheapest credible verification.
## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-06-03 | Accepted. Assessment philosophy locked: fluid learning + capstone/viva credentialing + documented integrity + proctoring staged-only-on-threshold. AI-use = allowed-with-disclosure. Research-backed (Assessment-Integrity Research 2026-06). | Anand Ganesan (Founder & MD) |
