---
title: "FDE F2 Practice — Validate Structured Outputs and Claims"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-m02-u01-l03-structured-outputs-and-rationale-v0.1]]"
  - "[[fde-f2-guidance-feature-project-activity-v0.1]]"
  - "[[fde-industry-scenario-review-index-v0.1]]"
  - "[[fde-f2-lesson-practice-tutor-guidance-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/02_Practice-and-Application/04_F2-Applied-AI/01_Lesson-Activities/Unit-01/fde-f2-u01-l03-structured-outputs-practice-v0.1.md"
tags: [academy, fde, f2, lesson-practice, locked]
---

# Validate Structured Outputs and Claims

**Founder-approved and locked.** Earlier draft references record the prior review state. Content approval does not authorise learner release or operational use. Formative companion to [[fde-m02-u01-l03-structured-outputs-and-rationale-v0.1]] after F2 teaching and tutor explanations. Use the same fictional scenario and project from F1; see [[fde-industry-scenario-review-index-v0.1]] and the [[fde-f2-guidance-feature-project-activity-v0.1|F2 project application]]. Reuse notes and checks rather than starting another project. This is not assessment, a score or a release gate; workload remains unvalidated.

**Safe working rule:** Use only the pack's fictional records and guidance. No actual personal, patient, employer or customer data, credentials, live tools or external calls. Any coding agent, provider, repository or execution requires separately approved access and safeguards. In their absence, write a labelled design and predictions, not claimed observations. Do not run unexplained commands or claim simulated model behaviour as actual model performance.

**Objective:** Design an output contract and distinguish structure validation from evidence-supported meaning.

### Step 1 — Design an envelope
Propose a JSON-like output with `case_id`, `status` (`supported` or `insufficient_evidence`), `suggestion`, and `sources` (source IDs and versions). Define required types and what an empty source list means. This is a proposed learning contract, not an approved product schema.

### Step 2 — Inspect two examples
Write a supported output grounded in one of your pack's passages and an uncertainty output for E. Then write a deliberately invalid copy, such as missing `status` or a made-up source ID. Predict which shape or reference checks should reject it.

### Step 3 — Inspect meaning separately
Construct a well-formed answer that cites a real source but overstates it. In Technology, claiming `TECH-G02` proves export access is granted is unsupported even though the ID exists. Explain why checking JSON and source membership cannot prove a passage entails the claim. A short rationale is a review aid, not proof of hidden reasoning.

### Step 4 — Design safe failure
Ask a coding agent for a mock validator and tests for the invalid shape, unknown ID and unsupported claim. Inspect what code can check and what needs human judgment. Propose rejection or an uncertainty response without executing an external action; log only fictional information. Record actual observations only if run under approved conditions.

**Self-check:** Syntax, identifier existence and claim support are three distinct checks. An uncertainty response may cite the pack's uncertainty guidance but may not invent the missing answer.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted F2 lesson-practice companion for Founder review. |
| v0.1 | 2026-11-23 | Recorded Founder approval of the F2 practice batch as authored; release and operational gates remain separate. |
