---
title: "Academy — Identity, verification and onboarding"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-experience-identity-onboarding-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-experience-interaction-batch-v1.0]]", "[[academy-user-experience-and-journeys-v0.3]]", "[[academy-component-spec-identity-context-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/02_Product-and-Experience/Interaction-Specifications/academy-experience-identity-onboarding-v1.0.md"
tags: [academy, product-experience, interaction-specification, locked]
---

# Identity, verification and onboarding

> **Founder-approved interaction requirements at stated scope (D-468).** Source documents prevail. These are not approved UI, visual designs, exact fields, technical stack, implemented screens, tests or permission to build. Outstanding decisions are not silently selected.

**Users:** direct learners, sponsored learners, organisation representatives and authorised staff. **Sources:** [[academy-user-experience-and-journeys-v0.3]] §2–4; [[academy-component-spec-identity-context-v1.0]]; [[academy-component-spec-accounts-organisations-v1.0]].

| State | What the experience must show / allow | Boundary / exception |
|---|---|---|
| Registration or sign-in | Distinguish intended direct and organisation account context; request only approved, purpose-explained information. | A person’s B2C and each B2B account use separate emails; no automatic record transfer. Do not disclose whether another account exists. |
| Email unverified / verification pending | Explain verification and a permitted way to resolve it; do not present a pending attempt as verified. | Email verification is required for Academy/programme information and free lessons. Exact onboarding/verification order and expiry/resend mechanics remain open. |
| Guided onboarding | Offer a guided introduction and purpose-limited, revisable information as requirements are later agreed. | Required fields, questions, completion rules and recommendation method are not selected. Recommendations cannot override eligibility or change programme order. |
| Multiple authorised roles or accounts | Clearly identify active account/organisation/role, and offer only independently permitted context changes. | A role-selection control does not itself grant that role; no cross-account history merge. |
| Interrupted, failed or stale context | Explain what can be resumed or corrected and offer appropriate support. | Recheck current identity and authority; no invented auto-recovery or security bypass. |

**Candidate checks:** unverified account cannot see restricted information; switching from direct to sponsored does not reveal personal history; pending verification is not success; unknown mandatory fields do not get hard-coded. All unexecuted. **Open:** data fields and purpose, ordering, re-entry, recovery, address canonicalisation, privacy and retention.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded interaction states and unexecuted acceptance examples. |
| v1.0 | 2026-11-23 | Founder approved this selected interaction authoring at stated scope (D-468); open choices and checks remain. |
