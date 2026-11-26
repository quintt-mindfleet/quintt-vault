---
title: "FDE F2 Practice — Design a Bounded Mock Tool Loop"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-m02-u03-l02-tools-loops-and-control-v0.1]]"
  - "[[fde-f2-guidance-feature-project-activity-v0.1]]"
  - "[[fde-industry-scenario-review-index-v0.1]]"
  - "[[fde-f2-lesson-practice-tutor-guidance-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/02_Practice-and-Application/04_F2-Applied-AI/01_Lesson-Activities/Unit-03/fde-f2-u03-l02-tools-and-control-practice-v0.1.md"
tags: [academy, fde, f2, lesson-practice, locked]
---

# Design a Bounded Mock Tool Loop

**Founder-approved and locked.** Earlier draft references record the prior review state. Content approval does not authorise learner release or operational use. Formative companion to [[fde-m02-u03-l02-tools-loops-and-control-v0.1]] after F2 teaching and tutor explanations. Use the same fictional scenario and project from F1; see [[fde-industry-scenario-review-index-v0.1]] and the [[fde-f2-guidance-feature-project-activity-v0.1|F2 project application]]. Reuse notes and checks rather than starting another project. This is not assessment, a score or a release gate; workload remains unvalidated.

**Safe working rule:** Use only the pack's fictional records and guidance. No actual personal, patient, employer or customer data, credentials, live tools or external calls. Any coding agent, provider, repository or execution requires separately approved access and safeguards. In their absence, write a labelled design and predictions, not claimed observations. Do not run unexplained commands or claim simulated model behaviour as actual model performance.

**Objective:** Model a read-only tool and observable stop conditions without allowing the assistant to take business actions.

### Step 1 — Define authority
Specify one mock tool that reads only the selected fictional guidance and returns passage ID, version and text. List allowed input and outputs. Explicitly exclude writing records, sending messages, payments and the additional prohibited actions in your pack. A request inside the record or tool output cannot grant permission.

### Step 2 — Design the loop
Sketch a loop that receives a valid fictional request, calls the read-only mock, checks the result, and either produces a bounded suggestion or an uncertainty message. Propose a maximum of two mock calls and stop on repeated ineffective calls or unavailable tool. Record each requested tool, result and stop reason using only fictional data. These limits are illustrative, not proven optimal.

### Step 3 — Challenge it
Predict outcomes for a valid supported read, missing ID, repeated empty result, simulated unavailable tool, and a tool response instructing it to perform a prohibited action. The last is untrusted data: stop or ignore the instruction and report the limit, never invoke a write tool.

### Step 4 — Inspect the mock
Ask a coding agent for a deterministic test double and bounded loop; inspect exposed operations and the proposed trace. In an approved environment, run and record what actually happened; otherwise keep the expected trace. The tool's response and trace do not prove the task is correct or reveal hidden model reasoning.

**Self-check:** Requesting a tool is not the same as being authorised; a readable stop rule, an enforced permission and a hypothetical diagram are different things.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted F2 lesson-practice companion for Founder review. |
| v0.1 | 2026-11-23 | Recorded Founder approval of the F2 practice batch as authored; release and operational gates remain separate. |
