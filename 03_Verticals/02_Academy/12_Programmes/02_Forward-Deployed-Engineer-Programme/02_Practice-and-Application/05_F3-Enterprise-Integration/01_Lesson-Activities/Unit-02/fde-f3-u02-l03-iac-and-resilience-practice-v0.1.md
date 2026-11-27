---
title: "FDE F3 Practice — Review Change and Recovery Plans"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-m03-u02-l03-infrastructure-as-code-and-resilience-v0.1]]"
  - "[[fde-f3-mock-integration-project-activity-v0.1]]"
  - "[[fde-industry-scenario-review-index-v0.1]]"
  - "[[fde-f3-lesson-practice-tutor-guidance-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/12_Programmes/02_Forward-Deployed-Engineer-Programme/02_Practice-and-Application/05_F3-Enterprise-Integration/01_Lesson-Activities/Unit-02/fde-f3-u02-l03-iac-and-resilience-practice-v0.1.md"
tags: [academy, fde, f3, lesson-practice, locked]
---

# Review Change and Recovery Plans

**Founder-approved and locked.** Earlier draft references record the prior review state. Content approval does not authorise learner release or operational use. Formative companion to [[fde-m03-u02-l03-infrastructure-as-code-and-resilience-v0.1]] after F3 teaching and tutor explanations. Carry forward the same fictional scenario and project from F1–F2. F1 and F2 practice are approved as authored; F3 practice is now approved as authored. Reuse notes and checks for the [[fde-f3-mock-integration-project-activity-v0.1|F3 project application]], not a separate project. This is not formal assessment, a score or a release gate; workload remains unvalidated.

**Safe working rule:** Use only supplied fictional data. No actual personal, patient, customer or employer data, credentials, live services, cloud resources, deployment or external calls. Coding-agent, repository and execution access require separate approval and safeguards. If unavailable, write a labelled design and predictions; do not claim unrun work as observed. Inspect agent suggestions and do not run unexplained commands.

**Objective:** Review a hypothetical infrastructure change and design a paper recovery exercise without applying or restoring anything.

### Step 1 — Review a proposed plan
A fictional change plan says: `update application configuration; remove the only data store; create a replacement store`. The scenario does not establish a real data store. Identify the possible data-loss and availability risks, what is unknown about preservation, and why a reviewed plan is not permission to apply it.

### Step 2 — Explain recovery targets
For a labelled teaching example only, propose an RPO of 24 hours and an RTO of 4 hours. Explain that RPO concerns acceptable data loss measured in time and RTO concerns time to restore service. These values are illustrative assumptions, not scenario requirements or achieved results.

### Step 3 — Design a paper drill
List the fictional data, responsible human, isolated test target, restore steps, verification of completeness and stop/escalation conditions. A backup notification alone is not proof that restore works. Do not run a restore or claim a successful drill.

### Step 4 — Check and carry forward
Ask a coding agent to explain the plan and identify risky or missing steps. Inspect its explanation and record decisions and unanswered questions for F4 evaluation. No IaC plan or apply command, cloud resource, backup or real data is authorised by this activity.

**Self-check:** Can you explain the difference between a proposed recovery target and an observed result? Would safe recovery require an approved, actually executed and verified test? Yes.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted F3 lesson-practice companion for Founder review. |
| v0.1 | 2026-11-23 | Updated the F2 practice approval reference; F3 remains draft. |
| v0.1 | 2026-11-23 | Recorded Founder approval of the F3 practice batch as authored; release and operational gates remain separate. |
