---
title: "FDE Applied Project — Submission Brief"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-assessment-and-certification-blueprint-v0.1]]"
  - "[[fde-applied-project-review-index-v0.1]]"
  - "[[fde-graduate-capability-map-v0.1]]"
  - "[[fde-practice-and-application-index-v0.1]]"
  - "[[fde-industry-scenario-review-index-v0.1]]"
  - "[[fde-technology-support-project-scenario-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/12_Programmes/02_Forward-Deployed-Engineer-Programme/03_Assessment-and-Certification/Applied-Project/fde-applied-project-submission-v0.1.md"
tags: [academy, fde, assessment, applied-project, learner-brief, draft]
---

# FDE Applied Project — Submission Brief

> **Founder-approved content (PR #411).** Approval applies to this document as authored; historical draft and review wording below records its earlier state. Proposed details and operational gates explicitly left open remain open. Approval does not authorise live assessment, learner access, model/provider use, system implementation or certificate issuance. See [[fde-assessment-and-certification-combined-review-v0.1]].


**Draft for Founder review — not for learner use.** This is the proposed learner-facing task for the first part of the FDE assessment. The [[fde-assessment-and-certification-blueprint-v0.1|assessment blueprint]] is also under review. The Founder has directed use of the continuing project, submitted as a ZIP rather than a GitHub URL, and an initial project/evidence walkthrough without a mandatory live demonstration. VS Code and OpenCode installed on the learner’s and assessor’s respective machines are the selected working tools. The blueprint has been reconciled to ZIP submission as a draft; neither document is approved by publication. This draft does not establish final assessment requirements, eligibility, evidence sufficiency, a pass standard, an upload service or learner release. Items presented as tasks below are **proposed requirements for review**, not rules already in force.

## 1. Purpose and starting point

Use the same fictional industry scenario and project you developed through F1–F5. Show what you built or designed, why you made important choices, how you inspected coding-agent assistance and what the evidence does—and does not—show. Do not build a second application solely for this submission. You may refer to existing code, notes and artefacts rather than rewriting your practice activities.

The proposed formal assessment also includes a separate, recorded asynchronous AI-conducted Professional Review about your project. An assigned Quintuple-approved FDE assessor would independently review relevant evidence and make the formal assessment decision. The review content and final standards are not yet approved; this brief does not create them.

**Case:** Use your chosen fictional pack from [[fde-industry-scenario-review-index-v0.1]]. Keep its supplied records, source identifiers, versions, human decisions and excluded actions consistent. Formal assessment suitability and comparability of all packs still require separate approval and validation. Do not substitute a real employer or customer case.

## 2. What to submit — proposed evidence set

Provide a **ZIP of the project** and a concise **submission guide** inside it that points the reviewer to the relevant material. No GitHub URL or public/private repository access is required for this proposed submission. The guide can link to existing files; it need not duplicate them. The table is a proposed assessment checklist, not a final pass rule or a requirement to create eight separate documents.

| Area | Point the reviewer to evidence that explains | Typical existing material |
|---|---|---|
| Project and context | The fictional problem, intended user, boundaries, human decision, prohibited actions, assumptions and unknowns. | F1 problem note and F5 scope or workflow summary. |
| Foundation | The supplied record contract, validation and one trace of a valid and an invalid record. Explain relevant code and language choices. | Fixture, source files or labelled design, F1 checks and README. |
| AI-supported task | The bounded task, supplied guidance IDs and versions, one supported example and an uncertainty or no-evidence example. | F2 task specification, source inventory, feature or deterministic mock, example outputs. |
| Integration and access | The simulated record source, request/response contract, data flow, fictional roles and failure handling. | F3 diagram or notes, mock/test double or labelled design. |
| Evaluation and safety | Expected and observed results where available, unsupported citations or requests, invalid input, simulated denied access, unavailable dependency and safe diagnostics. | F4 check log, evaluation set, mock log and incident/fallback note. |
| Value and communication | The proposed value or adoption/business-service idea, stakeholder, assumptions, cost categories, risks, an evidence-based demonstration plan or storyboard, and next decision. | F5 value worksheet, audience notes and demonstration plan. |
| Handover and reflection | Setup, dependencies, what was actually verified, what remains unrun, known limitations, proposed responsibilities and one improvement. | README, handover and retrospective. |
| Assistance | Relevant use of a coding agent, tutor or other help; what you checked, changed or rejected and where you can explain your decisions. | Short assistance statement and project notes. |

A simulation or proposal is valid **as evidence of what it actually shows**; it is not automatically evidence that a real model, identity service, integration or production application works. The Founder requires a reviewable record of at least one relevant actual application run or test for certification. State the project snapshot/version, input, method or command actually used, expected outcome, observed output and limitations. An executed mock is an actual mock run, not a real model or production-system test. A recorded failure is still an actual run but may reveal a gap; the assessor considers it under the final standard. Safe accessible means and verification remain to be approved. No live demonstration is an initial requirement.

## 3. Prepare your submission guide

### Step 1 — Identify the project version

Provide the project name, selected scenario ID and version, and a short description of the exact project snapshot packaged in the ZIP. If you have a commit identifier, include it as an optional reference; otherwise say `not available` rather than inventing one. The final submission method, ZIP size and file limits, receipt, version replacement and access rules remain to be approved. Do not send the ZIP until an approved submission route exists.

### Step 2 — Give the reviewer a route through the work

Create a short table like the one below, replacing examples with your own paths or clearly labelled locations. If material has not been created, say `not created`; if a proposed location does not yet exist, say `planned`. Do not claim a file or repository exists merely because this example names it.

| Evidence | Location or status | What it shows |
|---|---|---|
| Problem and scope | `README` or other actual location / `planned` | The fictional user, decision and excluded actions. |
| Record contract and validation | Actual source, fixture or design location / `planned` | A valid case, missing ID and what checks the input. |
| AI task and sources | Actual note or code location / `planned` | Source IDs/versions, a supported answer and an uncertainty response. |
| Integration and evaluation | Actual mock, contract, check log or design location / `planned` | Read boundary, failure, simulated access and expected versus observed checks. |
| Value and handover | Actual notes or other location / `planned` | Value assumptions, demonstration plan, setup and limitations. |
| Assistance statement | Actual location / `planned` | How assistance was used and independently inspected. |

A single file can cover several areas. The final upload format, accessibility, device and equivalent alternative arrangements must be approved and disclosed before any formal submission.

### Step 3 — Explain your own work and decisions

In your own words, give a short explanation or annotated walkthrough of:

1. The fictional user, problem, human decision and one prohibited action.
2. Where one valid record enters, where the contract is checked and what the reviewer sees if an ID is missing.
3. How the AI-supported task or mock uses supplied guidance and what happens when the evidence does not support an answer.
4. How the mock integration handles a denied role or unavailable source and why a mock role is not real authentication.
5. Which checks you expected, which actually ran if any, what you observed, and which remain unrun.
6. A value hypothesis, an important cost or risk, and the next decision a stakeholder could consider.
7. Your relevant coding-agent or other assistance, one suggestion you inspected or changed, and something you would improve.

Write plainly; a diagram or annotated code excerpt may help, but neither replaces an explanation. Alternative languages and interfaces may be valid if the common capabilities and boundaries can be reviewed. The assessment is not a test of memorising a preferred stack.

### Step 4 — Assemble the ZIP

Package the project source, fictional fixtures and permitted source references, submission guide, setup and handover, check record, value artefacts and assistance statement, or clearly labelled plans where an item does not exist. Keep their relative paths understandable and point the guide to files actually included. If a check produced safe, relevant output, it may be included with the check log; do not invent it. Include a short file inventory so the assessor can navigate the snapshot.

Exclude passwords, tokens, keys, real personal or employer data, confidential files, unnecessary caches, virtual environments, downloaded dependencies and large generated files. Do not automatically include `.git` history: it may contain secrets or unnecessary metadata. A safe way to evidence Git learning, if needed, remains to be specified separately. The exact ZIP naming, size limits, accepted contents, accessibility and upload safeguards are open. A ZIP is a static snapshot, not proof of authorship, execution or successful delivery.

## 4. Prepare a clear evidence and test record

Identify the project version, input, expected outcome, command or method if actually used, observed outcome, and status for each relevant check. The status should make it possible to distinguish at least: **observed**, **simulated**, **predicted/unrun**, and **failed or unresolved**. These labels must not be used to hide an actual failure; record the failure and any subsequent correction separately. A simulated result can also be observed if a simulation was actually run—state both the method and the observation.

Proposed coverage to identify from your existing project:

| Case | What the reviewer should be able to find |
|---|---|
| Valid fictional record and missing required field | Expected behaviour and the contract; actual observed output if run, otherwise explicitly unrun. |
| Supported guidance | The exact source ID/version and a claim limited to what the passage supports. |
| Unsupported or missing guidance | An uncertainty response or plan; no invented policy or outcome. |
| Mock role denial or prohibited action | What the simulation permits or denies; a mock role is not proof of real authentication. |
| Unavailable mock dependency | A clear failure or fallback and the relevant observed or planned behaviour. |
| Source/citation or safety check | How a reviewer can inspect whether a claim is supported, and what remains uncertain. |

**Illustration only:** For the Technology pack, `T-103` and `TECH-G02` support a suggestion to check whether export is available, not a claim that access is granted. `T-102` has no supplied refund policy. A valid-looking citation does not itself prove that the claim follows from the source. For any other industry, use its own actual records, passages and excluded actions.

Example record: `Missing case ID — expected: invalid; method: not run; observed: none; status: predicted/unrun; reason: no approved environment.` If a check was actually run, record the real version, command and output or a reference to them; never replace an absent observation with an agent's statement that a test passed. Avoid screenshots or logs containing secrets or personal information.

## 5. Assistance, safety and integrity

VS Code and OpenCode installed on your own machine are the selected tools for this workflow; model/provider configuration and access arrangements still require review. Coding-agent assistance is consistent with the programme's learning approach. In the proposed submission, describe the type of assistance, the project areas affected and how you inspected or checked the result. Do not imply the learner must have written all code unaided. The exact permitted tools, extent of outside help and assistance rules for formal preparation and the Professional Review remain open and must be disclosed in advance.

Use only the approved fictional case and synthetic material. Do not include real personal, patient, customer or employer information, passwords, API keys, access tokens or confidential documents. Do not contact a real customer, deploy an application, invoke a live business or customer service, or perform an external business action for this exercise. Use of a model provider through OpenCode remains subject to the separately reviewed configuration. Do not make a repository public or send the ZIP to an unapproved service by assumption. If you discover sensitive data or a potentially unsafe action, stop and use the future approved support process; no current operational route is established by this draft.

The Founder considers US/EU-hosted model processing acceptable in principle for this fictional educational project workflow. This does not automatically change Academy learner-record storage, the Professional Review or other processing decisions. A locally installed agent can transmit project content to its chosen provider; assess provider terms, processing locations, retention, assessment IP and relevant learner-linked data before use. No approved provider configuration, upload service, sandbox or assessment interface is established by this draft.

## 6. How the submission connects to review

The proposed assigned assessor would review the submitted ZIP and relevant recorded Professional Review evidence against FDE-specific standards disclosed in advance. An assessor may use locally installed VS Code and OpenCode with a future Quintuple audit instruction packet to assist a read-only review, then verify its findings against the project and submit the reviewed report as evidence under approved arrangements. The Founder selected 0–4 advisory ratings for applicable technical areas with evidence and an unable-to-assess option; the draft anchors need review and calibration. Ratings are not averaged into an automatic decision; the assigned human remains accountable. The Professional Review would ask about your actual project and may introduce a relevant hypothetical change, such as an unavailable mock source or a request outside the scenario's authority. You explain your reasoning; a live demonstration is not initially required.

Possible areas for assessment include the problem and authority, technical foundations, agent-assisted work, AI evidence and uncertainty, integration and access, evaluation and safety, and value and handover. These are candidate areas only. Final criteria, how the components combine, evidence sufficiency, feedback, challenge and reassessment arrangements are not yet approved. An AI's output or a coding agent's claim cannot independently award a certificate.

## 7. Proposed preparation checklist

Before any eventual submission, a learner should be able to locate or clearly mark the status of:

- The selected scenario, project snapshot, ZIP inventory and submission guide.
- The project explanation, fictional fixtures, source references, code or labelled design, and F1–F5 handoff artefacts.
- A check record separating expected results, actual observations, simulations, failures and unrun work.
- The value assumptions, demonstration plan or storyboard, handover and assistance statement.
- Known gaps and questions for the later Professional Review.

The final brief must disclose the approved evidence threshold, permitted assistance, standard, ZIP upload and file requirements, accessibility and access arrangements, privacy and recording notice, human assessor role, feedback and challenge/reassessment routes **before** work counts. This draft does not establish a deadline, attempt limit, numerical pass mark, live demonstration or certificate.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted the learner-facing Applied Project submission task for Founder review; formal evidence and release decisions remain open. |
| v0.1 | 2026-11-23 | Amended the draft to use a project ZIP and the Founder-selected local VS Code/OpenCode workflow; blueprint reconciliation and operational gates remain open. |
| v0.1 | 2026-11-23 | Updated the draft for the Founder’s actual-run evidence and 0–4 advisory audit decisions; content and release approval remain separate. |
| v0.1 | 2026-11-23 | Recorded Founder approval of PR #411 content; outstanding policy, validation and operational gates remain separate. |
