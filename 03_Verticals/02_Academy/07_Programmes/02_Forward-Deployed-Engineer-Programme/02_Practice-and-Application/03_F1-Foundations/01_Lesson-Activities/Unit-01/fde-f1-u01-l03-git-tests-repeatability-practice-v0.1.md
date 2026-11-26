---
title: "FDE F1 Practice — Git, Tests and Repeatability: Make the Work Reviewable"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-m01-u01-l03-git-tests-and-repeatability-v0.1]]"
  - "[[fde-f1-foundation-project-activity-pilot-v0.1]]"
  - "[[fde-industry-scenario-review-index-v0.1]]"
  - "[[fde-f1-lesson-practice-tutor-guidance-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/02_Practice-and-Application/03_F1-Foundations/01_Lesson-Activities/Unit-01/fde-f1-u01-l03-git-tests-repeatability-practice-v0.1.md"
tags: [academy, fde, f1, lesson-practice, locked]
---

# Git, Tests and Repeatability: Make the Work Reviewable

**Founder-approved and locked.** Earlier draft references describe the prior review state. Content approval is not learner release or operational approval. Formative companion to [[fde-m01-u01-l03-git-tests-and-repeatability-v0.1]]; study the F1 lessons and tutor explanations before practice. Use your chosen fictional pack from [[fde-industry-scenario-review-index-v0.1]]. This activity is not formal assessment, a score, a gate or learner-release approval. Reuse the same notes and fictional project for the approved [[fde-f1-foundation-project-activity-pilot-v0.1|F1 application]] rather than creating a second project. Duration and beginner workload are unvalidated.

**Safe working rule:** Use only supplied fictional material. No real personal or employer data, credentials, live services or external calls. Code execution, coding-agent use, repository creation and sharing depend on separately approved access and safeguards. Without access, produce a labelled design and predictions; do not represent unrun work as observed. Do not execute an unexplained agent command.

**Objective:** Explain a reviewable change, create meaningful checks and describe how another person could repeat the work without exposing secrets.

### Step 1 — Plan a change
Choose one small improvement to your record flow, such as reporting a missing ID clearly. Write the intended change and the files it would affect. Explain what a Git commit records and why you would inspect a diff before accepting an agent's changes. A commit is a snapshot of tracked changes, not proof the application is safe.

### Step 2 — Design checks
Write expected results for a valid A, invalid D and an A copy with its description missing. Include both the input and expected behaviour; do not use a real record. Explain how a test could fail even if the program appears to work for A. Compare with the selected pack, not a different industry's contract.

### Step 3 — Inspect and record
Ask a coding agent to suggest the smallest change and explain the diff and proposed tests. With authorised access only, review changes, run approved checks and record actual command, outcome and failures; otherwise provide a proposed diff and label checks unrun. Never claim a commit, push or passing test happened unless it did. GitHub account, repository visibility and sharing are not yet approved assumptions.

### Step 4 — Make repeatability possible
Write a short README outline: purpose, fictional-data scope, prerequisites, setup and run instructions, checks and known limitations. Mark instructions unverified when not run. Identify one item that must never be committed, such as an API key, and review the proposed files for it before any authorised sharing.

**Self-check:** Tests distinguish expected from observed behaviour; a README identifies prerequisites and uncertainty; a clean-looking diff is not proof of security or a substitute for actual tests.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Initial F1 lesson-practice draft for Founder review. |
| v0.1 | 2026-11-23 | Recorded Founder approval of F1 practice content as authored; release gates remain separate. |
