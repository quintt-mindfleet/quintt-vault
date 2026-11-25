---
title: "AG M1 L1 — Beyond the Model"
type: vertical-kb
status: draft
version: v1.0
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[ag-m01-module-overview-v1.0]]"
  - "[[ag-graduate-capability-map-v1.0]]"
  - "[[ag-m01-l02-ai-in-organisational-workflows-v1.0]]"
  - "[[academy-lesson-experience-and-content-blueprint-v1.0]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/01_Modules/Module-01-AI-as-an-Organisational-System/lessons/ag-m01-l01-beyond-the-model-v1.0.md"
tags: [academy, ai-governance, lesson, draft]
---

# AG M1 L1 — Beyond the Model

**Content identity:** `ag-m01-l01` (working label) · **Order:** 1 of 3 · **Master language:** English · **Estimated learner time:** 120 minutes, unvalidated · **Capability:** GC1.

**Authoring notice:** This is a draft English lesson with ordered steps, learner text, practice and review guidance. Step IDs and types are illustrative content-as-code labels, not an approved machine-readable schema. The internal-only review notes at the end must be separated from approved learner content before any future publication or ingestion. No formal assessment, score, time lock or faculty-reviewed milestone is established. No coding is required.

**Lesson outcomes:** distinguish an AI model from an application and the organisation's wider system; identify inputs, outputs and decision points; explain why a model output is not automatically an authorised action; and state what remains unknown.

**Case:** Harbour Dairy Distribution is fictional and is not Quintuple's pilot. The company is considering an AI assistant to help a dispatcher plan deliveries. We do not assume the assistant is deployed, makes decisions independently or has any particular access.

## Step 01 — Opening hook | `opening_hook` | 8 min

A dispatcher receives a suggestion: “Deliver to Route B before Route A.” The suggestion appears in a familiar chat interface. A colleague says, “The AI has decided the route.”

**Consider:** Has a route actually been decided? What else would you need to know? Write two questions. For example, you might ask who reviews the suggestion or whether a vehicle is dispatched automatically. There is no need to know the technology yet.

## Step 02 — Purpose | `learning_purpose` | 7 min

Using an AI tool is a starting point, but governance requires us to look beyond the tool's interface. In this lesson you will learn to see the difference between the model, the application around it and the organisational system in which people make decisions and actions have consequences.

A useful result is not simply “I can name an AI tool.” It is “I can explain where the output came from, how it enters a workflow and what happens next.”

## Step 03 — Content block: what the model does | `content_block` | 18 min

An **AI model** is a component that produces an output from inputs according to its design and training. Depending on the model and task, the output might be a generated text, a classification, a forecast or another result. A conversational model can produce a plausible response without knowing whether it is correct in a particular business situation.

A model is not automatically the screen, the business policy, a human decision-maker or the database from which an application retrieves information. It may be one component in a larger arrangement. The fact that a response sounds confident is not evidence that the data used is current or that the recommendation is appropriate.

For Harbour Dairy, a model might help generate a suggested route. We do not yet know its inputs, limitations, provider or how the suggestion is used. Those are questions to investigate, not gaps to fill with assumptions.

**Pause:** Is “the model suggested Route B” the same statement as “a vehicle has been sent to Route B”? Explain the difference.

## Step 04 — Worked example: model, application and system | `worked_example` | 15 min

Consider three levels of description:

1. **Model:** a component produces a suggested ordering from information supplied to it.
2. **Application:** a user interface collects information, sends a request to the model and displays a suggestion. Other software may retrieve data or apply rules; we must verify what this application actually does.
3. **Organisational system:** people, data, application, decisions, policies and operational actions interact. A dispatcher may review a suggestion; a driver may receive an approved route; shops may be affected by delivery timing.

These are analytical distinctions, not a claim that every application has the same architecture. The application may use more than one model, other software, or no model for some tasks. The organisation may have written or unwritten practices. Our job is to ask what exists in the defined use case.

## Step 05 — Practice: sort and explain | `practice_activity` | 20 min

For each statement, identify whether it most directly describes a **model output**, an **application feature**, a **human decision/action**, or **information still unknown**. Explain why. A statement may involve more than one category; justify your choice.

A. The assistant displays a proposed delivery order on a screen.

B. The dispatcher decides whether to accept the proposal.

C. The model generates a suggested order from supplied inputs.

D. We have not established whether a driver receives an update automatically.

**Reflect:** Which of these could affect the shops, and through what chain of events?

## Step 06 — Content block: suggestion versus action | `content_block` | 15 min

A **suggestion** is information offered for a decision. An **action** changes something: for example, sending a delivery instruction, changing a record or triggering a payment. A suggestion can still influence a consequential action even when it does not execute that action itself.

The same model output can be used in different ways. In one workflow, the dispatcher checks the route and decides whether to use it. In another, software could be configured to send an instruction automatically. These are different governance situations, even if the model output is identical.

Do not assume the human review is meaningful just because a person is present. Ask what the person can see, whether they have time and authority to disagree, and what happens when they do. We will examine accountability and controls more deeply in later modules.

## Step 07 — Apply and discuss | `application_task` | 25 min

Choose one scenario:

- **Harbour Dairy:** the assistant proposes a delivery order.
- **Alternative:** a college uses an AI application to suggest which student support requests should be reviewed first.

Create a four-row note: **model output**, **application**, **human decision**, **possible action or effect**. Mark each item as **known**, **assumed** or **needs investigation**. Include one person or group who may be affected.

If using the tutor, ask it to challenge one assumption, not to invent facts. If tutor support is not available, review your note against the questions above or discuss it with a permitted learning partner. Do not enter real personal, student, customer or employer information.

## Step 08 — Understanding check and closure | `understanding_check` | 12 min

Answer in your own words:

1. How is an AI model different from an AI application?
2. Why can a recommendation have consequences even if a human makes the final decision?
3. Name two things you would need to find out before describing the full system.

**Takeaway:** AI governance begins by understanding the system and its context, not by assuming a model output is an authorised decision. In [[ag-m01-l02-ai-in-organisational-workflows-v1.0]] we will trace how information and decisions move through a workflow.

---

## Internal review guidance — not learner-facing

**Step feedback, not formal answer key:** A's visible screen is an application feature; B is a human decision; C is a model output; D is an unknown. More than one layer can be relevant if the learner explains the relationship. In the understanding check, look for a distinction between a model component and the application surrounding it, an explanation of influence on human action, and specific unknowns such as data source, authority or whether action is automated. If reasoning is incomplete, suggest reviewing Steps 04–06; do not assign a formal pass/fail outcome.

**Tutor boundaries:** Ask one clear follow-up at a time; use only the fictional facts provided; recognise reasonable alternative answers; distinguish observed content from inference; do not claim to be faculty or report private conversations to a sponsor. If a learner introduces sensitive information, avoid seeking more and direct them to an approved support/privacy route once defined. Tutor access and feedback mechanisms remain future design work.

**Sources and review:** This foundational explanatory framing is Quintuple-authored teaching material informed by the Academy's [[academy-lesson-experience-and-content-blueprint-v1.0]] and [[ag-graduate-capability-map-v1.0]], not a verbatim external standard. Verify factual descriptions, accessibility, terminology and learning timings before approval. The case is fictional. Internal feedback must be classified separately from learner-facing content during eventual publishing.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Initial draft of the ordered first lesson, scenario, practice, tutor boundaries and internal review guidance. |
