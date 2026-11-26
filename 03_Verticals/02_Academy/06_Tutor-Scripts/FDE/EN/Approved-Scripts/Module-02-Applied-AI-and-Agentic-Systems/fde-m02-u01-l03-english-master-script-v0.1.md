---
title: "FDE M02-U01-L03 — English Master Voice Script"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-m02-u01-l03-structured-outputs-and-rationale-v0.1]]"
  - "[[fde-m02-u01-l03-english-master-script-register-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Tutor-Scripts/FDE/EN/Approved-Scripts/Module-02-Applied-AI-and-Agentic-Systems/fde-m02-u01-l03-english-master-script-v0.1.md"
tags: [academy, fde, tutor, english, locked]
---

# FDE M02-U01-L03 — English Master Voice Script

**Founder-approved English master text.** Copy only the spoken words under a selected segment or branch heading. Audio generation, pronunciation checks and learner release remain separate.


## Segment 01

A fictional support application needs to show a human reviewer whether a request needs more information. The model produces a confident paragraph, but the application cannot reliably identify the result, and the explanation cites a detail that was not in the request. How can the system make the output easier to check without mistaking a neat structure for truth?

## Segment 02

Explain schemas, structured outputs, validation and bounded repair. Distinguish a model's stated explanation from the evidence that supports a claim and from records of what the system actually did. Recognise when a human review is required and why format validation cannot establish factual accuracy.

## Segment 03

A structured output organises a response into fields with defined meanings. A schema describes which fields are expected and which values are allowed. For a fictional summary, a contract might include summary as text, missing information as a boolean and basis as a short description of the supplied evidence.

For example, a fictional response may contain a summary, a true or false missing-information flag, and a short description of its evidence.

The application can check that the output is a valid object, required fields are present, values have the right types and any permitted categories are respected. For example, the text value true is not the same J SON value as the boolean value true. A schema might disallow unexpected fields if the use case requires it. It should also represent a genuine “unknown” or “nothing found” state where appropriate, rather than force a false choice.

Some providers offer structured-output or constrained-decoding features; support and limitations vary. Validate at your own application's boundary even when a provider offers assistance. A structurally valid response can still be unsupported, misleading or inappropriate for the task.

## Segment 04

Compare two responses. One is invalid J SON. The other is valid J SON but says “refund approved” when the fictional input only asked for a refund. The first fails a format check. The second may pass a format check while failing a factual and authority check.

Design checks at two points: when output enters the application, so malformed responses are not blindly used; and in the test suite, so changes to prompts, schemas or models can be compared against known cases. A test might verify required fields, permitted values, the missing-information case and whether a statement refers to information actually supplied. Some checks require human judgment or a separately validated method; a simple keyword match cannot prove a claim is supported.

## Segment 05

If validation fails, the application might reject the result, retry under a defined limit, apply a narrowly justified mechanical correction, or use a disclosed safe fallback. These choices have different safety, availability and cost implications. A retry can repeat the failure and incurs additional time or cost; silent unlimited retries are not a safeguard.

Mechanical correction must not invent substantive information. Converting a numeric string to a number can be acceptable only if the contract explicitly permits it and the conversion is validated. Filling an absent evidence field with an invented source is not a repair. Record and review failures or repairs under appropriate privacy and access rules; a rising failure rate can signal a regression. A human-review flag is useful only if the system has an authorised process that actually handles it.

## Segment 06

A model can produce a stated rationale: a brief explanation of its response. This may help a reviewer understand what to check, but it is not a reliable transcript of the model's internal process and can itself be incorrect. Separate three things:
Claim: what the model says happened or should happen.
Evidence or stated basis: information actually available that a reviewer can check.
System record: appropriately governed information about inputs, outputs, versions or actions that actually occurred.

None automatically proves the other. Do not present a plausible explanation as proof that a decision was fair, legally compliant or performed by an authorised person. Avoid collecting or exposing private data unnecessarily, and do not require disclosure of hidden model reasoning. Whether a short, evidence-linked explanation is useful depends on the task and audience.

## Segment 07

Specify a three-field output for the fictional support-summary task: a summary, a missing-information indicator and a brief evidence reference. Decide which fields are required and how “unknown” is expressed.
Prepare fictional fixtures: a valid object, malformed J SON, a missing required field, the wrong type, an extra field and a well-formed answer containing an unsupported claim. Predict which checks can catch each issue.
Ask a coding agent to propose a small validator and tests using mocked responses, not a real provider. Review what each test checks; don't assume the generated test catches the same error the generated code makes.
In an authorised environment, inspect commands and run the checks. Record actual results and one limitation. Decide what the application should do when it cannot establish a safe result rather than fabricating one.

This is formative. The continuing project and its assessment use separate materials and approved rules.

## Segment 08

Give one example of output that passes schema validation but is not supported. Why should a retry be limited and visible? Why is a model's stated explanation not conclusive evidence of its internal reasoning? Revisit or ask the tutor for an alternative example. The next unit explores how source information is ingested and retrieved.

## Branch 01 — Alternative explanation

A response can fit the required fields and still make an unsupported claim. Check structure and factual support separately.

The application can reject a response with a missing field or wrong value type. It must separately determine whether the content is supported and within the task’s authority; those checks can require human judgment.

## Branch 02 — Different analogy

A correctly filled form can still contain a false statement. A schema checks the form, not the truth of every statement.

A form may have every required box completed, while the description inside one box is mistaken. Check the claim against the evidence rather than concluding that a valid format makes it true.

## Branch 03 — Additional example

A fictional summary includes a valid missing-information flag but claims a delivery date that the source never supplied.

The application might accept the shape and still need a reviewer to challenge the unsupported date. A bounded retry or safe fallback can be designed, but a repair must not invent the missing evidence.

## CHANGELOG

Version zero point one, 2026-11-23: Drafted from approved lesson for review; no audio or learner release.

Version zero point one, 2026-11-23: Founder approved the scripts and authorised quality improvements; branch teaching expanded. Audio and learner release remain separate.
