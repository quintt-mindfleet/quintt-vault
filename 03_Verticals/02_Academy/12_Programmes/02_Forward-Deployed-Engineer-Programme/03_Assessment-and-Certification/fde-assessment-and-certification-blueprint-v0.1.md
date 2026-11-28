---
title: "FDE Assessment and Certification Blueprint"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-programme-purpose-and-promise-v0.2]]"
  - "[[fde-graduate-capability-map-v0.1]]"
  - "[[fde-programme-structure-and-learning-path-v0.1]]"
  - "[[fde-practice-and-application-index-v0.1]]"
  - "[[fde-industry-scenario-review-index-v0.1]]"
  - "[[academy-assessment-and-certification-architecture-v1.2]]"
  - "[[academy-authorization-architecture-v1.2]]"
  - "[[ag-formal-assessment-combined-review-v0.2]]"
  - "[[fde-certificate-and-issuance-proposal-v0.1]]"
  - "[[fde-opencode-advisory-audit-scale-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/12_Programmes/02_Forward-Deployed-Engineer-Programme/03_Assessment-and-Certification/fde-assessment-and-certification-blueprint-v0.1.md"
tags: [academy, fde, assessment, certification, blueprint, draft]
---

# FDE Assessment and Certification Blueprint

> **Founder-approved content (PR #411).** Approval applies to this document as authored; historical draft and review wording below records its earlier state. Proposed details and operational gates explicitly left open remain open. Approval does not authorise live assessment, learner access, model/provider use, system implementation or certificate issuance. See [[fde-assessment-and-certification-combined-review-v0.1]].


**Draft for Founder review.** This blueprint translates the discussion into a proposed FDE assessment design. It is not an approved assessment, final standard, learner-facing brief, operational workflow, certificate policy or permission to upload learner projects, process learner data, use an AI provider or release the programme. The approved FDE lessons and practice remain unchanged. The Founder is reviewing this blueprint, not approving the proposals merely by their publication.

## 1. Decisions already discussed and boundaries

The Founder agreed the following FDE direction:

1. Use the **continuing learner project and its artefacts** as the basis for an Applied Project review rather than requiring a second application built from scratch. The learner submits a ZIP snapshot rather than a GitHub URL. Detailed upload, storage, security and access arrangements remain open.
2. Use an **AG-like Professional Review**: an asynchronous, recorded initial AI-conducted conversation about the learner's own project and decisions, followed by an independent formal judgment by an assigned Quintuple-approved human assessor. This adopts the structural direction, not AG's programme-specific criteria or automatic operational design.
3. A **ZIP project and evidence walkthrough is the initial review format**; a live application demonstration is not an initial requirement. A demonstration may be considered later, not silently imposed on existing learners.

The Founder subsequently selected evidence of **at least one relevant actual application run or test** for certification, with no mandatory live demonstration, and 0–4 technical audit ratings with an unable-to-assess option as advisory input to an independent human decision. A walkthrough is not proof of execution. Safe accessible means, evidence verification, formal eligibility and final standards remain to be designed and disclosed. Approval of fictional learning scenarios or formative practice is not automatic approval of a formal assessment case, rubric or learner release.

The shared [[academy-assessment-and-certification-architecture-v1.2]] describes a Professional Review as a structured discussion and review by an authorised assessor. AG's [[ag-formal-assessment-combined-review-v0.2|approved assessment record]] identifies wording to reconcile with its AI-conducted initial conversation and independent human review. The same dependency applies to this proposed FDE model. Do not silently amend the locked shared architecture; reconcile it during separately authorised architecture work before operational use.

## 2. What the assessment should establish

**Proposed purpose:** assess whether a learner can understand and responsibly explain a bounded, continuing technical project; use and inspect coding-agent assistance; reason about data, AI, integration and failure; and communicate evidence, uncertainty and potential value. The standard should reflect FDE's beginner-accessible learning pathway, not demand unaided memorisation of every command or imply that a graduate replaces an experienced engineer.

The evidence must distinguish:

- **Content completion** from demonstrated capability; progress alone is not a certificate.
- The learner's authored explanations and decisions from code or text generated with assistance.
- A **proposed design**, a deterministic mock, an actual observed run and a production system. None is interchangeable.
- A supported suggestion from a human decision or an unauthorised external action.
- A fictional problem and estimated value from a real client, measured benefit, deployed integration or verified market demand.

F1–F5 practice is approved as authored and prepares the same continuing project; see [[fde-practice-and-application-index-v0.1]]. Practice remains formative by default. Only evidence specifically identified in advance under approved formal rules should count toward the assessment. Prior learner exposure to the fictional case is expected, not an integrity failure; the assessment should examine the learner's own project, choices and response to a relevant changed fact rather than rely on case secrecy.

## 3. Proposed end-to-end journey

| Stage | Proposed learner experience | Evidence and authority boundary |
|---|---|---|
| Prepare | Follow the programme's fixed learning sequence and develop the fictional project with permitted coding-agent support. | Completion and eligibility rules are not yet approved; a formative practice response or private tutor chat does not automatically count. |
| Receive formal brief | Before work is treated as formal evidence, receive the task, required evidence, standards, permitted assistance, AI-review format and recording notice, human role, feedback and challenge/reassessment routes. | Versions, timing, accommodations, identity verification and assessment-specific tool rules need approval. |
| Submit project | Submit a ZIP of the continuing project, identify relevant evidence and artefacts, and include a reviewable record of at least one actual relevant application run or test. Declare assistance under the eventual rules. | Proposed evidence set is in §4; actual access, version freeze and alternative-access rules are open. Do not submit secrets or real employer, customer, patient or personal data. |
| Professional Review | In a disclosed, asynchronous, recorded initial AI conversation, explain the submitted project and respond to follow-up and a relevant hypothetical change. | The AI's questions and observations are evidence, not a decision. Ordinary tutor support is separate; the assessment tool's exact permitted assistance and access require separate design. |
| Human assessment | An assigned, Quintuple-approved FDE assessor reviews both the project and the relevant review record against the approved FDE standard, documents the rationale and identifies gaps. | Faculty status alone does not confer assessor authority; sponsors cannot appoint Quintuple assessors. AI does not independently determine the result. |
| Feedback and next step | Give understandable feedback and, under approved rules, a route for clarification, challenge or reassessment where appropriate. | Attempt limits, timing, outcomes, possible remedies and decision-makers are open; do not invent guarantees or deadlines. |
| Certification | If all approved programme completion and assessment requirements are met, issue a Quintuple credential under separately defined authority. | Identity, issuance, verification, record retention and operational controls must be approved and implemented separately. No certificate exists merely because the blueprint is drafted. |

## 4. Applied Project — proposed submission and walkthrough

The learner presents the **same project** developed in the selected fictional industry context. The F5 value and handover materials can be reused; there is no proposed second project or demand to recreate every lesson activity as a separate document.

| Evidence area | What the learner would identify for review | What it cannot establish by itself |
|---|---|---|
| Project overview | The fictional organisation, intended reviewer, problem, scope, human decisions, prohibited actions and unknowns. | A real customer, authorised external action or production deployment. |
| Project snapshot and changes | Relevant source files, fictional fixtures, project structure, setup and version or snapshot to be reviewed. | A working program merely because files or commits exist; authorship or comprehension merely from a Git history. |
| F1 foundation | Data contract, input handling and validation with an explanation of relevant code and technology choices. | That a test ran if its only evidence is a prediction or an agent's claim. |
| F2 AI feature | Task, supplied source IDs/versions, bounded output or mock, source support and uncertainty handling. | Real model performance from a deterministic mock or factual support from a citation ID alone. |
| F3 integration | Mock contract and flow, role/permission assumptions, failure handling and clear limits. | Real authentication, a live enterprise system or security compliance from simulated roles. |
| F4 evaluation and safety | Evaluation cases, expected and actual outcomes where available, known failures, safe observability and incident/fallback notes. | Production safety or broad performance from a small simulated set. |
| F5 value and handover | Stakeholder narrative, value and cost assumptions, demonstration **plan or walkthrough**, setup and limitations, and next decision. | Measured savings, validated price, revenue, legal compliance or an actual sale. |
| Assistance | Learner's account of relevant coding-agent or other help, what they inspected or changed, and what they can explain. | A presumption of misconduct simply because tools were used, or verified authorship based only on an agent transcript. |

The future learner brief should identify the **minimum, non-duplicative** artefacts and point to existing project material rather than mandate every table above as a new file. An assessor should be able to follow the relevant ZIP material and learner explanation without assuming that every approved practice example has independently become assessment evidence.

### Actual run/test evidence — Founder direction

At least one relevant actual application run or test must have been performed and a reviewable record supplied for certification. The proposed record identifies the project snapshot/version, check or command and method, fictional input, expected behaviour, observed output and known limitations. The human assesses whether it is relevant and credible under the final standard; a copied statement, agent assertion or predicted result alone does not establish execution. An executed mock is an actual mock run, not evidence of real model, enterprise service or production performance. A failed run remains an actual run but may reveal a material gap; honesty about the failure does not automatically pass or fail the learner. A safe accessible method and equivalent accommodations must be approved and disclosed. A live demonstration is not initially required.

## 5. Professional Review — proposed content and safeguards

The review is a formal, disclosed conversation about the submitted work, not an ordinary private support chat. It should invite the learner to trace a representative record, identify where validation occurs, explain a source-supported or uncertainty response, discuss the mock integration and failure, interpret the evaluation evidence, and communicate a reasoned value or handover decision. The learner may refer to their own project under rules disclosed in advance; exact reference-material and assistance rules during the review remain open.

A short, scenario-appropriate **changed fact or failure question** is proposed to examine transfer of understanding. For example, a fictional mock source is unavailable or a stakeholder requests an action the scenario excludes. The learner explains the implications and a safe response; they need not implement the change or demonstrate a live application. Equivalent valid reasoning should be accepted. Changed facts and questions must be separately authored, checked for industry-specific fit and disclosed as a question type before use; no question bank or automated grading is approved here.

The initial conversation should be recorded as assessment evidence under an approved, disclosed notice and processing/retention policy. A human assessor reviews the relevant record and the project independently; an AI-generated summary may assist but must not substitute for access to the relevant underlying evidence or become an unchallengeable decision. If the AI misstates a project fact, asks an unsuitable question, fails, loses a response or cannot access material, the process must provide an approved correction and human fallback. The AI's access to submitted ZIP contents is **not assumed**: what material it receives, how it receives it, processing location, privacy and access controls remain unresolved.

## 6. Candidate capability areas — not yet the standard

The following is a **proposed assessment map**, not an approved rubric, scoring rule, fixed dimension count or pass threshold. Each area needs explicit, learner-disclosed indicators, examples of sufficient evidence and material gaps, and calibration across scenarios before use.

| Candidate area | Relevant evidence and explanation | Example concern requiring review |
|---|---|---|
| Problem, user and scope | F1/F5 problem and workflow, human decision, limits and assumptions. | Learner repeatedly treats a prohibited action as authorised. |
| Technical foundation and agent-assisted work | F1 data contract, code and checks; learner traces a record and explains their use and inspection of a coding agent. | Learner cannot explain the core flow or distinguish an agent claim from an observed result. |
| AI task, evidence and uncertainty | F2 task, sources, bounded output and no-evidence response. | A material invented policy is presented as established despite correction or review. |
| Integration and authority | F3 data flow, mock contract, permissions and failure. | A simulated role is asserted to prove real authentication or a read is treated as write authority. |
| Evaluation, safety and operations | F4 cases, results, limitations, safe diagnostics and failure response. | Unrun checks are represented as passed or a mock as proof of production safety. |
| Value, communication and handover | F5 value assumptions, costs, stakeholder explanation, demonstration plan and responsible handover. | Hypothetical benefit is presented as measured savings or an invented sale. |

These examples identify possible gaps, not automatic verdicts. The formal standard must state how material gaps are identified, how both components contribute, how defensible alternatives and reasonable accommodations are handled, and whether numerical or non-numerical results are appropriate. Do not silently import AG's six dimensions or thresholds; an FDE-specific standard is required.

## 7. ZIP, audit, privacy and fairness — design proposals

- **ZIP:** Learners submit the continuing project as a ZIP, not a GitHub URL. Set safe archive inspection, size/content limits, receipt/version, authorised storage, access, retention and removal rules; no upload or storage system is implied. Do not include credentials, real personal or confidential employer data, unnecessary dependencies or automatically include `.git` history.
- **Selected tools:** Learners and assessors use locally installed VS Code and OpenCode. A future faculty tutor provides the [[fde-opencode-project-audit-instruction-packet-v0.1|audit packet]]. The assigned human verifies its report. The selected 0–4 technical ratings and UA are advisory only, not an average, automated pass or certificate; the proposed [[fde-opencode-advisory-audit-scale-v0.1|scale]] needs calibration.
- **Safety and processing:** An agent can transmit content to a model provider even when locally installed. The Founder considers US/EU-hosted processing acceptable in principle for the fictional project workflow, not a blanket change to learner-record storage or Professional Review processing. Review the provider, retention, learner-linked data, assessment IP, rights and policy before use. A prompt does not enforce read-only or archive safety.
- **Accessible access:** Design an accessible safe means of recording the actual run/test and an equivalent route if a learner cannot use the selected tools or ZIP submission. Alternatives and accommodations need approval and testing, not assumptions.
- **B2C/B2B separation:** Keep personal and sponsored records separate. Sponsors see permitted status and outcomes, not raw answers, private AI chats or faculty notes by default. Earned B2B certificates may be independently retained and verified after departure under a future process; 35% progress alone does not qualify.
- **Scenario fairness:** Review each fictional case and changed fact for assessment fit and comparable workload. Do not infer industry expertise, actual employer facts or identical difficulty. Disclose assessment, recording, permitted assistance, accessibility, feedback and challenge before use. Folder names do not provide access controls.

## 8. Certification meaning — proposed boundaries

A Quintuple FDE programme certificate should represent that the learner has met **the final approved programme completion and human-assessed FDE standard** under the disclosed evidence route. It must not imply professional licensure, employer endorsement, a guaranteed job, independent readiness for every engineering role, real customer deployment, audited security/compliance or unobserved application execution.

The [[fde-certificate-and-issuance-proposal-v0.1|certificate proposal]] gives candidate wording and checks. Final title, record, issuance, verification, corrections, departure delivery and completion conditions require approval. An actual-run record is required, but does not establish production performance or a mandatory live demonstration.

## 9. Decisions for Founder review

| Decision | Proposed starting point | Status / trade-off |
|---|---|---|
| Assessment structure | Continuing Applied Project plus recorded AI-conducted Professional Review and independent assigned human assessment; walkthrough, no initial live demo. | Founder direction recorded; detailed operational and assessment content still requires approval. |
| Practical evidence | At least one reviewable record of a relevant actual application run or test; no initial live demo. | Founder selected; safe accessible format, verification and policy need design. |
| Evidence and standard | Minimal project evidence across F1–F5 and an FDE-specific human-assessed standard. | Proposed; exact outputs, indicators, decision rules, feedback and reassessment remain open. |
| Assistance | Coding agents can assist project preparation; learner must understand and disclose relevant assistance under formal rules. | Detailed permissions during preparation and Professional Review, acceptable assistance and integrity procedure remain open. |
| ZIP and alternatives | Submit a ZIP; use local VS Code/OpenCode, with a human-verified audit report. | Founder direction recorded; upload, safety, approved provider, access, accommodations and fallback require review. |
| Audit scoring | 0–4 advisory technical ratings, evidence references and unable-to-assess. | Founder selected the approach; proposed anchors require approval and calibration. No average or automatic decision. |
| Formal case and fairness | Use the learner's fictional scenario and assess their own work and a relevant changed fact. | Proposed; formal case suitability, changed-fact content and cross-industry comparability need validation and approval. |
| Human and certificate | A Quintuple-approved assigned assessor makes an independent decision; credential follows approved requirements. | Assessor qualification, conflicts, issuance and verification remain open. |
| Future live demonstration | Not an initial requirement; consider later. | Any mandatory future change requires separately approved rules, advance disclosure and a fair transition. |

## 10. Authoring and release dependencies

The Applied Project, Professional Review, assessor guidance, audit scale and certificate proposal have been drafted for combined review. FDE faculty and assessor qualification materials remain to be authored separately. Separate learner-facing materials from protected assessment content logically; a file path alone does not protect them. Independently validate beginner workload, source accuracy, scenario comparability, accessibility and assessment integrity.

Reconcile the shared assessment architecture and authorisation dependencies before operationalisation; review legal, rights, privacy, the scoped hosted-model direction, learner-record and Professional Review processing targets, provider terms, ZIP access and retention, human capacity and certification controls. Tutor scripts, regional language work, audio, onboarding, system architecture and product development remain separately scoped. No live learner, database, cloud, deployment or external-system action is authorised by this draft.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted an FDE assessment and certification blueprint recording Founder direction and the open practical-evidence decision. |
| v0.1 | 2026-11-23 | Updated the draft for the Founder’s actual-run evidence and 0–4 advisory audit decisions; content and release approval remain separate. |
| v0.1 | 2026-11-23 | Recorded Founder approval of PR #411 content; outstanding policy, validation and operational gates remain separate. |
