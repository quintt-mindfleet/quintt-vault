---
title: "AG M8 Stage 2 — Integrated Governance Design"
type: vertical-kb
status: locked
version: v1.0
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[ag-m08-module-overview-v1.0]]"
  - "[[ag-m08-s02-internal-guidance-v1.0]]"
  - "[[ag-graduate-capability-map-v1.0]]"
  - "[[academy-assessment-and-certification-architecture-v1.2]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/12_Programmes/01_AI-Governance-Programme/01_Modules/Module-08-Applied-Project-and-Professional-Review/lessons/ag-m08-s02-integrated-governance-design-v1.0.md"
tags: [academy, ai-governance, integrated-application, stage, locked]
---

# AG M8 Stage 2 — Integrated Governance Design

**Working identity:** `ag-m08-s02` · **Order:** 2 of 3 · **Master language:** English · **Capability:** GC9 integrating GC1–GC8 · **Duration:** to be tested.

> **Internal delivery note:** The numbered steps are the complete proposed written learner stage. Founder-approved written stage; approval does not authorise learner release, formal assessment, tutor script or audio. Separate guidance: [[ag-m08-s02-internal-guidance-v1.0]]. File location does not enforce access.

## Step 01 — A stack of disconnected notes

You have a use-case map, a risk list, a data note and a proposed control. But the risk says urgent requests might be delayed, while the control only measures whether the application is online. Both are plausible topics; they do not yet form a connected response.

A strong design makes the link from purpose to decision, risk, control, evidence and action visible—and says what remains uncertain.

## Step 02 — Purpose of this stage

You will integrate your framing into a proposed governance design and explain the choices, evidence needs and trade-offs. This is guided practice for the GC9 capability, not a formal assessment specification or proof that a real system is safe.

## Step 03 — Trace the chain

Use this chain as a reasoning aid: **purpose → decision → risk → control objective → control → responsible role → evidence → monitoring and escalation → decision to continue or change.** The links matter more than the shape of the diagram.

In the fictional college case, an objective might be that urgent requests are identified and brought to a staff member’s attention in time. A proposed control might let staff flag a request for immediate review and override the suggested order. Before relying on it, the team must establish whether staff can identify urgency, have authority and time to override, and can reach an appropriate escalation route.

## Step 04 — Make data and people part of the design

A design should show data entering the workflow, the source and quality questions, who can view or correct it, and whether an external service receives it. It should also show the requester, reviewer, decision owner and any proposed specialist support. Unknown roles and permissions remain unknown until confirmed.

Suppose the proposed control depends on an urgency field. If that field is missing, outdated or not visible to staff, the control may not address the risk. If staff see the field but are not authorised to depart from the suggested order, “human review” may be ineffective. Consider how the person can actually act, not just whether a human is present.

## Step 05 — Choose controls and recognise limitations

A preventive measure might restrict changes to review criteria; a detective measure might flag potentially urgent cases; a corrective measure might provide a route to re-order and address a delayed request. These are examples to investigate, not requirements established by the scenario.

State trigger, actor, action, timing, fallback and evidence for each important control. Consider failure and side effects. A flag that appears for almost every request may overwhelm staff; one that misses uncommon urgent cases may create false confidence. Additional review may slow ordinary requests. Make that trade-off explicit and seek evidence rather than choosing an arbitrary threshold.

## Step 06 — Use sources and monitor the outcome

Create a source note distinguishing potentially applicable law, guidance, standards, contracts and internal policy. Record issuer, version, date checked, applicability assumptions and the question for a qualified reviewer. Do not declare a legal conclusion from this fictional scenario.

A monitoring plan should state what is observed, who reviews it, when an issue prompts action and what evidence remains unavailable. For example, a count of opened requests does not by itself show that urgent requests were correctly identified or handled. Distinguish a control described on paper from one shown to operate, and from evidence of effectiveness.

## Step 07 — Worked integrated design

| Link | Proposed response for the fictional case |
|---|---|
| Purpose and decision | Suggest review order; staff decide what to review. |
| Risk | Missing urgency information may contribute to delayed attention. |
| Objective and control | Bring potential urgency to staff attention; staff may flag and change the order. |
| Authority and fallback | A designated reviewer can override; confirm who handles an unresolved concern if that reviewer is unavailable. |
| Evidence and monitoring | Record flag, decision and outcome with appropriate privacy safeguards; periodically examine unresolved cases. |
| Gaps and trade-off | Detection capability, staffing and actual timing are unknown; flags could increase workload. |

A decision-maker could request a limited test, further investigation or a delay, depending on actual authority and risk. The table is a proposal, not proof that any control exists or satisfies an external requirement.

## Step 08 — Practice: build and revise

Using your fictional framing note, create one integrated design with at least two risk chains. For each, show the proposed control, role, evidence, limitation and escalation route. Add a data-flow and source question. Write a short recommendation that includes an alternative and a trade-off.

Now add a new fact: the organisation proposes automatically notifying requesters based on the tool’s output. Identify which decision boundary, risks, data flows and approvals would need reassessment. Do not assume that the earlier design authorises the new use. This is low-stakes practice, not a formal Applied Project requirement.

## Step 09 — Check your reasoning

1. Does each important control address the stated risk?
2. Who is authorised to act if the control detects a problem?
3. What evidence would distinguish a planned control from an operating one?
4. What remains uncertain about legal requirements or data use?
5. What changes when the application sends notifications automatically?

No scoring or automatic gate is established.

## Step 10 — Carry forward

An integrated design is useful when another person can follow the decision and challenge its assumptions. The next stage prepares you to explain, defend and revise your reasoning without claiming a formal assessment has been approved.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Initial complete written project-stage draft for Founder review. |
| v1.0 | 2026-11-23 | Founder approved this module; locked this document. Learner release and outstanding assessment and implementation decisions remain separate. |
