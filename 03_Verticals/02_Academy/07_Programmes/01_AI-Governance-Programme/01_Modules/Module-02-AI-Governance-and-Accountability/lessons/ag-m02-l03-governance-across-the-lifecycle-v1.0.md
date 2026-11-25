---
title: "AG M2 L3 — Governance Across the AI Lifecycle"
type: vertical-kb
status: locked
canon_version: v1.0
version: v1.0
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[ag-m02-module-overview-v1.0]]"
  - "[[ag-m02-l02-accountability-and-authority-v1.0]]"
  - "[[ag-graduate-capability-map-v1.0]]"
  - "[[academy-lesson-and-tutor-delivery-decision-v1.0]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/01_Modules/Module-02-AI-Governance-and-Accountability/lessons/ag-m02-l03-governance-across-the-lifecycle-v1.0.md"
tags: [academy, ai-governance, lesson]
---

# AG M2 L3 — Governance Across the AI Lifecycle

**Working identity:** `ag-m02-l03` · **Order:** 3 of 3 · **Master language:** English · **Primary capability:** GC2, introducing GC8 · **Duration:** to be measured.

> **Review and delivery note:** The numbered steps are the proposed written learner lesson. Metadata and this note are internal authoring information. The Founder has approved the written lesson; learner release, timing and implementation remain subject to separate review. A separate tutor script follows lesson approval. Internal guidance is in [[ag-m02-l03-internal-guidance-v1.0]] and must not automatically appear in learner content or an audio-generation package. Step identifiers are working labels, not a validated frontend or database schema.

---

## Step 01 — Approved once, governed forever? | Opening hook

The fictional Harbour Dairy Distribution has approved a limited trial of an assistant that suggests delivery orders. Before the trial, the company recorded who could approve each suggested order. Three months later, the company wants to use the tool for a different distribution area with different delivery patterns.

A manager says, “The trial was approved, so we do not need another review.”

Another colleague asks: “Has the use changed? Do the original data, responsibilities and checks still fit? What did we learn from the trial?”

**Pause and think:** Is approval for one situation necessarily sufficient for another? Write two facts you would want to examine before deciding. This fictional case does not establish that a real pilot or a successful trial occurred.

## Step 02 — What you will learn | Learning purpose

AI governance is not an approval document created once and then forgotten. An organisation's purpose, data, technology, people and operating environment can change. Those changes can make an earlier decision or control unsuitable.

In this lesson, you will follow governance across planning, building or acquiring, deployment, operation, review and retirement. You will identify questions, possible evidence and decisions at each stage. These stages are a **teaching model**, not a claim that every organisation or external framework uses exactly these names or follows a single linear path.

## Step 03 — Plan: decide what problem to solve | Content block 1

At **planning**, the organisation defines the intended use, the decision or activity AI may support and the people potentially affected. It should ask whether the use is appropriate, who will be accountable and what information is needed before committing to a design.

For the fictional delivery assistant, useful planning questions include:

- What outcome is the tool intended to improve: route preparation time, reliable delivery, or both?
- Which decisions remain with the dispatcher, and which actions could the application perform?
- What delivery information is needed, and who can confirm its suitability?
- Which shops, drivers and staff may be affected if the suggestion is incorrect?
- Who can authorise a trial, and what would cause the organisation to stop or reconsider it?

A written use-case description can help communicate these decisions. But writing a plan is not the same as verifying that inputs are suitable or that people can perform the responsibilities assigned to them.

## Step 04 — Build or acquire: design and test for the intended use | Content block 2

An organisation may build an application itself, buy one, or combine external services with its own workflow. In all cases, the organisation needs to understand enough about the intended use, limitations, data and responsibilities to make an informed decision.

At this stage, questions might include:

- Does the application present the information a reviewer needs?
- Can the reviewer change or reject a suggestion and report a concern?
- Are tests representative of the intended workflow and sufficiently documented?
- What limitations, dependencies or unresolved issues remain?
- Who can decide whether those issues are acceptable for a limited trial?

A successful demonstration on one example does not establish reliable operation in all circumstances. Likewise, a supplier's statement about a capability is useful input, but the organisation still needs to determine what evidence is appropriate for its own use case. Detailed testing methods and risk controls belong to later lessons.

## Step 05 — Deploy: make an explicit decision to begin | Content block 3

**Deployment** is the point at which the system begins being used in its intended environment. Before beginning, an authorised person or group should understand the scope of use, known limitations, responsibilities and conditions for stopping or escalating issues.

For the fictional trial, a deployment decision might specify that the assistant will suggest delivery orders for one area, that a dispatcher reviews each suggestion, and that issues are reported through a defined route. These are possible design choices for the exercise—not evidence that the company has implemented them.

An approval should describe what it covers. Permission for a limited trial is not automatically permission for broader use, different data or automatic actions. The organisation should decide what changes require review; the correct boundary depends on the use case.

## Step 06 — Operate and review: observe, respond, learn | Content block 4

During **operation**, people and systems use the application. The organisation needs a way to notice relevant issues, respond to exceptions and understand whether its assumptions continue to fit.

Suppose a driver reports repeated address errors. The organisation should not simply record that “AI is unreliable” without investigation. It may need to examine the input data, application, decision process and handoffs. The person responsible for the process needs to know when an issue should be escalated, paused or resolved.

During **review**, responsible people examine evidence from operation and decide whether changes are needed. A review might ask whether the intended purpose is being met, whether people can exercise their responsibilities, whether incidents have exposed a gap, or whether the system's use has changed.

A record that a review was scheduled is not the same as evidence that an effective review occurred. Equally, an isolated operational record does not necessarily establish that a control works consistently. Appropriate evidence and frequency depend on the use case and should be defined later.

## Step 07 — Change and retirement | Content block 5

A system can change after it is deployed: a new data source may be introduced, a model or application may be updated, users may change, or the system may be used for a new purpose. Not every change carries the same impact. The organisation needs a way to identify meaningful changes and decide who reviews them.

**Retirement** means ending a particular use of the system or component. The organisation may need to communicate the change, arrange an alternative process and decide what happens to relevant records and access under applicable policy. This lesson does not specify a universal retention rule or legal requirement.

The lifecycle is not a one-way conveyor belt. An issue during operation can lead back to planning or design. A proposed expansion can require review before further deployment. A review may result in changes, continued use under defined conditions, or stopping a use. Human accountability continues across those decisions.

## Step 08 — Worked example and practice | Worked example and practice

Return to Harbour Dairy's proposed expansion to a new area:

| Point | Possible question | Evidence or decision still needed |
|---|---|---|
| Plan the expansion | Are the delivery patterns and affected shops different? | Define the new scope and who is affected. |
| Build/acquire | Does the existing application have suitable data and limitations for the new area? | Inspect relevant information and tests. |
| Deploy | Who can approve the expanded use, and under what conditions? | Record an authorised decision and unresolved concerns. |
| Operate | How will drivers and dispatchers report an issue? | Establish and test the reporting route. |
| Review | What was learned from the trial and the new use? | Review appropriate operational evidence. |
| Retire or change | What happens if the use no longer fits its purpose? | Decide who can pause, change or end it. |

These are teaching questions, not evidence of actual controls. For practice, choose **two** points in the table. For each, propose a question, identify a role that might need to answer it, and state one piece of information you would seek. Mark proposed roles as assumptions until confirmed.

An alternative is the fictional college support-request application from the previous lesson: imagine staff want to extend it to a new support team. What has changed, and who should review the proposed expansion? Do not assume it makes admission or grading decisions.

## Step 09 — Apply and check | Application and reflection

Add a lifecycle note to your fictional use-case map:

1. State the initial purpose and scope.
2. Identify one question before use begins and one during operation.
3. Describe a change that could make the original assumptions unsuitable.
4. Identify an unknown decision owner or escalation route.
5. State what you cannot conclude without further evidence.

Then explain: Why does a prior approval not necessarily cover a changed use? What is the difference between a planned review and evidence that a review occurred?

This is formative practice, not a formal assessment or approved certification requirement. Use the text tutor for support when available, or revisit the lesson and worked example. Do not enter real confidential or personal information.

## Step 10 — Module closure | Closure

Across this module, you have examined what governance does, how authority and accountability differ, and why oversight continues across an AI system's lifecycle.

A useful governance approach is not a promise of zero risk or a one-time document. It connects purpose, responsible people, decisions, controls and evidence—and revisits them when the system or its context changes.

The next module develops **AI risk literacy**: identifying and prioritising risks and considering how they might be treated. Your use-case, decision-rights and lifecycle notes are starting points for that work, not evidence that a real system has been assessed or approved.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Initial complete written lesson draft on governance throughout the AI lifecycle. |
| v1.0 | 2026-11-23 | Founder approved and locked this module document; delivery and unresolved operational decisions remain separate. |
