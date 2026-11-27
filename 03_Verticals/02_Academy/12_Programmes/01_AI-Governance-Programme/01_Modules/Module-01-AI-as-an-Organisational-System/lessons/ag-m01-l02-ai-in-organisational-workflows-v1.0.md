---
title: "AG M1 L2 — AI in Organisational Workflows"
type: vertical-kb
status: locked
canon_version: v1.0
version: v1.0
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[ag-m01-module-overview-v1.0]]"
  - "[[ag-graduate-capability-map-v1.0]]"
  - "[[ag-m01-l01-beyond-the-model-v1.0]]"
  - "[[ag-m01-l03-understanding-an-ai-use-case-v1.0]]"
  - "[[academy-lesson-and-tutor-delivery-decision-v1.0]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/12_Programmes/01_AI-Governance-Programme/01_Modules/Module-01-AI-as-an-Organisational-System/lessons/ag-m01-l02-ai-in-organisational-workflows-v1.0.md"
tags: [academy, ai-governance, lesson]
---

# AG M1 L2 — AI in Organisational Workflows

**Working identity:** `ag-m01-l02` · **Lesson order:** 2 of 3 · **Master language:** English · **Primary capability:** GC1, introducing GC2 · **Duration:** to be measured with representative learners.

> **Review and delivery note:** The numbered steps below are the proposed complete written learner lesson, not a voice-generation script. Metadata and this notice are internal authoring information, not learner-facing content. The Founder has approved this written content; implementation, timing and learner release remain subject to separate review and approval. A separate tutor script follows the lesson approval. Internal guidance is in [[ag-m01-l02-internal-guidance-v1.0]] and must not be automatically included in learner content or a voice-generation package. Step identifiers are working labels, not a tested frontend or database schema.

---

## Step 01 — The missed delivery | Opening hook

A dispatcher at Harbour Dairy Distribution approves a suggested delivery order. Later that day, a driver reports that a shop was missed because the delivery address was outdated.

A meeting begins. One colleague says, “The AI made a mistake.” Another says, “The dispatcher should have checked.” A third says, “The address in the order was wrong, so this has nothing to do with AI.”

Who is right?

We do not yet know. The address may have been outdated before the application received it. The dispatcher may or may not have seen the address. The driver may have noticed a problem but lacked a clear way to report it. The AI may have influenced the ordering of deliveries, but the scenario does not establish that it created the address.

**Pause and think:** Write down two questions you would ask before deciding what happened. One might concern information; another might concern a handoff or decision.

Harbour Dairy is a fictional teaching case. It is not an account of Quintuple's operations or an actual customer. We will add stated assumptions when needed and leave other details open.

## Step 02 — Follow the work, not just the tool | Learning purpose

In Lesson 1, we distinguished a model, an application and the wider organisation. Now we will follow the **workflow**: the connected activities through which information becomes a decision and an action.

By the end of this lesson, you should be able to:

1. Describe a simple AI-enabled workflow in order.
2. Identify an AI output, a decision and an operational action as separate things.
3. Recognise handoffs between people or systems and identify information needed at those points.
4. Identify someone affected by the workflow who may never use the AI application.
5. State what is known and what must be investigated before assigning responsibility.

You do not need to understand code or every technical component. You need to follow what happens and ask who can see, decide or act at each point.

## Step 03 — What is a workflow? | Content block 1

A **workflow** is a connected set of activities used to achieve an outcome. In the delivery case, the outcome might be a workable order for visiting shops. In a college, a workflow might be the process for receiving and responding to support requests.

For the Harbour Dairy teaching example, assume the proposed workflow is:

```text
1. Orders and delivery information are available to an application.
2. The application uses an AI component to produce a suggested delivery order.
3. A dispatcher reviews the suggestion and can approve or change it.
4. The approved order is communicated to a driver.
5. The driver attempts the deliveries and can report an issue.
```

These five steps are **scenario assumptions for this lesson**, not observations from a real deployment. We have not specified how information is collected, what the dispatcher can see, how the order is communicated, or whether a reported issue receives a response. Those omissions matter.

A workflow can involve both technology and people. AI may contribute at one point, while other steps rely on ordinary software, a person or a physical action. If we look only at the AI output, we can miss where information entered, where authority was exercised or where a problem became visible.

### An analogy: a relay

Think of a relay in which one participant passes something to the next. A successful outcome depends on more than the speed of one runner: the handoffs matter too. In a workflow, what is passed may be an order, a recommendation, a decision or a report of an exception.

The analogy is not a full model of organisational responsibility. Unlike a relay, a real workflow may have branches, loops, multiple owners and decisions that need to be revisited. It is useful because it reminds us to look between the activities as well as at each activity.

## Step 04 — Information, recommendation, decision and action | Content block 2

These four parts often appear close together on a screen, but they answer different questions.

**Information** is what is available to a person or system: for example, an order and its recorded delivery address. We should ask where it came from, when it was last updated and who can correct it. A data field being present does not prove it is accurate.

**Recommendation** is an output offered to support a decision. In our scenario, the AI suggests a delivery order. A recommendation may be helpful, but it is not automatically correct and does not by itself establish who has authority to use it.

**Decision** is a choice about what should happen. Here, the stated scenario says the dispatcher can approve or change the suggestion. It does not tell us what evidence the dispatcher sees or whether they have enough time to review it.

**Action** is what is done after a decision: for example, communicating the approved order to the driver. An action can also be taken by software if that is how a system is designed—but we must not assume automation where the case does not establish it.

These distinctions help us ask a more useful question than “Did the AI do it?” We can ask: **Which information was used? What was suggested? Who decided? What action followed?**

## Step 05 — Work through the missed delivery | Worked example

Return to the reported missed delivery. We know that a driver reported a shop was missed because an address was outdated. We do not know why the address was outdated or what each participant could see.

| Part of the workflow | What the scenario says | What remains to investigate |
|---|---|---|
| Information | A delivery address was outdated. | Where did the address originate, and when could it have been corrected? |
| AI suggestion | The tool suggested a delivery order. | Did the address influence the suggestion, and what information was supplied? |
| Dispatcher decision | The dispatcher approved an order. | Was the address visible? Could the dispatcher change it or ask for clarification? |
| Driver action | The driver attempted deliveries and reported a missed shop. | When and to whom was the issue reported? Could the driver get an updated address? |
| Affected party | The shop did not receive the intended delivery. | What was the consequence for the shop, and was it informed? |

A good initial conclusion is: **the workflow needs investigation**. It would be premature to claim that the model caused the outdated address, that the dispatcher ignored information, or that the problem was unrelated to the AI. Each is a possibility to examine, not an established fact.

## Step 06 — Handoffs and exceptions | Content block 3

A **handoff** occurs when information, work or responsibility passes between participants or systems. For example, the application presents a recommendation to the dispatcher. Later, an approved order is communicated to the driver. Each handoff raises questions:

- What information does the recipient receive?
- Can the recipient tell whether it is complete or current?
- Who can correct an error or request clarification?
- What happens if the next step cannot be performed?

An **exception** is a situation that needs a different response from the ordinary flow. A driver finding an outdated address is one example. Reporting an exception is not the same as resolving it: someone must be able to receive the report, decide what to do and communicate the next step.

A well-drawn workflow should therefore show more than the happy path. It can show an unresolved question such as “Who receives an address correction?” without inventing the answer.

## Step 07 — Practice: map a handoff | Practice activity

Use the fictional delivery workflow from Step 03. Write a short answer to each question:

1. What is the AI output? What is the dispatcher's decision?
2. Identify two handoffs. What information should each recipient receive to perform their role?
3. A driver reports an outdated address. What additional information is needed before deciding what caused the issue?
4. Name one person or group affected by the workflow who may never see the AI application.
5. Write one fact from the scenario, one assumption you are making and one question you cannot yet answer.

You may use a diagram, a table or plain sentences. This is low-stakes **practice**, not formal assessment. If available, ask the text tutor to challenge your assumptions; otherwise compare your reasoning with Steps 03–06. Do not enter real customer, employee or other sensitive information.

## Step 08 — Who can decide, and what can we know? | Content block 4

**Authority** concerns who or what is permitted to make a decision or carry out an action. **Accountability** concerns who is answerable for decisions and outcomes. An individual may perform a step without being authorised to change the policy or data source that shapes it.

In the teaching scenario, the dispatcher can approve or change the suggested order. That is a stated assumption. It does not establish who owns the delivery policy, who approves the AI's use, or who investigates recurring problems. We need to ask.

A record can help us understand an event. For instance, an approval record may show that an order was approved. It may not, on its own, show what the dispatcher saw, whether the information was accurate or whether the review was meaningful. Likewise, a policy describing an approval does not by itself prove that approval happened in practice.

For now, the important skill is not to design every control. It is to recognise what the workflow tells us—and what evidence would be needed to know more. Later modules develop authority, controls and operational evidence in depth.

## Step 09 — Apply and check | Application and understanding check

Extend the system note you created in Lesson 1. Using the delivery case or the fictional college support-request example, add:

- At least three participants or components and their roles.
- Two handoffs, with the information moving between them.
- One recommendation, one decision and one subsequent action.
- One affected group outside the direct users.
- One possible exception and two questions that remain unanswered.

For the college scenario, assume only that an application suggests an order for reviewing support requests and staff decide what to review. Do not assume it makes admissions, grading or other decisions.

Now explain in your own words:

1. Why is a recommendation not the same as an approval or action?
2. Why might someone who never uses the AI still be affected?
3. What would you want to inspect before claiming that a review actually occurred?

If your answer depends on a fact not supplied in the scenario, mark it as an assumption or unknown. You may use the text tutor for support when available or review the lesson independently. This activity does not establish a formal pass mark.

## Step 10 — What to carry forward | Closure

An AI-enabled workflow is a chain of information, recommendations, decisions, handoffs and actions. A problem may become visible far from the model itself, and the right response begins with evidence rather than blame.

You have extended your initial system note into a workflow description. In the next lesson, you will use that work to create a **bounded use-case map**: a concise account of purpose, people, data, decisions, effects and unresolved questions.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Initial structural draft of the workflow lesson. |
| v1.0 | 2026-11-23 | Substantially expanded the learner-facing lesson, separated internal guidance and removed unvalidated timings. |
| v1.0 | 2026-11-23 | Founder approved the written lesson; locked content pending separate delivery and implementation review. |
