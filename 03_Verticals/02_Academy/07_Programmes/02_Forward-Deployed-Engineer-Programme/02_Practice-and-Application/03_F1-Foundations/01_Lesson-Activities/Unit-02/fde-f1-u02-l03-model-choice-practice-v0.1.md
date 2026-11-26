---
title: "FDE F1 Practice — Model Awareness: Decide Whether a Model Is Needed"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-m01-u02-l03-model-internals-and-selection-v0.1]]"
  - "[[fde-f1-foundation-project-activity-pilot-v0.1]]"
  - "[[fde-industry-scenario-review-index-v0.1]]"
  - "[[fde-f1-lesson-practice-tutor-guidance-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/02_Practice-and-Application/03_F1-Foundations/01_Lesson-Activities/Unit-02/fde-f1-u02-l03-model-choice-practice-v0.1.md"
tags: [academy, fde, f1, lesson-practice, locked]
---

# Model Awareness: Decide Whether a Model Is Needed

**Founder-approved and locked.** Earlier draft references describe the prior review state. Content approval is not learner release or operational approval. Formative companion to [[fde-m01-u02-l03-model-internals-and-selection-v0.1]]; study the F1 lessons and tutor explanations before practice. Use your chosen fictional pack from [[fde-industry-scenario-review-index-v0.1]]. This activity is not formal assessment, a score, a gate or learner-release approval. Reuse the same notes and fictional project for the approved [[fde-f1-foundation-project-activity-pilot-v0.1|F1 application]] rather than creating a second project. Duration and beginner workload are unvalidated.

**Safe working rule:** Use only supplied fictional material. No real personal or employer data, credentials, live services or external calls. Code execution, coding-agent use, repository creation and sharing depend on separately approved access and safeguards. Without access, produce a labelled design and predictions; do not represent unrun work as observed. Do not execute an unexplained agent command.

**Objective:** Explain why F1's deterministic record checks do not require a model, and prepare a cautious model-choice note for a possible later feature.

### Step 1 — Separate two tasks
For the selected scenario, describe F1's rule-based validation and a possible F2 task that helps a human find relevant supplied guidance. Explain why a model's plausible text is not proof of an answer and why a rule checking a required ID can be checked without a model.

### Step 2 — Explain the basics
In your own words, describe tokens as pieces of text processed by a model, a context window as a limit on what it can consider at once, and why output can vary. Explain that the model generates an output rather than independently verifying its truth; the surrounding application and human reviewer still matter.

### Step 3 — Compare options without invented numbers
Create a small comparison of three hypothetical options: no model, an approved-if-available model, and a deterministic mock. Compare suitability for validation and future guidance assistance, source support, cost/latency questions and privacy/processing-location questions. Mark provider, price, speed and actual availability as unknown unless independently verified. A mock can illustrate a flow, not real model quality.

### Step 4 — Test your reasoning
Ask a coding agent to challenge your comparison and identify an unsupported assumption. Check the critique against the scenario: for Technology, `T-102` has no supplied refund policy, so no model option makes that policy known. Keep a short decision note and two questions to investigate in F2. Do not send data to an external model or claim a model evaluation occurred.

**Self-check:** F1 validation can use explicit rules; F2 assistance needs source and uncertainty boundaries; a future provider choice requires verified suitability, rights, processing and cost, not just a model's fluent answer.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Initial F1 lesson-practice draft for Founder review. |
| v0.1 | 2026-11-23 | Recorded Founder approval of F1 practice content as authored; release gates remain separate. |
