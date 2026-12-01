---
title: "Academy Auth Detailed Design — Trusted request context and policy outcome"
version: "0.1"
status: draft
---

# Trusted request context and policy outcome

**Focused working design for BD-M01 / Auth.** Sources: [[academy-authorization-architecture-v1.6]]; [[academy-build-policy-resource-boundary-matrix-v0.1]]; [[academy-non-frontend-authoring-workflow-decision-v1.0|D-589]] records the Founder’s authoring direction. [[academy-authorization-architecture-v1.6|Locked Authorization v1.6]] and other applicable controlled authorities prevail.

## Inputs, ownership and failure semantics
A protected request requires authenticated human or non-human actor, relevant user/account, applicable organisation/relationship, requested resource/action and purpose, scoped role/attributes, skills, entitlement and consent/evidence where required. Skills support suitability but do not independently grant access. The request’s actor, client-supplied context and trusted server-derived context must not be conflated.

## Proposed logical evaluation
1. Authenticate the subject using a later-approved mechanism; fetch current account/relationship and independently verify any acting persona or service identity. Context selection from the client is only a hint.
2. Resolve the resource owner and current policy/version, grants, restrictions and required relationship/entitlement/consent. If required context is missing, return a safe needs-context result; if a required trusted service cannot determine the result, return unavailable/indeterminate. Neither permits the protected action.
3. Evaluate applicable grants within their exact scopes; an explicit restriction overrides a grant and default is deny. An authorised result is specific to actor, purpose, resource and action, not a general capability token.
4. Recheck at actual protected access and after delay, revocation, changed scope or a specific human approval. Apply appropriate safe reason and minimised correlation without disclosing hidden resource existence. Define a distinction between an actual persona denial versus missing context/technical failure; do not use labels to exclude a genuine denial from Nex-to-Founder review.

## Review criteria and unresolved decisions
Synthetic cases: spoofed organisation/role; permission expired in queue; valid grant overridden by restriction; unavailable policy source; correctly scoped human approval followed by changed consent. Unexecuted. **Needs decision:** identity/policy product, exact claims/context lifetime, representation, failure protocol and factual reason taxonomy.

## Scope and safety

No physical schema, provider, code, repository, policy grant or real data processing is approved by this draft. Candidate checks are unexecuted; Founder approval of the completed Tech PMO remains required before development in a separate chat, and release remains separate.
