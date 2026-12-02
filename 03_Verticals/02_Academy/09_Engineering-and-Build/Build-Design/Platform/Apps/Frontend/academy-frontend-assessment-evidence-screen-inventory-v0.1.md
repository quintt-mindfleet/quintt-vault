---
title: "Academy Frontend — Assessment and Evidence Submission Screen Inventory"
version: "0.1"
status: draft
classification: Hybrid IP
agent_scope: internal-exclude
---

# S09 — Assessment and evidence submission: proposed screen inventory

**Purpose:** translate the approved assessment architecture, current detailed requirements and learner-facing AG/FDE programme sources into potential learner-facing screen families for Founder discussion before visual design. A row may become a screen, tab, panel or state. This is **not** a fixed route, an assessment standard, approved UI, implemented feature, evidence of released content or authority to build or run an assessment.

The Founder marked the S08 representative visual concept set complete and requested discussion of S09. The [[academy-frontend-major-pages-and-persona-navigation-v0.1|approved major-page inventory]] separates **S09 assessment and evidence submission**, **S10 Professional Review**, and **S11 results, feedback and certificates**. These connect, but should not be conflated. Their order is governed by the applicable programme and actual conditions, not this list. The earlier S06/S07 lesson-ID discrepancy remains to be confirmed; this does not amend the locked major-page inventory.

## 1. Proposed learner-facing S09 view families

| ID | Potential view | What the learner needs | Boundaries and programme-specific detail |
|---|---|---|---|
| A01 | **Assessment overview and readiness** | See the current programme, assessment components, known completed/outstanding requirements, available next action and actual access state. | Source-backed, versioned status only; readiness is not a pass or certificate. AG's required learning and indexed practice have programme-specific requirements; do not invent universal progress percentages or gates. |
| A02 | **Formal assessment brief and disclosures** | Understand what counts, relevant criteria, expected evidence, permitted assistance, recording/evidence use, human role, applicable accessibility, interruption and review/challenge information before formal work counts. | Programme/version-specific and protected content only after authorisation. Acknowledgement is not automatically legal consent; dates, attempts, legal basis and operational notice remain open. |
| A03 | **Applied Project task and work area** | Read the authorised fictional case and task; organise a governance proposal or project explanation as the programme requires. Allow clear routes back to the brief and help. | AG has a fictional governance Applied Project. FDE has one continuing fictional project and a walkthrough. Formats, editing, safe storage and actual features remain open; no assumption that practice notes automatically become formal evidence. |
| A04 | **Evidence preparation and assistance** | Review what the programme asks the learner to prepare, including relevant assistance disclosure and, for FDE, a clear record of what was actually run/tested versus simulated or unrun. | FDE certification needs reviewable evidence of at least one actual relevant run or test; not a mandatory live demo or automatic pass. AG assistance has its own rules; do not demand private Tutor transcripts. Exact fields, upload formats and safe handling remain open. |
| A05 | **Evidence intake / upload** | Provide a secure, accessible way to offer applicable evidence and see factual file/validation or intake status, with a path to resolve issues. | FDE direction uses the continuing project ZIP and relevant evidence/walkthrough; AG's final submission method is not selected here. Archives are untrusted and never automatically executed. No claim of success or safety before it is established. |
| A06 | **Review, confirm and submit** | Review the specific evidence and applicable notices, identify what will be submitted, and explicitly submit when eligible. Show whether finalisation is pending, confirmed or uncertain. | A file upload alone is not a formal submission. Actor/account, eligibility and evidence/version must be checked. No undisclosed waiver, consent, deadline, automatic outcome or submission guarantee. |
| A07 | **Submission receipt and human-review status** | See the actual recorded submission, relevant evidence version, current status and expected human-review window where known, or honest uncertainty and an appropriate next step. | A receipt is neither an assessment pass nor human review. Notify if the expected window changes; don't invent a turnaround. Valid pre-expiry submission may be reviewed after expiry without extending general course access. |
| A08 | **Revision or correction of submitted evidence** | Where permitted, see the relevant evidence version and the available route to revise before review or request a later correction. | FDE ZIP may be revised before formal review; later corrections use a traceable approved process. Review-start definition, eligibility, prior versions, controls and effects remain open; never silently overwrite evidence or promise universal resubmission. |

These are potential view **families**, not eight mandatory pages. A04 may be part of A03 or A05; A05–A07 could share a responsive workflow. Some may be unnecessary for a particular programme or status. Exact activity content and submission rules are governed by the applicable programme and separately approved operational process.

## 2. Supporting states and shared routes

Design these across the relevant views rather than assuming each requires its own screen:

- **Access and readiness:** pending verification, ineligible, expired or unknown authority; show truthful conditions and permitted next action without exposing protected material. Recheck each action and the active B2C/B2B account; an AI persona or sponsor does not confer submission rights.
- **Save, intake and interruption:** distinguish unsaved, saving, unconfirmed and durably recorded states; invalid or unsafe file, upload error, uncertain finalisation and interrupted work need a truthful next step. Preserve usable evidence where possible, without promising recovery. Technical interruption does not automatically fail an attempt.
- **Accessibility, accommodations and help:** provide accessible instructions and controls and a route to request individual accommodation or human support. Do not promise a specific accommodation, immediate response or fixed decision time. Explain relevant privacy and limits before sharing context.
- **Privacy and integrity:** restrict submitted work to authorised learner and assigned personnel; sponsors do not automatically see raw answers, private Tutor chats or faculty notes. Protect keys and assessor-only guidance. Show allowed assistance per programme and do not treat a flag or suspected misuse as automatic misconduct or failure.
- **Unreviewable or delayed evidence:** incomplete, unreadable or unavailable evidence remains pending/unable to assess with appropriate human handling, not an automatic pass or fail. The review window is shown if established; if unknown, say so, and communicate a changed expectation under the approved process.

## 3. Programme examples and boundaries

**AI Governance:** the approved AG assessment direction requires the Applied Project and Professional Review together. Before formal assessment, required AG learning and the source-indexed required practice are checked against the applicable programme version. Those practice activities are not silently converted to formal evidence or an undisclosed practice score. The assigned approved human considers the actual project and relevant recorded review against AG's six non-numeric dimensions; neither a missing component nor an unresolved material gap is automatically compensated. Assistance during project preparation and during the formal review has different disclosed rules. See [[academy-ag-formal-assessment-controlled-amendment-proposal-v1.0|AG controlled amendment]] and [[ag-applied-project-assessment-v0.1|AG learner project brief]].

**FDE:** the approved direction uses the one continuing fictional project as a ZIP, relevant walkthrough and recorded Professional Review. A reviewable record of at least one relevant actual application run or test is required for certification; an unrun plan is not an observed test, and execution alone is not a pass. The learner and reviewer use the programme-selected local VS Code/OpenCode workflow, subject to actual access, configuration and safety approvals; a local editor does not guarantee local model processing. An assigned approved human assesses project and relevant review evidence together against the approved initial FDE standard. Technical AI observations/ratings are advisory. See [[fde-applied-project-submission-v0.1|FDE learner project brief]] and [[fde-professional-review-learner-brief-v1.0|FDE review learner brief]].

**Professional Review (S10):** AG and FDE use an asynchronous, recorded AI-conducted initial conversation followed by independent human assessment of the relevant project and review evidence. Before formal evidence collection, Quintuple assigns an approved assessor; give programme-specific notices and check applicable prerequisites. It is not an ordinary private Tutor chat, automatic AI outcome, mandatory live demonstration or approval to collect a recording now. The S09 overview may link to its status and S10, but the conversation itself needs its own screen discussion.

**Results and certificates (S11):** authorised human outcomes, meaningful feedback, challenge/reassessment and separately governed certificate status are separate from an S09 receipt. AG verified full completion may exist while certificate issuance is pending. No universal numerical threshold, attempt limit, fee or fixed deadline is set here.

## 4. Sources and suggested design order

- [[academy-assessment-and-certification-architecture-v1.2|Assessment and Certification Architecture]] §§3–9: categories, programme-specific evidence, independent human assessment, privacy and fair handling.
- [[academy-experience-assessment-certification-v1.0|Assessment interaction requirements]] and [[academy-sys-07-assessment-faculty-specification-v1.0|SPEC-07]]: readiness, notices, submission, interruption, role and evidence requirements. The interaction document's older statement that the AG amendment is pending is historical; [[academy-ag-formal-assessment-controlled-amendment-proposal-v1.0|D-494 approved it]] and integrated the specified requirements into a controlled successor.
- [[academy-assessment-faculty-certificate-detailed-specification-v2.4|Assessment detailed specification v2.4]] AF-01–10, AF-14, AF-17–20, AF-22, AF-36–38 and L3F: programme boundaries, assignment, ZIP, actual-run evidence, change and fairness. Current source and later applicable decisions govern.
- [[academy-l2-assessment-review-window-and-delay-v1.0|Review window and delay]], [[academy-l2-fde-scenario-choice-and-evidence-continuity-v1.0|scenario/evidence continuity]] and [[academy-learning-assessment-connected-design-v0.1|learning/assessment connected design]]: honest status, protected evidence and logical handoffs; checks are not execution evidence.
- [[academy-ag-fde-formal-assessment-current-source-trace-v1.0|AG/FDE source trace]], [[academy-ag-formal-assessment-controlled-amendment-proposal-v1.0|AG amendment]], [[fde-applied-project-submission-v0.1|FDE project brief]] and [[fde-professional-review-learner-brief-v1.0|FDE learner review brief]]: distinct programme standards and actual authored directions. Protected assessor-only materials are not learner-facing and were not copied into this inventory.

**Design progress:** under selection-as-approval, the chosen [[academy-s09-assessment-readiness-visual-study.png|A01 assessment overview]] and [[academy-s09-assessment-brief-visual-study.png|A02 assessment brief]] desktop visuals are approved as static visuals. See [[academy-experience-design-start-v0.1|the work area]] for their sources and limitations, including A01's incorrect FDE label and misleading microphone icon, and A02's incomplete illustrative disclosure. The remaining screen families and actual assessment behaviours remain for discussion. Design S10 conversation and S11 outcome separately; no fixed route or new requirement follows.

## Change log

| Revision | Change | Decision / status |
|---|---|---|
| 0.1 | Reviewed the assessment architecture, current system/detailed specifications and learner-facing AG/FDE sources; proposed S09 view families, states and S10/S11 boundaries. | Draft for Founder discussion; no new screens, formal processes, implementation or release approved by the inventory. |
| A01 visual | Linked the selected AG overview/readiness layout and documented the generated label and icon limitations. | A01 static visual approved under selection-as-approval; content, behaviour, implementation and release remain separate. |
| A02 visual | Linked the selected AG assessment-brief layout and recorded that its summary and controls are illustrative, not complete disclosures. | A02 static visual approved under selection-as-approval; full notices, behaviour, implementation and release remain separate. |
