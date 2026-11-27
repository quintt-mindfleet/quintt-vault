---
title: "FDE M2 U1 L3 — Structured Outputs and Rationale"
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
  - "[[fde-legacy-removal-and-history-index-v0.1|F2.1.3_Structured-Outputs-and-Rationale]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/12_Programmes/02_Forward-Deployed-Engineer-Programme/01_Modules/Module-02-Applied-AI-and-Agentic-Systems/Unit-01-Task-Specification-and-Promptcraft/fde-m02-u01-l03-structured-outputs-and-rationale-v0.1.md"
tags: [academy, fde, applied-ai, learner-lesson, locked]
---

# Structured Outputs and Rationale

> Historical FDE source references in this document now link to the pre-removal Git snapshot. This pointer update does not amend the substantive content. See [[fde-legacy-removal-and-history-index-v0.1]].


**Founder-reviewed and approved written lesson.** The Founder approved all FDE lessons as authored. This is not learner-release approval, a tutor script, a provided coding agent or an implemented practice environment. The linked original source and its detailed labs are retained in the FDE archive; technical/source checks and other release gates remain separate.

## Step 01 — Fluent but unusable | Opening hook

A fictional support application needs to show a human reviewer whether a request needs more information. The model produces a confident paragraph, but the application cannot reliably identify the result, and the explanation cites a detail that was not in the request. How can the system make the output easier to check without mistaking a neat structure for truth?

## Step 02 — What you will learn | Learning purpose

Explain schemas, structured outputs, validation and bounded repair. Distinguish a model's stated explanation from the evidence that supports a claim and from records of what the system actually did. Recognise when a human review is required and why format validation cannot establish factual accuracy.

## Step 03 — Define the output contract | Content

A **structured output** organises a response into fields with defined meanings. A **schema** describes which fields are expected and which values are allowed. For a fictional summary, a contract might include `summary` as text, `missing_information` as a boolean and `basis` as a short description of the supplied evidence.

```json
{"summary":"Delivery was reported late", "missing_information":true, "basis":"The fictional request gives no delivery date"}
```

The application can check that the output is a valid object, required fields are present, values have the right types and any permitted categories are respected. For example, the text `"true"` is not the same JSON value as the boolean `true`. A schema might disallow unexpected fields if the use case requires it. It should also represent a genuine “unknown” or “nothing found” state where appropriate, rather than force a false choice.

Some providers offer structured-output or constrained-decoding features; support and limitations vary. Validate at your own application's boundary even when a provider offers assistance. A structurally valid response can still be unsupported, misleading or inappropriate for the task.

## Step 04 — Validate the envelope and the claim | Worked example

Compare two responses. One is invalid JSON. The other is valid JSON but says “refund approved” when the fictional input only asked for a refund. The first fails a format check. The second may pass a format check while failing a factual and authority check.

Design checks at two points: when output enters the application, so malformed responses are not blindly used; and in the test suite, so changes to prompts, schemas or models can be compared against known cases. A test might verify required fields, permitted values, the missing-information case and whether a statement refers to information actually supplied. Some checks require human judgment or a separately validated method; a simple keyword match cannot prove a claim is supported.

## Step 05 — Handling an invalid result | Content

If validation fails, the application might reject the result, retry under a defined limit, apply a narrowly justified mechanical correction, or use a disclosed safe fallback. These choices have different safety, availability and cost implications. A retry can repeat the failure and incurs additional time or cost; silent unlimited retries are not a safeguard.

Mechanical correction must not invent substantive information. Converting a numeric string to a number can be acceptable **only if the contract explicitly permits it and the conversion is validated**. Filling an absent evidence field with an invented source is not a repair. Record and review failures or repairs under appropriate privacy and access rules; a rising failure rate can signal a regression. A human-review flag is useful only if the system has an authorised process that actually handles it.

## Step 06 — Rationale is not proof of reasoning | Content

A model can produce a **stated rationale**: a brief explanation of its response. This may help a reviewer understand what to check, but it is not a reliable transcript of the model's internal process and can itself be incorrect. Separate three things:

1. **Claim:** what the model says happened or should happen.
2. **Evidence or stated basis:** information actually available that a reviewer can check.
3. **System record:** appropriately governed information about inputs, outputs, versions or actions that actually occurred.

None automatically proves the other. Do not present a plausible explanation as proof that a decision was fair, legally compliant or performed by an authorised person. Avoid collecting or exposing private data unnecessarily, and do not require disclosure of hidden model reasoning. Whether a short, evidence-linked explanation is useful depends on the task and audience.

## Step 07 — Schema and validation exercise | Guided formative activity

1. Specify a three-field output for the fictional support-summary task: a summary, a missing-information indicator and a brief evidence reference. Decide which fields are required and how “unknown” is expressed.
2. Prepare fictional fixtures: a valid object, malformed JSON, a missing required field, the wrong type, an extra field and a well-formed answer containing an unsupported claim. Predict which checks can catch each issue.
3. Ask a coding agent to propose a small validator and tests using **mocked responses**, not a real provider. Review what each test checks; don't assume the generated test catches the same error the generated code makes.
4. In an authorised environment, inspect commands and run the checks. Record actual results and one limitation. Decide what the application should do when it cannot establish a safe result rather than fabricating one.

This is formative. The continuing FDE project and its actual tools, access, review and assessment rules remain to be authored separately.

## Step 08 — Understanding check and continuation | Check

Give one example of output that passes schema validation but is not supported. Why should a retry be limited and visible? Why is a model's stated explanation not conclusive evidence of its internal reasoning? Revisit or ask the tutor for an alternative example. The next unit explores how source information is ingested and retrieved.

## Source and review notes

The linked original and its citations are retained in the legacy archive for provenance and comparison. Check technical accuracy, source currency, rights, accessibility and workload before learner release. This written lesson does not establish a tutor script, coding agent, sandbox, external data processing or audio. The separate progressive project, assessment and operational environment will be designed later.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Initial adaptation of existing F2 teaching into ordered written-lesson steps for Founder review. |
| v0.1 | 2026-11-23 | Founder reviewed and approved the written lesson as authored; source, practice, scripts and release gates remain separate. |

| v0.1 | 2026-11-23 | Repointed removed FDE legacy source references to the preserved Git snapshot; substantive content unchanged. |
