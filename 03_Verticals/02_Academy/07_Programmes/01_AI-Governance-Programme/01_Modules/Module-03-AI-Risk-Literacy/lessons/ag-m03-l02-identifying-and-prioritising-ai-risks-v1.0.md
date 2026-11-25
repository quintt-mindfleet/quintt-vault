---
title: "AG M3 L2 — Identifying and Prioritising AI Risks"
type: vertical-kb
status: draft
version: v1.0
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[ag-m03-module-overview-v1.0]]"
  - "[[ag-m03-l01-understanding-ai-risk-v1.0]]"
  - "[[ag-m03-l03-risk-treatment-and-residual-risk-v1.0]]"
  - "[[V1.1.1_AI-Risk-Periodic-Table]]"
  - "[[academy-lesson-and-tutor-delivery-decision-v1.0]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/01_Modules/Module-03-AI-Risk-Literacy/lessons/ag-m03-l02-identifying-and-prioritising-ai-risks-v1.0.md"
tags: [academy, ai-governance, lesson, risk-literacy, draft]
---

# AG M3 L2 — Identifying and Prioritising AI Risks

**Working identity:** `ag-m03-l02` · **Order:** 2 of 3 · **Master language:** English · **Primary capabilities:** GC3, introducing GC4 · **Duration:** to be tested.

> **Review and delivery note:** The numbered steps are the proposed written learner lesson. Metadata and this note are internal authoring information. This draft is not approved for learner release or a voice-generation script. Internal guidance is in [[ag-m03-l02-internal-guidance-v1.0]] and must not automatically appear in learner content or an audio package. Step identities are working labels, not a validated frontend or database schema.

---

## Step 01 — Two concerns, limited information | Opening hook

At the fictional Harbour Dairy Distribution, a team considering an AI delivery assistant identifies two concerns:

- **Concern A:** the assistant might repeat an incorrect address, causing a delivery to be missed.
- **Concern B:** staff might rely on a suggestion without understanding when they can change it.

The team has not measured how often either problem could occur. A colleague proposes labelling A “low” and B “medium” immediately. Another asks whether they know enough to make that comparison.

**Pause and think:** What would you need to know about each concern, its consequences and the people affected before deciding which requires attention first?

Harbour Dairy is a fictional teaching case, not an account of Quintuple's operations. The concerns are hypotheses, not reports of actual incidents.

## Step 02 — What you will learn | Learning purpose

Risk identification turns broad concern into specific possibilities worth investigating. Prioritisation helps decide where attention, evidence and action may be needed first. Neither activity should hide uncertainty behind a confident-looking number.

By the end of this lesson, you should be able to use risk lenses to ask broader questions, create a clear risk-register entry, compare possible consequences and likelihood using available evidence, and explain when more investigation or escalation is needed.

## Step 03 — Start from the use case | Content block 1

Begin with your use-case map. Identify the purpose, data, AI output, decision, action and people affected. At each point ask: **What could prevent the intended outcome or produce an unwanted outcome?**

For the delivery scenario, asking only “Could the model be inaccurate?” may miss other concerns:

- An address may be incomplete before it reaches the application.
- A dispatcher may not have enough information or authority to challenge a suggestion.
- A driver may have no effective route to report a problem.
- A decision to expand the tool to a new area may be made without reviewing changed circumstances.

These are possible risk scenarios to examine, not evidence that the fictional company has these failures. Some arise partly from AI capability; others arise from the surrounding information, people and workflow. AI governance requires considering the system as used, not blaming the model for every issue.

## Step 04 — Use lenses, not a checklist that ends thinking | Content block 2

Quintuple's earlier **AI Risk Periodic Table** organises its material around eight risk dimensions. As a learning aid, we can use the following names as **lenses for questions**:

| Lens | Example question |
|---|---|
| **Strategic** | Could the way the organisation adopts or depends on AI undermine an important objective? |
| **Governance** | Are decision rights, accountability or oversight unclear? |
| **Data** | Could missing, outdated, inappropriate or poorly controlled information affect the use? |
| **Model** | Could the model's output be unsuitable, inaccurate or outside its limitations for this task? |
| **Technology** | Could a connected application, access path or infrastructure problem affect the workflow? |
| **Human** | Could users misunderstand an output or lack the ability or support to challenge it? |
| **Operational** | Could a handoff, exception or everyday process fail? |
| **External** | Could a supplier, external actor or change outside the organisation affect the use? |

These lenses are Quintuple-authored teaching aids, not an assertion that an external standard requires these exact categories. A scenario can involve more than one lens. For example, an outdated address may involve data and operations; a reviewer lacking information may involve human and governance questions. A category name is a **starting point for reasoning**, not the risk statement itself.

The legacy table contains additional risk names, severity levels and ownership mappings. Those details require controlled review before being used as a new definitive learner-facing framework. This lesson does not adopt a universal one-cell classification, mandatory score or fixed owner simply because a category is named.

## Step 05 — Build a useful risk-register entry | Content block 3

A **risk register** is a structured way to record and revisit identified risks. A first entry can be simple:

| Field | What to record |
|---|---|
| Use case and decision | Where the risk arises. |
| Cause or condition | What might contribute to the event. |
| Risk event | What might happen. |
| Consequence and affected parties | What harm or disruption could follow, and who experiences it. |
| Existing measures | What has actually been established, not merely proposed. |
| Evidence and uncertainty | Facts, assumptions and questions. |
| Preliminary priority and rationale | Why attention may be needed, with uncertainty noted. |
| Owner or decision-maker | The confirmed owner, or “unknown—needs assignment.” |

A register is not proof that a risk has been treated. A blank ownership field can be a useful finding if it prompts the organisation to assign responsibility. We will design treatment in the next lesson.

## Step 06 — Reason about priority | Content block 4

Priority asks which risk needs attention and why. Two common considerations are:

- **Possible impact:** what could happen, how serious it could be, who might be affected and whether the effect could be corrected.
- **Likelihood:** how plausible or frequent the event may be in the specific context, based on available evidence.

Also consider **uncertainty**. If evidence is weak, saying “low likelihood” merely because no incident has been reported can be misleading. An absence of reported incidents is not necessarily evidence that incidents cannot occur or that reporting is effective.

A serious possible consequence with uncertain likelihood may warrant investigation or escalation rather than an invented probability. Conversely, a frequent minor inconvenience may need operational improvement but should not automatically be described as a crisis. There is no universally correct ordering without context and responsible judgment.

Numbers or severity labels can help a team communicate if their meaning and evidence are defined. A label is not a substitute for explaining the rationale, affected parties, assumptions and uncertainty. This lesson does not set a mandatory numerical scale or universal threshold.

## Step 07 — Worked comparison | Worked example

For the fictional delivery assistant, consider:

| Risk note | What is known | What should be investigated | Preliminary response |
|---|---|---|---|
| An outdated address may cause a missed delivery. | The example allows for delivery information and a driver handoff; no incident frequency is supplied. | Source and update process for addresses, scale of possible impact and ability to correct an error. | Investigate data and handoffs before assigning a confident priority. |
| A dispatcher may accept suggestions without enough information to challenge them. | The use involves a proposed suggestion and human review; the review interface is not specified here. | What the dispatcher sees, their authority, time and escalation route. | Examine oversight design and seek responsible review. |

Both risks can involve multiple lenses. Neither automatically outranks the other based on the short description alone. If a new fact shows that an address error could affect a safety-critical delivery, or that staff cannot stop an unsuitable action, the comparison may change. Record the new evidence and revise the assessment.

## Step 08 — Practice: create and compare entries | Practice activity

Use the fictional college support-request scenario: an application suggests review order; staff decide what to review; no details of the data or escalation process are supplied.

1. Write two risk hypotheses with cause, event, consequence and affected parties.
2. Use two or more lenses to check whether you missed an important question; do not force each concern into only one category.
3. Identify an existing measure **only if it is stated**; otherwise write “not established.”
4. Describe what evidence would help assess possible impact and likelihood.
5. State which concern needs investigation or escalation first, or explain why you cannot yet compare them confidently.

This is formative practice, not a formal assessment. Use a fictional example and avoid real student or workplace data. The text tutor may help examine the reasoning when available; otherwise revisit Steps 04–07.

## Step 09 — Apply and reflect | Application and understanding check

Extend your risk note from the previous lesson into a first register entry using the fields in Step 05. Add a preliminary priority rationale, the information you lack and an owner **only if the scenario establishes one**.

Then explain:

1. Why is “data risk” not a complete risk statement?
2. How could one scenario involve data, human and operational concerns together?
3. Why can an unreported incident history be insufficient to conclude likelihood is low?
4. When might investigation or escalation be a better first step than assigning a score?

Your register is a working learning artefact, not proof that a real system is safe or a formal project has been completed. No pass threshold or time lock is established.

## Step 10 — What to carry forward | Closure

Use the use case to identify specific risks, and use structured lenses to broaden the questions—not to stop reasoning. Prioritisation requires a defensible explanation of possible impact, likelihood and uncertainty.

In the next lesson you will consider what the organisation can do about a risk, who would own the response and why risk can remain even after a control is proposed.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Initial complete written lesson draft on risk lenses, registers and reasoned prioritisation. |
