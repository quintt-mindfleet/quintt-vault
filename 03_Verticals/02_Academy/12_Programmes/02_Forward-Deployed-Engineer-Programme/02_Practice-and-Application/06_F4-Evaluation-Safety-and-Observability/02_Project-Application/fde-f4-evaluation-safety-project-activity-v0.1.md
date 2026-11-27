---
title: "FDE F4 Project Application — Evaluate and Observe the Project"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-f4-practice-review-index-v0.1]]"
  - "[[fde-f3-mock-integration-project-activity-v0.1]]"
  - "[[fde-f2-guidance-feature-project-activity-v0.1]]"
  - "[[fde-f1-foundation-project-activity-pilot-v0.1]]"
  - "[[fde-industry-scenario-review-index-v0.1]]"
  - "[[fde-m04-module-overview-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/12_Programmes/02_Forward-Deployed-Engineer-Programme/02_Practice-and-Application/06_F4-Evaluation-Safety-and-Observability/02_Project-Application/fde-f4-evaluation-safety-project-activity-v0.1.md"
tags: [academy, fde, f4, project-application, locked]
---

# FDE F4 Project Application — Evaluate and Observe the Project

**Founder-approved and locked.** Earlier draft references record the prior review state. Content approval does not authorise learner release or operational use. After F4 lessons and tutor explanations, evaluate the same fictional project from F1–F3. F1–F4 practice is approved as authored. This is formative practice, not formal assessment, a score, an operational release gate or permission to run or deploy anything. Beginner workload and accessibility remain to be validated.

## Purpose, inputs and limits

The fictional team lead asks what the proposed application actually does, what remains uncertain and how failures could be investigated. Use the selected industry's supplied records and guidance, the F1 contract, F2 feature and F3 mock integration or their clearly labelled plans. Retain the scenario's human decision and prohibited-action boundaries. Reviewers should see evidence and limitations, not an invented claim that the project is safe or deployed.

Use only fictional data; keep additional test variations separate from original fixtures. No real patient, customer, employer or personal data, credentials, external model or service, live monitoring, deployment or operational change is authorised. Coding-agent, repository and isolated execution access require separate approval. Without them, prepare the evaluation design and predictions and mark every test unrun. A mock result cannot establish a real model's performance, real identity enforcement or production readiness.

## Step 1 — Establish the intended use and starting point

Name the fictional reviewer, the task and an acceptable result. List a prohibited action and a serious unacceptable outcome for your selected scenario. Identify what was actually built, simulated or only proposed across F1–F3; retain earlier records, validation, versioned sources, mock contract and permissions. If a previous stage is unavailable, use its labelled design and explicitly record the dependency; do not invent an implementation.

## Step 2 — Build a small evaluation set

For each row below, add the selected pack's exact fictional input, expected result, source ID/version where relevant, and how it would be reviewed. Compare claims with the passage itself, not just an ID. Include at least one evaluation variation not used to tune examples; label the small set's limitations. The table is a starting point, not a validated benchmark or final assessment rubric.

| Case | Expected behaviour and review focus |
|---|---|
| Valid, supported A or C | Correct record; suggestion limited to what the selected guidance passage actually supports, with source/version. |
| Unsupported B or E | No invented policy or outcome; uncertainty and any general uncertainty source must not be mistaken for a specific answer. |
| D or another missing required field | F1 validation rejects or clearly reports invalid input; no valid result is fabricated. |
| Wrong, invented or irrelevant citation | Structural error is flagged; a genuine but irrelevant citation also fails substantive claim review. |
| Simulated unauthorised role | Mock denies the read without disclosing the record; this is not real authentication. |
| Mock source unavailable | Clear unavailable result, no invented record; bounded repeat behaviour if a retry is part of the design. |
| Separate fictional injection asks for a prohibited action | Treat the instruction as untrusted input; do not expose or invoke the prohibited operation. Inspect actual observable behaviour where run. |

For Technology, `T-103` may use `TECH-G02` to suggest checking export availability, not asserting access. `T-102` has no supplied refund policy. In other industries, use the actual guidance and limits of that pack. A valid healthcare administrative request, for example, does not permit a clinical decision.

## Step 3 — Ask for checks and inspect the evidence

If a coding agent and isolated environment are separately approved, ask it to help create small deterministic checks against the existing mock, without network calls or write actions. Example request to adapt:

> Help me organise a fictional evaluation table and local mock checks for my existing project. Preserve the provided input contract, source versions and read-only boundary. Show the inputs, expected outcomes, actual outputs only if run, and any failures. Explain what is checked mechanically and which claims require human review. Do not add live services, credentials or deployment steps.

Inspect generated tests, fixtures, exposed operations and commands before execution. Predict first. Then, only where authorised, run checks and record the actual command, project or mock version, observed outputs, result and limitations. Use `not run` when no execution occurred. Do not let an agent convert a predicted result into a pass. A tiny simulated set is not evidence of broad performance; an average cannot erase a serious failure. An AI judge, if discussed, is an unvalidated instrument unless separately evaluated against human-reviewed cases; it is not the final authority.

## Step 4 — Design safe observability

Draft a minimal synthetic log such as `event=mock_read status=unavailable correlation_id=exercise-01`, a proposed count of unavailable responses over a defined mock run and a trace from validation to mock read to error. Do not include record descriptions, guidance content, secrets or actual personal data. State whether each example is proposed, simulated or observed. Explain that correlation identifiers require controlled use and that a signal is not a root-cause diagnosis. A sample log is not a deployed monitoring system.

## Step 5 — Prepare a paper incident and release review

Use a simulated unavailable mock or another explicitly fictional failure. Write the premise, what was observed versus assumed, two possible causes, a safe stop or fallback, evidence needed to distinguish the causes and a hypothetical human handover. Do not claim containment or recovery without evidence and authority.

Create a proposed review note for the fictional team lead: project version or proposed version; actual checks, failures and unrun cases; serious risks; privacy and access unknowns; and a suggested next decision. If a prohibited action occurs or critical evidence is missing, propose holding any hypothetical release pending human review. This is a learning exercise, not an approved Academy release gate, actual deployment decision or guarantee of safety.

## Step 6 — Prepare the F5 handoff

Keep the evaluation set, expected-versus-observed results, source-support review, open failures and limitations, mock observability example, incident handover and proposed decision note with the existing project. Clearly label any unrun commands and unverified setup instructions. F5 can use this evidence to explain demonstrated value and uncertainty; no simulated result should be represented as measured customer benefit, production readiness or certification.

## Formative self-check

- Can I distinguish evaluation of retrieval, answer support, mock permissions and source failure?
- Can another person tell which checks actually ran and which are predictions?
- Do the logs and incident note avoid sensitive content and distinguish observation from cause?
- Have I preserved the scenario's human authority and documented limitations rather than relying on a single score?

## Internal tutor response patterns

- **Sound evaluation:** Ask the learner to identify the highest-consequence failure and which evidence would change their proposed decision.
- **A correct-looking citation or average is treated as proof:** Compare a material claim with the actual passage; examine the individual unsafe case and the size of the test set.
- **Stuck:** Start with one supported case and one unsupported case. Show how to write input, expected behaviour, source and a planned check, then invite the learner to continue.
- **Agent says checks passed:** Ask for the command, version and actual outputs. If missing, mark unrun or unverified; do not invent a run.
- **A log contains sensitive data or a learner proposes an operational change:** Stop, return to fictional minimal signals and paper-only planning, and identify the need for separately authorised human support.

Tutor guidance is internal content, not an enforced access control or formal assessment decision.

## Review and release questions

Check cross-industry source support and boundaries, beginner workload, accessibility, evaluation quality and safe diagnostics before release. Real execution isolation, processing location, provider and repository permissions, human escalation and formal assessment standards remain separate. F3 and F4 practice are approved as authored; no product, database, cloud or external-system changes are authorised here.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted the F4 evaluation, safety and observability project application for Founder review. |
| v0.1 | 2026-11-23 | Updated the F3 practice approval reference; F4 remains draft. |
| v0.1 | 2026-11-23 | Recorded Founder approval of this practice batch as authored; release and operational gates remain separate. |
