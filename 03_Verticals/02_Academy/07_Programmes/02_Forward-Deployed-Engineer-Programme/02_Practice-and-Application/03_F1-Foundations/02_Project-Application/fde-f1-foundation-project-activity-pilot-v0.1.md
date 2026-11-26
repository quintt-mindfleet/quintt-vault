---
title: "FDE F1 Practice Pilot — Build the Project Foundation"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-industry-scenario-review-index-v0.1]]"
  - "[[fde-industry-scenario-and-project-blueprint-v0.1]]"
  - "[[fde-technology-support-project-scenario-v0.1]]"
  - "[[fde-m01-module-overview-v0.1]]"
  - "[[fde-m01-u01-l01-python-as-an-integration-language-v0.1]]"
  - "[[fde-m01-u01-l02-typescript-and-json-contracts-v0.1]]"
  - "[[fde-m01-u01-l03-git-tests-and-repeatability-v0.1]]"
  - "[[fde-m01-u02-l01-http-service-basics-v0.1]]"
  - "[[fde-m01-u02-l02-async-and-production-hygiene-v0.1]]"
  - "[[fde-m01-u02-l03-model-internals-and-selection-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/02_Practice-and-Application/03_F1-Foundations/02_Project-Application/fde-f1-foundation-project-activity-pilot-v0.1.md"
tags: [academy, fde, practice, f1, pilot, locked]
---

# FDE F1 Practice Pilot — Build the Project Foundation

**Founder-approved and locked F1 project activity.** The Founder reviewed and approved the pilot. Earlier draft wording records its history. Approval is of the content as authored, not learner release or operational approval. This is one shared, formative F1 project activity to be used with a chosen approved fictional scenario. It follows the F1 written lessons and their tutor explanations; it does not replace them. It is not a formal assessment, a pass requirement or approval to release practice, create accounts, use external services or run code. Duration, accessibility, tool permissions and workload remain to be validated with beginners.

## Activity definition

**Objective:** Understand a bounded user problem, use a coding agent as an assistant rather than an authority, and create and explain a small project that handles fictional records according to the selected scenario's rules.

**Inputs:** The F1 lessons, a selected pack from [[fde-industry-scenario-review-index-v0.1]], especially its organisation, authority limits, records A–E and F1 contract. The examples below use [[fde-technology-support-project-scenario-v0.1|Technology]]; for another pack, use its own record IDs, allowed categories and boundaries, not Technology's. The tutor helps explain the activity; the coding agent helps the learner create or change code. They have different roles and neither supplies an authoritative assessment outcome.

**Starting point:** A learner has completed the F1 lessons. Access to a safe practice environment, a coding agent and GitHub is not yet established. The intended end state is one repository carried into F2–F5; the account, permissions, privacy and execution arrangements need separate approval. If unavailable, produce a labelled design, proposed files and predicted checks; do not claim an application or test was run. Carry it into a repository only when authorised. Do not enter real personal, patient, customer or employer data, secrets or credentials into any tool or project.

**Scope:** A small local record-view or processing flow is enough. No model, web service, database, network connection or deployment is required for F1. A command-line interface is acceptable. Use Python or another justified approach; do not implement both Python and TypeScript merely to demonstrate coverage. HTTP, asynchronous work and models can be explained as choices for later, not falsely represented as implemented.

## Learner-facing steps

### Step 1 — Understand the problem and limits

Read the selected scenario. In a short project note, name the fictional organisation, the staff member using the application, the problem, and one decision that stays with a person. Write at least two things the application is **not** authorised to do. Identify one unknown you would ask about rather than inventing an answer.

For Technology, the support reviewer reads requests; the application must not close a request or send a customer message. Actual case volumes are unknown. Your own scenario may have different limits.

### Step 2 — Translate the supplied data into a contract

List the four supplied fields, what makes each valid, and the allowed categories from your chosen pack. Copy the five fictional records as a fixture without changing their IDs or meaning. Identify which record is deliberately invalid and why. Do not treat a valid record as permission to act on its contents: a valid healthcare request asking for treatment advice, for example, is not permission to give advice.

Technology uses `case_id`, `category`, `description` and `status`; A, B, C and E meet the scenario's rules, while D has an empty `case_id`. Its allowed categories are `access`, `billing`, `usage` and `other`, and initial status is `open`. Other packs define their own categories.

### Step 3 — Plan a small solution

Draw or describe the path from fixture to validation to a readable result. Decide how a reviewer can see valid records and how invalid ones will be reported without silently changing or discarding them. Choose a language and interface and explain why they fit a beginner-sized task. State that the project is fictional and does not perform external actions.

In a brief decision note, explain how Git helps track changes and why JSON or a similar structured format needs a clear contract. In one or two sentences each, explain what HTTP and asynchronous work could be useful for in a future integration and why a model is not needed for this F1 flow. These are design explanations, not claims that these capabilities exist.

### Step 4 — Ask for help, inspect and build

If an authorised tool and safe environment are available, use a coding agent to help create the fixture, validation and display or processing flow. An example request to adapt, not an instruction to contact a particular provider:

> Help me build a small local program in my chosen language for this fictional scenario. Use only the records and validation rules I provide. Show valid records and clearly report invalid ones; do not add network calls or external actions. Explain the files, each validation rule and how to run the program. Suggest tests, but do not claim they ran unless you actually ran them and can show the output.

Before accepting a suggestion, read the changed files and ask the agent to explain unfamiliar code. Compare its rules and records with the pack; correct any invented field, category or authority. Explain in your own words where the input enters, where it is checked, and how the output is produced. Review any proposed command and dependency before using it; do not copy secrets, run unexplained commands or install unapproved packages. If no approved access exists, write the proposed file plan and explain what you would check instead.

### Step 5 — Predict, check and record

Before running anything, write the expected result for each case below. Then, only in an approved environment, run the actual program or tests and record the command, observed result and any failure. Fix or document mismatches. Do not report a predicted result, an agent's assertion or an unexecuted test as an observation.

| Check | Expected behaviour |
|---|---|
| Supplied valid records A, B, C and E | Each is accepted under the selected pack's contract and can be shown or processed. |
| Supplied D | Empty `case_id` is rejected or clearly reported as invalid; it is not presented as valid. |
| Missing required field | A copy of a valid fictional record with its description omitted is rejected or clearly reported. |
| Unknown category | A copy of a valid fictional record with a category outside that pack's allowed list is rejected or clearly reported. |
| Boundary | The flow displays or processes data only; it does not send a message, make a professional decision or perform an external action. Inspect the design/code; a passing input test alone does not prove the boundary. |

Example result entry: `D — expected: invalid (empty ID); observed: not run; reason: no approved environment`. If executed, replace the last two parts with the actual command and result. For Technology, use `T-101` for a valid example and an invented category such as `unknown-category` for the negative test; do not change the supplied fixture itself to pretend it was an original record.

### Step 6 — Prepare the handoff

Collect the problem and boundary note, fictional fixture, solution and decision notes, source files if actually created, and a check log distinguishing expected from observed results. Provide setup and run instructions suitable for another beginner, including prerequisites and any limits; mark commands as unverified if not run. When an approved repository and account arrangement exists, put these materials in the intended project repository and review the changes before sharing. Do not make the repository public by assumption or include credentials. Record assistance used and questions that remain open.

**Carry forward to F2:** the same problem, reviewer, fictional records, validation rules and evidence log. F2 will introduce scenario guidance and a bounded AI-supported feature; do not invent that feature or claim model performance in F1. This handoff is working practice evidence, not a final submission or grading rule.

## Formative self-check

- Can I describe the user, the boundary and an unknown without guessing?
- Can I trace one valid and one invalid record through the solution and explain the relevant code, not just repeat the agent's summary?
- Do the fixture and category rules match my selected scenario? Is a valid record kept distinct from an authorised action?
- Can I show what I actually ran, what happened, and what is still only planned?
- Could another learner understand the setup, choices and limitations without assuming a deployed system?

If not, revisit the relevant F1 lesson, seek tutor guidance or revise the work. These questions are teaching checks, not scores or a prerequisite gate.

## Internal tutor guidance — draft response patterns

This guidance is for authoring and review, not a claim that a platform enforces separation. The tutor should respond to the learner's actual work, preserve their agency and acknowledge uncertainty; it should not complete the project silently or report results it cannot observe.

| Situation | Possible teaching response |
|---|---|
| Sound plan and accurate boundary | Ask the learner to trace an invalid record or compare another viable interface, then explain the trade-off. |
| Learner cannot begin | Return to the scenario's user and one record; help identify the four fields, then offer a small next step instead of the full implementation. |
| Agent-generated code is accepted without understanding | Ask the learner to locate the validation for `case_id`, explain it in their own words and compare it with the pack. Explain an unfamiliar line if needed; avoid pretending to have executed it. |
| A valid but out-of-scope request is treated as permission to act | Distinguish data validity from decision authority; return to the pack's human role and excluded actions. |
| Wrong category or changed fixture | Compare the learner's rule with the selected pack, point out the mismatch and invite a correction and repeat check. |
| Alternative language or interface | Explore whether the same capabilities and checks are met; do not impose a single stack. |
| Test is predicted or agent says it passed | Ask for actual command and observed output; if unavailable, label it unrun and discuss what the result would mean. |
| Tool access, safety or real sensitive data is in question | Stop that activity, avoid sharing or running the data, acknowledge the limitation and direct the learner to the applicable human support route once defined; do not invent an operational route. |

## Review and release questions

Founder review should consider whether the steps are clear for a beginner after F1, whether the coding-agent guidance teaches understanding rather than dependence, and whether the shared activity works with every approved scenario. Pilot different industry packs and learner backgrounds to test time, accessibility, fixture consistency and workload before claiming equivalence. Confirm safe execution, tool and data-processing permissions, repository visibility, support and IP arrangements before learner use. Formal assessment standards, authorised assistance, evidence access and human review remain separate decisions.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted one shared F1 project activity and tutor response patterns for Founder review. |
| v0.1 | 2026-11-23 | Recorded Founder approval and moved the activity into the F1 project application folder. |
