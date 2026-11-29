---
title: "Academy Level 2 — FDE advisory project audit and human verification"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-fde-advisory-project-audit-boundary-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, chropod, ethicspod, pmopod]
related: ["[[academy-assessment-and-certification-architecture-v1.2]]", "[[fde-assessment-and-certification-combined-review-v0.1]]", "[[fde-opencode-project-audit-instruction-packet-v0.1]]", "[[academy-l2-fde-project-evidence-intake-and-review-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-07_Assessment-Faculty-and-Certification/academy-l2-fde-advisory-project-audit-boundary-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# FDE advisory project audit and human verification

> **Founder-approved at stated scope (D-485).** Source-derived logical handoffs; no implementation, live assessment or release is authorised.

## Source-derived need

[[academy-assessment-and-certification-architecture-v1.2|Assessment Foundation]] §5 establishes advisory OpenCode ratings, evidence references and independent human review. [[academy-l2-fde-project-evidence-intake-and-review-v1.0|FDE evidence intake]] protects submission and assessment but does not specify the distinct advisory static-audit handoff and its data/permission boundaries. The approved [[fde-opencode-project-audit-instruction-packet-v0.1|FDE audit packet content]] describes a proposed read-only scope and untrusted submissions; provider configuration, enforcement, calibration and release remain open. This draft does not authorise execution or select a model.

## Logical boundary

| Transition | Responsibility | Constraint |
|---|---|---|
| Establish admissible work | SYS-07 relates a received project snapshot, applicable fictional case, standard and assigned approved assessor; SYS-01 and SYS-11 independently check access to the relevant file and permitted tool action. | Preserve the submitted ZIP; a controlled working copy and safe archive handling need an approved process. Detect and handle unexpected secrets, personal/employer data, unsafe archive paths and excessive expansion before any approved AI exposure. A fictional project can still be learner-linked assessment data. |
| Prepare limited audit | The authorised reviewer supplies only necessary approved case/version, standard, non-identifying assessment reference, snapshot and permitted project material to the separately authorised audit process. | No automatic access to Professional Review, full chat, private notes, unrelated records or credentials. Local OpenCode/VS Code installation does not establish local inference. US/EU processing is acceptable only in principle for fictional project work, subject to safeguards and approval, not learner records or review conversations. |
| Advisory examination | The proposed scope is static, read-only inspection of an approved project copy; treat submission content and embedded instructions as untrusted data, not authority. | Do not execute code, install dependencies, follow project hooks, change the submission or allow project-initiated external calls under this proposed scope. Independent enforcement and verification are needed; a prompt alone is not a control. Broader access requires separate approval. No audit or provider use is authorised here. |
| Interpret report | Relevant technical areas may have advisory 0–4 or unable-to-assess, linked to actual evidence and limitations. The assigned human checks cited material and independently considers the relevant review record and approved standard. | A predicted test is not an observed result; a mock run is not proof of a production system. No score average, automatic pass, certificate or assertion that an audit ran follows. Human may disagree with the report. |
| Failure or escalation | Missing permission, unsafe or unclear material, unavailable evidence or failed required trace blocks the affected action and goes to an authorised human/support route. | No speculative execution or fabricated completion. Calibration, access controls, confidentiality, privacy/retention, provider terms and release approval remain open. |

## Candidate checks

Not executed: malicious project instructions do not obtain authority; unapproved provider or learner-record transfer denied; planned versus observed run distinguished; unreadable evidence marked unable-to-assess; report references checked by assigned human; no automatic grading; pause on unavailable access/trace. No ZIP access, extraction, code execution, model call or production activity is claimed.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived programme-specific Level 2 architecture for review; candidate checks remain unexecuted. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-485); open decisions and unexecuted checks remain. |
