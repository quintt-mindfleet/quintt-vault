---
title: "AG M5 L02 — Designing and Selecting Controls"
type: vertical-kb
status: locked
version: v1.0
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[ag-m05-module-overview-v1.0]]"
  - "[[ag-m05-l02-internal-guidance-v1.0]]"
  - "[[ag-graduate-capability-map-v1.0]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/01_Modules/Module-05-Governance-Architecture-and-Controls/lessons/ag-m05-l02-designing-and-selecting-controls-v1.0.md"
tags: [academy, ai-governance, governance-architecture, lesson, locked]
---

# AG M5 L02 — Designing and Selecting Controls

**Working identity:** `ag-m05-l02` · **Order:** 2 of 4 · **Master language:** English · **Capabilities:** GC6, GC2, GC4 · **Duration:** to be tested.

> **Internal delivery note:** The numbered steps are the complete proposed written learner lesson. Founder-approved written lesson; approval does not authorise learner release, tutor script or audio. Guidance is separate in [[ag-m05-l02-internal-guidance-v1.0]]; file separation does not enforce access. Step labels are not a database specification.

## Step 01 — The approval that nobody checks

Harbour Dairy proposes that a dispatcher review each route before it is sent. A document describes this review, but it does not say what the dispatcher should check, how they can change the route or whether they have enough time. Is “human review” a reliable control simply because it is written down?

Pause: what would need to happen for the review to reduce a specific risk?

## Step 02 — What you will learn

You will connect a risk to a control objective, design a specific measure and distinguish preventive, detective and corrective controls. You will examine limitations, ownership and evidence rather than treating controls as a list of assurances.

## Step 03 — From risk to objective to control

A **risk** describes what might happen and its consequence. A **control objective** describes the outcome a safeguard should achieve. A **control** is the specific measure intended to help achieve that objective.

Example: an outdated delivery address may lead to a missed delivery. An objective could be to identify and resolve uncertain addresses before the dispatcher finalises a route. A proposed control could require the dispatcher to hold a flagged delivery and refer it to a designated address-verification role. This does not guarantee all stale addresses will be flagged.

A strong control description says the action, trigger, actor or system, information used, timing, expected result, exception route and evidence. “Be careful” is a good intention but not a complete control.

## Step 04 — Three useful control functions

**Preventive** controls aim to stop or reduce the chance of an unwanted event, such as restricting who can change a delivery address. **Detective** controls aim to reveal an issue, such as identifying conflicting address records. **Corrective** controls aim to resolve or recover from a problem, such as a verified correction and a process for notifying affected drivers.

These are functions, not guarantees. A single measure may have more than one function. A warning can detect a possible conflict but cannot by itself confirm which address is correct; a correction can fix the record but may not reach a route already sent to a driver. Design across the sequence, not only at the model output.

## Step 05 — Select controls proportionately

Consider possible impact, likelihood, uncertainty, affected people and the effort and side effects of the proposed measure. An extra approval may reduce unauthorised changes but also delay urgent deliveries. A team should make that trade-off explicit, not assume that more approvals always mean better governance.

Controls can be organisational, human or technical, and commonly work together. Human review needs clear authority, usable information and realistic time. Access restrictions need an approved access policy and practical enforcement. A control should have an owner who can maintain it and a route for reporting failure. Ownership and design are proposals until actually authorised.

## Step 06 — Test the design before claiming protection

Ask: Does the control address the stated cause? Who performs it? What happens when the person or system is unavailable? What information supports the decision? How might the control fail or create a new problem?

Imagine a warning that marks every address as uncertain. Dispatchers may ignore it because almost all warnings are unhelpful. Alternatively, the warning might never appear even when information is wrong. Evidence of warnings displayed is not evidence that an address was checked or corrected. Examine the whole chain, including overrides and exceptions.

## Step 07 — Worked example: a control record

For the fictional address risk, a proposed record might say:

| Field | Proposed design; not an implemented fact |
|---|---|
| Risk and objective | An outdated address may cause a missed delivery; identify and resolve uncertain addresses before release. |
| Trigger and action | When conflicting addresses are identified, the dispatcher holds the affected delivery and requests verification. |
| Responsible roles | Dispatcher acts; a designated verification role investigates. Both assignments need confirmation. |
| Evidence | Record the conflict, decision and resolution without unnecessary personal details. |
| Failure and fallback | If the verifier is unavailable, an authorised backup decides whether to delay or use an alternative process. |

The record says what the team proposes. It does not show that conflicts are always detected, that a backup exists or that the measure is effective.

## Step 08 — Practice: design a control

For the fictional college tool that suggests a review order, suppose staff could miss an urgent request if the data is incomplete. Propose one preventive, one detective and one corrective measure. For one measure, specify trigger, actor, action, evidence, failure mode and fallback. Identify a potential delay or burden.

Label assumptions; do not include real student details. This is formative practice, not an assessment or evidence of deployment.

## Step 09 — Check your reasoning

1. What is the difference between a risk, objective and control?
2. Why is “human in the loop” insufficient as a control description?
3. Can a warning alone prove that an error was corrected?
4. How can a control reduce one risk while introducing another?

No score or automatic gate is defined. Compare your reasoning with the worked record.

## Step 10 — Carry forward

Controls are specific measures connected to risks and decisions. Their effectiveness must be examined in operation. Next we connect controls to evidence, assurance and change.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Initial written English lesson draft for Founder review. |
| v1.0 | 2026-11-23 | Founder approved Module 5; locked this document. Learner release and outstanding review remain separate. |
