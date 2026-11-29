---
title: "Academy Level 2 — FDE evaluation evidence and value handoff"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-fde-evaluation-evidence-and-value-handoff-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-learning-experience-architecture-v1.2]]", "[[fde-f4-evaluation-safety-project-activity-v0.1]]", "[[fde-f5-value-and-handover-project-activity-v0.1]]", "[[academy-l2-fde-progressive-project-and-practice-boundary-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-05_Content-and-Delivery/academy-l2-fde-evaluation-evidence-and-value-handoff-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# FDE evaluation evidence and value handoff

> **Founder-approved at stated scope (D-487).** Source-derived logical handoffs only; no implementation, live assessment or release is authorised.

## Why this boundary is needed

[[academy-learning-experience-architecture-v1.2|Learning Foundation]] §§8–9 distinguishes formative work, evidence and competence. The approved [[fde-f4-evaluation-safety-project-activity-v0.1|F4 application]] produces fictional evaluation and diagnostic work, and [[fde-f5-value-and-handover-project-activity-v0.1|F5 application]] reuses it in a value and handover story. [[academy-l2-fde-progressive-project-and-practice-boundary-v1.0|Progressive practice architecture]] names F4 and F5 but does not connect evidence status, mock observability and the later value claim. This draft assigns the learning handoff without making practice an Academy release gate or assessment rubric.

## Cross-stage logical boundaries

| Transition | Responsibility and result | Constraint |
|---|---|---|
| Establish evaluation context | SYS-05 relates the approved selected scenario and F1–F3 artefacts or labelled plans to F4 practice; SYS-06 may guide interpretation without claiming a run occurred. | Learner distinguishes built, simulated, proposed and unknown; no safe execution, real monitoring or live service follows from content approval. |
| Create evaluation evidence | The activity relates fictional input, expected outcome, relevant source/version, actual observed result where separately authorised, and limitations. | Unsupported source, invalid record, simulated denied read, dependency failure and fictional injection are distinct cases. A source identifier is not proof of substantive support; a small mock set does not prove real-model performance or real authentication. |
| Explain signals and incidents | Use only permitted synthetic, minimal diagnostic examples and distinguish observation, assumption, possible cause and proposed human handoff. | A fictional log is not deployed Academy observability; do not expose secrets, record descriptions, source content or real learner information in the exercise. A hypothetical hold is not an approved operational release decision. |
| Carry into value and handover | SYS-05 makes the applicable F4 artefacts or labelled plans available in the same learner context for F5; learner links proposed value, assumptions, costs and next decision to the actual evidence. | A prediction or mock is not measured customer benefit, compliance, market demand or production readiness. Distinguish proposed metrics and unknown baselines; do not invent interviews, sales or a contract. |
| Formal evidence boundary | SYS-07 accepts only separately disclosed and authorised formal evidence under the relevant programme rules; CMP-03 checks actor, assignment and resource. | Formative output is not automatically graded or certified. An actual-run/test record required for certification is a separate condition; planned F4 cases or a mock assertion do not establish that a run occurred. |

## Candidate checks

Not executed: predicted versus observed result; invented citation versus actual passage; no real sensitive data in synthetic signals; unrun check carried into F5 without promotion to pass; hypothetical saving not reported as measured; approved assessor cannot infer certification from an exercise. Exact artefact persistence, safe execution, assessment standards, human review and release remain open.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived Level 2 boundary for Founder review; candidate checks remain unexecuted. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-487); open decisions and unexecuted checks remain. |
