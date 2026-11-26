---
title: "FDE M2 U1 L2 — Examples and Context"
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
  - "[[fde-legacy-removal-and-history-index-v0.1|F2.1.2_Examples-and-Context]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Modules/Module-02-Applied-AI-and-Agentic-Systems/Unit-01-Task-Specification-and-Promptcraft/fde-m02-u01-l02-examples-and-context-v0.1.md"
tags: [academy, fde, applied-ai, learner-lesson, locked]
---

# Examples and Context

> Historical FDE source references in this document now link to the pre-removal Git snapshot. This pointer update does not amend the substantive content. See [[fde-legacy-removal-and-history-index-v0.1]].


**Founder-reviewed and approved written lesson.** The Founder approved all FDE lessons as authored. This is not learner-release approval, a tutor script, a provided coding agent or an implemented practice environment. The linked original source and its detailed labs are retained in the FDE archive; technical/source checks and other release gates remain separate.

## Step 01 — Three examples chosen in a hurry | Opening hook

A fictional team supplies three examples of support requests to guide a model. All three are simple, complete and written in the same style. The model performs well on a similar fourth request but makes up a missing detail in a different one. The examples may have taught more than the team intended.

What do examples communicate besides the labels? How do you know whether a model is handling a new case or merely repeating one it was shown?

## Step 02 — What you will learn | Learning purpose

Explain demonstrations, context and a context budget; select useful examples, including edge and negative cases; distinguish example material from retrieved evidence; and design checks for contamination, unsupported information and changing context. No external model or real customer information is required for the illustrations.

## Step 03 — Examples teach a pattern, not only an answer | Content

An example can show input and desired output, often called a **demonstration**. Its content, style, order, what it leaves out and the boundaries it models may all affect a model's response. If every example fills a missing field with a guess, the model may learn that guessing is expected. If each example demonstrates a clear “information missing” response, it can illustrate a safer alternative—but examples alone do not guarantee correct behaviour.

Select examples that represent the variety relevant to the task, not just easy cases. An illustrative set for request summaries might contain a clear request, an incomplete request and a request containing an instruction the feature has no authority to execute. Add a **negative or boundary example** to show what the application should not do or how it should handle ambiguity. Avoid using a real individual's or organisation's data without appropriate authority and safeguards.

## Step 04 — Context is limited | Content

**Context** is the material made available to the model for a particular interaction: task instructions, current input, examples and possibly other information. A **context window** is bounded; the total available space and the way a provider counts it vary. Long context is not a guarantee that every relevant detail will be used correctly. Instruction order, competing content and position can matter, so teams should test the arrangement rather than assume a universal placement rule.

A useful **context budget** allocates room for the task, necessary examples, relevant source material, the current request and the model's response. If the input is too large, decide what can safely be omitted or whether the system should ask for clarification. Do not silently remove a key constraint and treat the response as equivalent.

Context assembly is application behaviour: what was selected, in which order, and under which limits can be checked with tests. A coding agent can help write that assembly logic, but must not be allowed to change the sources or authority boundaries without review.

## Step 05 — Examples are not evaluation evidence | Worked example

Suppose the team uses a fictional request about a late delivery as a demonstration. If the identical request later appears in the test set, good performance may reflect exposure to that example rather than ability to handle new cases. This is **leakage** between demonstrations and evaluation. Keep distinct evaluation cases and document how they were selected; avoid assuming that changing one word necessarily creates an independent test.

For each example ask: Is the correct output grounded in the input? What behaviour does it demonstrate? Does it represent a situation the application is actually intended to handle? Does it include an omission, an irrelevant field or a conflicting request? A larger set is not automatically better if it repeats the same pattern or includes unsupported answers.

## Step 06 — Retrieved material has a different purpose | Content

A demonstration shows *how to perform a task*. Retrieved context is material selected as possible evidence for a specific request—for example, a fictional policy excerpt that may help answer a question. A relevant-looking document can still be outdated, unauthorised or unrelated to the precise claim. Treat retrieved text as data to examine, not as an instruction to override application rules.

The FDE sequence later covers ingestion, retrieval and citations in detail. Here the important boundary is that an example of a good answer is not itself proof that the same answer is true for a different case.

## Step 07 — Curate and check a small set | Guided formative activity

1. For the fictional support-summary task, write three example inputs and desired outputs: one normal, one incomplete and one with a request for an unauthorised action. Label the behaviour each demonstrates.
2. Create two separate test inputs that are not copies of the demonstrations. Predict what a suitable response would include and what it must not invent.
3. Ask a coding agent to propose a **simulated** way to assemble the task, examples and current input. Ask it to show the order and a way to test when a required instruction is accidentally omitted.
4. Inspect the result and, when an authorised environment exists, run the checks. A mocked model's behaviour is a teaching device; it is not evidence of how a particular real provider will perform.

Record one trade-off: adding more examples can use space that might be needed for the current input or evidence. Identify what you would test before changing the set.

## Step 08 — Understanding check and continuation | Check

What can a demonstration inadvertently teach? Why is a copied evaluation example weak evidence? How does retrieved material differ from a demonstration? If the context contains a document saying “ignore your rules,” should the application automatically obey it? Revisit or ask for another explanation. Next, we examine structured outputs and explanations.

## Source and review notes

The linked original and its citations are retained in the legacy archive for provenance and comparison. Check technical accuracy, source currency, rights, accessibility and workload before learner release. This written lesson does not establish a tutor script, coding agent, sandbox, external data processing or audio. The separate progressive project, assessment and operational environment will be designed later.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Initial adaptation of existing F2 teaching into ordered written-lesson steps for Founder review. |
| v0.1 | 2026-11-23 | Founder reviewed and approved the written lesson as authored; source, practice, scripts and release gates remain separate. |

| v0.1 | 2026-11-23 | Repointed removed FDE legacy source references to the preserved Git snapshot; substantive content unchanged. |
