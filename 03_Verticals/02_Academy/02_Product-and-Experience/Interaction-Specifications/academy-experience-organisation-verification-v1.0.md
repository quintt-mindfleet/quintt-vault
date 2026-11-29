---
title: "Academy — Organisation registration and verification"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-experience-organisation-verification-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-experience-interaction-batch-v1.0]]", "[[academy-user-experience-and-journeys-v0.3]]", "[[academy-component-spec-accounts-organisations-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/02_Product-and-Experience/Interaction-Specifications/academy-experience-organisation-verification-v1.0.md"
tags: [academy, product-experience, interaction-specification, locked]
---

# Organisation registration and verification

> **Founder-approved interaction requirements at stated scope (D-468).** Source documents prevail. These are not approved UI, visual designs, exact fields, technical stack, implemented screens, tests or permission to build. Outstanding decisions are not silently selected.

**User:** organisation registrant/representative; review by Quintuple. **Sources:** [[academy-component-spec-accounts-organisations-v1.0]]; [[academy-user-experience-and-journeys-v0.3]] §4.1.

| State | Interaction | Boundary / exception |
|---|---|---|
| Registered / email unverified | Guide representative to required email verification and permitted next steps. | Organisation and representative authority are separate from email verification. |
| Email verified, organisation unverified | Permit appropriate free exploration; show that verification is needed for paid actions and invitations. | Do not infer organisational approval or permit invitations from registration alone. |
| Submitted / under review | Show factual submission and review status with required next action if known. | 24 working hours is Founder direction from required-information submission, not automatic approval or a demonstrated service level; calendar remains open. |
| More information / delayed / rejected | Explain permitted status and request only necessary information through appropriate route. | Do not claim PAN/GST mandatory for every organisation; avoid unauthorised evidence disclosures. |
| Verified or authority changed | Show actual verification and permitted role-scoped actions; recheck authority on change. | Owners/admins/coordinators have distinct approved scopes; change of representative is not automatically authorised. |

**Candidate checks:** timeout does not verify; free exploration after email verification does not grant paid action; unverified representative cannot invite; evidence inaccessible to unrelated organisations. Unexecuted. **Open:** fields, exact evidence, verification calendar, reviewer capacity and response wording.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded interaction states and unexecuted acceptance examples. |
| v1.0 | 2026-11-23 | Founder approved this selected interaction authoring at stated scope (D-468); open choices and checks remain. |
