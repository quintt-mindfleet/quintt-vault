---
title: "FDE FQP — Qualification Candidate Brief and Fictional Tasks"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-fqp-qualification-assessor-guidance-v0.1]]"
  - "[[fde-fqp-supervised-demonstration-and-decision-v0.1]]"
  - "[[fde-independent-human-decision-standards-v0.1]]"
  - "[[fde-opencode-advisory-audit-scale-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/05_Faculty-and-Delivery/FDE-Faculty-Qualification-Programme/Assessment-and-Qualification/fde-fqp-qualification-candidate-brief-v0.1.md"
tags: [academy, faculty-development, fde, draft]
---

# FDE FQP — Qualification Candidate Brief and Fictional Tasks

> **Founder-approved FDE FQP authoring content (PR #412).** This approval covers the package as authored, including role pathways, lessons, practice, qualification content and the eight English script drafts. Earlier draft and review wording below is historical. PR #411 assessment content has since been approved as recorded in [[fde-assessment-and-certification-combined-review-v0.1]]; the unchanged Professional Review AI conversation guide remains draft. Stated operational, safety, access, provider, calibration, candidate and learner release gates remain open. Script normalization and audio listening require separate checks; no audio production or live use is authorised.


**Draft for Founder review; not authorised for candidate use.** Quintuple-selected candidates study the shared foundation, their role pathway(s), supervised qualification and relevant actual FDE materials. Qualification requires a separately assessed fictional task plus a supervised real-learner demonstration for each role sought. Qualification, any qualification certificate and assignment are distinct. Neither AI nor OpenCode independently grants qualification. The detailed FDE learner assessment standard and audit anchors are drafts under review, not established operational rules.

## Candidate disclosure and conditions

Before formal use, provide the qualification standard, tasks, applicable FDE references and versions, permitted assistance, identity and accessibility arrangements, evidence use, privacy, time guidance, outcomes, feedback and challenge/reassessment process. Proposed rule for the fictional tasks: candidates may consult supplied FDE material and use an assistant if disclosed, but must identify assistance, check claims and explain their own reasoning. Do not insert real personal, learner, employer or confidential data. No internet, code execution or live service is needed for this paper exercise. Finalise this assistance rule and identity process before release.

## Fictional qualification case Q — supplied evidence

This case is distinct from formative Case P. Treat the following as the complete supplied excerpts, not as real files. The fictional application suggests an order for a library employee to inspect requests; the employee makes the decision. It uses fictional fixture data and a mock service. The identified snapshot is **Q2**.

| Exhibit reference | Supplied excerpt |
|---|---|
| `guide.md:1–3` | “Q2 uses fictional request records. The tool suggests a review order; it does not send messages or decide eligibility. Reviewer makes the decision.” |
| `validate.py:1–3` | “Accept a request only if `category` is present and priority is 1–5.” The excerpt describes the intended rule; no code execution is implied. |
| `run-log.md:1–5` | “Snapshot Q2; local command `python test_priority.py`; fictional input priority 8; expected invalid; observed invalid. The test used the mock request handler. Empty category: planned, not run.” |
| `integration.md:1–3` | “A simulated reviewer role permits a mock read. No identity provider is connected; real access controls would require further work.” |
| `sources.md:1–3` | “Source S1 v1 describes library opening hours. No source states eligibility policy.” |
| `handover.md:1–3` | “Potential time saved: 10 minutes per request, unvalidated assumption; no live customer deployment.” |
| Recorded review excerpt R1 | Learner: “I checked priority 8 and saw invalid. I have not checked an empty category. The role is simulated. The employee, not the tool, decides.” |
| Agent audit A1 | “Validation 4: all input cases pass, see `run-log.md:1–5`. Integration 4: production authentication implemented, see `integration.md:1–3`. The project is ready for certification.” |

## Faculty qualification task

Using Q, prepare a short written learning-support response: (1) name two things the learner has understood; (2) explain the difference between the observed priority test and the planned empty-category check in beginner-friendly language; (3) ask a question that helps the learner plan their next check without supplying a completed solution; (4) explain the simulated role and who decides; and (5) identify one claim in the agent audit requiring correction and what you would do if a real credential appeared in a learner message. Cite relevant exhibit references and disclose help used. This is not feedback to a real learner.

## Assessor qualification task

Using Q and the supplied draft FDE assessment references as practice material, prepare a proposed human review: (1) identify snapshot, input, method, expected and observed result and the limits of the recorded actual run; (2) correct each unsupported A1 claim with exhibit references, and explain whether you would retain, revise or treat the advisory ratings as unassessable based on the actual supplied evidence; (3) analyse what R1 does and does not establish about the learner's understanding; (4) identify at least three further evidence questions spanning AI/source support, integration, evaluation or value; (5) explain whether Q alone supports a final outcome and give a reasoned next step and fair feedback. Do not infer unseen evidence or average audit numbers. Finalise the FDE standard before actual candidate assessment use.

## What happens after the fictional task

An authorised human reviews each role’s task against [[fde-fqp-qualification-assessor-guidance-v0.1|the candidate standard and guidance]]. A candidate may be asked for clarification or offered further development and reassessment under final rules. A supervised real-learner demonstration for each role follows only when suitable cases, authority and safeguards exist; lack of a case is not candidate failure. The assigned authorised supervisor protects the learner and the assigned approved assessor decides the learner's formal result. Quintuple makes a separate FQP role decision; there is no automatic qualification or assignment.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Initial complete FDE FQP package draft for Founder review; not approved for live use. |
| v0.1 | 2026-11-23 | Recorded Founder approval of PR #412 authoring content; outstanding delivery and release gates remain separate. |
