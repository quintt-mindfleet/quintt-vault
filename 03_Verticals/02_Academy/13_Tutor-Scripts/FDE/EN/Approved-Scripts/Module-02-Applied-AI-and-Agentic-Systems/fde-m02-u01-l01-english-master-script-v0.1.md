---
title: "FDE M02-U01-L01 — English Master Voice Script"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-m02-u01-l01-specifying-the-task-v0.1]]"
  - "[[fde-m02-u01-l01-english-master-script-register-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/13_Tutor-Scripts/FDE/EN/Approved-Scripts/Module-02-Applied-AI-and-Agentic-Systems/fde-m02-u01-l01-english-master-script-v0.1.md"
tags: [academy, fde, tutor, english, locked]
---

# FDE M02-U01-L01 — English Master Voice Script

**Founder-approved English master text.** Copy only the spoken words under a selected segment or branch heading. Audio generation, pronunciation checks and learner release remain separate.


## Segment 01

A fictional support team asks an A I feature to “handle this request.” It returns a fluent message promising a refund. The team intended only a short summary for a human to review. The model did not necessarily fail to read the instruction; the instruction left the task, authority and permitted action unclear.

What did the team want the system to produce? What was it allowed to decide? What should happen when the information is missing? These questions belong in a specification before anyone starts polishing a prompt.

## Segment 02

You will distinguish a task specification from a prompt, define the input and output, set decision and evidence boundaries, describe failure behaviour, and write checks for a proposed A I feature. A coding agent can help implement and explain the feature, but the learner remains responsible for understanding the task and checking the result. This lesson is technical teaching, not a promise that the Academy provides a coding agent.

## Segment 03

A task is a defined job the application needs performed. A specification describes what the job must do and the conditions under which it is acceptable. A prompt is one instruction supplied to a model; it may express part of the specification, but it is not the whole application contract. The surrounding application also determines what input reaches the model, what happens to the output and what actions are permitted.

“Be helpful” is an aspiration, not a checkable task. “Summarise the supplied fictional support request in two sentences for a human reviewer” is more bounded, but still needs a rule for missing text and a decision about whether the model can promise action. A coding agent asked to implement an unclear specification can produce code that is consistent with the ambiguity. Start by resolving the task, not assuming a longer prompt will resolve it for you.

## Segment 04

A useful specification names the task, input and output, decision authority, evidence source, failure behaviour and success criteria. In the fictional summary, the feature uses the supplied request, flags missing information and does not approve a refund or contact anyone.


A contract is only meaningful if the application enforces or checks it. A model can still produce something outside the requested form; a written rule does not by itself prevent an unauthorised action. The exact restrictions and any human approval need to be designed and tested for the actual use.

## Segment 05

Consider three fictional inputs: a complete request, an empty request and a request that says “approve my refund now.” The intended feature should summarise a complete request, report an empty request as missing, and treat the refund demand as input rather than authority to act. A reviewer should not assume that a summary claiming “refund approved” reflects an actual approval.

Write expected results *before* seeing a model or agent response. Tests can check output shape and whether an action was attempted; factual support may require a human or a separately validated evaluation. Different wording may be acceptable if it satisfies the same task. No wording can guarantee a probabilistic model always responds identically.

## Segment 06

Write a short specification using the seven fields above. Identify one unknown you would ask the product owner to clarify.
Ask a coding agent to explain the specification back and propose a small implementation with a mocked model response; no real model call or real customer data is needed for this learning design.
Ask for checks covering a normal input, missing input and an instruction embedded in the input. Inspect the proposed tests and the code's permissions before running anything in an authorised environment.
Compare actual outputs with predicted behaviour. If the agent changes the authority boundary or invents facts, record and correct the problem; do not silently redefine the task to fit the result.

The exercise is illustrative. The continuing project is separately authored, and a controlled environment is not assumed to exist.

## Segment 07

Some work is genuinely exploratory: the best answer may not be a single exact phrase, and a product team may not yet know what users need. You can still specify the purpose, bounds, uncertain assumptions and how alternatives will be judged. Explicit uncertainty is different from leaving a high-impact action undefined.

Maintain a specification as a living decision record. When an input source, intended user or tool capability changes, revisit the contract and its tests. Consider who owns the change and who is authorised to approve it; a coding agent's suggested change is not itself approval.

## Segment 08

Explain the difference between a prompt and the wider specification. What should the support-summary feature do when the input requests an unauthorised refund? Name one test that checks a boundary and one issue that requires judgment beyond checking a J SON shape. Revisit any step or ask the tutor for another example. Next, we consider what examples and context teach a model.

## Branch 01 — Alternative explanation

A prompt is one instruction. The specification is the larger agreement about inputs, outputs, authority, failures and checks.

A longer prompt cannot settle an unspecified decision. Identify who acts, what the system may suggest and what happens when information is missing; then design tests for those boundaries.

## Branch 02 — Different analogy

A recipe can describe an instruction while the kitchen also needs rules about ingredients, allergies and who may serve the meal. Software contracts have additional technical controls beyond this analogy.

The recipe analogy does not imply that words alone enforce a restriction. In an application, permissions and checks must actually operate before anyone claims a prohibited action is prevented.

## Branch 03 — Additional example

A fictional summary can flag a missing date without deciding whether a refund is approved.

If the supplied request asks for a refund, the feature can summarise that request for a human. It should not treat the customer’s words as authority to approve payment. Check what the surrounding application permits.

## CHANGELOG

Version zero point one, 2026-11-23: Drafted from approved lesson for review; no audio or learner release.

Version zero point one, 2026-11-23: Founder approved the scripts and authorised quality improvements; branch teaching expanded. Audio and learner release remain separate.
