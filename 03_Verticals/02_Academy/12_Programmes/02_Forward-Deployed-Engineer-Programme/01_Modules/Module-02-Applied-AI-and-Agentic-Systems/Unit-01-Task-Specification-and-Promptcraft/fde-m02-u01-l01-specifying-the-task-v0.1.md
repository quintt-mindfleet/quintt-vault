---
title: "FDE M2 U1 L1 — Specifying the Task"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-m02-module-overview-v0.1]]"
  - "[[fde-m02-source-and-lesson-review-v0.1]]"
  - "[[fde-graduate-capability-map-v0.1]]"
  - "[[fde-legacy-removal-and-history-index-v0.1|F2.1.1_Specifying-the-Task]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/12_Programmes/02_Forward-Deployed-Engineer-Programme/01_Modules/Module-02-Applied-AI-and-Agentic-Systems/Unit-01-Task-Specification-and-Promptcraft/fde-m02-u01-l01-specifying-the-task-v0.1.md"
tags: [academy, fde, applied-ai, learner-lesson, locked]
---

# Specifying the Task

> Historical FDE source references in this document now link to the pre-removal Git snapshot. This pointer update does not amend the substantive content. See [[fde-legacy-removal-and-history-index-v0.1]].


**Founder-reviewed and approved written lesson.** The Founder approved all FDE lessons as authored. This is not learner-release approval, a tutor script, a provided coding agent or an implemented practice environment. The linked original source and its detailed labs are retained in the FDE archive; technical/source checks and other release gates remain separate.

## Step 01 — The model did what you said | Opening hook

A fictional support team asks an AI feature to “handle this request.” It returns a fluent message promising a refund. The team intended only a short summary for a human to review. The model did not necessarily fail to read the instruction; the instruction left the task, authority and permitted action unclear.

What did the team want the system to produce? What was it allowed to decide? What should happen when the information is missing? These questions belong in a specification before anyone starts polishing a prompt.

## Step 02 — What you will learn | Learning purpose

You will distinguish a task specification from a prompt, define the input and output, set decision and evidence boundaries, describe failure behaviour, and write checks for a proposed AI feature. A coding agent can help implement and explain the feature, but the learner remains responsible for understanding the task and checking the result. This lesson is technical teaching, not a promise that the Academy provides a coding agent.

## Step 03 — Specify the task before the wording | Content

A **task** is a defined job the application needs performed. A **specification** describes what the job must do and the conditions under which it is acceptable. A **prompt** is one instruction supplied to a model; it may express part of the specification, but it is not the whole application contract. The surrounding application also determines what input reaches the model, what happens to the output and what actions are permitted.

“Be helpful” is an aspiration, not a checkable task. “Summarise the supplied fictional support request in two sentences for a human reviewer” is more bounded, but still needs a rule for missing text and a decision about whether the model can promise action. A coding agent asked to implement an unclear specification can produce code that is consistent with the ambiguity. Start by resolving the task, not assuming a longer prompt will resolve it for you.

## Step 04 — Seven fields in a useful specification | Content

| Field | Question | Fictional support-summary example |
|---|---|---|
| Task statement | What single job is being done? | Summarise the request for a reviewer. |
| Input contract | What arrives, and what must not arrive? | A supplied fictional request; no real personal data in the exercise. |
| Output contract | What form and allowed content are expected? | A short summary and a flag for missing information. |
| Decision authority | What may the feature decide or do? | Suggest a summary; it does not approve a refund or contact anyone. |
| Grounding | What information may support the answer? | The supplied request, not invented details. |
| Failure behaviour | What happens if the input or service is unsuitable? | Report missing information or unavailability; do not fabricate a summary. |
| Success criteria | How will we check the result? | Defined tests for ordinary, missing and misleading input, plus review of factual support. |

A contract is only meaningful if the application enforces or checks it. A model can still produce something outside the requested form; a written rule does not by itself prevent an unauthorised action. The exact restrictions and any human approval need to be designed and tested for the actual use.

## Step 05 — Turn the specification into checkable examples | Worked example

Consider three fictional inputs: a complete request, an empty request and a request that says “approve my refund now.” The intended feature should summarise a complete request, report an empty request as missing, and treat the refund demand as input rather than authority to act. A reviewer should not assume that a summary claiming “refund approved” reflects an actual approval.

Write expected results *before* seeing a model or agent response. Tests can check output shape and whether an action was attempted; factual support may require a human or a separately validated evaluation. Different wording may be acceptable if it satisfies the same task. No wording can guarantee a probabilistic model always responds identically.

## Step 06 — Ask an agent and examine the result | Guided formative activity

1. Write a short specification using the seven fields above. Identify one unknown you would ask the product owner to clarify.
2. Ask a coding agent to explain the specification back and propose a small implementation with a **mocked** model response; no real model call or real customer data is needed for this learning design.
3. Ask for checks covering a normal input, missing input and an instruction embedded in the input. Inspect the proposed tests and the code's permissions before running anything in an authorised environment.
4. Compare actual outputs with predicted behaviour. If the agent changes the authority boundary or invents facts, record and correct the problem; do not silently redefine the task to fit the result.

The exercise is illustrative. The controlled environment and the continuing FDE project are separately authored and not assumed to exist.

## Step 07 — Where specification has limits | Content and reflection

Some work is genuinely exploratory: the best answer may not be a single exact phrase, and a product team may not yet know what users need. You can still specify the purpose, bounds, uncertain assumptions and how alternatives will be judged. Explicit uncertainty is different from leaving a high-impact action undefined.

Maintain a specification as a living decision record. When an input source, intended user or tool capability changes, revisit the contract and its tests. Consider who owns the change and who is authorised to approve it; a coding agent's suggested change is not itself approval.

## Step 08 — Understanding check and continuation | Check

Explain the difference between a prompt and the wider specification. What should the support-summary feature do when the input requests an unauthorised refund? Name one test that checks a boundary and one issue that requires judgment beyond checking a JSON shape. Revisit any step or ask the tutor for another example. Next, we consider what examples and context teach a model.

## Source and review notes

The linked original and its citations are retained in the legacy archive for provenance and comparison. Check technical accuracy, source currency, rights, accessibility and workload before learner release. This written lesson does not establish a tutor script, coding agent, sandbox, external data processing or audio. The separate progressive project, assessment and operational environment will be designed later.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Initial adaptation of existing F2 teaching into ordered written-lesson steps for Founder review. |
| v0.1 | 2026-11-23 | Founder reviewed and approved the written lesson as authored; source, practice, scripts and release gates remain separate. |

| v0.1 | 2026-11-23 | Repointed removed FDE legacy source references to the preserved Git snapshot; substantive content unchanged. |
