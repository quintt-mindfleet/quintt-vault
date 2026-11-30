---
title: "Academy Build Design — 01 — Auth, identity, context and policy"
version: "0.1"
status: draft
---

# 01 — Auth, identity, context and policy

> **Connected working design — not approved implementation.** Drafted from approved requirements, current controlled amendments and the Founder-approved pre-product mental model. Proposed operations and states are not physical schemas, services or evidence of completed tests. Where specifics are open, do not invent them. No development or release authorised.

**Source anchors:** [[academy-authorization-architecture-v1.5]], [[academy-data-design-identity-organisation-v1.1]], [[academy-contract-design-identity-policy-v1.1]], [[academy-pre-product-experience-and-quint-oversight-decision-v1.0]]. Follow later controlled amendments where they apply; linkages here are scoped inputs, not an atomic completeness audit.

### Boundary and ownership
Auth owns trusted identity, active contextual membership, roles, attributes, relationship facts and permission evaluation interfaces; it does not own commercial eligibility, learning progress, persona charter or programme content. Authenticated human, persona, service and model are distinct. A client-supplied role, skill, organisation or persona is an untrusted claim until verified against authoritative records. Founder is currently also Super Admin, but another admin does not thereby inherit Founder-only authority. Skills support suitability but do not independently grant access.

### Proposed request contract and enforcement
Build an immutable, short-lived request context from authenticated subject, active separate account, acting persona/service if any, organisation and relationship, programme, requested operation, purpose and relevant current attributes. Treat the chosen account/organisation as context selection, not a grant. Ask policy to evaluate exact subject–action–resource–purpose; return allow, deny, missing context or indeterminate with a safe reason and correlation. A protected operation must not run on indeterminate. Independently enforce database restrictions and controls for files, tools, APIs and actions; never rely on the UI or a prompt. Re-evaluate after approval, context change, revocation or delay and immediately before a consequential action.

### Flows and evidence
A B2C/B2B account switch re-establishes context without copying history. A sponsored learner's membership does not grant an organisation access to private chats, raw answers or faculty notes. The system records minimal actor, purpose, resource scope, policy result and outcome; audit alteration or deletion by ordinary roles is prohibited. Preserve lawful correction and disposal under their own authority. Distinguish a rejected human request from an actual denied persona request: the latter follows Nex-to-Founder review.

### Candidate verification and unresolved design
Test spoofed tenant/role, privilege escalation, dual-account switching, revoked access mid-task, unavailable policy service and allowed action after proper human approval. These are unexecuted scenarios. Open: identity provider, permission representation, DB enforcement mechanism, evidence minimisation and retention, context expiry and legal basis; no physical schema, claims format or technology selected.

**Build and handoff:** Define concrete interfaces, ownership, safe failure modes, schema, package versions, test cases and sequence in the coordinated Tech PMO after design decisions. Interfaces between modules cannot bypass independent authorisation. Infrastructure requirements follow the approved design.
