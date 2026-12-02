---
title: "Academy Frontend — Practice and FDE Scenario Screen Inventory"
version: "0.1"
status: draft
classification: Hybrid IP
agent_scope: internal-exclude
---

# S08 — Practice and FDE scenario work: proposed screen inventory

**Purpose:** identify the learner-facing view families worth considering for practice and FDE scenario work, before the Founder selects visual layouts. This is a source-linked discussion proposal: a row can become a screen, panel, state or part of a lesson. The list is **not** an approved fixed sequence, mandatory screen count, detailed interaction specification, technology selection, implementation or release authorisation.

The [[academy-frontend-major-pages-and-persona-navigation-v0.1|approved major-page inventory]] calls the recently illustrated lesson-and-prepared-audio group **S06**, Lumi learning interaction **S07**, and practice/FDE scenario work **S08**. The Founder referred to the recently completed lesson concept as S07 while directing S08. This draft preserves the existing IDs without silently relabelling a locked inventory; confirm any intended renumbering separately. The eight representative lesson desktop visuals are recorded in [[academy-experience-design-start-v0.1|Academy experience]]. They are static visual approvals, not a completed application or approval of every lesson state. A dedicated S07 teaching-interaction design remains separately scoped.

## 1. Relationship to the lesson visuals

The approved lesson visuals already cover an initial [[academy-lesson-practice-visual-study.png|practice response]] (L05), [[academy-lesson-application-visual-study.png|application note]] (L06), and [[academy-lesson-understanding-check-visual-study.png|reflection]] (L07). Reuse these where suitable rather than redesigning the same entry view. Subsequent S08 visual studies cover an FDE practice response and a self-check presentation, but do **not** establish feedback behaviour, technical execution, scenario choice or saved-work/recovery functionality. Practice occurs after the relevant teaching in the approved programme sequence; it is not automatically formal assessment. Actual programme activities determine whether a view or state is needed and whether it is required or optional.

## 2. Proposed S08 view families

| ID | Potential view / state | Learner purpose and example | Design boundary |
|---|---|---|---|
| P01 | **Practice activity and response** | Read a question or task and express reasoning, choose applicable options or produce a short note. Reuse the L05/L06 visual pattern; support more than one selection when the authored activity calls for it. | Shared AG/FDE, activity-specific. Clearly label required/optional where defined; no hidden prerequisite, mandatory AI conversation or assumption that every activity is the same form. |
| P02 | **Formative feedback and next step** | Where authorised and designed, understand feedback or hints, revisit material, revise or retry. Show the applicable source and limitations rather than an unexplained grade. | This is an additional state absent from the initial L05 visual, not an automatic pass/fail or formal assessment. Type, source and timing of feedback need design; teaching Tutor requires entitlement. |
| P03 | **FDE scenario selection** | Explore applicable approved fictional industry packs; see an industry-based suggestion if applicable and freely choose another permitted pack. | A suggestion is not a forced choice. Pack approval is not release readiness or equal difficulty; availability and entitlement are independently checked. |
| P04 | **Scenario brief and supplied materials** | Understand the chosen fictional organisation, problem, user, scope and human decision boundaries; review the scenario's supplied synthetic records, rules and relevant guidance when appropriate. | Preserve each pack's actual content and unknowns. No real customer, employee, patient or employer data; no external actions or fabricated integrations. |
| P05 | **Continuing project / stage work** | Understand the current project stage, task, input and intended working handoff; see how prior work relates to the next F1–F5 stage. | One continuing fictional project, not five unrelated submissions. Use programme-specific content and actual confirmed state; a visual timeline is not approval of completion rules or a grading rubric. |
| P06 | **Technical-work / lab handoff** | Where the activity calls for technical work, show practical instructions, device/environment expectations, safety boundaries and what to do if an approved environment or tool is unavailable. | FDE application-building and testing require desktop/laptop. Local/external work is distinct from an Academy-hosted coding agent or sandbox, neither of which is assumed. Environment, permissions, costs and accessible alternatives remain open. |
| P07 | **Working artefacts, checks and carry-forward** | Help learners organise an activity's notes and project handoff; distinguish predicted, simulated, not-run and actually observed checks where applicable. Show a save state only when known. | Proposed learning workspace, not a promise of repository integration, uploads, file storage or recovery. Formative project evidence is not a formal submission or a pass. |
| P08 | **Scenario change and consequences** | When change is applicable and available, explain the proposed change and its known effect before confirmation, preserving the context of prior work. | Controlled change is a separate conditional state: timing, approver, reuse and effects are unresolved. Do not silently delete progress/evidence, promise universal availability, invent a reset or bypass sequence. |

P01–P02 apply to relevant AG and FDE practice; P03–P08 are conditional FDE-oriented experiences. P03 does not have to be the first screen of free preview or onboarding; exact placement remains open. A scenario brief, project-stage view, work handoff and checks might be combined or split according to actual learning needs.

### Shared controls and states, not automatically separate screens

- **Access and context:** verified account, programme, entitlement and published content are independently checked. The first two FDE lessons are free after verification before AG completion, without a teaching Tutor; beyond preview, verified full AG completion and the applicable entitlement are required. Certificate issuance need not precede access if completion is verified. Selection of a scenario is not itself an entitlement.
- **Guidance and personas:** Lumi may assist with teaching and practice only where entitled and authorised; free-preview Lumi may provide the Founder-directed non-teaching navigation/introduction, pending controlled charter reconciliation. Explain unavailable help and offer applicable routes back to material or support; do not imply feedback is always AI-generated.
- **Continuity and privacy:** show saving, confirmed saved or unconfirmed/failed only when known; don't promise recovery or offline learning. Protect learner work, sensitive assessment evidence and private Tutor interactions separately; account and organisation context do not merge. Avoid real personal data and secrets in scenario practice.
- **Devices and accessibility:** support AG learning and FDE written learning on mobile and desktop; FDE application-building/testing requires a desktop/laptop. Design keyboard access, reading order, screen-reader labels, focus, contrast and understandable errors; exact standards, accommodations and testing remain open.
- **Blocked and unavailable states:** scenario unavailable, access/prerequisite unknown, device unsuitable, tool/environment unavailable, failed save and connection loss need honest explanations and practical authorised alternatives. No invented offline mode or safe lab access.

## 3. What remains separate

- **S07 Lumi learning interaction:** ordinary authorised teaching help is a distinct destination/interaction; no inference that lesson visual approval approved the whole Tutor workspace.
- **Faculty-reviewed Tutor-led Learning Sessions and formal assessment:** require advance disclosure and separate governance; faculty or an assigned human assessor has the relevant role, not an ordinary practice feedback view. FDE formal ZIP/project submission, Professional Review, actual relevant run/test and human outcome belong to the separately governed assessment flow; this inventory does not define that submission interface or treat working notes as accepted evidence.
- **FDE scenario selection/change:** can connect to onboarding and project work, but detailed onboarding screens are intentionally designed last. No unapproved onboarding flow follows from the selection concept.

## 4. Source-grounded example

The Founder-approved [[fde-industry-scenario-review-index-v0.1|FDE scenario review index]] records 12 fictional packs: Technology, ten other industry packs and general-business fallback. The [[fde-f1-foundation-project-activity-pilot-v0.1|approved F1 formative project pilot]] uses a selected pack to understand a fictional user and authority boundary, inspect synthetic records and their validation rules, plan a small solution, work only in an approved environment, distinguish predicted from actual checks, and prepare a working handoff for F2. When safe tools or an environment are unavailable it proposes a labelled design and predicted checks; it must not claim code ran. This is an example of what P04–P07 may need to support, not evidence that a lab, coding agent, repository or learner release exists.

## 5. Sources and recommendation

- [[academy-learning-experience-architecture-v1.2|Learning Experience Architecture]] and [[academy-lesson-experience-and-content-blueprint-v1.1|Lesson Experience and Content Blueprint]]: formative practice, teaching sequence, candidate step types, scenario/lab and assessment boundaries.
- [[academy-experience-lesson-delivery-v1.0|Lesson delivery interaction requirements]] and [[academy-content-learning-delivery-detailed-specification-v2.1|content and learning delivery detailed specification]] CD-03, CD-10–11, CD-20–24: entitlement, devices, selection, controlled change, continuity and required/optional labels.
- [[academy-l2-fde-scenario-choice-and-evidence-continuity-v1.0|FDE scenario choice and evidence continuity]]: source-based pack selection, project context, controlled change and separate assessment handoff.
- [[academy-learning-assessment-connected-design-v0.1|Learning/assessment connected design]]: practice and progress distinct from formal evidence and human outcome; working design, not implementation.
- [[fde-industry-scenario-review-index-v0.1|FDE scenario index]], [[fde-industry-scenario-and-project-blueprint-v0.1|scenario and project blueprint]] and [[fde-f1-foundation-project-activity-pilot-v0.1|F1 project pilot]]: approved authored fictional baseline at its stated scope, not release evidence.
- [[academy-sys-04-programme-entitlements-specification-v1.0|SPEC-04]] and [[academy-sys-07-assessment-faculty-specification-v1.0|SPEC-07]]: FDE preview/prerequisite and independently governed assessment.

**Design progress:** under the selection-as-approval direction, one representative desktop visual for each of P01–P08 is approved at static-visual scope: [[academy-s08-practice-response-visual-study.png|P01 FDE practice-response]], [[academy-s08-formative-feedback-visual-study.png|P02 self-check]], [[academy-s08-fde-scenario-selection-visual-study.png|P03 scenario-selection]], [[academy-s08-fde-scenario-brief-visual-study.png|P04 scenario-brief]], [[academy-s08-fde-project-stage-visual-study.png|P05 project-stage]], [[academy-s08-technical-work-handoff-visual-study.png|P06 technical-work handoff]], [[academy-s08-working-artefacts-checks-visual-study.png|P07 notes and checks]] and [[academy-s08-scenario-change-visual-study.png|P08 scenario change]]. See [[academy-experience-design-start-v0.1|the work area]] for sources and limitations, including inaccurate P03 descriptions, garbled P07 copy and overstrong P08 availability wording. The inventory is not an approved eight-screen flow; other feedback, save/error, responsive, accessibility, tool and assessment states need separate design and validation.

## Change log

| Revision | Change | Decision / status |
|---|---|---|
| 0.1 | Reviewed the practice, scenario, project, entitlement and assessment sources; proposed view families, overlap with existing lesson visuals, states and boundaries. | Draft for Founder discussion; no screen, feature, process, implementation or release approved by the inventory. |
| P01 visual | Linked the selected FDE practice-response visual and recorded the remaining view families. | P01 static visual approved under selection-as-approval; functionality, implementation and release remain separate. |
| P02 visual | Linked the selected self-check feedback visual and recorded its illustrative scope. | P02 static visual approved under selection-as-approval; feedback behaviour, implementation and release remain separate. |
| P03 visual | Linked the selected scenario-selection visual and recorded inaccurate generated descriptions and choice/access boundaries. | P03 static visual approved under selection-as-approval; scenario copy, functionality, implementation and release remain separate. |
| P04 visual | Linked the selected fictional Technology scenario brief and recorded content and material-access boundaries. | P04 static visual approved under selection-as-approval; functionality, implementation and release remain separate. |
| P05 visual | Linked the selected F1 continuing-project stage visual and its abbreviated-activity and execution boundaries. | P05 static visual approved under selection-as-approval; actual activity, functionality, implementation and release remain separate. |
| P06 visual | Linked the selected technical-work handoff visual and its environment and safety boundaries. | P06 static visual approved under selection-as-approval; tools, execution, functionality, implementation and release remain separate. |
| P07 visual | Linked the selected notes-and-checks visual and recorded garbled copy and not-run/observed distinction. | P07 static visual approved under selection-as-approval; actual saving, execution, functionality, implementation and release remain separate. |
| P08 visual and representative set | Linked the selected controlled-change visual and all eight representative desktop visuals; recorded overstrong availability wording. | P08 static visual approved under selection-as-approval; change policy, evidence handling, functionality, implementation and release remain separate. |
