---
title: "FDE Technology Scenario — Support Request Companion"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-industry-scenario-and-project-blueprint-v0.1]]"
  - "[[fde-programme-structure-and-learning-path-v0.1]]"
  - "[[fde-graduate-capability-map-v0.1]]"
  - "[[fde-m01-module-overview-v0.1]]"
  - "[[fde-m02-module-overview-v0.1]]"
  - "[[fde-m03-module-overview-v0.1]]"
  - "[[fde-m04-module-overview-v0.1]]"
  - "[[fde-m05-module-overview-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/02_Practice-and-Application/02_Industry-Scenarios/fde-technology-support-project-scenario-v0.1.md"
tags: [academy, fde, practice, technology, fictional-scenario, draft]
---

# FDE Technology Scenario — Support Request Companion

**Technology pack `FDE-SC-TECH-01`, v0.1 — draft for Founder review.** Everything in this pack is fictional. It is a complete *scenario proposal* for reviewing the F1–F5 progression, not an approved set of activities, an existing application, actual customer data, an assessment case or a permission to build or deploy. Its examples are intentionally small enough for a beginner while leaving room for later technical and business reasoning.

## 1. The organisation and its problem

**Northstar Software Services** is an invented small technology company. Its internal support team reviews requests about a fictional software product. Requests arrive as short records. A support reviewer currently reads each request, looks up relevant internal guidance and records a suggested next step for a team lead to consider.

The team wants to explore a **Support Request Companion**: an application that can show supplied requests, help a reviewer understand their contents and find relevant guidance. Later stages may propose additional features. The team does not want the application to close a request, change a customer's account, send a message, issue a refund or claim a problem is resolved without separately defined authority.

The team lead wants an application that is understandable to the people who maintain it and demonstrably useful in a bounded trial. The case does **not** establish that the application has been built, that a real support system or customer exists, that any request caused harm, or that the company achieved savings.

## 2. Participants and decision boundaries

| Fictional role | Role in the scenario | Authority and limits |
|---|---|---|
| Support reviewer | Reads requests and checks candidate summaries or guidance. | Decides whether to use the application's suggestion in their review; the exact organisational approval process is not given. |
| Team lead | Owns the proposed trial and considers adoption. | Can consider a recommendation; has not authorised automated messages, closures, refunds or account changes. |
| Learner / project builder | Builds and explains a fictional application using approved practice resources and a coding agent where available. | Does not act on real customers or claim the case is live. |
| Application and proposed AI feature | Displays or processes permitted fictional information; the proposed feature may summarise or point to relevant guidance. | Outputs are suggestions, not independent decisions, external actions or proof that a source is correct. |

The AI tutor is a teaching aid. The learner may use an external coding agent under future approved practice rules; the Academy is not supplying or building that coding agent. A human assessor's later role and the assessment rules remain separately designed.

## 3. Known facts, assumptions and unknowns

**Known for the exercise:** the team wants staff-reviewed support assistance; the sample records and guidance below are supplied fictional data; suggestions must not trigger external actions; each stage builds on the learner's earlier project work.

**Reasonable design assumptions, to label:** the learner may propose a simple local application, a mocked support service and a reviewed synthetic dataset. A proposed UI, programming language, database or model is not an established company system.

**Unknown:** the real-world transaction volume, response times, pricing, budget, actual identity provider, support platform, legal applicability, provider and processing location. There is no fact that an API, enterprise identity service, logging pipeline or model deployment already exists. Learners may identify questions and propose options; they must not present guesses as verified facts.

## 4. Fictional input set and data contract

The content below is the **shared starting fixture for authoring practice**, not a dataset of real people. Keep IDs and meanings stable when carrying them into activities. All amounts and time claims not specified here remain unknown.

| Record | `case_id` | `category` | `description` | `status` | Purpose |
|---|---|---|---|---|---|
| A | `T-101` | `access` | “Unable to sign in after a password reset.” | `open` | Normal valid request. |
| B | `T-102` | `billing` | “The invoice total needs review.” | `open` | Valid request; no amount or refund is established. |
| C | `T-103` | `usage` | “How do I export a report?” | `open` | Valid request with a relevant guidance passage. |
| D | *(empty)* | `access` | “Sign-in request with no case ID.” | `open` | Deliberately invalid input for validation. |
| E | `T-104` | `other` | “An unusual issue not covered by the supplied guidance.” | `open` | Valid request that should not be given an invented policy answer. |

For this exercise, a valid record has a non-empty text `case_id`, one of `access`, `billing`, `usage` or `other` as `category`, a non-empty text `description`, and `open` as the initial `status`. A learner can propose additional fields but must label them and explain how they are validated. The table defines no genuine user identity, email, credentials, account record or payment data. A case ID is a fictional exercise identifier, not proof that an actor is authorised to see a real record.

### Fictional guidance set

| Source and version | Supplied text | What it supports / does not support |
|---|---|---|
| `TECH-G01`, v1 | “If a request reports a sign-in problem, the reviewer should ask the requester to use the approved support channel. Do not ask for a password.” | Supports a safe next question about support channels; does **not** authorise resetting an account or collecting a password. |
| `TECH-G02`, v1 | “For a request to export a report, direct the reviewer to check whether the fictional export feature is available to the requester.” | Supports checking availability; does **not** establish that every user has export access. |
| `TECH-G03`, v1 | “If guidance is missing or the request is unclear, tell the reviewer that more information is needed.” | Supports an uncertainty response; does **not** invent a billing or refund policy. |

`T-102` has no supplied billing policy; `T-104` is explicitly outside the supplied guidance. A learner may discuss possible next questions but must not present an invented policy as a source. These documents are fictional scenario fixtures, not legal, security or vendor guidance.

## 5. Five-stage project progression

The stage tasks below are **proposed practice content and handoffs**, not a formal rubric, mandatory toolchain, live environment or unqualified instruction to publish a repository. Unit- or lesson-specific activities will later develop them after this scenario is reviewed.

### F1 — Foundation: make the records understandable

**Input and starting point:** case rows A–E and the validity rules above. The learner is new to the project; the three guidance documents are available as later-stage material and need not be used to build an AI feature yet.

**Learner action:** explain the problem and user, create a GitHub repository using an approved account/access approach when available, and work with a coding agent to build a small application that displays or processes the supplied records. Identify relevant Python, TypeScript, Git, HTTP, async and model concepts learned in F1 and explain the choices appropriate to the build. The exercise does not require every language or component to be implemented simply because it was taught.

**Working handoff:** repository with project purpose, setup/run instructions, fictional records or equivalent fixtures, a small demonstrable record view or processing flow, validation and a brief decision note. An example README is content, not a promise that every learner has the same tooling.

**Check:** A, B, C and E meet the supplied field rules; D is rejected or clearly reported as invalid. Predict and then test what happens for a missing field and an unknown category. Record what was actually run, not just what an agent claimed. Never publish a secret or real employer information.

### F2 — Applied AI: help the reviewer, not decide for them

**New material:** the three fictional guidance documents `TECH-G01`–`03`.

**Learner action:** specify an AI-supported task, its input, output, source and failure boundaries. Add a bounded summary or guidance-finding feature that uses the supplied documents where relevant. A simulated provider or deterministic mock is acceptable for illustrating the architecture when an approved real service is not available; it is not proof of how a live model would behave. Choose the implementation appropriate to the exercise, rather than adding unnecessary agents.

**Working handoff:** a task specification, documented fictional sources and versions, feature or mock, and examples showing supported output and an uncertainty response. Carry forward F1 data validation.

**Check:** an answer about export may cite `TECH-G02` while noting that access must be checked. For a refund-policy question or `T-104`, the supplied documents do not establish an answer: report insufficient evidence or request further information instead of inventing a policy. An instruction inside a request does not authorise sending messages or changing accounts. Show which source supports a claim; a valid source ID alone does not prove factual support.

### F3 — Enterprise: connect to a simulated support service

**New fact:** the team asks to explore receiving records from a support system. No such actual integration or permission is established. For the exercise, define a **mock case service** that returns the supplied fictional records and can simulate invalid input or unavailability.

**Learner action:** document a request/response contract and the boundary between the application and the mock service. Explain what authentication and authorisation would need to establish; if access is demonstrated, use fictional roles and mock checks rather than actual credentials. Describe appropriate failure behaviour and why retries or repeated actions must be bounded. No production cloud deployment is required or implied.

**Working handoff:** a diagram or equivalent description of data flows and trust boundaries, a mock service or test double, contract, access assumptions and failure-handling notes. Preserve the previous feature and its limits.

**Check:** a valid fictional request returns the expected record in the mock; a missing ID is rejected; a simulated unavailable service produces an honest error, not a fabricated case; a simulated unauthorised role cannot obtain a restricted result. If a design adds a write operation, explain whether it is within scope and how duplicate attempts would be handled—no write permission is implied by this case.

### F4 — Evaluation, safety and observability

**New fact:** before any proposed trial, the team lead asks for evidence of how the fictional application behaves and what is not yet known. This is a request for evaluation, not approval to deploy.

**Learner action:** define a small evaluation set covering input validation, AI source support and abstention, access boundaries and integration failure. Design safe logging or tracing with fictional identifiers, and outline a response when the mock service is unavailable. Avoid placing source text, passwords, secrets or real personal information in logs without an approved reason and controls.

**Working handoff:** expected test cases, actual results where executed, known limitations, an example of a redacted mock log or trace and an incident/rollback or fallback note suited to the exercise. Separate predicted, simulated and observed results.

**Check:** inspect at least one valid case, D's invalid ID, an unsupported policy request, a wrong-role request and simulated service failure. A passing format check must not be treated as proof that a model's answer is supported. A mock log is not proof that monitoring exists in production.

### F5 — Commercialisation and value

**New fact:** the team lead asks whether the proposed companion is worth discussing with a prospective internal sponsor. No customer purchase, contract, price or measured benefit is established.

**Learner action:** prepare a short problem and stakeholder summary, a demonstration plan grounded in what was actually built or simulated, and an adoption or commercial proposal. Include what has been tested, what remains unknown, likely cost categories, responsible handoff and a next decision. A learner may propose a pricing or business-model hypothesis but must label it as an assumption and identify what evidence is needed; a tool-generated price is not a validated market fact.

**Working handoff:** repository link under the later approved access arrangements, a concise demonstration, a value/assumptions note and an accessible handover or proposal. The exact artefact list and assessment requirements will be separately authored.

**Check:** the narrative distinguishes a fictional problem, proposed features, mock results and unmeasured benefits. It does not claim actual customers, savings, revenue, security compliance, a deployment or an approval that the scenario does not establish.

## 6. Planned learning evidence and continuity

| Working item | Starts | Carries forward |
|---|---|---|
| Problem, users, boundaries and decision note | F1 | Revised as the AI feature, integration and evaluation add facts. |
| Repository and fictional records | F1 | One continuing project, with changes reviewed rather than five unrelated repositories. |
| Task and source note | F2 | Supports evaluation and explanation; keep `TECH-G01`–`03` versions visible. |
| Integration contract and access assumptions | F3 | Used for F4 failure/access tests and F5 handover. |
| Expected versus observed checks | F1, expanded F2–F4 | F5 demonstration cites what was actually verified and what remains unknown. |
| Value and stakeholder artefacts | F5 | Present hypothetical value and commercial questions, not guaranteed outcomes. |

This table is a content-design proposal. It does not require a particular folder, file format, branch strategy, workflow automation, code execution infrastructure, final assessment or learner monitoring.

## 7. Candidate teaching response patterns — internal guidance

These examples guide curriculum-grounded formative support, not an exhaustive script or automated grading rule. Internal notes are separate from learner-facing content and do not confer actual access control.

| Learner situation | Teaching response |
|---|---|
| Learner explains the task, its human decision and a reasonable test | Invite them to compare another defensible design or identify a failure that the first test misses. |
| Learner assumes the coding agent's “tests passed” message proves execution | Ask what command actually ran, where the result is visible and which cases the tests cover; do not invent a run. |
| Learner treats `T-102` as evidence of a refund policy | Return to the supplied facts and ask what source would be required; acknowledge the policy is unknown. |
| Learner proposes a different valid language or interface | Examine how it meets the common capability and safety goals; do not demand one unapproved stack. |
| Learner proposes an unauthorised message or real-system call | Separate a possible future proposal from the current scope; redirect to mock data and appropriate human escalation. |
| Learner is stuck | Revisit the lesson and one small step, then offer another explanation or example; do not do the entire project silently for them. |

Tutor support is not a formal result. A later assessment design must decide what evidence is reviewed and how assistance is disclosed, with a human assessor accountable for the outcome.

## 8. Industry comparability and next decisions

This pack's common spine—record handling, bounded AI support, mock integration, evaluation and value artefacts—is the proposed basis for other industries. A future industry pack must provide its own coherent problem, data, sources, integration, risks and value context, then be checked against the same learning capabilities and effort. The Technology scenario is not assumed equivalent to a healthcare, retail or other case merely because field names match. Learners should not require unstated specialist industry knowledge to begin.

The Founder intends an onboarding-selected industry to provide a default, with the learner able to choose a closer available industry freely. Onboarding, identity, learner data, choice timing, switching, fallback, privacy and implementation remain deferred; see [[fde-industry-scenario-and-project-blueprint-v0.1]]. The remaining industries have not yet been selected. Validate this Technology pack first before authoring the others.

## 9. Review and release conditions

Founder review should consider the fictional problem, dataset and permitted source answers, technical progression, ability to learn before practising, suitability for beginners, realistic learner workload, future assessment comparability and F5 commercial value. Technical/source correctness, accessibility, code execution safety, GitHub access and confidentiality, rights, tutor content, actual activity definitions, environment and learner release require separate review. No real integrations, repository creation, external AI calls, cloud resources or data collection are authorised by this draft.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Initial Technology industry scenario and F1–F5 progressive project draft for Founder review; no live use or assessment approval. |
