---
title: "AG M3 L2 — Identifying and Prioritising AI Risks"
type: vertical-kb
status: locked
version: v1.0
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[ag-m03-module-overview-v1.0]]"
  - "[[ag-m03-l01-understanding-ai-risk-v1.0]]"
  - "[[ag-m03-l03-risk-treatment-and-residual-risk-v1.0]]"
  - "[V1.1.1_AI-Risk-Periodic-Table](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Foundational-Frameworks/V1.1.1_AI-Risk-Periodic-Table.md)"
  - "[[academy-lesson-and-tutor-delivery-decision-v1.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/12_Programmes/01_AI-Governance-Programme/01_Modules/Module-03-AI-Risk-Literacy/lessons/ag-m03-l02-identifying-and-prioritising-ai-risks-v1.0.md"
tags: [academy, ai-governance, lesson, risk-literacy, locked]
---

# AG M3 L2 — Identifying and Prioritising AI Risks

**Working identity:** `ag-m03-l02` · **Order:** 2 of 3 · **Master language:** English · **Primary capabilities:** GC3, introducing GC4 · **Duration:** to be tested.

> **Review and delivery note:** The numbered steps are the proposed written learner lesson. Metadata and this note are internal authoring information. The Founder has approved this written lesson. Approval does not authorise learner release or a voice-generation script. Internal guidance is in [[ag-m03-l02-internal-guidance-v1.0]] and must not automatically appear in learner content or an audio package. Step identities are working labels, not a validated frontend or database schema.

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

## Step 04 — The Quintuple AI Risk Periodic Table: all 40 risks | Content block 2

Quintuple developed the **AI Risk Periodic Table** to organise AI-related risk into eight categories and 40 named risks. It is a Quintuple framework—not a claim that an external standard uses this exact table. We use it to broaden investigation across the system surrounding AI, not merely to study model errors.

The table below preserves the original risk names and identifiers so you can connect your reasoning to the framework. The explanations are written for this lesson. The category-and-number position is a reference point; assess actual consequences in the **specific use case** rather than assuming a label alone establishes the outcome. The original framework associates positions with five severity levels and in several cases gives a range; the contextual assessment and the meaning of an identifier are not the same decision. The detailed scales, one-cell mapping and ownership rules remain subject to controlled framework review and are not silently changed here.

### C1 — Strategic risk

These concern how AI adoption, dependence and market change may affect the organisation's longer-term direction.

| Original ID | Risk | What to investigate |
|---|---|---|
| R-C1-S1 | **AI Brand Dilution** | Could use of similar AI-generated experiences weaken the organisation's distinct identity or value? |
| R-C1-S2 | **Competitive Asymmetry** | Could differences in AI capability or adoption affect the organisation's competitive position? |
| R-C1-S3 | **Strategic Lock-In** | Could dependence on a supplier or platform make it difficult or costly to change direction? |
| R-C1-S4 | **Business Model Obsolescence** | Could changes in AI capabilities or competitors' use of them undermine the current business model? |
| R-C1-S5 | **Existential Mismatch** | Could AI expansion exceed the organisation's capacity to govern and operate it, threatening its viability? |

### C2 — Governance risk

These concern decision rights, oversight, accountability and the ability to demonstrate what happened.

| Original ID | Risk | What to investigate |
|---|---|---|
| R-C2-S1 | **Approval Bypass** | Could an action proceed without the approval required for that action? |
| R-C2-S2 | **Audit Gap** | Could missing records prevent a responsible person from reconstructing an important decision or action? |
| R-C2-S3 | **Accountability Diffusion** | Could responsibilities be distributed so unclearly that no accountable owner can be identified? |
| R-C2-S4 | **Regulatory Misalignment** | Could the use conflict with applicable requirements? Confirm applicability and seek qualified advice. |
| R-C2-S5 | **Governance System Collapse** | Could the scale or complexity of AI use exceed the organisation's ability to govern it meaningfully? |

### C3 — Data risk

These concern information used by, produced by or retained around an AI-enabled workflow.

| Original ID | Risk | What to investigate |
|---|---|---|
| R-C3-S1 | **Data Staleness** | Could outdated information affect an output or decision? |
| R-C3-S2 | **Training-Production Drift** | Could differences between training data and operating data affect performance for the current use? |
| R-C3-S3 | **Data Lineage Loss** | Could missing information about data origin or movement prevent necessary investigation? |
| R-C3-S4 | **Data Poisoning** | Could an adversary introduce harmful data into a relevant data or training process and affect behaviour? |
| R-C3-S5 | **Catastrophic Data Loss** | Could critical data be irrecoverably lost, disrupting operation, review or recovery? |

### C4 — Model risk

These concern model behaviour and outputs in the intended context.

| Original ID | Risk | What to investigate |
|---|---|---|
| R-C4-S1 | **Output Inconsistency** | Could similar inputs produce materially inconsistent outputs in a way that affects the task? |
| R-C4-S2 | **Hallucination** | Could the model present incorrect or unsupported information as if it were reliable? |
| R-C4-S3 | **Demographic Bias** | Could model behaviour contribute to systematically different outcomes for demographic groups? Investigate evidence and context. |
| R-C4-S4 | **Catastrophic Misclassification** | Could an incorrect classification contribute to severe consequences in the use case? |
| R-C4-S5 | **Model Misalignment** | Could the model's behaviour or objective diverge materially from the intended goal? |

### C5 — Technology risk

These concern applications, infrastructure, access and the services on which the use depends.

| Original ID | Risk | What to investigate |
|---|---|---|
| R-C5-S1 | **Latency Degradation** | Could slower responses interfere with the workflow or user experience? |
| R-C5-S2 | **Service Disruption** | Could an outage interrupt a dependent activity, and what happens when it does? |
| R-C5-S3 | **Capacity Saturation** | Could demand exceed available capacity and impair the service? |
| R-C5-S4 | **Security Breach** | Could unauthorised access compromise systems or expose information? |
| R-C5-S5 | **Platform Collapse** | Could prolonged loss of a platform or provider disrupt essential operations? |

### C6 — Human risk

These concern how people use, challenge or interact with AI and how expertise is maintained.

| Original ID | Risk | What to investigate |
|---|---|---|
| R-C6-S1 | **Skill Atrophy** | Could repeated dependence reduce a person's ability to perform or evaluate the underlying work? |
| R-C6-S2 | **Over-Reliance** | Could people accept an output without appropriate scrutiny? |
| R-C6-S3 | **Under-Reliance** | Could people disregard useful output without appropriate evaluation, losing a potential benefit? |
| R-C6-S4 | **Prompt Injection / Social Engineering** | Could an adversarial instruction or manipulation lead an AI-enabled process towards an unintended action? |
| R-C6-S5 | **Organisational Capability Collapse** | Could loss of human expertise make the organisation unable to sustain essential work when AI is unavailable? |

### C7 — Operational risk

These concern the way the system participates in day-to-day work, including handoffs and recovery.

| Original ID | Risk | What to investigate |
|---|---|---|
| R-C7-S1 | **Exception Volume** | Could too many cases require human handling, overwhelming the intended process? |
| R-C7-S2 | **Escalation Failure** | Could an issue be raised without a clear or responsive path to resolve it? |
| R-C7-S3 | **Cross-Workflow Conflict** | Could an action in one workflow conflict with needs or controls in another? |
| R-C7-S4 | **Cascading Operational Failure** | Could a failure in one activity spread to dependent activities? |
| R-C7-S5 | **Operational Continuity Loss** | Could an AI-related disruption prevent essential work until recovery? |

### C8 — External risk

These concern dependencies, events or actors outside the organisation that may affect AI use.

| Original ID | Risk | What to investigate |
|---|---|---|
| R-C8-S1 | **Vendor Pricing Volatility** | Could supplier pricing changes materially affect the cost or viability of the use? |
| R-C8-S2 | **Regulatory Shift** | Could a change in an applicable requirement require a review of the use? Verify the current position. |
| R-C8-S3 | **Adversarial Targeting** | Could an external actor target the AI-enabled system, for example through malicious inputs? |
| R-C8-S4 | **Geopolitical Disruption** | Could geopolitical events or restrictions affect access to a required service or capability? |
| R-C8-S5 | **Foundational Technology Shift** | Could a major technology change make an existing investment unsuitable or incompatible? |

### How to use the table

1. Start with a specific use case and decision; do not start by assigning every one of the 40 risks to every system.
2. Use the eight categories and named risks to ask what may be relevant and what information is missing.
3. Describe the actual cause, event, consequence and affected people. A name such as “data staleness” alone is not a complete risk statement.
4. Assess severity, likelihood and uncertainty in context. For example, outdated data may be a minor inconvenience in one situation and contribute to serious harm in another.
5. Identify who can investigate or decide. A named category or legacy persona label does not itself establish who is authorised in a particular organisation.

Some concerns can be examined through more than one category: malicious instructions might raise human, external and technology questions. The legacy source presents a single-cell mapping; the redesigned method for handling overlap, full severity ranges and ownership requires Founder review rather than an unannounced change to a locked framework.

The original five severity labels are **S1 Nuisance, S2 Limited, S3 Significant, S4 Severe and S5 Catastrophic**. These describe the original table's structure. They are not an automatic score for a learner's scenario or an approved universal escalation threshold. A response must explain the actual impact, affected people, likelihood and evidence—not simply quote the row or column.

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

The first concern can be investigated using **R-C3-S1 Data Staleness**: an outdated address could contribute to a missed delivery. The second can be explored using **R-C6-S2 Over-Reliance** and **R-C2-S1 Approval Bypass** as questions about review and authority, where the actual facts warrant them. These are possible connections to investigate, not findings that approval was bypassed or that staff relied on a wrong output.

Both risks can involve multiple lenses. Neither automatically outranks the other based on the short description alone. If a new fact shows that an address error could affect a safety-critical delivery, or that staff cannot stop an unsuitable action, the comparison may change. Record the new evidence and revise the assessment.

## Step 08 — Practice: create and compare entries | Practice activity

Use the fictional college support-request scenario: an application suggests review order; staff decide what to review; no details of the data or escalation process are supplied.

1. Write two risk hypotheses with cause, event, consequence and affected parties.
2. Identify at least two relevant named risks from the 40-risk table and explain why they may apply. Note any overlap and uncertainties; do not treat a label alone as a complete scenario.
3. Identify an existing measure **only if it is stated**; otherwise write “not established.”
4. Describe what evidence would help assess possible impact and likelihood.
5. State which concern needs investigation or escalation first, or explain why you cannot yet compare them confidently.

This is formative practice, not a formal assessment. Use a fictional example and avoid real student or workplace data. The text tutor may help examine the reasoning when available; otherwise revisit Steps 04–07.

## Step 09 — Apply and reflect | Application and understanding check

Extend your risk note from the previous lesson into a first register entry using the fields in Step 05. Add a preliminary priority rationale, the information you lack and an owner **only if the scenario establishes one**.

Then explain:

1. Choose one of the 40 named risks. Why is its name alone not a complete risk statement?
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
| v1.0 | 2026-11-23 | Restored all 40 original named risks and identifiers in learner-facing content, with contextual explanations and explicit reconciliation boundaries. |
| v1.0 | 2026-11-23 | Founder approved revised Module 3; locked this document. Learner release and outstanding framework review remain separate. |
