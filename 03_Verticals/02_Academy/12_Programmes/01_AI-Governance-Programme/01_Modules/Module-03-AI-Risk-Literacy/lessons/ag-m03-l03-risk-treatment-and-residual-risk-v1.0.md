---
title: "AG M3 L3 — Risk Treatment and Residual Risk"
type: vertical-kb
status: locked
version: v1.0
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[ag-m03-module-overview-v1.0]]"
  - "[[ag-m03-l02-identifying-and-prioritising-ai-risks-v1.0]]"
  - "[[ag-graduate-capability-map-v1.0]]"
  - "[[academy-lesson-and-tutor-delivery-decision-v1.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/12_Programmes/01_AI-Governance-Programme/01_Modules/Module-03-AI-Risk-Literacy/lessons/ag-m03-l03-risk-treatment-and-residual-risk-v1.0.md"
tags: [academy, ai-governance, lesson, risk-literacy, locked]
---

# AG M3 L3 — Risk Treatment and Residual Risk

**Working identity:** `ag-m03-l03` · **Order:** 3 of 3 · **Master language:** English · **Primary capabilities:** GC3 and GC4 · **Duration:** to be tested.

> **Review and delivery note:** The numbered steps are the proposed written learner lesson. Metadata and this note are internal authoring information. The Founder has approved this written lesson. Approval does not authorise learner release or a voice-generation script. Internal guidance is in [[ag-m03-l03-internal-guidance-v1.0]] and must not automatically appear in learner content or an audio package. Step identities are working labels, not a validated frontend or database schema.

---

## Step 01 — “We added an approval button” | Opening hook

The fictional Harbour Dairy Distribution is considering an AI assistant that suggests delivery orders. A team identifies a risk: dispatchers may accept a suggestion without enough information to notice an outdated address.

Someone says, “We added an approval button, so the risk is solved.” A dispatcher asks, “What will I see before I approve? Can I change the order or ask someone to correct the address?”

**Pause and think:** What would you need to know before saying the approval button reduces this risk? Could a problem remain even if the dispatcher uses it?

The business and situation are fictional; they do not describe a real Quintuple system or customer. No control in this example should be assumed to exist outside the exercise.

## Step 02 — What you will learn | Learning purpose

Identifying a risk is not the end of the work. An organisation must decide what, if anything, to do about it; who can make that decision; and how it will know whether the response works.

By the end of this lesson, you should be able to compare treatment options, connect a proposed control to a specific risk, distinguish a proposed measure from an operating one, explain residual risk and identify when a responsible person should review or escalate uncertainty.

This is an introductory learning method. It does not authorise a learner to accept risk for an organisation, make a legal decision or claim a system is safe.

## Step 03 — What is risk treatment? | Content block 1

**Risk treatment** means choosing and carrying out an appropriate response to a risk. Depending on context, an organisation might consider:

- **Avoiding the risk:** not proceeding with a particular use or action.
- **Reducing the risk:** changing the design or process to reduce the likelihood or possible impact.
- **Sharing or transferring part of the risk:** for example, through an arrangement with another party, while recognising that responsibilities and harms do not necessarily disappear.
- **Accepting a remaining risk:** a suitably authorised person decides to proceed within defined conditions, with the reasoning recorded and applicable obligations considered.

These are ways to think about options, not instructions that every option is lawful or appropriate in every situation. “Accept” is not a shortcut to ignore a serious harm, and a learner cannot decide for an unnamed organisation who has authority to accept it.

Often a good first action is to **investigate**. When the information needed to compare options is missing, the responsible person may need evidence before choosing a treatment.

## Step 04 — Connect a control to the risk | Content block 2

A control is useful only if it addresses a relevant part of the risk in a way people or systems can actually carry out.

Consider the proposed risk: “The dispatcher may approve a suggestion without seeing that an address is outdated.” Possible measures might include:

1. Show the dispatcher the relevant address and its last verified status before approval.
2. Allow the dispatcher to change the suggestion or refer the address for correction.
3. Give the driver a clear way to report an address issue.
4. Assign a responsible role to respond to those reports and examine repeated errors.

These are **candidate measures**, not claims that Harbour Dairy has implemented them. Each raises further questions: Is the information current? Does the dispatcher have time and authority? Who responds? How quickly? What happens if the application cannot show the information?

Adding a button alone may record that someone clicked it. It does not establish that they saw useful information, understood the consequence or had authority to reject the suggestion. A control should be explained in relation to its intended effect, owner, operation and evidence—not merely named.

## Step 05 — Proposed, implemented and operating are different | Content block 3

A **proposed control** is an idea or planned measure. An **implemented control** exists in the relevant system or process. An **operating control** is being carried out in practice. Evidence that it is effective for its intended purpose requires further evaluation appropriate to the use case.

For example:

| Claim | What could support it | What it does not automatically prove |
|---|---|---|
| “The design requires an address check.” | An approved design or procedure. | That the application shows the address or anyone checks it. |
| “The screen shows the address.” | An appropriate inspection or test of the relevant version. | That the address is accurate or the dispatcher can correct it. |
| “A dispatcher checked an address on one occasion.” | A reliable record or observation of that occasion. | That every address is checked or errors are consistently resolved. |
| “The process reduces missed deliveries.” | A suitable evaluation using relevant operational evidence. | That no delivery will ever be missed. |

A learner should not claim that a control exists or works merely because it appears in a proposed diagram. Later modules explore governance architecture, data and operating evidence in more depth.

## Step 06 — Residual risk and decision authority | Content block 4

**Residual risk** is the risk that remains after the relevant response or controls are taken into account. For example, even if a dispatcher can see and correct an address, the address may still be inaccurate, the reviewer may miss an issue, or a correction may fail to reach the driver.

A proposed control has not yet reduced an actual operating risk simply because it was written down. Before judging residual risk in a real use, ask what is implemented, what has been observed, what remains uncertain and whether further treatment is needed.

The person performing a check may not be the person authorised to decide whether the organisation can proceed with the remaining risk. The organisation must identify the appropriate accountable decision-maker and escalation route. If an issue exceeds a person's authority, or evidence is insufficient for a consequential decision, escalation or pausing the use may be appropriate.

Record the reasoning and conditions for review. If the data source, use, affected people or control changes, the earlier judgment may no longer fit. Do not invent a universal residual-risk score, approval threshold or review schedule.

## Step 07 — Worked example: compare responses | Worked example

For the fictional address concern, the team considers:

| Option | Potential benefit | Question or limitation |
|---|---|---|
| Continue without changing the workflow | No immediate process change. | The stated concern remains; who is authorised to decide and what evidence supports the choice? |
| Add an approval button only | Makes an approval action available. | It may not show current information or provide a correction route. |
| Show relevant address information, allow correction and assign an exception response | May help a reviewer detect and address an issue. | Requires suitable data, authority, practical capacity and testing; residual risk remains. |
| Pause the suggested-order use while investigating | Avoids relying on it during uncertainty. | The organisation needs a workable alternative process and an authorised decision. |

The third option may be promising, but this table is not proof that it is always the best or legally sufficient response. Compare it with the purpose, possible consequences, costs, people affected and available evidence. Consider who has authority to decide and how the chosen response would be evaluated.

## Step 08 — Practice: propose and challenge | Practice activity

Use the fictional college application that suggests the order for staff to review support requests. Staff decide what to review; the scenario does not establish how urgent requests are identified.

1. Describe a plausible risk involving an urgent request.
2. Propose one measure intended to reduce it.
3. Explain how that measure addresses the risk and what it depends on.
4. Identify one limitation or residual concern.
5. Identify a role that might need to own or review the response; mark it as a proposal unless the scenario establishes it.
6. State what evidence would help determine whether the measure operates.

Do not assume the system makes admissions or grading decisions. This is low-stakes practice; use fictional information only. You may use the text tutor to challenge the proposal when available or revisit Steps 04–07.

## Step 09 — Apply and reflect | Application and understanding check

Return to the risk-register entry you began in the previous lesson. Add:

- A treatment option and why it fits the risk.
- A control or action and a **proposed** owner.
- What evidence you would seek to see whether it exists and operates.
- A residual concern and a question for the authorised decision-maker.
- A change or event that should prompt the risk to be reconsidered.

Then explain:

1. Why is a proposed control not evidence of an operating control?
2. What is residual risk, and why might it remain after a review step?
3. Who should decide whether an organisation can accept residual risk: the learner, the AI or an authorised accountable person?
4. Why might pausing for investigation be preferable to guessing?

No formal pass threshold, mandatory project or automatic progression gate is set here.

## Step 10 — Module closure | Closure

You have developed a risk statement, used lenses to broaden the questions, compared concerns using impact, likelihood and uncertainty, and proposed a treatment while considering what may remain.

Your register is a **learning artefact**, not a completed assessment of a real organisation. The next module focuses on data governance: understanding sources, quality, access and responsibilities that support an AI-enabled use case.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Initial complete written lesson draft on treatment options, controls, evidence and residual risk. |
| v1.0 | 2026-11-23 | Founder approved revised Module 3; locked this document. Learner release and outstanding framework review remain separate. |
