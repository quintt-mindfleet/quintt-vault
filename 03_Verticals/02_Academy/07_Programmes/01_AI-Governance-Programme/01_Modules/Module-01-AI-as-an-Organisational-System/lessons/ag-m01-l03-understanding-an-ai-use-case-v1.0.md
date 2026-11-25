---
title: "AG M1 L3 — Understanding an AI Use Case"
type: vertical-kb
status: draft
version: v1.0
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[ag-m01-module-overview-v1.0]]"
  - "[[ag-graduate-capability-map-v1.0]]"
  - "[[ag-m01-l02-ai-in-organisational-workflows-v1.0]]"
  - "[[academy-lesson-experience-and-content-blueprint-v1.0]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/01_Modules/Module-01-AI-as-an-Organisational-System/lessons/ag-m01-l03-understanding-an-ai-use-case-v1.0.md"
tags: [academy, ai-governance, lesson, draft]
---

# AG M1 L3 — Understanding an AI Use Case

**Content identity:** `ag-m01-l03` (working label) · **Order:** 3 of 3 · **Master language:** English · **Estimated learner time:** 120 minutes, unvalidated · **Capability:** GC1, with an introduction to GC2 and GC3.

**Authoring notice:** Draft English master lesson, not learner-approved or an executable schema. Internal review guidance must be separated before future publishing. The application is formative practice, not a formal project or certification requirement. No pass mark, time lock or faculty-reviewed milestone is established. No coding is required.

**Lesson outcomes:** scope an AI use case, map its components and participants, distinguish known facts from assumptions and gaps, and explain what the map does and does not establish.

**Case:** Harbour Dairy Distribution is a fictional teaching scenario, not Quintuple's real pilot. Its proposed tool suggests a delivery order for a dispatcher to review. An approved order is communicated to a driver. How data is checked and how exceptions are handled have not been established.

## Step 01 — Opening hook | `opening_hook` | 8 min

A manager says, “Our AI delivery system is governed.” You are asked what that means. You have only seen the assistant's screen and a route suggestion.

Can you tell whether the full use case is governed? Write down three things you would need to learn about the people, information or decisions around it. A screen is evidence that a screen exists; it does not establish that the surrounding workflow is safe or that controls operate.

## Step 02 — Purpose | `learning_purpose` | 7 min

A **use-case map** is a structured description of a specific situation in which an AI capability is used. It is not a complete risk assessment, a legal opinion or proof of control effectiveness. Its purpose is to establish what you know and where you need further information before making governance decisions.

By the end of this lesson you will produce a simple map and explain its limits.

## Step 03 — Content block: define the boundary | `content_block` | 18 min

Begin with a purpose: what outcome is the organisation trying to support? Then set a boundary. In the Harbour Dairy example, a useful first boundary is “suggest and review a delivery order,” not “govern every operation in the company.”

Identify:

- **Purpose and context:** why the use case exists and under what circumstances it is used.
- **Participants:** users, accountable roles, other people and connected systems.
- **Inputs:** information supplied to the application or model, and what is unknown about its origin or quality.
- **Outputs:** suggestions, classifications or other results.
- **Decisions and actions:** who or what can approve, change, communicate or execute something.
- **Affected parties:** people or groups who may experience the consequences.
- **Unknowns:** information you need before drawing conclusions.

The use-case boundary should include consequential handoffs even when those occur outside the screen. It need not attempt to document every activity in the enterprise.

## Step 04 — Worked example | `worked_example` | 15 min

| Map element | Harbour Dairy working note |
|---|---|
| Purpose | Help a dispatcher consider a proposed delivery order. |
| AI involvement | A tool provides a suggested order; the model and inputs are not yet characterised. |
| People | Dispatcher reviews; driver receives an approved order; shops may be affected. |
| Decision/action | Dispatcher may approve or change a suggestion; the approved order is communicated to the driver. |
| Known limitations | The example does not establish input quality, record keeping, escalation or whether the design has been deployed. |
| Questions | Who provides the delivery information? Can the driver challenge an order? How is approval recorded? |

The map is intentionally incomplete. “Unknown” is a useful finding, not a failure. Do not turn a plausible assumption into a verified fact merely to complete the table.

## Step 05 — Practice: find the missing information | `practice_activity` | 20 min

A fictional college is considering an application that suggests the order in which staff should review student support requests. Staff decide what to review; the lesson gives no further facts.

1. State a bounded purpose in one sentence.
2. Name one likely user and two groups who might be affected. Label guesses as assumptions.
3. Identify one model output and a decision that should not be assumed to be automatic.
4. Write three questions about data, authority or escalation.
5. State what you cannot conclude from the description.

Do not use real student data. If the situation is ambiguous, explain the ambiguity instead of filling gaps with invented details.

## Step 06 — Content block: facts, assumptions and evidence | `content_block` | 15 min

A **fact for the scenario** is something supplied or verified within its scope. An **assumption** is something you treat as possible or temporarily true without sufficient evidence. An **unknown** is a question you have not resolved. Evidence might include an approved workflow description, interviews, a relevant decision record or observed system behaviour; each has its own limits.

For example, a document may show that approval was designed, while a reviewed operational record may help establish that a particular approval occurred. Neither automatically proves that approval works correctly in every case. When actual implementation claims matter, check appropriate evidence and permissions.

For practice, use the scenario facts given and label any additions. Later governance work can investigate the data, risks, controls and applicable requirements in more depth.

## Step 07 — Apply: create your use-case map | `application_task` | 25 min

Use the fictional delivery or college scenario and complete this template. A professional may use a workplace scenario only after an appropriate process and permission are defined; for now use a fictional, non-sensitive example.

| Field | Your note | Known / assumed / unknown |
|---|---|---|
| Purpose and boundary | | |
| Users and responsible roles | | |
| Inputs and where they come from | | |
| AI output | | |
| Human or system decision | | |
| Resulting action and handoffs | | |
| Affected people | | |
| Evidence or questions needed | | |

Explain your map to the tutor or review it yourself using these prompts: Did you distinguish a suggestion from an action? Did you include anyone affected outside the direct users? Are unknowns labelled? Does the boundary include a meaningful handoff?

This map is a practice artefact. It may be useful for later module activities, but no formal Applied Project, scoring or certification requirement is set here.

## Step 08 — Understanding check and closure | `understanding_check` | 12 min

Answer:

1. What is the scope of your use case, and what have you deliberately left outside it?
2. Which entry in your map is an assumption, and how would you check it?
3. Why does a map of a designed control not prove the control is operating?

**Module takeaway:** A governed AI discussion begins with a bounded understanding of the system, its information, people, decisions and effects. You have built a starting map—not yet a full governance architecture. The next module will develop governance and accountability in greater depth.

---

## Internal review guidance — not learner-facing

**Practice feedback:** A reasonable college map may identify support staff as users and students as affected parties, but roles and data must be labelled as assumptions unless supplied. Staff decide the review order in the stated scenario; the description does not establish automated decisions on admissions or grades. Useful questions include what data is used, who can change a suggestion and where exceptions go. Look for a bounded purpose, distinction between recommendation and action, explicit unknowns and evidence questions. Do not score this draft practice or claim competence from a completed template alone.

**Tutor boundaries:** Help learners clarify scope and identify contradictions; do not fill in unknowns as facts, evaluate formal certification or reveal private conversation details to sponsors. Explain uncertainty and recommend human help where appropriate. The exact support and escalation process remains open.

**Sources and review:** Quintuple-authored teaching method aligned to [[academy-lesson-experience-and-content-blueprint-v1.0]] and [[ag-graduate-capability-map-v1.0]]. Fictional scenarios do not assert deployment, outcome or legal status. Before approval, test time, accessibility, realism and whether learners can transfer the method to a different context. Internal guidance requires separate classification and access controls at publication.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Initial draft of the use-case mapping lesson with guided scenario, application template and internal review guidance. |
