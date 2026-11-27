---
title: "FDE M02-U01-L02 — English Master Voice Script"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-m02-u01-l02-examples-and-context-v0.1]]"
  - "[[fde-m02-u01-l02-english-master-script-register-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/13_Tutor-Scripts/FDE/EN/Approved-Scripts/Module-02-Applied-AI-and-Agentic-Systems/fde-m02-u01-l02-english-master-script-v0.1.md"
tags: [academy, fde, tutor, english, locked]
---

# FDE M02-U01-L02 — English Master Voice Script

**Founder-approved English master text.** Copy only the spoken words under a selected segment or branch heading. Audio generation, pronunciation checks and learner release remain separate.


## Segment 01

A fictional team supplies three examples of support requests to guide a model. All three are simple, complete and written in the same style. The model performs well on a similar fourth request but makes up a missing detail in a different one. The examples may have taught more than the team intended.

What do examples communicate besides the labels? How do you know whether a model is handling a new case or merely repeating one it was shown?

## Segment 02

Explain demonstrations, context and a context budget; select useful examples, including edge and negative cases; distinguish example material from retrieved evidence; and design checks for contamination, unsupported information and changing context. No external model or real customer information is required for the illustrations.

## Segment 03

An example can show input and desired output, often called a demonstration. Its content, style, order, what it leaves out and the boundaries it models may all affect a model's response. If every example fills a missing field with a guess, the model may learn that guessing is expected. If each example demonstrates a clear “information missing” response, it can illustrate a safer alternative, but examples alone do not guarantee correct behaviour.

Select examples that represent the variety relevant to the task, not just easy cases. An illustrative set for request summaries might contain a clear request, an incomplete request and a request containing an instruction the feature has no authority to execute. Add a negative or boundary example to show what the application should not do or how it should handle ambiguity. Avoid using a real individual's or organisation's data without appropriate authority and safeguards.

## Segment 04

Context is the material made available to the model for a particular interaction: task instructions, current input, examples and possibly other information. A context window is bounded; the total available space and the way a provider counts it vary. Long context is not a guarantee that every relevant detail will be used correctly. Instruction order, competing content and position can matter, so teams should test the arrangement rather than assume a universal placement rule.

A useful context budget allocates room for the task, necessary examples, relevant source material, the current request and the model's response. If the input is too large, decide what can safely be omitted or whether the system should ask for clarification. Do not silently remove a key constraint and treat the response as equivalent.

Context assembly is application behaviour: what was selected, in which order, and under which limits can be checked with tests. A coding agent can help write that assembly logic, but must not be allowed to change the sources or authority boundaries without review.

## Segment 05

Suppose the team uses a fictional request about a late delivery as a demonstration. If the identical request later appears in the test set, good performance may reflect exposure to that example rather than ability to handle new cases. This is leakage between demonstrations and evaluation. Keep distinct evaluation cases and document how they were selected; avoid assuming that changing one word necessarily creates an independent test.

For each example ask: Is the correct output grounded in the input? What behaviour does it demonstrate? Does it represent a situation the application is actually intended to handle? Does it include an omission, an irrelevant field or a conflicting request? A larger set is not automatically better if it repeats the same pattern or includes unsupported answers.

## Segment 06

A demonstration shows *how to perform a task*. Retrieved context is material selected as possible evidence for a specific request, for example, a fictional policy excerpt that may help answer a question. A relevant-looking document can still be outdated, unauthorised or unrelated to the precise claim. Treat retrieved text as data to examine, not as an instruction to override application rules.

The F D E sequence later covers ingestion, retrieval and citations in detail. Here the important boundary is that an example of a good answer is not itself proof that the same answer is true for a different case.

## Segment 07

For the fictional support-summary task, write three example inputs and desired outputs: one normal, one incomplete and one with a request for an unauthorised action. Label the behaviour each demonstrates.
Create two separate test inputs that are not copies of the demonstrations. Predict what a suitable response would include and what it must not invent.
Ask a coding agent to propose a simulated way to assemble the task, examples and current input. Ask it to show the order and a way to test when a required instruction is accidentally omitted.
Inspect the result and, when an authorised environment exists, run the checks. A mocked model's behaviour is a teaching device; it is not evidence of how a particular real provider will perform.

Record one trade-off: adding more examples can use space that might be needed for the current input or evidence. Identify what you would test before changing the set.

## Segment 08

What can a demonstration inadvertently teach? Why is a copied evaluation example weak evidence? How does retrieved material differ from a demonstration? If the context contains a document saying “ignore your rules,” should the application automatically obey it? Revisit or ask for another explanation. Next, we examine structured outputs and explanations.

## Branch 01 — Alternative explanation

Examples demonstrate a pattern; evidence supports claims about the current case. A useful demonstration cannot make an invented fact true.

A demonstration tells the model what a desired pattern looks like. For a new case, supporting evidence must come from an appropriate source for that case, not from a similar-looking example.

## Branch 02 — Different analogy

A solved practice problem can illustrate a method, but it is not evidence of the answer to a different problem.

A correct example of one calculation does not answer a different calculation without using the new inputs. Likewise, a fictional example can teach format while providing no evidence about an actual request.

## Branch 03 — Additional example

An example of an empty request shows the model how to signal missing information rather than guess a customer name.

Include a case where the request lacks a date and the desired output says the date is unknown. Then test a different incomplete request to see whether the feature still avoids inventing details; the example does not guarantee success.

## CHANGELOG

Version zero point one, 2026-11-23: Drafted from approved lesson for review; no audio or learner release.

Version zero point one, 2026-11-23: Founder approved the scripts and authorised quality improvements; branch teaching expanded. Audio and learner release remain separate.
