---
title: "FDE M2 U3 L2 — Tools, Loops and Control"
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
  - "[[fde-legacy-removal-and-history-index-v0.1|F2.3.2_Tools-Loops-and-Control]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Modules/Module-02-Applied-AI-and-Agentic-Systems/Unit-03-Agentic-Systems-and-Control/fde-m02-u03-l02-tools-loops-and-control-v0.1.md"
tags: [academy, fde, applied-ai, learner-lesson, locked]
---

# Tools, Loops and Control

> Historical FDE source references in this document now link to the pre-removal Git snapshot. This pointer update does not amend the substantive content. See [[fde-legacy-removal-and-history-index-v0.1]].


**Founder-reviewed and approved written lesson.** The Founder approved all FDE lessons as authored. This is not learner-release approval, a tutor script, a provided coding agent or an implemented practice environment. The linked original source and its detailed labs are retained in the FDE archive; technical/source checks and other release gates remain separate.

## Step 01 — It did what you authorised | Opening hook

A fictional agent is asked to investigate a support request. It has access to a tool that can issue a refund as well as read the request. The agent invokes the refund tool twice. The problem is not only what it wrote: the available tool could change the world.

## Step 02 — What you will learn | Learning purpose

Distinguish a model response from a tool call, define a tool's inputs and authority, explain bounded loops, approvals and idempotency, and propose evidence a human can inspect. A coding agent can help build a simulated example; it must not be given real authority simply to complete this lesson.

## Step 03 — A tool call crosses a boundary | Content

A **tool** is an operation an application makes available to a model or agent: for example, retrieve a fictional record, calculate a total or request a change. A tool definition typically describes its name, intended purpose and input shape; the application decides whether the action is permitted and executes or rejects it. A model's decision to call a tool is a request, not automatic proof of authority.

Distinguish **read** from **write** operations. Reading may disclose sensitive information; writing can alter a record, spend money or contact a person. Both need appropriate access. Give the smallest useful permission for the task and validate arguments at the execution boundary, not only in the model's text. A valid-looking call can still target an unauthorised user or contain inappropriate data.

## Step 04 — A fictional tool contract | Worked example

Imagine a support assistant with two mock tools: `read_case(case_id)` and `request_refund(case_id, amount)`. A fictional task asks it to summarise a case for a human; it has no permission to issue a refund. The correct boundary is not “the prompt says don't refund” while still giving the agent unrestricted access to the write tool. The application should deny or avoid exposing the action under the approved design and record an appropriate result.

For a separately authorised refund workflow, define who may request the action, an allowed amount and currency, applicable approval, an idempotency strategy and a clear response for denial or failure. A repeated request with the same key is safe only if the receiving service implements deduplication correctly. Do not treat seeing a record before acting as equivalent to receiving approval for the action.

## Step 05 — Loops need observable limits | Content

An agent loop can gather information, call a tool, inspect the result and choose a next step. It may be useful for tasks requiring multiple operations, but it can repeat work, consume resources or keep acting without making progress. Define a maximum number of steps, time or cost budget appropriate to the task, and a **stop condition** that can be observed and checked.

“Keep working until the answer feels good” is not a reliable stop rule. A clearer rule might be: stop after a specified number of failed attempts, return an error and refer the case to an authorised human. Also detect repeated calls with the same ineffective arguments and handle unavailable tools. A successful tool response does not prove the overall task is complete; compare it with the task's conditions.

## Step 06 — Approval, audit and untrusted output | Content

A human approval gate is relevant when an action needs authority or a consequence is difficult to reverse. Define what the person sees, what they are approving, how the approval relates to the actual action and what happens if approval is denied or unavailable. A button in a diagram is not proof the process works.

Tool output is **untrusted input** to the agent: a retrieved document or API response may contain errors or text that attempts to redirect the system. Treat it according to the task and authorised sources, not as a new instruction granting more power. A trace or audit record can show the tool requested, permitted decision, result, relevant version and uncertainty, subject to privacy and access controls. It does not automatically prove a model's internal reasoning or make a harmful action acceptable.

## Step 07 — Tutor interaction | Guided thought

Ask the tutor to contrast “the agent may read a case” with “the agent may approve a refund.” Describe what each permission permits, one risk and one check. Why might a request ID or approval reference be useful without becoming a substitute for authority?

## Step 08 — Build a bounded mock agent | Formative activity

1. Specify the fictional summary task, a read-only mock tool and a prohibited write action. List allowed inputs and expected failure behaviour.
2. Ask a coding agent to propose a simulated loop with a step limit and a test double for the tool. Inspect what operations it exposes before any authorised execution.
3. Test a valid read, an invalid input, a repeated unsuccessful call, an untrusted tool response asking for a refund and an unavailable tool. Predict expected results before running.
4. Record the mock actions, stop reason and any attempted unauthorised request. Explain which controls are merely proposed and which were actually tested. No payment, real case, live account or external system is involved.

## Step 09 — Understanding check and continuation | Check

What is the difference between a tool request and permission to act? Why is reading not the same as approving? What makes a stopping condition observable? Next we compare agent patterns and the protocols that can connect tools.

## Source and release notes

The original chapter, source citations and historical examples are retained in the legacy archive for attribution and comparison. This approved adaptation does not claim word-for-word equivalence or reproduce every original lab detail. Check accuracy, source currency, rights, accessibility and suitability for beginners before learner release. No external AI service, live dataset, coding agent, sandbox, voice or learner access is authorised by this document.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Adapted existing F2 teaching into ordered English-lesson steps, with technical explanation and safe formative practice for review. |
| v0.1 | 2026-11-23 | Founder reviewed and approved the written lesson as authored; source, practice, scripts and release gates remain separate. |

| v0.1 | 2026-11-23 | Repointed removed FDE legacy source references to the preserved Git snapshot; substantive content unchanged. |
