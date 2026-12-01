---
title: "Academy Auth Detailed Design — Role templates, assignments and reporting"
version: "0.1"
status: draft
---

# Role templates, assignments and reporting

**Focused working design for BD-M01 / Auth.** Sources: [[academy-authorization-architecture-v1.6]]; [[academy-role-template-reporting-and-persona-recommendation-decision-v1.0]]; [[academy-non-frontend-authoring-workflow-decision-v1.0|D-589]] records the Founder’s authoring direction. [[academy-authorization-architecture-v1.6|Locked Authorization v1.6]] and other applicable controlled authorities prevail.

## Logical role and assignment model
A role template is an approved version of standard policies/dependencies, not a global entitlement. A subject can hold multiple scoped grants, each with an authoritative assigning human, template version, scope, applicable conditions and revocation/effective facts. The approved matrix distinguishes Founder, Platform Super Admin, Operations, Auditor, organisation owner/admin/coordinator, faculty, assessor and learner; holding one role does not imply another.

## Proposed operation sequence
1. Verify the requesting human’s current power to assign the requested approved template within the target scope and any higher-risk approval conditions in the locked matrix. Do not infer delegator authority from a reporting line or persona instruction.
2. Associate subject, version, exact scope, assigning human, applicable dependencies and effective status through an attributable domain transition. Standard template policies/dependencies apply upon authorised assignment, subject to current context and restrictions.
3. On amendment, expiry or revocation, ensure subsequent protected actions use the currently valid assignment and policy; record correction or revocation with attributable evidence. Exact historical migration/version semantics remain open.
4. A persona may recommend an assignment but an authorised human confirms. A reportee does not inherit a manager’s private data, communications or full permissions. Faculty is not automatically assessor; a qualification is not automatically an operational role.

## Review criteria and unresolved decisions
Use synthetic delegation-beyond-scope, conflicting grants/restrictions, revoked assignment and persona-only recommendation cases; compare expected outcomes to the locked role/action matrix. No checks run. **Needs decision:** exact delegation granularity, policy-template version migration, actor UX and related exception/review mechanisms. This draft does not expand any locked grant.

## Scope and safety

No physical schema, provider, code, repository, policy grant or real data processing is approved by this draft. Candidate checks are unexecuted; Founder approval of the completed Tech PMO remains required before development in a separate chat, and release remains separate.
