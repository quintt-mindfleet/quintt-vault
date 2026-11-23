---
title: "FDE Capstone Brief"
type: capstone-brief
programme: fde
doc_kind: fde-capstone-brief
status: draft
version: v1.0
canon_version: v1.0
last_updated: 2026-10-30
owner: Founder
classification: internal
agent_scope: tutor
audience: student
capstone_components: 5
rubric_id: "FDE-CAPSTONE-RUBRIC-v1.0"
pass_rule: "overall ≥ 70% · ≥ 2 on every dimension · no unresolved critical safety failure"
vault_path: "03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/03_Capstone/FDE-Capstone-Brief-v1.0.md"
tags:
  - capstone
  - fde
  - student-facing
  - assessment
related:
  - "[[FDE-Programme-Blueprint-v1.0]]"
  - "[[FDE-Capstone-Rubric-v1.0]]"
  - "[[FDE-Exception-Protocol-v1.0]]"
---

# FDE Capstone Brief

> **You are not being asked to build the most impressive system. You are being asked to take one ambiguous business problem all the way to a system you can defend — and to be honest about the parts you did not solve.**

---

## §1 — What the capstone is for

The programme's outcome claim is that you can take an ambiguous business problem through to a deployed, evaluated, governed system, and defend the decisions you made while doing it.

That cannot be demonstrated in fragments, which is why this is one capstone rather than six module projects. The AI Governance programme's capstone defends a governance plan. This one defends a working system. Together they are your evidence of competence.

The standard is not perfection. It is **defensibility**: every claim in your submission should survive a question about how you know it.

---

## §2 — The five evidence components

Your submission has five parts. They map one-to-one onto the rubric's five dimensions, so the evidence you submit is exactly what is assessed.

| # | Rubric dimension | What you submit | What it must show |
|---|---|---|---|
| 1 | **Problem fit** | Discovery brief and process map | Who the users are, what the work costs today, what evidence you have, what alternatives exist, what the scope is, what is explicitly out of scope, and the baseline |
| 2 | **Engineering** | Repository | Architecture and data-flow diagrams, API contract, a note on why you chose the model you chose, tests, README, pinned dependencies, and no committed secrets |
| 3 | **Evaluation** | Versioned evaluation set and results | The set, its provenance and coverage, the results, a failure analysis of what it got wrong, and a limitations statement |
| 4 | **Safety and operations** | Safety dossier and operations handover | Access control, data minimisation, injection tests, approvals, residual risk — plus logs, metrics, traces, limits, rollback, and the incident path |
| 5 | **Value and communication** | Value plan and demonstration | Baseline, target, measurement period, costs, attribution caveats; a 5–8 minute recorded demonstration; a one-page executive summary |

**Component 3 is a set, not a score.** A single number without the items behind it cannot be assessed.

**Component 4 is two documents in one dimension.** A system that is safe but has no operating path, or operable but unsafe, fails the dimension.

---

## §3 — The four approved scenarios

Each scenario has fictional data and mocked external systems. You may choose one, or propose an equivalent for approval before you begin.

| Scenario | The user | The problem | What makes it hard |
|---|---|---|---|
| **A — Internal operating-procedure assistant** | A factory floor supervisor | Procedures are in a 400-page PDF and a wiki nobody trusts; questions get answered from memory | Conflicting sources, version currency, and the refusal case where the procedure does not cover the situation |
| **B — Support-ticket triage copilot** | A support team lead | Tickets are triaged by hand, inconsistently, and the backlog grows every month | The classification taxonomy is ambiguous, and a wrong priority is costlier in one direction than the other |
| **C — Manufacturing maintenance knowledge helper** | A maintenance technician | Fault knowledge lives with three retiring engineers | Long tail of rare faults, and a wrong instruction has physical consequences |
| **D — University student-services navigator** | A student services officer | Eligibility rules span several documents that disagree | Rules change annually, and an incorrect answer creates a commitment the institution must honour |

**Choose on the basis of the problem you can investigate, not the system you can build.** The scenario that is hardest to build is frequently the one that is easiest to evaluate, because the failure modes are visible.

---

## §4 — The safe-learning boundary

This boundary is absolute. It is a platform safety constraint, not a suggestion.

1. **Never** connect a course agent to a real customer, student, patient or employee system.
2. **Never** paste real personal, confidential or regulated information into an unapproved model or tool.
3. **All external actions** in labs must be mocked, reversible, or explicitly approved in writing.

If you believe your scenario requires an exception, the answer is no. Change the scenario.

---

## §5 — How you submit

| Item | Requirement |
|---|---|
| Format | A repository plus a submission document that links to each evidence component |
| Versioning | Each save is a new version. The latest version at the deadline is the one assessed |
| AI-use disclosure | **Mandatory on every submission, including when no AI was used.** Tools, purposes, and governance notes |
| Scenario proposal | If not one of A–D, submit the proposal and wait for approval before starting |
| Demonstration | 5–8 minutes, recorded. It must include one path that fails or one limitation, shown deliberately |

**On the AI-use disclosure.** It is required at the platform level, and it is itself an assessed governance artefact. A submission that used AI extensively and discloses it precisely is stronger than one that used AI lightly and discloses it vaguely. The disclosure is not a confession; it is evidence that you understand what you were doing.

**On the demonstration.** A demonstration with no visible limitation is a demonstration of marketing, not of engineering. Show the failure you know about.

---

## §6 — What happens after you submit

1. **Your submission is assigned to a Programme Assessor.** Assessment is against the published rubric, which you can read before you start.
2. **You attend a recorded viva.** Twenty minutes, against the same rubric. The assessor will ask you to explain decisions, defend numbers, and account for the limitations you stated. You will be asked about things that went wrong.
3. **A result is recorded**: `pass`, `referred`, or `fail`.
   - **Pass** — the certificate is issued.
   - **Referred** — you may submit a new version and be re-vivaed.
   - **Fail** — recorded by the platform; cohort retry policy is an institutional decision.

**You must have completed the mastery gate for every unit before the capstone is assessed.** Passing the mastery gate does not earn the credential; earning the credential requires passing every mastery gate.

---

## §7 — The five things that most often cost marks

Drawn from assessment practice, stated here because they are avoidable:

| What goes wrong | Why it costs marks | What to do instead |
|---|---|---|
| **An evaluation set you built to pass** | The failure analysis in component 3 is empty, which is the strongest available signal that the set measured nothing | Include items the system fails, and analyse them |
| **No baseline** | Component 1 and component 5 both lose the ability to claim anything | Measure the current process, even roughly, before you change it |
| **A demonstration with no limitation** | Component 5 reads as a pitch rather than an engineering account | Show the known failure, and say what it would take to fix |
| **A safety dossier that restates policy** | Component 4 is assessed on whether specific risks were identified and mitigated, not on whether the right words appear | Name the failure mode, the control, and the residual risk |
| **A value plan with one number and no bounds** | Component 5 is assessed on whether the claim is attributable | State the measurement period, the counterfactual, and what you cannot separate |

---

## §8 — What good looks like

A strong submission is recognisable in one reading, and not because it is large.

- **Every claim has a source** — a measurement, a document, an observed behaviour, or an explicit statement that it is an assumption.
- **The limitations statement is specific.** "The system has not been evaluated on documents longer than ten pages" beats "further testing is recommended."
- **The demonstration shows a failure and its handling.** This is the single most reliable marker of a student who understands their own system.
- **The repository explains itself.** A reader who was not present can run it, and can see why it is shaped as it is.
- **The value plan could be defended in front of a finance reviewer.** It has a baseline, a period, a cost, and the portion you are not claiming.

---

## §9 — Programme references

| Document | What it gives you |
|---|---|
| `FDE-Capstone-Rubric-v1.0` | The five dimensions, the four performance levels, and the pass rule. Read it before you start |
| The 36 canon chapters | The method for every component. F5 in particular is the capstone's spine: discovery, mapping, scope, value |
| Your strand mastery banks | A self-check on whether you can apply each method before you are assessed on it |

**Assessment apparatus is not indexed into the Tutor.** If you have a question about what the rubric means, ask your assigned assessor before the viva — not the Tutor, which will correctly refuse to discuss assessment apparatus.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-30 | Initial authoring. Student-facing capstone brief: purpose, the five evidence components mapped 1:1 to the rubric dimensions, the four approved scenarios with what makes each hard, the absolute safe-learning boundary, submission mechanics including the mandatory AI-use disclosure and the requirement to demonstrate a limitation, the post-submission path through assignation, recorded viva and three outcomes, the five avoidable losses of marks, and a description of what a strong submission looks like. | masterpod (Strategy & Capital) — for Founder ratification |
