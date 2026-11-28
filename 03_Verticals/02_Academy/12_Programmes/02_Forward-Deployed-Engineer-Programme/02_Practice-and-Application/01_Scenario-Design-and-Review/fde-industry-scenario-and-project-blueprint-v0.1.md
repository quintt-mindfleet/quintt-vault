---
title: "FDE Industry Scenario and Progressive Project Blueprint"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-programme-purpose-and-promise-v0.2]]"
  - "[[fde-programme-structure-and-learning-path-v0.1]]"
  - "[[fde-graduate-capability-map-v0.1]]"
  - "[[fde-m01-module-overview-v0.1]]"
  - "[[fde-m02-module-overview-v0.1]]"
  - "[[fde-technology-support-project-scenario-v0.1]]"
  - "[[ag-integrated-application-blueprint-v1.0]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/12_Programmes/02_Forward-Deployed-Engineer-Programme/02_Practice-and-Application/01_Scenario-Design-and-Review/fde-industry-scenario-and-project-blueprint-v0.1.md"
tags: [academy, fde, practice, scenario-blueprint, draft]
---

# FDE Industry Scenario and Progressive Project Blueprint

**Founder-review draft; no implementation, learner release or assessment standard authorised.** The Founder directed industry-specific fictional scenarios built from one common backbone: author and review one Technology scenario first; only then develop the other industry scenarios together. The list of other industries and their scenarios is not yet selected. This document is a content-authoring blueprint, not a database schema, frontend specification or onboarding form.

## 1. Purpose and boundaries

After each module's written lessons and tutor support, learners progressively develop one application in a GitHub repository, using coding agents as aids and explaining their decisions and checks. The same industry scenario and project continue through F1–F5. Lesson teaching is not replaced by project instructions. Short lesson companions and module applications may prepare the learner; their eventual activity count, required status and content are not decided by this blueprint.

The Academy teaches learners how to work with coding agents; it does not build or provide one. A controlled practice environment is intended but not designed or operationally approved here. A GitHub link and learner-created artefacts are intended as assessment evidence; exact submission, review, permitted assistance, standards and certificate rules remain separate decisions. Formal evidence requires advance disclosure and an explicitly assigned Quintuple-approved human assessor; ordinary private tutor interactions do not automatically become assessment evidence.

## 2. The shared content formula — FDE proposal

Use three logical components when authoring each industry scenario and its activities, informed by but not silently equated with the AG practice formula in [[ag-integrated-application-blueprint-v1.0]]:

1. **Shared activity definition:** learning objective, module/unit links, learner-facing task, staged inputs, working output, checks and permissible scope. The required capability and fixed programme sequence stay consistent across scenarios.
2. **Teaching response patterns:** multiple possible tutor approaches for sound reasoning, missing evidence, a viable alternative, mistakes, uncertainty or a learner needing scaffolding. They guide a curriculum-grounded tutor; they are neither an exhaustive response classifier nor a fixed script, and they do not replace honest uncertainty or human escalation.
3. **Industry context pack:** a separately authored, internally coherent fictional organisation, workflow, users, facts, data, documents, integration, risks, changed facts and value context. Substituting industry nouns alone is not a scenario design.

The pieces are content-design concepts, not a final personalisation formula, database table or enforced product control. Review the FDE model against AG and future programme needs before choosing any shared implementation.

## 3. A common scenario contract

Each pack must explicitly provide:

| Content element | Minimum authoring requirement |
|---|---|
| Identity and scope | Stable working scenario ID and version, industry, fictional organisation and a bounded user problem; note that it is not a real customer. |
| People and authority | Named fictional roles, their decisions and limits; distinguish a model suggestion, human decision and system action. |
| Facts and unknowns | State supplied facts, assumptions to investigate and facts learners must not invent. New stage facts must not silently overwrite earlier ones. |
| Safe inputs | Fictional, internally consistent records and a small source set; identifiers, fields, versions and expected handling, without personal, health, customer or employer data. |
| Common functional spine | View and process bounded records; add an AI-supported feature when useful; simulate an integration; add checks and operational signals; communicate value. Specific implementation choices may differ. |
| Module-by-module progression | Starting state, new facts or changes, learner action, output, checks, dependencies and handoff for each of F1–F5; no hidden prerequisite on a later module. |
| Failures and boundaries | Missing/invalid inputs, unsupported AI answer, integration failure, access boundary and at least one changed fact. Mark what must be simulated; no real action is assumed. |
| Value and commercial context | An identifiable stakeholder and decision, baseline or explicit unknown, costs and uncertainties; do not invent revenue, compliance or validated savings. |
| Cross-scenario equivalence | Coverage of the same capabilities, comparable effort and accessible domain explanation, with domain-specific risks preserved. Document differences and validate, rather than asserting equivalence. |
| Learner/tutor/assessor separation | Learner facts and tasks separate from tutor guidance and any future protected formal assessment; approval of a learning scenario does not automatically approve it as a formal case. |

A stable functional spine makes industry contexts comparable without requiring the same implementation, UI, database, language or conclusion. Equivalent options must still support the same capability evidence. No live system, hosted service, external API or specific sandbox is assumed.

## 4. F1–F5 progression contract

| Stage | Learner-facing build direction | Minimum working output for later activities | Representative verification |
|---|---|---|---|
| F1 — Foundation | Understand the problem and set up a repository; build a small application that accepts and presents fictional records. Use a coding agent to assist, not as an unchecked authority. | Repository, a small runnable or otherwise demonstrable foundation, setup instructions and a brief explanation of the structure. | Known valid record, missing required field and safe handling of an invalid input. Actual execution depends on an approved environment. |
| F2 — Applied AI | Extend the same application with a bounded AI-supported task using scenario documents, with a simulated or otherwise authorised model path. Specify input, output, evidence and uncertainty. | Task specification, feature or representative mock, source references, response and no-evidence behaviour. | Supported answer or summary; a missing or irrelevant source; do not invent evidence. A mock illustrates behaviour, not real model performance. |
| F3 — Enterprise | Extend the project with an appropriately bounded, simulated integration and explain identity, permissions, contracts and failure. | Contract, mock integration, permission/data-flow explanation and tested failure behaviour. | An unauthorised action, invalid request, unavailable dependency and repeat handling where relevant. No production deployment is implied. |
| F4 — Evaluation | Develop an evaluation set, checks and safe operational visibility for the evolved application. | Documented tests, results actually obtained, known gaps and a mock observability or incident response example. | A supported and unsupported answer, invalid data, integration failure and logging that avoids secrets. Do not count a predicted result as a run. |
| F5 — Commercial value | Explain the problem, application, demonstrated evidence, adoption and a plausible commercial path. | Demonstration, value assumptions, stakeholder-facing summary and handover or commercial artefacts. | Distinguish fictional assumptions and estimates from measured outcomes; disclose costs, uncertainties and limitations. |

Outputs above are **proposed formative working evidence**, not final required submission formats, grading criteria, deadlines or an automatic progression gate. Learners may revisit earlier choices and explain why. The repository and its artefacts carry forward; how persistence, selection, access, grading and software execution work remains open.

## 5. Scenario assignment — Founder direction, implementation deferred

The Founder intends onboarding to collect the learner's industry selection, use that selection as a default for the matching approved scenario, and allow the learner to freely choose the closest available industry. This is a **programme-experience direction**, not proof of an existing onboarding process, permission to collect or process data, an inferred employer, a matching algorithm or a schema. Onboarding, permitted data collection, sponsor visibility, storage and retention are deferred until the AG and FDE content and dependent activities can be designed together.

Design for cases where a learner has no selected industry, the desired industry is not offered or the learner changes their choice. Propose a transparent manual selection and a reviewed general fallback where available; do not silently invent or infer an industry. The exact fallback, whether and how a change affects existing project work, mapping of selections to packs, learner choice timing and assessment fairness remain open. Preserve the distinction between independent B2C and organisation-sponsored B2B records; do not transfer personal learning records across them or grant a sponsor access to answers, private tutor chat or faculty notes by default.

## 6. Quality review and future scenario expansion

Review one Technology pack first, including every stage, fictional data, source consistency, domain clarity for beginners, comparable complexity, safety, accessibility, time, rights and traceability. Only after the Founder validates the blueprint and first scenario should the other agreed industry packs be authored. The remaining industry list, pack count and formal case allocation are not predetermined.

Keep the practice case and its tutor guidance distinct from a formal assessment case. If a familiar learning scenario is later assessed, design for prior exposure: examine the learner's own choices and reasoning, use authorised new evidence or changed facts as appropriate, and do not rely on secrecy alone. Approval of one learning pack is not automatic approval of all future industries or of a formal assessment.

## 7. Separate release and operational gates

Repository visibility, learner account and consent arrangements, safe alternative access, confidentiality and IP, dependencies, code execution isolation, outbound network and cost limits, security, processing location, accessibility, support, workload and reviewer capacity remain open. Avoid real employer or personal data, live customer integrations, real payment, unrestricted network access, credentials and production deployment in authored fictional exercises. A protected label or mock description does not enforce technical controls. No onboarding, data collection, system, database, deployment or external-system action is authorised.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted a common FDE industry scenario and progressive project blueprint, recording Founder direction on selection and a first Technology pack for separate review. |
