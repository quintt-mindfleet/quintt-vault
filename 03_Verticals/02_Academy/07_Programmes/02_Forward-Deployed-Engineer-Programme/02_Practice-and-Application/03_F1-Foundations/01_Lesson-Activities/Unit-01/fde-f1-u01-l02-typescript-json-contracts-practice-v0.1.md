---
title: "FDE F1 Practice — TypeScript and JSON: Describe and Check the Boundary"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-m01-u01-l02-typescript-and-json-contracts-v0.1]]"
  - "[[fde-f1-foundation-project-activity-pilot-v0.1]]"
  - "[[fde-industry-scenario-review-index-v0.1]]"
  - "[[fde-f1-lesson-practice-tutor-guidance-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/02_Practice-and-Application/03_F1-Foundations/01_Lesson-Activities/Unit-01/fde-f1-u01-l02-typescript-json-contracts-practice-v0.1.md"
tags: [academy, fde, f1, lesson-practice, locked]
---

# TypeScript and JSON: Describe and Check the Boundary

**Founder-approved and locked.** Earlier draft references describe the prior review state. Content approval is not learner release or operational approval. Formative companion to [[fde-m01-u01-l02-typescript-and-json-contracts-v0.1]]; study the F1 lessons and tutor explanations before practice. Use your chosen fictional pack from [[fde-industry-scenario-review-index-v0.1]]. This activity is not formal assessment, a score, a gate or learner-release approval. Reuse the same notes and fictional project for the approved [[fde-f1-foundation-project-activity-pilot-v0.1|F1 application]] rather than creating a second project. Duration and beginner workload are unvalidated.

**Safe working rule:** Use only supplied fictional material. No real personal or employer data, credentials, live services or external calls. Code execution, coding-agent use, repository creation and sharing depend on separately approved access and safeguards. Without access, produce a labelled design and predictions; do not represent unrun work as observed. Do not execute an unexplained agent command.

**Objective:** Distinguish a JSON record, a TypeScript description of its expected shape and a runtime check on untrusted data.

### Step 1 — Describe the same record
Using A from your selected pack, write a small JSON example containing its four supplied fields and exact values. List your pack's category values and initial status. Do not add a real identity or infer an extra policy.

### Step 2 — Describe the contract
Sketch a TypeScript type or interface for the four fields, with the scenario's category alternatives and `open` status. Compare it with the JSON: which field is text, and which values are restricted? Explain that a type describes expectations during development; data received at runtime still needs checking.

### Step 3 — Challenge the boundary
Predict the result for A, D's empty ID, and a copy of A with a category outside your pack's list. Ask a coding agent to suggest a runtime guard or parser and explain how it checks missing fields, non-empty text and allowed values. Inspect whether it validates every rule rather than merely casting the input. If authorised to execute TypeScript, run and record actual checks; otherwise keep a labelled sketch and predictions. A learner may use a different language in the main project; this companion does not require a second application.

### Step 4 — Carry forward
Add the field contract and your explanation of compile-time versus runtime checking to the project decision note. If the TypeScript sketch is not used in the project, label it as a learning example.

**Self-check:** A meets the pack rules, D fails its ID rule and the altered category is invalid. A TypeScript assertion on its own cannot make outside JSON valid. Compare with the actual pack rather than assuming Technology's categories apply everywhere.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Initial F1 lesson-practice draft for Founder review. |
| v0.1 | 2026-11-23 | Recorded Founder approval of F1 practice content as authored; release gates remain separate. |
