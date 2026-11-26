---
title: "FDE FQP — Entry Questionnaire and Practical Pre-check"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-fqp-programme-overview-v0.1]]"
  - "[[fde-fqp-qualification-candidate-brief-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/05_Faculty-and-Delivery/FDE-Faculty-Qualification-Programme/fde-fqp-entry-and-selection-v0.1.md"
tags: [academy, faculty-development, fde, draft]
---

# FDE FQP — Entry Questionnaire and Practical Pre-check

> **Founder-approved FDE FQP authoring content (PR #412).** This approval covers the package as authored, including role pathways, lessons, practice, qualification content and the eight English script drafts. Earlier draft and review wording below is historical. PR #411 assessment content has since been approved as recorded in [[fde-assessment-and-certification-combined-review-v0.1]]; the unchanged Professional Review AI conversation guide remains draft. Stated operational, safety, access, provider, calibration, candidate and learner release gates remain open. Script normalization and audio listening require separate checks; no audio production or live use is authorised.


**Draft selection content; not an open application or approved admissions policy.** The Founder selected an application and short practical pre-check, with Quintuple review. Relevant technical experience—not full FDE completion—is the entry premise. The 2–3-hour combined candidate effort is a planning target, not validated. Questions and reviewer rules require accessibility, fairness and privacy review before use.

## Candidate information and questionnaire

Tell candidates the purpose, time estimate, role choices, assistance permitted, information not to include, reviewer and decision process, accessibility/support and privacy/retention notice under final policy. Ask them not to send real customer or employer data, proprietary code, credentials, or personal data about another person. Answer concisely; fictionalised professional examples are welcome.

1. **Relevant technical experience:** Describe a software, data, integration, testing or architecture task you contributed to. What did you personally do, and what were its limits?
2. **AI-assisted development:** Describe how you have used a coding agent or AI feature, or how you would approach one if your exposure is limited. What did or would you inspect and check? Distinguish a model suggestion from a test result.
3. **Role sought:** Faculty, assessor or both? Describe any experience explaining technical concepts, reviewing technical evidence or giving evidence-based feedback relevant to that role.
4. **Practical example:** Describe a technical decision, alternative and trade-off, using a fictionalised example. What evidence would change your mind?
5. **Motivation and availability:** Why do you want the role and what availability can you realistically offer? Do not ask for unrelated sensitive personal information.

## Fictional practical pre-check

A request tool uses a fixture. The permitted priority is 1 to 5. Its coding agent says: “I fixed validation; all invalid values now fail.” The fictional record contains:

- `rules.txt`: “priority must be an integer from 1 to 5.”
- `validator.py`: `if priority > 5: return "invalid"`; otherwise returns `"accepted"`.
- `check.txt`: input `6`, expected `invalid`, observed `invalid` in a recorded local test. A check for an empty value is listed as planned, with no output.

Answer: (a) what does the actual test show and what does it not show? (b) identify at least two inputs or conditions that need investigation and why; do not assume the language runtime handles every input safely. (c) Explain how you would inspect and check the agent's assertion safely using fictional data; distinguish your proposed checks from checks already run. (d) Write two or three sentences explaining the issue to a beginner without completing their project for them.

No environment or live execution is required for this paper pre-check; written reasoning is sufficient. Reasonable alternatives are welcome. Proposed allowed assistance: reference materials and coding-agent assistance may be used if disclosed, but the candidate must explain and own the response. This rule, identity/integrity and any accessible alternative need approval before disclosure.

## Proposed Quintuple review

| Area | Look for | Concern / follow-up |
|---|---|---|
| Relevant background | Specific contribution and plausible technology exposure. | Vague claim: request clarification; do not reject purely for title, degree or years. |
| AI-assisted judgment | Distinguishes claim, inspection and actual test; honest about unfamiliarity. | Uncritical acceptance: ask for the intended verification. |
| Practical reasoning | Notes that input 6 produced the reported invalid result only, and that zero/negative or empty/non-integer inputs need checking. | Claims all invalid values were tested or invents an observed result. |
| Communication | A clear, respectful explanation of range and uncertainty; does not solve the full project for the learner. | Jargon or certainty that misleads; consider an accessible alternative. |
| Role and motivation | Role fit and ability to engage responsibly; relevant mentoring/review examples if available. | Unclear role or availability: clarify without assuming a disability or background implies inability. |

An authorised Quintuple reviewer records evidence against these areas and chooses **select for FQP**, **request clarification**, or **not select**, with a reason and candidate communication under final policy. No aggregate score or years threshold is approved. Incomplete evidence or an unavailable accommodation should trigger clarification/deferral, not an invented result. A strong application is not role qualification. Define reviewer authority, conflicts, support, retention and appeal/reapplication before launch.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Initial complete FDE FQP package draft for Founder review; not approved for live use. |
| v0.1 | 2026-11-23 | Recorded Founder approval of PR #412 authoring content; outstanding delivery and release gates remain separate. |
