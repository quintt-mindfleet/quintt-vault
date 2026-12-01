---
title: "Academy Auth Detailed Design — Account recovery and address withdrawal"
version: "0.1"
status: draft
---

# Account recovery and address withdrawal

**Focused working design for BD-M01 / Auth.** Sources: [[academy-authorization-architecture-v1.6]]; [[academy-exception-identity-access-v0.1]]; [[academy-non-frontend-authoring-workflow-decision-v1.0|D-589]] records the Founder’s authoring direction. [[academy-authorization-architecture-v1.6|Locked Authorization v1.6]] and other applicable controlled authorities prevail.

## Recovery paths under existing authority
If active A is inaccessible and inactive B is already verified and unexpired, a recovery code may be sent to B; after proper proof the user may recover and make B active. This is a narrow exception to normal active-only communications. If neither eligible verified email is accessible, direct the user to the relevant email provider or organisation; no support override is assumed.

## Proposed operation sequence
1. Accept a recovery request without revealing whether a submitted address is registered. Determine through trusted identity records whether B is associated, verified, unexpired and eligible for the narrow recovery path.
2. Send a recovery-purpose verification only to an eligible B. Treat dispatch, delivery, proof and secure session as separate facts. Provider failure or uncertainty does not create recovery authority.
3. On valid proof, create or resume a secure session under the later-approved identity mechanism and activate B. To remove inaccessible A after recovery, require the approved additional verification through B; add C using the normal proof and applicable B2B approval process.
4. An authorised organisation may withdraw approval of a secondary address. Notify the learner and prevent future use for the sponsored account. Do not invent how to withdraw an active/only accessible address; that fairness and security case remains open.

## Completion and safeguards
Loss of B2B sponsorship does not justify retaining access to organisational learning records merely to preserve certificates. The earned certificate remains independently retainable and verifiable; identity verification and delivery require a separate approved design. Support personnel and personas cannot bypass identity proof or inherit a human exception merely to restore access.

## Review criteria and unresolved decisions
Synthetic checks: verified vs expired B, inaccessible A/B, failed code delivery, B2B approval withdrawn and attempted old-account data transfer. Unexecuted. **Needs decision:** secure-session controls, exact recovery proof/time limits, lawful handling of released addresses, active/only-accessible withdrawal and independent certificate retrieval.

## Scope and safety

No physical schema, provider, code, repository, policy grant or real data processing is approved by this draft. Candidate checks are unexecuted; Founder approval of the completed Tech PMO remains required before development in a separate chat, and release remains separate.
