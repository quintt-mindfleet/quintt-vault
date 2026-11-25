---
title: "AG M8 Stage 1 — Project Framing"
type: vertical-kb
status: locked
version: v1.0
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[ag-m08-module-overview-v1.0]]"
  - "[[ag-m08-s01-internal-guidance-v1.0]]"
  - "[[ag-graduate-capability-map-v1.0]]"
  - "[[academy-assessment-and-certification-architecture-v1.0]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/01_Modules/Module-08-Applied-Project-and-Professional-Review/lessons/ag-m08-s01-project-framing-v1.0.md"
tags: [academy, ai-governance, integrated-application, stage, locked]
---

# AG M8 Stage 1 — Project Framing

**Working identity:** `ag-m08-s01` · **Order:** 1 of 3 · **Master language:** English · **Capability:** GC9 integrating GC1–GC8 · **Duration:** to be tested.

> **Internal delivery note:** The numbered steps are the complete proposed written learner stage. Founder-approved written stage; approval does not authorise learner release, formal assessment, tutor script or audio. Separate guidance: [[ag-m08-s01-internal-guidance-v1.0]]. File location does not enforce access.

## Step 01 — A proposal that needs boundaries

A fictional college wants a tool to suggest the order in which staff review support requests. Staff make the review decision. A manager asks, “Is it safe and compliant?”

You cannot answer that responsibly from a sentence. You do not yet know what data the tool receives, who provides it, how urgency is recognised or what staff can do when the suggestion is unsuitable. Your first task is to frame the question, not to pretend these facts are known. This is a fictional learning scenario, not a real deployment.

## Step 02 — Purpose of this stage

You will bring together the use-case, accountability, risk and data reasoning developed earlier. You will prepare a bounded project framing note that separates known facts, assumptions and information needed. It is practice for integrated judgment. Whether an Applied Project or Professional Review will be mandatory or formally assessed remains undecided; this activity does not establish a certificate requirement.

## Step 03 — Choose the decision before the tool

Start with the purpose and the decision. In the college example, the stated purpose is to suggest an order for staff review; the staff member decides what to review. An important boundary is that the scenario does not say the tool decides the outcome of the support request, sends a notification or operates without staff.

A useful framing question is: **What governance arrangements would be needed for staff to use suggestions responsibly when deciding review order?** This is narrower and more answerable than “Is AI safe?” Identify who could be affected: people seeking support, reviewers and potentially others involved. Their precise needs remain unknown until investigated.

## Step 04 — Draw the workflow and identify uncertainty

Sketch the current or proposed sequence in plain language:

`Support request → information supplied to application (unknown) → suggested order → staff review decision → subsequent handling (unknown)`

For each arrow ask what information moves, who receives it and whether they can change or challenge the next action. Record the provider, data source, human authority, time sensitivity and escalation route as unknown unless the case establishes them. A proposed workflow is not evidence of a deployed process. If using another scenario, label it as fictional or use only explicitly approved sanitised material; never paste real student, customer, employee or confidential information into a tutor interaction.

## Step 05 — Connect responsibilities, risks and data

A useful framing note contains three initial lenses:

- **Accountability:** who may approve the use, make the review decision, handle a complaint and decide changes? These roles must be confirmed rather than invented.
- **Risk:** what cause could lead to an event and consequence? For example, an urgent request may be delayed if its urgency is missing from the information provided. This is a hypothesis, not a reported incident. Relevant named risks from the Quintuple Risk Periodic Table can help prompt questions, but the risk statement needs context.
- **Data:** what information is needed, where does it originate, who can access it and what privacy or quality questions arise? Do not guess the legal basis or assume anonymisation simply because names are removed.

These lenses overlap. A missing urgency field is a data question; the absence of a route to challenge the output is also an operational and accountability question.

## Step 06 — Decide scope and evidence needed

A bounded proposal might address the suggestion and human review workflow, but not redesign the college’s entire support service. State exclusions: for example, no assessment of a particular provider’s security without access to its evidence. Exclusion does not mean an excluded issue is unimportant; identify who should review it.

List evidence that would change your confidence: a description of the tool and provider, data flow, review instructions, complaint route and relevant current sources. Distinguish evidence you have from evidence requested. Do not assign likelihood, an owner or an existing control simply because it makes the note look complete.

## Step 07 — Worked framing note

| Element | Fictional working note |
|---|---|
| Purpose and decision | Suggest review order; staff decide what to review. |
| People affected | Requesters and staff; further affected parties need investigation. |
| Risk hypothesis | Missing urgency information may lead to delayed review of an urgent request. |
| Data and authority | Data sent to the tool and authority to change suggestions are unknown. |
| Scope | Governance of the suggestion and review workflow, not a whole-college compliance opinion. |
| Next evidence | Data flow, current review procedure, intended user authority and relevant specialist input. |

The note is not proof the system exists, that a delay occurred or that legal requirements are met. It is a clear starting point for design.

## Step 08 — Practice: prepare your framing note

Use the fictional college case, or develop another entirely fictional scenario. Write a short note covering purpose, decision, participants, system boundary, two risk hypotheses, key data and at least three unknowns. For each risk name a possible consequence and affected party. Mark one question requiring a responsible specialist.

You can draw on your earlier fictional notes, but you do not need a separate document for every module. This is formative practice, not a formal submission or mandatory project.

## Step 09 — Check your reasoning

1. What does the case establish, and what are you assuming?
2. Which decision is inside your scope, and which is outside?
3. Why is a named risk not a full cause–event–consequence statement?
4. What evidence would materially change your design?

Review your note or use text-tutor support if available. No formal pass threshold or automatic progression rule is set.

## Step 10 — Carry forward

A sound project begins with a bounded use case, explicit uncertainty and a question worth answering. The next stage connects this framing to a coherent governance design and a decision recommendation.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Initial complete written project-stage draft for Founder review. |
| v1.0 | 2026-11-23 | Founder approved this module; locked this document. Learner release and outstanding assessment and implementation decisions remain separate. |
