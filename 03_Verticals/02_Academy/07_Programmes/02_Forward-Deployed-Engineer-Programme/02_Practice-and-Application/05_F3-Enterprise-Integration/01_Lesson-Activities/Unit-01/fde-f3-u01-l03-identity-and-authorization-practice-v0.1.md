---
title: "FDE F3 Practice — Separate Identity from Permission"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-m03-u01-l03-identity-and-authorization-v0.1]]"
  - "[[fde-f3-mock-integration-project-activity-v0.1]]"
  - "[[fde-industry-scenario-review-index-v0.1]]"
  - "[[fde-f3-lesson-practice-tutor-guidance-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/02_Practice-and-Application/05_F3-Enterprise-Integration/01_Lesson-Activities/Unit-01/fde-f3-u01-l03-identity-and-authorization-practice-v0.1.md"
tags: [academy, fde, f3, lesson-practice, locked]
---

# Separate Identity from Permission

**Founder-approved and locked.** Earlier draft references record the prior review state. Content approval does not authorise learner release or operational use. Formative companion to [[fde-m03-u01-l03-identity-and-authorization-v0.1]] after F3 teaching and tutor explanations. Carry forward the same fictional scenario and project from F1–F2. F1 and F2 practice are approved as authored; F3 practice is now approved as authored. Reuse notes and checks for the [[fde-f3-mock-integration-project-activity-v0.1|F3 project application]], not a separate project. This is not formal assessment, a score or a release gate; workload remains unvalidated.

**Safe working rule:** Use only supplied fictional data. No actual personal, patient, customer or employer data, credentials, live services, cloud resources, deployment or external calls. Coding-agent, repository and execution access require separate approval and safeguards. If unavailable, write a labelled design and predictions; do not claim unrun work as observed. Inspect agent suggestions and do not run unexplained commands.

**Objective:** Distinguish authentication, authorisation and a fictional role simulation for the read-only project.

### Step 1 — Identify actors and actions
List the fictional reviewer, another fictional role without read permission, the application and mock source. Propose a minimal permission table for reading the supplied records; no one receives a write permission from this exercise. Label these role names and permissions as design assumptions, not organisational facts.

### Step 2 — Separate the questions
Explain that authentication asks who or what is making a request, while authorisation asks whether that identified actor may perform a particular action on a resource. Knowing a case ID does not authenticate the caller or grant access. Describe an actual identity provider, policy and audit process as unknown, not established.

### Step 3 — Simulate the decision
Predict an allowed read for the designated fictional reviewer, a denial for the other role, and denial of a prohibited write even for the reviewer. In an approved isolated mock, roles may be supplied as test inputs to demonstrate branching; this is not authentication and a caller-supplied role is not trustworthy access control. Ask a coding agent to explain where decisions are checked and what the simulation cannot protect.

### Step 4 — Carry forward
Keep the table, permitted actions, denial behaviour and expected versus observed mock checks. Do not create credentials, connect an identity system or claim security compliance.

**Self-check:** Is access denied without returning restricted data in the simulation? Would the design still need trustworthy identity, server-side enforcement and review before a real deployment? Yes.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted F3 lesson-practice companion for Founder review. |
| v0.1 | 2026-11-23 | Updated the F2 practice approval reference; F3 remains draft. |
| v0.1 | 2026-11-23 | Recorded Founder approval of the F3 practice batch as authored; release and operational gates remain separate. |
