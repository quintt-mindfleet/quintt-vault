---
title: "Academy Level 2 — AG assessment assistance and integrity boundary"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-ag-assessment-assistance-and-integrity-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-assessment-and-certification-architecture-v1.2]]", "[[ag-assessment-complete-content-proposal-v0.1]]", "[[academy-l2-ag-formal-evidence-and-human-decision-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-07_Assessment-Faculty-and-Certification/academy-l2-ag-assessment-assistance-and-integrity-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# AG assessment assistance and integrity boundary

> **Founder-approved at stated scope (D-487).** Source-derived logical handoffs only; no implementation, live assessment or release is authorised.

## Why this boundary is needed

[[academy-assessment-and-certification-architecture-v1.2|Assessment Foundation]] §§5 and 8 requires programme-governed assistance, disclosure and fair integrity handling. [[ag-assessment-complete-content-proposal-v0.1|Approved AG standard]] §3 distinguishes preparation assistance from formal-review assistance and prescribes a short disclosure and fair human handling. [[academy-l2-ag-formal-evidence-and-human-decision-v1.0|AG formal evidence architecture]] connects the project and review but refers to assistance rules without carrying their different permissions across the teaching-to-assessment handoff. This draft specifies that boundary; it does not change the approved content or create a surveillance mechanism.

## Logical handoffs

| Stage | Responsibility and outcome | Boundary |
|---|---|---|
| Before project work | SYS-07 associates the actual AG standard and permitted assistance with the relevant case/version; SYS-05 makes the rules available to the learner before formal evidence counts. | Disclose privacy, accommodation, challenge and other required conditions; no undisclosed evidence rule. Access to teaching or a role is not formal-assessment authority. |
| Project preparation | SYS-06 may provide separately authorised formative explanations, questions, alternatives and feedback. Learner may use external AI or human help for explanation and feedback under the approved content rules. | Learner owns the accuracy and reasoning; no undisclosed authorship or impersonation. Do not enter personal, confidential or restricted information into tools. External-tool legal/privacy and suitability review remains a release gate, not permission to call one. |
| Submit and acknowledge | CMP-15 receives the project with a short acknowledgement of the kind of assistance and whether external tools or another person contributed; it supplies relevant evidence to the assigned human. | The acknowledgement is not a request for a private Tutor transcript and does not prove unaided authorship. The learner must be able to explain and revise their work. Protected evidence is independently authorised and not sent to a sponsor by default. |
| Formal review | CMP-15/13 apply the disclosed review conditions: the learner may consult the submitted project and provided case; the AI reviewer may clarify without coaching. | A separate Tutor, other AI or another person may not supply answers during the review except an expressly approved accommodation. Preparation rules cannot be silently carried forward into the review; no attempt to monitor or record unrelated communications is authorised. |
| Concern or interruption | Refer specific suspected misuse evidence to an authorised human and let the learner respond; distinguish an AI error, ambiguity, interruption or approved accommodation from learner misconduct. | Suspicion or model output alone is not a result or penalty. Investigation procedures and sanctions remain open; preserve relevant evidence and uncertainty and use proportionate fair handling. |

## Dependencies and candidate checks

SYS-01 independently checks actor, assignment and resource; SYS-09 traces minimised decisions; SYS-08 routes appropriate support. Not executed: permitted preparation versus prohibited review assistance; approved accommodation; acknowledgement without chat disclosure; concern without automatic penalty; ambiguous question and interruption; sponsor and cross-account denial. Formal assessment, human capacity, privacy/legal review, provider suitability and release remain separate.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived Level 2 boundary for Founder review; candidate checks remain unexecuted. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-487); open decisions and unexecuted checks remain. |
