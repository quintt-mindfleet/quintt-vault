---
title: "FDE F3 Practice — Specify a Reliable Mock Contract"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-m03-u01-l02-reliability-and-contracts-v0.1]]"
  - "[[fde-f3-mock-integration-project-activity-v0.1]]"
  - "[[fde-industry-scenario-review-index-v0.1]]"
  - "[[fde-f3-lesson-practice-tutor-guidance-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/02_Practice-and-Application/05_F3-Enterprise-Integration/01_Lesson-Activities/Unit-01/fde-f3-u01-l02-reliability-and-contracts-practice-v0.1.md"
tags: [academy, fde, f3, lesson-practice, locked]
---

# Specify a Reliable Mock Contract

**Founder-approved and locked.** Earlier draft references record the prior review state. Content approval does not authorise learner release or operational use. Formative companion to [[fde-m03-u01-l02-reliability-and-contracts-v0.1]] after F3 teaching and tutor explanations. Carry forward the same fictional scenario and project from F1–F2. F1 and F2 practice are approved as authored; F3 practice is now approved as authored. Reuse notes and checks for the [[fde-f3-mock-integration-project-activity-v0.1|F3 project application]], not a separate project. This is not formal assessment, a score or a release gate; workload remains unvalidated.

**Safe working rule:** Use only supplied fictional data. No actual personal, patient, customer or employer data, credentials, live services, cloud resources, deployment or external calls. Coding-agent, repository and execution access require separate approval and safeguards. If unavailable, write a labelled design and predictions; do not claim unrun work as observed. Inspect agent suggestions and do not run unexplained commands.

**Objective:** Define a checkable read contract and reason about invalid requests, unavailable dependencies and repeat calls.

### Step 1 — Write the contract
Describe a read-only mock request containing a fictional case ID and a simulated role, and a response containing the supplied record or a clear error. Define missing or malformed ID, unknown ID and unavailable mock outcomes. No actual endpoint, credential or network is required. Use your pack's exact fields and allowed values; D is invalid because its ID is empty.

### Step 2 — Predict failure and repetition
Choose a finite timeout and retry policy as explicitly hypothetical design values. Predict what happens when a read fails twice: stop and report unavailable, not a fabricated record. Explain why repeating a read generally differs from repeating a write; a write, if separately authorised in future, would require an explicit deduplication design. An idempotency key alone is not proof that a receiving system deduplicates.

### Step 3 — Test the contract
Write inputs and expected results for valid A, D, unknown ID and mock unavailability. Ask a coding agent to suggest a deterministic mock and tests; inspect types, failure paths and exposed operations before any approved execution. Record actual command and results only if run; otherwise mark them predicted. Do not call a real service.

### Step 4 — Carry forward
Keep the request/response examples, assumptions and test log for the F3 project. Note what the contract cannot guarantee about a real provider, actual data or authorisation.

**Self-check:** Does a failure stay a failure rather than a plausible record? A passing mock demonstrates only the tested mock behaviour, not real-world reliability.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted F3 lesson-practice companion for Founder review. |
| v0.1 | 2026-11-23 | Updated the F2 practice approval reference; F3 remains draft. |
| v0.1 | 2026-11-23 | Recorded Founder approval of the F3 practice batch as authored; release and operational gates remain separate. |
