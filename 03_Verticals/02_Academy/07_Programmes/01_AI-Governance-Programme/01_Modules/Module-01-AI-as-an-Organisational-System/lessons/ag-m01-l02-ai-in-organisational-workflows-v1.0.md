---
title: "AG M1 L2 — AI in Organisational Workflows"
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
  - "[[ag-m01-l01-beyond-the-model-v1.0]]"
  - "[[ag-m01-l03-understanding-an-ai-use-case-v1.0]]"
  - "[[academy-lesson-experience-and-content-blueprint-v1.0]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/01_Modules/Module-01-AI-as-an-Organisational-System/lessons/ag-m01-l02-ai-in-organisational-workflows-v1.0.md"
tags: [academy, ai-governance, lesson, draft]
---

# AG M1 L2 — AI in Organisational Workflows

**Content identity:** `ag-m01-l02` (working label) · **Order:** 2 of 3 · **Master language:** English · **Estimated learner time:** 120 minutes, unvalidated · **Capability:** GC1, with an introduction to GC2.

**Authoring notice:** Draft English master lesson, not learner-approved or an executable schema. Internal review guidance must be separated before future publishing. No formal assessment, pass mark, time lock or faculty-reviewed milestone is established. No coding is required.

**Lesson outcomes:** trace an information-to-action workflow; identify people, decisions, handoffs and affected parties; distinguish recommendation, approval and execution; and recognise where evidence or authority is unknown.

**Case:** Harbour Dairy Distribution is fictional. In this lesson, assume it is considering a tool that displays a suggested delivery order to a dispatcher. The dispatcher reviews it; only an approved order is then communicated to the driver. We do not know what information the dispatcher sees, whether drivers can challenge an order, or how approval is recorded. These are scenario assumptions, not claims about an actual deployment.

## Step 01 — Opening hook | `opening_hook` | 8 min

The suggested delivery order looks reasonable. The dispatcher approves it. A driver later reports that a shop was missed because an address was outdated.

Is the issue “the AI made a mistake,” “the data was wrong,” “the dispatcher failed,” or something else? You cannot decide from these facts alone. Write down two possible explanations and one question you would ask before assigning responsibility.

## Step 02 — Purpose | `learning_purpose` | 7 min

An AI output passes through a workflow: information is collected, suggestions are produced, people or systems make decisions, and an action can affect others. In this lesson you will trace that chain rather than treating the model as the whole organisation.

## Step 03 — Content block: follow the workflow | `content_block` | 18 min

A **workflow** is a connected set of activities used to achieve an outcome. In a delivery workflow the outcome might be a route for a day's orders. The chain may include:

1. An order is received or updated.
2. Information about orders and deliveries is made available to an application.
3. An AI component produces a suggestion.
4. An authorised person or system decides what to do.
5. A delivery instruction is communicated.
6. A driver acts and records an outcome or exception.

Do not assume these are the actual steps in every organisation. In particular, determine who supplies information, what data may be missing, and whether a later system can act automatically. A handoff is the point where information, work or responsibility passes between people or systems. Handoffs are important places to ask what is known, what may be lost and who can resolve an exception.

## Step 04 — Worked example: a decision is not a delivery | `worked_example` | 15 min

For the fictional case:

```text
Orders and delivery information
    → application prepares a request
    → AI suggests an order
    → dispatcher reviews and approves or changes it
    → approved order is communicated to driver
    → driver delivers or reports an exception
```

The AI suggestion is not the same as the dispatcher's decision, and the decision is not the same as a completed delivery. The driver and shop are affected even if they never interact with the AI. If the address was outdated, the issue may involve a data update, a handoff, an application design, the decision process or more than one factor. We need evidence to understand what happened.

## Step 05 — Practice: find decisions and handoffs | `practice_activity` | 20 min

Use the fictional flow above and answer:

1. Identify the model output, the human decision and the operational action.
2. Identify two handoffs and what information each recipient needs.
3. Who may be affected but not directly use the AI application?
4. Where could a person raise an exception? What do we not yet know about whether they can?
5. Write one assumption and one question for the person responsible for the workflow.

Draw the flow with words and arrows or describe it in plain language. Either is acceptable.

## Step 06 — Content block: authority and evidence | `content_block` | 15 min

**Authority** concerns who or what is permitted to make a decision or perform an action. **Accountability** concerns who is answerable for relevant decisions and outcomes. They are related, but a person may perform an activity without having authority to change all of the rules around it.

Ask: who can approve a delivery order? Can the dispatcher change an AI suggestion? Can a driver report that an instruction is not feasible? Who investigates recurring issues? We must establish the answers for the use case, not assign roles based on job titles alone.

A record of a decision may help explain what happened, but a design document or a screenshot alone does not prove a control operated correctly. Later modules address governance evidence and monitoring in detail.

## Step 07 — Apply and discuss | `application_task` | 25 min

Extend the map you began in Lesson 1. Add:

- At least three participants or system components and their roles.
- Two handoffs, including what moves between them.
- One decision and one operational action.
- One affected person or group outside the direct users.
- Two unknowns and who might be able to clarify them.

You may use the Harbour Dairy case or the fictional college support-queue scenario. In the college example, do not assume the AI decides admissions or grades; define the bounded support-request use case. Use tutor support to challenge one unclear handoff, or review independently with the list above. Do not include real personal or confidential organisational information.

## Step 08 — Understanding check and closure | `understanding_check` | 12 min

Answer:

1. What is the difference between a recommendation, an approval and an operational action?
2. Why might someone who never uses the AI application still be affected by it?
3. What evidence would you request to understand whether a decision was reviewed?

**Takeaway:** Governance follows the complete chain of information, authority and action. In [[ag-m01-l03-understanding-an-ai-use-case-v1.0]] you will bring those elements into a bounded use-case map.

---

## Internal review guidance — not learner-facing

**Practice feedback:** In the stated case, AI produces a suggestion; the dispatcher approves or changes it; communication to the driver and the delivery are distinct subsequent actions. Examples of handoffs include the application's suggestion to the dispatcher and the approved order to the driver. A shop can be affected without using the tool. Whether drivers can challenge an order and how approval is recorded are explicitly unknown. Accept alternative interpretations supported by the scenario; avoid blaming a person or model without evidence.

**Tutor boundaries:** Work within the stated fictional facts, challenge unsupported assumptions and help the learner distinguish a decision from an action. Do not make a formal competence judgment, reveal private conversations or claim faculty reviewed them. Offer an independent review path if tutor interaction is unavailable; exact non-AI experience remains to be designed.

**Sources and review:** Quintuple-authored conceptual content aligned to [[academy-lesson-experience-and-content-blueprint-v1.0]] and [[ag-graduate-capability-map-v1.0]]; the fictional case is not evidence of a deployed system. Check terminology, accessibility, rights and timing before approval. Internal guidance requires separate access and publishing treatment.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Initial draft of the workflow lesson with a fictional case, guided practice and internal review guidance. |
