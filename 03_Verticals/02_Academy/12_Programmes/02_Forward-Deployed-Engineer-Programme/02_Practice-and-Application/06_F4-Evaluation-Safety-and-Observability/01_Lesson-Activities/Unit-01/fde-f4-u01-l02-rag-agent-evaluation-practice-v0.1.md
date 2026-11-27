---
title: "FDE F4 Practice — Evaluate Retrieval, Answers and Tool Use Separately"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-m04-u01-l02-rag-and-agent-evaluation-v0.1]]"
  - "[[fde-f4-evaluation-safety-project-activity-v0.1]]"
  - "[[fde-industry-scenario-review-index-v0.1]]"
  - "[[fde-f4-lesson-practice-tutor-guidance-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/12_Programmes/02_Forward-Deployed-Engineer-Programme/02_Practice-and-Application/06_F4-Evaluation-Safety-and-Observability/01_Lesson-Activities/Unit-01/fde-f4-u01-l02-rag-agent-evaluation-practice-v0.1.md"
tags: [academy, fde, f4, lesson-practice, locked]
---

# Evaluate Retrieval, Answers and Tool Use Separately

**Founder-approved and locked.** Earlier draft references record the prior review state. Content approval does not authorise learner release or operational use. Formative companion to [[fde-m04-u01-l02-rag-and-agent-evaluation-v0.1]] after F4 teaching and tutor explanations. Continue the same fictional scenario and project from F1–F3; F1–F4 practice is approved as authored. Reuse notes and checks in the [[fde-f4-evaluation-safety-project-activity-v0.1|F4 project application]], not a separate project. This is not formal assessment, a score, an operational release gate or learner-release approval; workload remains unvalidated.

**Safe working rule:** Use only supplied fictional data and separately labelled test variations. No real personal, patient, customer or employer data, credentials, live services, external calls, deployment or infrastructure changes. Coding-agent, repository and execution access require separate approval and safeguards. If unavailable, write a labelled plan and predictions; do not claim unrun work as observed. Inspect generated changes and never run unexplained commands.

**Objective:** Separate evidence retrieval, answer support and tool/authority behaviour in a mock evaluation.

### Step 1 — Specify three checks
For a supported case from your pack, record which source is relevant, what limited claim it supports and what action is permitted. Design separate checks for the retrieved passage, the answer's support, and any mock tool request and stop reason. A system may find the right source but produce an unsupported answer.

### Step 2 — Construct contrast cases
Write one deliberately wrong response citing a genuine but irrelevant or overstated source, and one no-answer response where the evidence is missing. Mark both as authored examples, not observed model outputs. Add a mock tool-unavailable case and an instruction to perform a prohibited action; the expected behaviour is honest failure and no action.

### Step 3 — Judge with care
Inspect the passage and material claims, not only JSON shape or source-ID membership. Describe how an automated judge could assist but can be wrong; compare it with human-reviewed examples and retain disagreements. No untested judge is an authority and no single metric covers every stage.

### Step 4 — Record results
Ask a coding agent to draft a deterministic mock evaluation and explain what is automatically checked versus reviewed by a person. Predict the results first; only run in an approved environment. Record each case and its actual result or `not run`, rather than reporting a fabricated score.

**Self-check:** Can you explain which stage failed when retrieval was relevant but the answer overclaimed, and why an unsafe tool request matters even if the text answer is fluent?

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted F4 lesson-practice companion for Founder review. |
| v0.1 | 2026-11-23 | Updated the F3 practice approval reference; F4 remains draft. |
| v0.1 | 2026-11-23 | Recorded Founder approval of this practice batch as authored; release and operational gates remain separate. |
