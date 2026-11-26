---
title: "FDE Applied Project — Assessor Review Guidance"
type: vertical-kb
status: draft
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

**Internal draft for Founder review; not an approved rubric or operational instruction.** This companion describes a proposed human review of [[fde-applied-project-submission-v0.1]]. The [[fde-assessment-and-certification-blueprint-v0.1|assessment blueprint]], formal standards and execution-evidence threshold are still under review. Publication does not permit learner access, repository access or assessment. A folder or label does not enforce access controls; an approved protected assessor package and role permissions must be designed separately.

## 1. Reviewer role and limits

A Quintuple-approved FDE assessor, explicitly assigned to the formal work, would review the identified project version and the relevant recorded Professional Review under standards disclosed to the learner in advance. Faculty status alone is not assessor authority; an organisation sponsor cannot appoint Quintuple's assessor. An AI may help organise evidence if separately authorised, but it cannot make the certification decision or replace the assessor's review of relevant underlying evidence.

This guidance does not decide assessor qualification, conflicts, access, assessment outcomes, threshold, feedback policy or certification. Do not assess a learner, execute repository code, access external material or invite a repository collaborator on the strength of this draft. FDE assessor preparation and the operation of the review need separate authoring and approval.

## 2. Proposed review sequence

1. **Confirm the formal context:** identify the approved brief and standard, assigned learner, chosen scenario/version, approved evidence route and reviewed repository version. Confirm advance notice, appropriate access, conflicts and accommodations under later approved procedures. Do not treat a practice activity as formal evidence merely because it exists.
2. **Locate the submission guide:** follow its pointers to the fictional problem, code or labelled design, fixtures, source documents, check log, integration and access notes, value/handover and assistance statement. Record an inaccessible or missing item as unresolved; do not assume its contents.
3. **Trace a representative case:** compare the supplied fixture to its contract, input handling, source and output. Inspect a valid and invalid input and a supported and unsupported answer, using the selected pack rather than Technology-specific expectations for every industry. Identify what was actually observed, simulated, predicted, failed or not run.
4. **Review technical and professional reasoning:** examine the learner's explanation, coding-agent disclosure and inspection, mock integration, authority boundaries, failure handling, evaluation and value claims. A particular language, interface or wording is not the only defensible answer.
5. **Connect to Professional Review:** review the relevant recorded conversation when available, including the learner's response to a scenario-appropriate changed fact. If the record is incomplete or AI misstates evidence, mark the issue for the future approved clarification/human-fallback process. Do not treat an AI summary or generated score as the decision.
6. **Record and communicate:** link observations to specific evidence and the future approved standard; distinguish facts from interpretation, note contrary evidence and unresolved gaps, and use the approved feedback/challenge/reassessment process once defined. This document does not establish a pass or fail rule.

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

The initial method is a repository/evidence walkthrough; a live application demonstration is not required. The Founder has **not yet decided** whether any actual run/test evidence must be present for certification. Until a disclosed standard and safe access arrangements are approved, neither reject a submission solely for being unexecuted nor treat design-only evidence as automatically sufficient. Escalate the unresolved policy rather than guessing. If actual evidence is eventually required, a recorded or otherwise reviewable run may differ from a live demonstration; approved accessibility and verification arrangements must specify what counts.

Do not execute unknown code or install dependencies merely to verify a learner's work. Future approved isolation, permissions, privacy, IP and processing-location safeguards would govern any execution. If the learner submits secrets, real personal information or out-of-scope material, stop and follow an approved incident/support process once defined; do not invent one or forward the data unnecessarily.

## 5. Fairness and case-specific checks

The learner may select an approved fictional industry pack, subject to separate formal-use approval. Verify its actual fields, source IDs, permitted actions and domain-specific limits. For Technology, `TECH-G02` supports checking export availability, not assuming access; no supplied refund policy for `T-102` may be invented. For healthcare, a valid administrative record does not authorise clinical advice. These examples illustrate the review method; no single industry should impose hidden specialist knowledge.

Formal case fit, beginner workload, accessibility and comparable difficulty must be tested across industries before use. Accept different justified languages or designs where the same disclosed capability is demonstrable; do not assume identical code or require a live provider, production deployment or MCP. Accommodations and an equivalent route for learners unable to use GitHub remain to be designed and tested.

## 6. Proposed review record

A future internal record could capture: assigned assessor and conflict check; approved standard and case versions; repository/version and access status; evidence locations; what was observed versus planned; Professional Review record and any correction; evidence supporting each capability; material concerns and contrary evidence; rationale under the approved standard; feedback and next steps under approved rules. Do not include private tutor chats or additional personal information by default. Retention, sponsor visibility, access and record structure remain open and require privacy and authorisation design.

## 7. Remaining authoring and release gates

Approve the Applied Project brief and assessment-fit of the cases; decide minimum execution evidence, permitted assistance and repository access; author and disclose FDE-specific standards and Professional Review content; define assessor qualification and assignment, feedback, challenge/reassessment and certification rules. Reconcile the locked shared assessment architecture with the AI-conducted initial review and independent human judgment through a separate authorised process. Verify privacy, India-only processing target, rights, provider terms, safe execution, fairness, accessibility, human capacity and release before any real learner assessment.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted internal project review guidance and a candidate capability map for Founder review; no standard or operational access approved. |
