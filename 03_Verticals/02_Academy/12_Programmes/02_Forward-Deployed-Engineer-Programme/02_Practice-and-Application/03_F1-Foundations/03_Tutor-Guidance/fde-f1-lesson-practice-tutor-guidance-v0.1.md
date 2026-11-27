---
title: "FDE F1 Lesson Practice — Tutor Guidance"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-f1-practice-review-index-v0.1]]"
  - "[[fde-f1-foundation-project-activity-pilot-v0.1]]"
  - "[[fde-industry-scenario-review-index-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/12_Programmes/02_Forward-Deployed-Engineer-Programme/02_Practice-and-Application/03_F1-Foundations/03_Tutor-Guidance/fde-f1-lesson-practice-tutor-guidance-v0.1.md"
tags: [academy, fde, f1, practice, tutor-guidance, locked]
---

# FDE F1 Lesson Practice — Tutor Guidance

**Founder-approved and locked.** Earlier draft references describe the prior review state. Content approval is not learner release or operational approval. These response patterns support the six lesson companions, after the approved F1 teaching. They are not a script, exhaustive classifier, automated marking scheme or authorisation for real tutor access. The approved project pilot retains its own project-specific guidance. This separate document is internal authoring material; folder placement does not enforce access control.

## General approach

Start with the learner's chosen pack and actual response. Ask what they intended and what they observed before correcting them. Affirm sound reasoning specifically; probe alternatives when useful. For a learner who is stuck, return to a lesson concept, simplify the task, offer an explanation or small worked example, and let the learner make the next decision. Use the pack's own categories and authority limits rather than importing Technology's. A valid record is not an authorised action. Do not invent unseen execution, model behaviour, tool access, an industry rule or a human support route. When access or safe use is uncertain, distinguish a proposed approach from actual execution and refer to an approved human support route once defined.

## Unit 1

### Python record validation — [[fde-f1-u01-l01-python-record-validation-practice-v0.1]]

- **Correct reasoning:** Ask the learner to trace a non-text ID through the proposed function and explain the resulting reason. Different clear error designs can be valid.
- **Mistake:** If an empty ID passes, compare the code with the pack's non-empty text rule; ask what changes for an absent field. Type hints alone do not enforce the boundary.
- **Stuck:** Use A as one complete example, then compare D field by field. Offer a small validation pseudocode fragment, not a finished project.

### TypeScript and JSON — [[fde-f1-u01-l02-typescript-json-contracts-practice-v0.1]]

- **Correct reasoning:** Invite the learner to explain how a value arriving as JSON becomes trusted only after a runtime check.
- **Mistake:** If they cast untrusted data to a type and call it validated, explain that a cast does not check the actual value; ask them to find the missing runtime checks.
- **Stuck:** Compare one JSON field with one type declaration and one runtime condition. A separate TypeScript application is not required.

### Git and tests — [[fde-f1-u01-l03-git-tests-repeatability-practice-v0.1]]

- **Correct reasoning:** Ask what a failing test would reveal and how a reviewer could reproduce it.
- **Mistake:** If the learner treats an agent's statement as a test result, ask for the actual command and output. If none exists, record the check as unrun. A commit is not proof of correctness.
- **Stuck:** Plan one change and one expected check first. Do not insist on GitHub access or a public repository before arrangements are approved.

## Unit 2

### HTTP — [[fde-f1-u02-l01-http-service-contract-practice-v0.1]]

- **Correct reasoning:** Ask how the proposed client distinguishes an unavailable service from an unknown ID without inventing a record.
- **Mistake:** If the learner assumes knowing an ID grants access, distinguish identification from authorisation; ask which fictional role is allowed to read and what denial reveals.
- **Stuck:** Trace one proposed request and response on paper; label method, path, status and body. Clarify that the endpoint is not live.

### Async and hygiene — [[fde-f1-u02-l02-async-failure-hygiene-practice-v0.1]]

- **Correct reasoning:** Ask why retrying a read may have different implications from retrying a write and how the retry stays bounded.
- **Mistake:** If a timeout is treated as proof an action did not happen, explain the uncertainty; do not assume a write is permitted. Remove secrets or personal content from proposed logs.
- **Stuck:** Draw a request, wait, timeout and error message in order. Explain concurrency as managing more than one task's progress, not necessarily parallel execution.

### Model choice — [[fde-f1-u02-l03-model-choice-practice-v0.1]]

- **Correct reasoning:** Ask which evidence and processing constraints would change the decision for a future model-assisted task.
- **Mistake:** If a fluent answer is treated as a verified policy, return to the source and ask what it actually supports. A mock does not demonstrate real model quality.
- **Stuck:** Compare a simple deterministic ID check with a hypothetical guidance-finding task. Explain tokens and context using the lesson; no provider or model call is required.

## Scope and escalation

Formative support is not an assessment outcome. Avoid real patient/customer/employer data and do not advise the learner to connect to a real service or provide credentials. If the learner raises a real clinical, financial, emergency or other professional matter beyond the fictional exercise, do not invent an answer; direct them to appropriate qualified help. Access, technical safeguards, tutor behaviour and human escalation still require separate operational design and review.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted response patterns for all six F1 lesson-practice companions. |
| v0.1 | 2026-11-23 | Recorded Founder approval of F1 practice content as authored; release gates remain separate. |
