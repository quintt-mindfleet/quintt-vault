---
title: "Academy Level 2 — AG Professional Review case and evidence boundary"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-ag-professional-review-case-and-evidence-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-assessment-and-certification-architecture-v1.2]]", "[[ag-ai-conducted-professional-review-content-v0.1]]", "[[academy-l2-ag-formal-evidence-and-human-decision-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-07_Assessment-Faculty-and-Certification/academy-l2-ag-professional-review-case-and-evidence-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# AG Professional Review case and evidence boundary

> **Founder-approved at stated scope (D-487).** Source-derived logical handoffs only; no implementation, live assessment or release is authorised.

## Why this boundary is needed

[[academy-assessment-and-certification-architecture-v1.2|Assessment Foundation]] §5 specifies asynchronous AI-conducted review and independent assigned human assessment. The approved [[ag-ai-conducted-professional-review-content-v0.1|AG review content]] specifies the case, changed fact, neutral questions and underlying evidence. [[academy-l2-ag-formal-evidence-and-human-decision-v1.0|AG formal assessment architecture]] identifies both components and six dimensions but does not map the reviewer’s access, changed-fact and evidence-to-human boundaries. This draft develops those handoffs, not a question bank, model or operational process.

## Logical flow

| Step | Responsible boundary and result | Constraint |
|---|---|---|
| Establish review conditions | CMP-15 relates the submitted project, approved College Support Queue case/version, applicable standard and disclosed review/recording, accessibility and challenge arrangements. | Do not count the interaction as formal evidence if required conditions are missing. Review content is approved as authored, not validated for live use; private Tutor chat is not automatically included. |
| Access relevant material | CMP-03 checks the actual AI actor, purpose and each resource; CMP-15 supplies only the authorised project and case material available through an approved future process. | Do not assume access to a project merely because it was submitted; missing or uncertain material requires honest clarification or a stop and human handling. No recipient inherits permission from the handoff. |
| Ask about the case | The AI uses approved question areas, asks one clear question at a time, allows an answer and neutrally clarifies without providing reasoning. | Distinguish actual case facts, learner proposals and uncertainty. The learner may question a false premise, explain uncertainty or revise an answer. No invented case facts, protected answers, human approval or unlimited repetitive probing. |
| Introduce the approved changed fact | The case proposes automatically messaging students based on the suggested order. CMP-15 keeps the fact and response associated with the authorised case/version and review evidence. | The proposal is not an approved or implemented action; no recipient, message content, data transfer, harm or legal breach is established. Other variants and practical validation need separate approval. |
| Preserve evidence and human review | CMP-15 associates full questions and responses, relevant corrections, interruptions and known limitations with case and standard versions. An optional AI brief may cite evidence and identify uncertainty; the assigned approved human reviews the project and relevant underlying conversation. | Brief separates learner statements from AI interpretation and is not a verdict or replacement record. Retention, secure access and lawful processing remain open; sponsor access to raw answers is not default. |
| Unfair or unavailable interaction | An authorised human considers misleading questions, truncated answers, accessibility issues and missing evidence and arranges fair handling under approved rules. | No automatic failure, invented successful recording or guaranteed follow-up mechanism; recording, capacity, notice and route need separate approval. Required permission or trace failure blocks affected protected work absent an approved alternative. |

## Candidate checks

Not executed: unavailable project; proposed message falsely described as deployed; false premise challenged; neutral follow-up without coaching; brief misquotes learner; assigned assessor verifies underlying evidence; interruption without failure; protected material and sponsor isolation. Reconcile any material conflict with locked foundations through controlled review; no assessment or provider use is authorised.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived Level 2 boundary for Founder review; candidate checks remain unexecuted. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-487); open decisions and unexecuted checks remain. |
