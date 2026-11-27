---
title: "AG M1 L3 — Understanding an AI Use Case"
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
  - "[[ag-m01-l02-ai-in-organisational-workflows-v1.0]]"
  - "[[academy-lesson-and-tutor-delivery-decision-v1.0]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/12_Programmes/01_AI-Governance-Programme/01_Modules/Module-01-AI-as-an-Organisational-System/lessons/ag-m01-l03-understanding-an-ai-use-case-v1.0.md"
tags: [academy, ai-governance, lesson]
---

# AG M1 L3 — Understanding an AI Use Case

**Working identity:** `ag-m01-l03` · **Lesson order:** 3 of 3 · **Master language:** English · **Primary capability:** GC1, introducing GC2 and GC3 · **Duration:** to be measured with representative learners.

> **Review and delivery note:** The numbered steps below are the proposed complete written learner lesson, not a voice-generation script. Metadata and this notice are internal authoring information, not learner-facing content. The Founder has approved this written content; implementation, timing and learner release remain subject to separate review and approval. A separate tutor script follows the lesson approval. Internal guidance is in [[ag-m01-l03-internal-guidance-v1.0]] and must not be automatically included in learner content or a voice-generation package. Step identifiers are working labels, not a tested frontend or database schema.

---

## Step 01 — “Our AI is governed” | Opening hook

A manager says, “Our AI delivery system is governed.” You are shown a screen with a route suggestion and an approval button. You are asked to confirm the manager's statement.

What do you actually know?

You have seen that the screen displays a suggestion and an approval button. You have not yet established what information was used, who is authorised to approve, whether the button was used, what happens after approval or how problems are handled. You also do not know whether the system is deployed or only being proposed.

The claim may turn out to be true, partly true or unsupported. The screen alone is not enough to decide.

**Pause and think:** Write down three things you would need to find out before making a judgment. Include one question about a person, one about information and one about a decision or action.

The delivery example in this module concerns **Harbour Dairy Distribution**, a fictional teaching case. It is not a description of Quintuple's actual systems or customers.

## Step 02 — A map before a verdict | Learning purpose

An **AI use-case map** is a structured description of a specific situation in which an AI capability is used. It helps you establish the purpose, people, information, outputs, decisions, actions, effects and unknowns before deciding what governance work is needed.

A use-case map is not itself a complete risk assessment, a legal opinion or proof that controls operate. It is a starting point for asking better questions.

By the end of this lesson, you should be able to:

1. Define a bounded purpose for an AI-enabled use case.
2. Map the relevant participants, information, AI output, decisions and actions.
3. Identify people who may be affected even if they do not use the AI application.
4. Distinguish scenario facts from assumptions and unresolved questions.
5. Explain what your map does—and does not—establish.

## Step 03 — Define a useful boundary | Content block 1

A **boundary** states what you are examining and what you are not yet examining. Without one, “map the organisation's AI” can become so broad that the learner cannot see a particular decision clearly. A boundary that is too narrow can hide the people or actions affected by that decision.

For Harbour Dairy, consider two possible descriptions:

- **Too broad for this first map:** “All dairy distribution activities, staff and technology.”
- **A useful starting boundary:** “An assistant suggests a delivery order, which a dispatcher reviews before an approved order is communicated to a driver.”

The second description still leaves questions. Does the driver have a way to report an issue? Where does the delivery information come from? Those questions may lead us to expand the boundary if the answers are necessary to understand the use case.

Now consider a boundary that is **too narrow**: “The text of the AI suggestion shown on a screen.” That excludes the approval, the driver and the shops that may be affected. It might describe a model output, but it does not describe the organisational use case.

A useful boundary is therefore neither “everything” nor “only the model.” It includes enough of the surrounding workflow to understand the intended decision and its consequences. What is enough depends on the use case.

## Step 04 — Build the map | Content block 2

A first map can use eight fields:

| Field | Question to ask |
|---|---|
| **Purpose and boundary** | What activity is supported, and where does this first map begin and end? |
| **Participants** | Who uses, manages or may be responsible for the activity? Which other systems participate? |
| **Inputs** | What information enters the application or model? What is known about its source and quality? |
| **AI output** | What does the AI component suggest, classify, generate or predict? |
| **Decision and authority** | Who or what decides what happens next, and what authority has actually been established? |
| **Actions and handoffs** | What happens after the decision, and what passes between participants? |
| **Affected parties** | Who might experience the result, including those who do not use the AI? |
| **Evidence and unknowns** | What is supported by the scenario, what is assumed, and what needs investigation? |

The fields connect. For example, an outdated input can influence an output; an output can influence a decision; a decision can lead to an action that affects someone else. The map should help the reader follow that chain, not merely fill eight boxes.

If an answer is unavailable, write “unknown” and add a question. An incomplete but honest map is more useful than a complete-looking map filled with unsupported claims.

## Step 05 — Worked example: Harbour Dairy | Worked example

For this example, assume the proposed application suggests a delivery order; a dispatcher can approve or change it; an approved order is then communicated to a driver. The case does not establish a deployed system, the quality of the data or how exceptions are resolved.

| Field | Working map | Basis |
|---|---|---|
| Purpose and boundary | Support a dispatcher in considering and communicating a delivery order. | Stated scenario. |
| Participants | Dispatcher and driver; an application and an AI component participate. The owner of the broader process has not been specified. | Partly stated; ownership unknown. |
| Inputs | Delivery information is available to the application. Specific sources and accuracy checks are unknown. | Stated at a high level; details unknown. |
| AI output | A suggested delivery order. | Stated scenario. |
| Decision | Dispatcher can approve or change the suggestion. | Stated assumption for this example. |
| Action and handoff | The approved order is communicated to a driver. The method of communication is unknown. | Partly stated. |
| Affected parties | Drivers and shops may be affected by the resulting delivery order. | Reasonable inference to investigate further. |
| Evidence and unknowns | Ask what information the dispatcher sees, who can correct an address and how an exception is handled. | Open questions, not established controls. |

Notice how the **basis** column prevents a plausible idea from becoming an asserted fact. The map says an approved order is communicated; it does not claim the AI automatically sends it. It identifies a question about correcting addresses; it does not claim a correction process exists.

## Step 06 — Facts, assumptions and evidence | Content block 3

A **scenario fact** is something supplied in the exercise or verified for the real use case being examined. An **assumption** is a proposition you are using without sufficient evidence. An **unknown** is something you have not established and need to investigate.

For a real system, possible evidence might include a documented workflow, an interview with a responsible person, a configuration review, a decision record or an observation of the process. Each has limits. A design document may show that an approval step was intended. An operational record may help establish that an approval occurred on a particular occasion. Neither automatically proves that review is meaningful or consistently effective in all cases.

This distinction protects the learner from two mistakes:

1. **Overclaiming:** “The approval button proves a human reviewed every decision.”
2. **Inventing certainty:** “There is definitely no escalation process,” when no information about escalation has been provided.

A better statement is: “The screen shows an approval button. We need to determine who can use it, what they can review and how the approval is recorded.”

When dealing with an actual organisation, use only authorised information and appropriate permissions. For this course activity, use the fictional scenarios; do not enter real customer, employee, student or other confidential data.

## Step 07 — Practice: a different context | Practice activity

A fictional college is considering an application that suggests the order in which staff should review student support requests. Staff decide what to review. No further facts are provided.

Create a short first map:

1. Write a bounded purpose in one sentence.
2. Name one likely user and two groups who might be affected. Mark any guesses as assumptions.
3. Identify the suggested output and the stated human decision.
4. Write three questions about data, authority or escalation.
5. State two things you cannot conclude from the description.

Do not assume the application makes admissions, grading or disciplinary decisions. Those activities are outside the facts supplied. If you think an additional role or process might exist, label it as an assumption to check.

This is low-stakes **practice**, not formal assessment. If available, use the text tutor to examine one assumption; otherwise compare your work with the eight fields in Step 04. Avoid entering real student or organisational data.

## Step 08 — Apply: prepare your use-case map | Application activity

Return to your notes from Lessons 1 and 2. Use the fictional delivery case or fictional college case and complete this template. You may write in sentences or create a simple diagram and supporting notes.

| Field | Your description | Known, assumed or unknown? | Evidence or question to resolve it |
|---|---|---|---|
| Purpose and boundary | | | |
| Participants and roles | | | |
| Inputs and sources | | | |
| AI output | | | |
| Decision and authority | | | |
| Actions and handoffs | | | |
| Affected parties | | | |
| Other unknowns | | | |

Review the result using four questions:

- Does the map distinguish a suggestion from a decision and an action?
- Does it include someone affected outside the direct user group?
- Have you identified a meaningful handoff rather than only the AI screen?
- Can a reader tell what is supported and what you still need to investigate?

If a field is unknown, leave it clearly labelled and write a useful question. The map is a **practice artefact**. It may support later learning, but completing it is not automatically a formal Applied Project or certification requirement.

## Step 09 — Understanding check | Check and reflection

Answer in your own words:

1. What is inside your use-case boundary, and what have you deliberately left outside it?
2. Identify one assumption in your map and explain how you would investigate it.
3. Why does a description of an approval control not prove that the control operates effectively?
4. If a person never uses the AI application, why might they still belong in your use-case map?

Revisit the worked example or request appropriate text-tutor support when available if you need another explanation. No formal pass mark, time lock or automatic progression rule is established by this lesson.

## Step 10 — Module closure | Closure

You began by looking beyond the model. You then traced a workflow and its handoffs. Finally, you built a bounded map of a use case, its people, information, decisions, effects and unknowns.

That map is a starting point for governance work—not a conclusion that the system is safe, compliant or adequately controlled. In the next module, we will examine governance and accountability more closely: who is responsible, what decisions they can make and how those responsibilities connect across an AI system's lifecycle.

Keep your practice map available for later learning if the platform supports it. This lesson does not establish how learner artefacts will be stored or shared.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Initial structural draft of the use-case mapping lesson. |
| v1.0 | 2026-11-23 | Substantially expanded the learner-facing lesson, separated internal guidance and removed unvalidated timings. |
| v1.0 | 2026-11-23 | Founder approved the written lesson; locked content pending separate delivery and implementation review. |
