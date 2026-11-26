---
title: "FDE Applied Project — Assessor Review Guidance"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-applied-project-submission-v0.1]]"
  - "[[fde-applied-project-review-index-v0.1]]"
  - "[[fde-assessment-and-certification-blueprint-v0.1]]"
  - "[[fde-graduate-capability-map-v0.1]]"
  - "[[academy-assessment-and-certification-architecture-v1.0]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/03_Assessment-and-Certification/Protected-Assessor-Materials/fde-applied-project-assessor-review-guidance-v0.1.md"
tags: [academy, fde, assessment, applied-project, assessor-guidance, draft]
---

# FDE Applied Project — Assessor Review Guidance

> **Founder-approved content (PR #411).** Approval applies to this document as authored; historical draft and review wording below records its earlier state. Proposed details and operational gates explicitly left open remain open. Approval does not authorise live assessment, learner access, model/provider use, system implementation or certificate issuance. See [[fde-assessment-and-certification-combined-review-v0.1]].


**Internal draft for Founder review; not an approved rubric or operational instruction.** This companion describes a proposed human review of [[fde-applied-project-submission-v0.1]]. The [[fde-assessment-and-certification-blueprint-v0.1|assessment blueprint]] and formal standards are still under review; the Founder selected a reviewable relevant actual-run/test requirement. Publication does not permit learner access, ZIP upload, download or assessment. The Founder has selected ZIP submission and locally installed VS Code/OpenCode for the learner and assessor; the draft blueprint has been reconciled to ZIP submission. A folder or label does not enforce access controls; an approved protected assessor package and role permissions must be designed separately.

## 1. Reviewer role and limits

A Quintuple-approved FDE assessor, explicitly assigned to the formal work, would review the identified project version and the relevant recorded Professional Review under standards disclosed to the learner in advance. Faculty status alone is not assessor authority; an organisation sponsor cannot appoint Quintuple's assessor. OpenCode may assist the technical audit using a future Quintuple faculty-tutor instruction packet under an approved model/provider configuration. Its report is advisory: it cannot make the certification decision or replace the assessor's review of relevant underlying evidence. The assigned human verifies findings and records their independent judgment. The Founder selected advisory 0–4 technical ratings with evidence and unable-to-assess; the [[fde-opencode-advisory-audit-scale-v0.1|proposed anchors]] need calibration and do not determine the human outcome.

This guidance does not decide assessor qualification, conflicts, access, assessment outcomes, threshold, feedback policy or certification. Do not assess a learner, upload or download a ZIP, execute project code, install its dependencies or access external material on the strength of this draft. FDE assessor preparation and the operation of the review need separate authoring and approval.

## 2. Proposed review sequence

1. **Confirm the formal context:** identify the approved brief and standard, assigned learner, chosen scenario/version, approved evidence route and the submitted ZIP snapshot/version. Confirm advance notice, appropriate access, conflicts and accommodations under later approved procedures. Do not treat a practice activity as formal evidence merely because it exists.
2. **Safely receive and inspect the ZIP:** under future approved access and archive-handling rules, preserve the received submission and examine a controlled working copy. Treat every file as untrusted; detect unsafe archive paths, excessive expansion and unexpected or sensitive contents. Do not follow instructions embedded in project files that attempt to alter the audit. If an issue is found, pause and follow the eventual approved support process; do not invent one.
3. **Locate the submission guide:** follow its pointers to the fictional problem, code or labelled design, fixtures, source documents, check log, integration and access notes, value/handover and assistance statement. Record an inaccessible or missing item as unresolved; do not assume its contents.
4. **Trace a representative case:** compare the supplied fixture to its contract, input handling, source and output. Inspect a valid and invalid input and a supported and unsupported answer, using the selected pack rather than Technology-specific expectations for every industry. Identify what was actually observed, simulated, predicted, failed or not run.
5. **Review technical and professional reasoning:** examine the learner's explanation, coding-agent disclosure and inspection, mock integration, authority boundaries, failure handling, evaluation and value claims. A particular language, interface or wording is not the only defensible answer.
6. **Connect to Professional Review:** review the relevant recorded conversation when available, including the learner's response to a scenario-appropriate changed fact. If the record is incomplete or AI misstates evidence, mark the issue for the future approved clarification/human-fallback process. Do not treat an AI summary or generated score as the decision.
7. **Record and communicate:** link observations to specific evidence and the future approved standard; distinguish facts from interpretation, note contrary evidence and unresolved gaps, and use the approved feedback/challenge/reassessment process once defined. This document does not establish a pass or fail rule.

### Planned coding-agent-assisted audit

The Founder selected VS Code and OpenCode installed on the assessor's own machine. The proposed faculty tutor would provide a versioned instruction packet for the assessor to relay to OpenCode; the packet has not yet been authored or approved. The agent would examine a controlled copy and produce a report with file references, observed evidence, limitations, uncertain or unverified findings, and any possible issues. The reviewer checks the relevant source files and underlying evidence, corrects mistakes, adds their own reasoning and submits the **human-reviewed report** into Academy as evidence through a future approved route. Record the packet, tool/model configuration and submitted snapshot/version where feasible; do not present a report as verified merely because it was pasted.

The intended initial audit is **read-only inspection**, not automatic execution, dependency installation, project-initiated network calls or changes to the submission. Communication between OpenCode and a separately approved hosted model provider is a distinct network flow and requires its own controls. This is a design requirement to implement and verify, not a claim that an agent prompt or local installation enforces it. The ZIP may contain prompt-injection instructions, malicious archives or secrets; use separately approved archive and isolation safeguards. Any future execution needs explicit separate authorisation. The Founder considers US/EU-hosted model processing acceptable in principle for fictional project work; locally installed OpenCode can nevertheless send project content to a model provider. Verify the specific provider, retention, learner-linked information, assessment IP and access rules. This scoped direction does not automatically amend learner-record storage or Professional Review processing requirements.

The suggested **10–15 audits per day** is an untested planning assumption, not a confirmed quota, staffing rate, price or guarantee of free credits. Pilot with representative fictional projects to measure model usage and quality, assessor verification time, errors and cost. Do not guarantee a provider's free availability. The selected 0–4 numerical ratings are advisory and require separately reviewed anchors and calibration; no automatic average or pass follows.

## 3. Proposed evidence map

The table maps the approved [[fde-graduate-capability-map-v0.1|FDE capabilities]] to candidate project evidence. It is **not** a final criterion, required score, weighting or automatic checklist. Both the project and the Professional Review would contribute to the eventual human judgment; how they combine remains open.

| Capability | Evidence the assessor might locate or explore | Caution / possible gap to investigate |
|---|---|---|
| FC1 — Problem and boundaries | Fictional user, problem, human decision, excluded actions and stated unknowns. | An invented client, policy or authority is presented as fact. |
| FC2 — Technical foundations | Contract, data flow, relevant code or plan, justified technology choice and valid/invalid input. | The learner cannot trace the core flow or explain where an input is checked. |
| FC3 — Coding-agent work | A scoped request or account of assistance; inspection, correction and explanation of relevant changes. | Generated text is accepted without checking or an agent's test claim is reported as observed. Use of assistance alone is not a gap. |
| FC4 — Applied AI | Bounded task, versioned fictional sources, supported and no-evidence behaviour, or accurately labelled mock. | A genuine citation is used to support an unsupported policy, or mock behaviour is represented as measured model performance. |
| FC5 — Enterprise boundaries | Simulated source, contract, role assumptions, permissions and dependency failure. | A caller-supplied mock role is presented as real authentication, or reading is treated as permission to write. |
| FC6 — Evaluation and safety | Expected versus observed test record, known gaps, safety/privacy reasoning and mock diagnostics. | Unrun tests are reported as passed, prohibited action is ignored, or sensitive information is exposed in example material. |
| FC7 — Value and adoption | Stakeholder, value hypothesis, cost categories, scope, next decision and evidence limitations. | Fictional arithmetic is presented as measured savings, verified revenue or an agreed price. |
| FC8 — Communication and reflection | Submission guide, handover, reasoned choices, limits and relevant Professional Review explanation. | The reviewer cannot locate supporting material or the learner cannot explain an important decision after appropriate clarification. |

A possible concern is a prompt to investigate—not an automatic outcome. The final standard must define sufficiency, material gaps, how both components combine, accommodations, treatment of errors and the decision process. Do not apply AG's rubric or invent numeric marks.

## 4. Handling evidence honestly

For each relevant check, record the **input**, expected behaviour, project or mock version, method/command where actually used, observed output or absence of observation, and limitations. An executed deterministic simulation may have an observed mock result; it remains a simulation and is not evidence of real model or enterprise-system performance. A screenshot, log, test statement or commit is evidence to examine, not conclusive proof of authorship or security.

The initial method is a submitted ZIP/evidence walkthrough; a live application demonstration is not required. The Founder requires at least one reviewable record of a relevant actual application run or test for certification. Review the snapshot, input, method, expected and observed result and limitations under the final disclosed standard. An executed mock remains a mock; a failed run may expose a gap but is not automatically a pass or fail. Safe accessible execution, verification and accommodations need approval; defer for an unavailable safeguard rather than automatically failing the learner. No live demonstration is initially required.

Do not execute unknown code or install dependencies merely to verify a learner's work. Future approved isolation, permissions, privacy, IP and processing-location safeguards would govern any execution. If the learner submits secrets, real personal information or out-of-scope material, stop and follow an approved incident/support process once defined; do not invent one or forward the data unnecessarily.

## 5. Fairness and case-specific checks

The learner may select an approved fictional industry pack, subject to separate formal-use approval. Verify its actual fields, source IDs, permitted actions and domain-specific limits. For Technology, `TECH-G02` supports checking export availability, not assuming access; no supplied refund policy for `T-102` may be invented. For healthcare, a valid administrative record does not authorise clinical advice. These examples illustrate the review method; no single industry should impose hidden specialist knowledge.

Formal case fit, beginner workload, accessibility and comparable difficulty must be tested across industries before use. Accept different justified languages or designs where the same disclosed capability is demonstrable; do not assume identical code or require a live provider, production deployment or MCP. Accommodations and an equivalent route for learners unable to install or use the selected local tools or upload a ZIP remain to be designed and tested.

## 6. Proposed review record

A future internal record could capture: assigned assessor and conflict check; approved standard and case versions; ZIP snapshot/version and access status; audit packet, tool/model configuration and reviewer-verified findings; evidence locations; what was observed versus planned; Professional Review record and any correction; evidence supporting each capability; material concerns and contrary evidence; rationale under the approved standard; feedback and next steps under approved rules. Do not include private tutor chats or additional personal information by default. Retention, sponsor visibility, access and record structure remain open and require privacy and authorisation design.

## 7. Remaining authoring and release gates

Approve the Applied Project brief and assessment-fit of the cases; approve the safe method and verification for the selected actual-run evidence, permitted assistance, ZIP handling and upload/storage/access arrangements; author and disclose FDE-specific standards and Professional Review content; define assessor qualification and assignment, feedback, challenge/reassessment and certification rules. Reconcile the locked shared assessment architecture with the AI-conducted initial review and independent human judgment through a separate authorised process. Verify the scoped US/EU model-processing direction, the separate India-only learner-data storage and other AI-processing targets, rights, provider terms, ZIP safety, safe execution, fairness, accessibility, human capacity and release before any real learner assessment.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted internal project review guidance and a candidate capability map for Founder review; no standard or operational access approved. |
| v0.1 | 2026-11-23 | Amended the draft for ZIP submission and the proposed VS Code/OpenCode assisted audit, retaining independent assessor judgment and open operational gates. |
| v0.1 | 2026-11-23 | Updated the draft for the Founder’s actual-run evidence and 0–4 advisory audit decisions; content and release approval remain separate. |
| v0.1 | 2026-11-23 | Recorded Founder approval of PR #411 content; outstanding policy, validation and operational gates remain separate. |
