---
title: "AG M5 L04 — Integrating and Defending a Governance Design"
type: vertical-kb
status: locked
version: v1.0
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[ag-m05-module-overview-v1.0]]"
  - "[[ag-m05-l04-internal-guidance-v1.0]]"
  - "[[ag-graduate-capability-map-v1.0]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/12_Programmes/01_AI-Governance-Programme/01_Modules/Module-05-Governance-Architecture-and-Controls/lessons/ag-m05-l04-integrating-and-defending-a-governance-design-v1.0.md"
tags: [academy, ai-governance, governance-architecture, lesson, locked]
---

# AG M5 L04 — Integrating and Defending a Governance Design

**Working identity:** `ag-m05-l04` · **Order:** 4 of 4 · **Master language:** English · **Capabilities:** GC6, GC2, GC4 · **Duration:** to be tested.

> **Internal delivery note:** The numbered steps are the complete proposed written learner lesson. Founder-approved written lesson; approval does not authorise learner release, tutor script or audio. Guidance is separate in [[ag-m05-l04-internal-guidance-v1.0]]; file separation does not enforce access. Step labels are not a database specification.

## Step 01 — The design meeting

The Harbour Dairy team has a use-case description, a list of risks and several proposed controls. The manager asks: “Can you show how these fit together, what remains uncertain and who must decide?”

A long list of risks will not answer that question. A polished diagram will not answer it either unless the links and limits can be explained.

## Step 02 — What you will learn

You will assemble a decision-and-control flow, trace a risk through proposed controls and evidence, and communicate an honest recommendation. You will practise explaining trade-offs and revising the design when new facts appear.

## Step 03 — Build a traceable chain

A useful governance design links **purpose → decision → risk → control objective → control → responsible role → evidence → review and escalation**. Each arrow should be explainable. If the decision changes, examine the linked risks and controls again.

For the delivery example: the purpose is to help prepare a route; the dispatcher decides what to release; outdated information may cause a missed delivery; the objective is to resolve identified address conflicts before release; the proposed control is a hold and verification; a designated role would verify; a record would show the decision and resolution. Each proposed role, capability and record must be checked before the design is treated as real.

## Step 04 — Look for broken links

A risk with no control may be accepted, treated or escalated according to authorised organisational practice; silence is not a decision. A control without a clear risk or objective may add burden without a clear benefit. A control with no owner may stop working. Evidence that no one examines may not lead to action.

Separation of duties can reduce certain conflicts, but staffing constraints matter. In a small team, a completely separate reviewer may not always be available. The team can consider an alternative such as periodic independent review; its suitability, independence and frequency require a responsible decision and evidence, not an assumed universal rule.

## Step 05 — Make a decision with uncertainty

A recommendation should state what is known, what is assumed, what evidence is missing, options and their consequences, and who can decide. For example, a team might recommend limited use while investigating the verification process, or recommend delaying use until a particular safeguard is established. Which is appropriate depends on potential harm and the authority and policy of the organisation.

**Residual risk** is the risk remaining after considering controls. Do not call it low merely because controls are planned. A responsible decision-maker may accept a residual risk within their authority, request further treatment, or decline the use. Document the rationale and review trigger; this lesson does not grant acceptance authority.

## Step 06 — Communicate to different audiences

A dispatcher may need a short instruction: what to check, when to stop, who to contact and what to record. A decision-maker needs the purpose, key risks, control gaps, options, evidence and decision requested. An independent reviewer needs enough traceability to examine how the conclusion was reached.

Changing the format does not mean hiding uncertainty. Avoid “the AI is safe” when the evidence only shows that one specific check was performed in a limited sample. Say what has been observed, over what period and what remains unknown.

## Step 07 — Worked example: a design recommendation

**Proposed decision:** whether to allow the delivery-suggestion use in a limited workflow. **Known in the fictional case:** a dispatcher decides what route to send. **Unknown:** whether conflicting addresses are reliably detected and who can verify them.

**Proposal:** identify an authorised verification role and a fallback; test how conflicts are surfaced; record how identified conflicts are resolved; review evidence before expanding use. **Trade-off:** verification may delay deliveries, but skipping it could permit incorrect routes. **Decision needed:** the responsible authority determines whether the evidence and interim arrangements justify use.

This is not a declaration that the application is safe, compliant or already deployed. If later information shows the application sends routes directly to drivers, the decision flow and controls need redesign.

## Step 08 — Practice: defend and revise

For the fictional college tool, prepare a one-page decision note: purpose, decision-maker, two risks, one control per risk, evidence needed, unresolved assumptions and a recommendation with a trade-off. Then imagine a new fact: the tool is proposed to notify students automatically instead of only suggesting an order to staff. Identify two parts of your design that must be reconsidered and who should decide.

Use fictional information only. This is practice, not a formal project, certification or a required assessment.

## Step 09 — Check your reasoning

1. Trace one risk from cause through control to evidence and responsible review.
2. Why is a planned safeguard not proof of low residual risk?
3. How does automatic notification change the decision boundary?
4. What should a decision-maker see when evidence is incomplete?

No universal score, assessment standard or automatic gate is defined.

## Step 10 — Module closure

You have connected governance architecture, decisions, controls and evidence into a reasoned design. This is a starting point for organisational review, not a legal opinion, certified architecture or proof of safe deployment. The next module explores standards and law; their applicability must be established for each real context.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Initial written English lesson draft for Founder review. |
| v1.0 | 2026-11-23 | Founder approved Module 5; locked this document. Learner release and outstanding review remain separate. |
