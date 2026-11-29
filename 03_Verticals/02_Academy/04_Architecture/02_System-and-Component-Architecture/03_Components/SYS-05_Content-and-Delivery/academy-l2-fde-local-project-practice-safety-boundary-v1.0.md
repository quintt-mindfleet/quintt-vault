---
title: "Academy Level 2 — FDE local project practice safety boundary"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-fde-local-project-practice-safety-boundary-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-lesson-experience-and-content-blueprint-v1.1]]", "[[fde-f1-foundation-project-activity-pilot-v0.1]]", "[[academy-l2-fde-progressive-project-and-practice-boundary-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-05_Content-and-Delivery/academy-l2-fde-local-project-practice-safety-boundary-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# FDE local project practice safety boundary

> **Founder-approved at stated scope (D-487).** Source-derived logical handoffs only; no implementation, live assessment or release is authorised.

## Why this boundary is needed

[[academy-lesson-experience-and-content-blueprint-v1.1|Lesson Blueprint]] §8 separates FDE application-building from lesson delivery and leaves execution safety open. [[fde-f1-foundation-project-activity-pilot-v0.1|Approved F1 project activity]] distinguishes learner, teaching Tutor and coding agent, a fictional fixture and an unavailable environment. [[academy-l2-fde-progressive-project-and-practice-boundary-v1.0|FDE progressive practice]] connects the stages but does not map a learner's safe local-work handoff or evidence status to the Academy experience. This is a logical boundary around separately authorised learner work, not an Academy-hosted sandbox or a permission to run code.

## Practice handoffs

| Transition | Responsibility | Safeguard |
|---|---|---|
| Prepare activity | SYS-05 relates F1 teaching, the learner's selected approved fictional pack and its objective, record contract and prohibited actions. SYS-01 checks the learner's actual account and entitlement. | Relevant teaching precedes practice; F1 has no assumed model, database, network or deployed service. Preserve the selected pack's facts instead of substituting a different industry's categories. |
| Separate tools and authority | SYS-06 may provide authorised teaching; a coding agent, repository and local environment are separate resources requiring their own review and permission. | The agent assists rather than assesses; the learner inspects and explains work. Do not expose secrets or real patient, customer, personal or employer data, and do not assume a public repository, provider, credentials or live service. |
| If safe access is unavailable | The learner can prepare a labelled plan, proposed files and predicted checks; SYS-05 presents a truthful status under the applicable programme rules. | Do not represent a plan, suggested command or agent assertion as a completed build or observed test. Formative F1 practice is not itself an automatic pass or certification. |
| If work is separately authorised | The learner reviews suggested changes, commands and dependencies before use and keeps fictional records, validation, boundary and evidence notes aligned with the selected pack. | Valid input does not authorise an external action. Approval of the activity alone does not authorise execution, installing a dependency, network access, external processing or sharing. |
| Carry forward | Relate the permitted F1 work or labelled plan, its scenario/version, known limitations and expected-versus-observed checks to the F2 activity. | Preserve actual versus simulated versus unrun status and account boundaries. Do not imply Academy has access to a repository or transfer work across accounts. Eventual formal ZIP submission and actual-run evidence require separately approved assessment arrangements. |

## Candidate checks and open decisions

Not executed: no environment → labelled plan; mock work versus actual run; invalid fixture and prohibited action; separately authorised coding agent versus Tutor; secret in a proposed file; cross-account project access; formal submission not inferred. Tool rights, location, repository visibility, execution isolation, accessibility and learner release remain open.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived Level 2 boundary for Founder review; candidate checks remain unexecuted. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-487); open decisions and unexecuted checks remain. |
