---
title: "Academy — Sponsored learner and organisation reporting"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-experience-sponsored-learner-reporting]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-experience-interaction-batch]]", "[[academy-user-experience-and-journeys]]", "[[academy-component-spec-accounts-organisations]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/02_Product-and-Experience/Interaction-Specifications/academy-experience-sponsored-learner-reporting.md"
tags: [academy, product-experience, interaction-specification, locked]
---

# Sponsored learner and organisation reporting

> **Founder-approved interaction requirements at stated scope (D-468).** Source documents prevail. These are not approved UI, visual designs, exact fields, technical stack, implemented screens, tests or permission to build. Outstanding decisions are not silently selected.

**Users:** invited sponsored learner and authorised organisation representative. **Sources:** [[academy-user-experience-and-journeys]] §4; [[academy-component-spec-accounts-organisations]]; [[academy-component-spec-invitations-seats]].

| State | Required interaction | Boundary / exception |
|---|---|---|
| Invitation presented | Explain sponsoring organisation and selected programme entitlement; guide user to appropriate separate B2B account. | Acceptance and email-verification/onboarding order remains open. Invalid/expired invitation cannot be accepted; direct learner to organisation representative. |
| Invitation accepted | Show actual acceptance/enrolment and next permissible action; distinguish entitlement from qualification or study access. | No personal B2C learning history is copied into sponsored account. FDE beyond preview requires verified AG completion. |
| Organisation dashboard | Show only authorised invitation, enrolment, progress, module and outcome/certificate statuses within current organisation and role. | No default raw assessment answers, private Tutor chats or faculty notes. Metadata never grants protected evidence access. |
| Suspension / departure | Explain actual access state and appropriate support route; distinguish suspension and formal removal. | Do not automatically grant credit for suspension; protect independently retainable earned certificates, not all organisation records. |
| Data missing / access revoked | State appropriate status without revealing another organisation’s data. | Recheck current account, role and relationship on each protected request. |

**Candidate checks:** one learner's direct history is not in sponsor view; wrong organisation denied; expired invitation not accepted; departing learner retains separately retainable certificate. Unexecuted. **Open:** certificate access mechanism, invitation onboarding order and reporting granularity.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded interaction states and unexecuted acceptance examples. |
| v1.0 | 2026-11-23 | Founder approved this selected interaction authoring at stated scope (D-468); open choices and checks remain. |
