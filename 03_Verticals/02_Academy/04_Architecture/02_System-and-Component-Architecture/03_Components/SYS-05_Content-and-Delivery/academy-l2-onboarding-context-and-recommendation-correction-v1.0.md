---
title: "Academy Level 2 — Onboarding context and recommendation correction"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-onboarding-context-and-recommendation-correction-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-learning-experience-architecture-v1.2]]", "[[academy-identity-account-access-detailed-specification-v1.8]]", "[[academy-l2-learner-onboarding-and-milestones-v1.0]]", "[[academy-l2-learner-memory-and-record-boundaries-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-05_Content-and-Delivery/academy-l2-onboarding-context-and-recommendation-correction-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Onboarding context and recommendation correction

> **Founder-approved at stated scope (D-488).** Source-derived logical handoffs only; no implementation, processing, operational action or release is authorised.

## Source and identified Level 2 handoff

[[academy-learning-experience-architecture-v1.2|Learning Foundation]] §5 provides a guided post-signup introduction and revisable background or diagnostic context, with meaningful recommendations and alternatives. The approved [[academy-identity-account-access-detailed-specification-v1.8|identity specification]] IA-19–21 describes a route to correct onboarding information and separately reviewed identity-sensitive changes. [[academy-l2-learner-onboarding-and-milestones-v1.0|Onboarding and milestones]] names the experience, while [[academy-l2-learner-memory-and-record-boundaries-v1.0|memory architecture]] addresses optional Tutor memory, not the correction and recommendation handoff for onboarding context. This draft does not choose any profile fields, onboarding question or mandatory diagnostic.

## Logical lifecycle

| Stage | Responsibility | Constraint |
|---|---|---|
| Introduce and collect | CMP-26 offers the introduction after signup; CMP-04/03 check the actual account, applicable purpose and authority for any separately approved context. | Clarify purpose, notice and optionality as decided; collect only suitable information necessary for the relevant purpose. Questions, consent/legal basis, verification ordering and accessibility remain open. B2C and each B2B record stay separate. |
| Suggest and explain | CMP-26 may use allowed, current learner-supplied context or an authorised self-assessment to suggest relevant learning and explain the recommendation; learner can explore other eligible options. | A self-assessment is revisable support context, not a diagnosis, permanent profile or automatic entry barrier. Recommendations do not alter approved sequence, FDE prerequisite or entitlement rules. Do not infer an employer or diagnose from industry. |
| Correct context | The learner can request correction of the appropriate account's onboarding information. CMP-04 routes straightforward edits where permitted, and identity, verification or other sensitive changes to authorised Quintuple review where required. | No universal direct-edit grant or specific verification process is chosen. Distinguish a learner statement from an AI inference; identity/address and organisation policy follow their separate approved boundaries. |
| Reconsider output | For a permitted correction, the experience can reconsider the affected recommendation against current authorised context and programme rules, and tell the learner the supported status. | Do not silently overwrite prior formal evidence, progress or a selected scenario, transfer data between accounts or promise the same recommendation. Scenario changes and enrolled-version consequences remain separately governed and open. |
| Failure or disputed change | Communicate known status and offer an independently authorised human route if needed. Block an affected protected edit when required permission or trace fails absent an approved alternative. | Do not report that unverified information was saved or that a change was approved. Minimise notice and trace; lawful retention and correction rights require qualified review. |

## Candidate checks

Not executed: revisable diagnostic without entry denial; appropriate correction versus identity review; explanation plus eligible alternative; no cross-organisation transfer; correction does not erase assessment or memory; scenario choice is not silently changed; unavailable control gives honest pending state. No onboarding data is collected or service released.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived Level 2 boundary for Founder review; candidate checks remain unexecuted. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-488); open decisions and unexecuted checks remain. |
