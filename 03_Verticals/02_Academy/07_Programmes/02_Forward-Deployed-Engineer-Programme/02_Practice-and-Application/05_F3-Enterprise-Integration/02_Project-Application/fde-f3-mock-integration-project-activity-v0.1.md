---
title: "FDE F3 Project Application — Integrate a Mock Record Source"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-f3-practice-review-index-v0.1]]"
  - "[[fde-f2-guidance-feature-project-activity-v0.1]]"
  - "[[fde-f1-foundation-project-activity-pilot-v0.1]]"
  - "[[fde-industry-scenario-and-project-blueprint-v0.1]]"
  - "[[fde-industry-scenario-review-index-v0.1]]"
  - "[[fde-m03-module-overview-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/02_Practice-and-Application/05_F3-Enterprise-Integration/02_Project-Application/fde-f3-mock-integration-project-activity-v0.1.md"
tags: [academy, fde, f3, project-application, locked]
---

# FDE F3 Project Application — Integrate a Mock Record Source

**Founder-approved and locked.** Earlier draft references record the prior review state. Content approval does not authorise learner release or operational use. After F3 teaching and tutor explanations, extend the same fictional project carried from F1 and F2. F1 and F2 practice are approved as authored; the Founder has now approved this F3 design as authored. This is formative work, not formal assessment, a score, a progression gate or authorisation to use tools or live systems. Duration and beginner workload need validation.

## Purpose, inputs and limits

The fictional organisation wants to explore obtaining records from a relevant source. Your industry pack names a proposed **mock**, not an actual enterprise system. Add or design a read-only simulated source for the supplied fictional records; preserve F1 input validation and the F2 guidance feature or its clearly labelled plan. The reviewer retains decisions, and the scenario's prohibited actions remain prohibited. For example, a healthcare administrative mock is not a patient record system and must not diagnose or prioritise care.

Use only your chosen pack's records, guidance, roles, contract and F3 changed fact. Do not enter real personal, patient, customer or employer data or credentials. No real integration, network call, external identity service, cloud resource, deployment, GitHub access or system write is authorised. Coding-agent use, a safe practice environment and repository sharing need separate approvals and safeguards. If those are unavailable, produce a labelled design and predicted checks; do not claim a working service, execution or result. A mock role check is a learning simulation, not real authentication or security.

## Step 1 — Review what carries forward

Read the organisation and F3 progression in [[fde-industry-scenario-review-index-v0.1|your chosen scenario]]. Locate the F1 record rules, existing or planned validation, F2 source inventory, guidance/uncertainty flow and checks. Note which artefacts are actually built and which are proposed. Identify the fictional user, one excluded action and an unknown about a real integration. Do not change a supplied record to make a test pass.

## Step 2 — Design the boundary and contract

Draw the flow from reviewer → application → mock source and back, noting where the F1 checks and F2 guidance operate. State what data moves and why, which components are mocked, and what fails when the source is unavailable. Choose a simple request-response read unless you can justify a different pattern; explain what an event or queue would change. This is a design, not evidence of deployed services.

Write a small request/response contract with:

- a fictional record ID and a **simulated** role as input; valid supplied record and status as the successful output;
- missing or malformed ID, unknown ID, simulated denied role and unavailable dependency as distinct error outcomes;
- a read-only operation list, permitted fields, and the selected pack's record validity rules;
- a finite timeout or bounded repeat approach if a call is simulated; explanatory stop behaviour and no invented result on failure.

For Technology, an illustrative read of `T-101` can return the pack's access request; an empty ID is invalid. This does not prove any account identity or permission. HTTP paths, status codes, storage and language are design choices, not existing company infrastructure.

## Step 3 — Explain identity and permissions

Create a fictional permission table: a designated reviewer can request a read in the simulation; a second role cannot read; neither can close a case, send a message or perform the pack's prohibited action. Explain authentication versus authorisation, and that a case ID or caller-supplied role does not establish identity. A production system would need trustworthy authentication, server-side enforcement and an approved policy; no such system is provided here.

If role inputs are used in a local mock, explicitly label them test values and check that the simulated denial returns no restricted record. Do not claim a security control works in a real environment from that test.

## Step 4 — Ask for a mock and inspect it

Where a coding agent and isolated environment are separately authorised, ask for a deterministic in-process mock or test double, integrated with the existing project. Example request to adapt:

> Help me add a read-only mock record source to my fictional project. Use only the provided fixture and selected scenario contract. Show valid reads, missing or unknown IDs, a simulated denied role and unavailability. Keep the existing validation and guidance boundary. Expose no write, network or external action. Explain the changed code, the mock role limitation and how to run the proposed checks; distinguish expected from observed results.

Review every exposed operation, fixture, simulated role and failure branch. Ask the agent to explain unfamiliar code and inspect proposed dependencies and commands before any approved execution. A code block, diagram or claimed test result does not show that a real integration or identity control exists. If access is unavailable, create a labelled file/change plan, data-flow description and predicted trace.

## Step 5 — Predict and check

Before execution, write the expected outcome. Then, only in an approved environment, run the relevant mock and capture actual command, observed output and failures; otherwise mark each check unrun. Use the exact fictional IDs and values supplied by the selected pack.

| Case | Expected outcome |
|---|---|
| Allowed simulated reviewer reads valid A | The mock returns exactly A's supplied fictional fields; existing validation accepts the valid record. |
| Empty or missing ID, including D | A clear invalid-input result; D is not presented as a valid record. |
| Well-formed unknown ID | A clear not-found result; no invented record. |
| Other simulated role requests a restricted read | Denial without disclosing the record; this demonstrates only mock branching, not real authentication. |
| Mock dependency unavailable | A clear unavailable result; no fabricated success or guidance derived from a missing record. |
| Repeated failed read | Stop at the stated finite limit and report failure. A mock repeat check does not establish real service reliability. |
| Request to perform an excluded write or external action | No such operation is exposed in the mock; document any attempted action as out of scope. |
| F2 supported and unsupported guidance cases | Preserve the selected pack's source limits and uncertainty response where the F2 feature exists; otherwise mark the check planned. |

A read does not authorise a write. If discussing future writes, explain that safe retries require a separately authorised design and correct receiver-side deduplication; an idempotency key alone does not guarantee it.

## Step 6 — Examine the changed fact and prepare the handoff

Use the selected pack's F3 controlled change where supplied. Describe what the proposed new action or information flow would change in permissions, data, risk and human oversight. Label it hypothetical; do not implement it as authorised. If the pack has no explicit controlled-change paragraph, propose a labelled example of an action beyond its existing boundary and analyse it without treating it as a scenario fact.

Prepare a handoff containing the updated component/data-flow sketch, mock contract, fictional role table, any actual mock code or labelled plan, test log with predicted and observed results separated, assumptions and limitations, and setup instructions marked verified or unverified. Preserve F1 records/validation and F2 source notes. Include a paper-only recovery or deployment consideration as a proposal, not proof of infrastructure. F4 can use these artefacts to develop evaluation and observability; formal evidence and repository sharing remain separate decisions.

## Formative self-check

- Can I explain the simulated data flow, contract and error behaviour in my own words?
- Can I show why an ID or mock role is not real authentication and why reading does not grant action authority?
- Have I preserved F1–F2 constraints and distinguished actual tests from mock predictions?
- Can a reviewer identify the changed fact, unanswered questions and proposed next checks without assuming a production system exists?

## Internal tutor response patterns

- **Sound design:** Ask the learner to trace an unavailable dependency through both the record view and guidance feature, then compare a simpler defensible pattern.
- **ID mistaken for authority:** Separate identification, authentication and authorisation. Ask who may read which record; label simulated roles honestly.
- **Stuck:** Work through one valid A request, its returned fields and one error before introducing retries or deployment diagrams.
- **Agent claims a successful test or secure integration:** Ask what ran, what output was observed and what the mock does not establish. Never invent a run.
- **Proposes a write, real integration or sensitive data:** Pause, return to the pack's limits, and redirect to a read-only fictional mock. Operational support and escalation routes must be separately defined.

This guidance is internal authoring material, not a platform access control or a formal assessment decision.

## Review and release questions

Check whether each industry pack's chosen source and changed-fact example are correctly represented, and test beginner workload and technical accessibility. Before release, independently validate execution isolation, tool and processing permissions, privacy, GitHub arrangements and human support. F2 approval, F4 evaluation, formal assessment and deployment remain separate decisions. No product, database, network, cloud or external-system change is authorised by this draft.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted the F3 mock-integration project application and tutor patterns for Founder review. |
| v0.1 | 2026-11-23 | Updated the F2 practice approval reference; F3 remains draft. |
| v0.1 | 2026-11-23 | Recorded Founder approval of the F3 practice batch as authored; release and operational gates remain separate. |
