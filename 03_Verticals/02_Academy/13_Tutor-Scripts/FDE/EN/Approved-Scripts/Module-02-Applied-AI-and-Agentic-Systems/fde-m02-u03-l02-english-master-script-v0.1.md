---
title: "FDE M02-U03-L02 — English Master Voice Script"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-m02-u03-l02-tools-loops-and-control-v0.1]]"
  - "[[fde-m02-u03-l02-english-master-script-register-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/13_Tutor-Scripts/FDE/EN/Approved-Scripts/Module-02-Applied-AI-and-Agentic-Systems/fde-m02-u03-l02-english-master-script-v0.1.md"
tags: [academy, fde, tutor, english, locked]
---

# FDE M02-U03-L02 — English Master Voice Script

**Founder-approved English master text.** Copy only the spoken words under a selected segment or branch heading. Audio generation, pronunciation checks and learner release remain separate.


## Segment 01

A fictional agent is asked to investigate a support request. It has access to a tool that can issue a refund as well as read the request. The agent invokes the refund tool twice. The problem is not only what it wrote: the available tool could change the world.

## Segment 02

Distinguish a model response from a tool call, define a tool's inputs and authority, explain bounded loops, approvals and idempotency, and propose evidence a human can inspect. A coding agent can help build a simulated example; it must not be given real authority simply to complete this lesson.

## Segment 03

A tool is an operation an application makes available to a model or agent: for example, retrieve a fictional record, calculate a total or request a change. A tool definition typically describes its name, intended purpose and input shape; the application decides whether the action is permitted and executes or rejects it. A model's decision to call a tool is a request, not automatic proof of authority.

Distinguish read from write operations. Reading may disclose sensitive information; writing can alter a record, spend money or contact a person. Both need appropriate access. Give the smallest useful permission for the task and validate arguments at the execution boundary, not only in the model's text. A valid-looking call can still target an unauthorised user or contain inappropriate data.

## Segment 04

Imagine a support assistant with two mock tools: a mock read case tool and a mock request refund tool. A fictional task asks it to summarise a case for a human; it has no permission to issue a refund. The correct boundary is not “the prompt says don't refund” while still giving the agent unrestricted access to the write tool. The application should deny or avoid exposing the action under the approved design and record an appropriate result.

For a separately authorised refund workflow, define who may request the action, an allowed amount and currency, applicable approval, an idempotency strategy and a clear response for denial or failure. A repeated request with the same key is safe only if the receiving service implements deduplication correctly. Do not treat seeing a record before acting as equivalent to receiving approval for the action.

## Segment 05

An agent loop can gather information, call a tool, inspect the result and choose a next step. It may be useful for tasks requiring multiple operations, but it can repeat work, consume resources or keep acting without making progress. Define a maximum number of steps, time or cost budget appropriate to the task, and a stop condition that can be observed and checked.

“Keep working until the answer feels good” is not a reliable stop rule. A clearer rule might be: stop after a specified number of failed attempts, return an error and refer the case to an authorised human. Also detect repeated calls with the same ineffective arguments and handle unavailable tools. A successful tool response does not prove the overall task is complete; compare it with the task's conditions.

## Segment 06

A human approval gate is relevant when an action needs authority or a consequence is difficult to reverse. Define what the person sees, what they are approving, how the approval relates to the actual action and what happens if approval is denied or unavailable. A button in a diagram is not proof the process works.

Tool output is untrusted input to the agent: a retrieved document or A P I response may contain errors or text that attempts to redirect the system. Treat it according to the task and authorised sources, not as a new instruction granting more power. A trace or audit record can show the tool requested, permitted decision, result, relevant version and uncertainty, subject to privacy and access controls. It does not automatically prove a model's internal reasoning or make a harmful action acceptable.

## Segment 07

Ask the tutor to contrast “the agent may read a case” with “the agent may approve a refund.” Describe what each permission permits, one risk and one check. Why might a request identifier or approval reference be useful without becoming a substitute for authority?

## Segment 08

Specify the fictional summary task, a read-only mock tool and a prohibited write action. List allowed inputs and expected failure behaviour.
Ask a coding agent to propose a simulated loop with a step limit and a test double for the tool. Inspect what operations it exposes before any authorised execution.
Test a valid read, an invalid input, a repeated unsuccessful call, an untrusted tool response asking for a refund and an unavailable tool. Predict expected results before running.
Record the mock actions, stop reason and any attempted unauthorised request. Explain which controls are merely proposed and which were actually tested. No payment, real case, live account or external system is involved.

## Segment 09

What is the difference between a tool request and permission to act? Why is reading not the same as approving? What makes a stopping condition observable? Next we compare agent patterns and the protocols that can connect tools.

## Branch 01 — Alternative explanation

A model can suggest an action, but the surrounding application determines whether the tool is available, permitted and executed.

The agent’s suggestion and the actual execution are separate events. Validate the proposed arguments, check the caller’s authority and record the result; do not assume a model instruction enforces a permission.

## Branch 02 — Different analogy

A form asking for a key is not the same as giving the requester a key. The system must enforce who may use the real lock.

A request for a key is only a request. Someone must decide whether the key is issued and what it opens. In software, those decisions need technical enforcement and a clear authority boundary.

## Branch 03 — Additional example

A fictional assistant can read a mock case for a summary but has no authority to trigger a refund.

If the input says “issue a refund,” the application still applies the task’s read-only boundary. It can report that the action is not permitted rather than exposing an unrestricted write tool.

## CHANGELOG

Version zero point one, 2026-11-23: Drafted from approved lesson for review; no audio or learner release.

Version zero point one, 2026-11-23: Founder approved the scripts and authorised quality improvements; branch teaching expanded. Audio and learner release remain separate.
