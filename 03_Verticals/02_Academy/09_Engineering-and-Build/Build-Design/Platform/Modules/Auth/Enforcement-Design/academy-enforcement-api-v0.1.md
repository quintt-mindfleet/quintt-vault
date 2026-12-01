---
title: "Academy Access Enforcement Design — API operation and error handling"
version: "0.1"
status: draft
---

# API operation and error handling

**Working enforcement design.** Controlled authority [[academy-authorization-architecture-v1.6]] and applicable later amendments prevail. Sources: [[academy-build-api-operation-envelope-matrix-v0.1]]; [[academy-integration-api-contracts-v0.1]]. Proposed interfaces are not new grants, physical implementation, executed tests or development authority.

## Request sequence
1. Authenticate the caller; validate the operation request and reject malformed input without trusting asserted privileges.
2. Resolve server-trusted context and the resource owner; obtain current applicable policy/relationship/entitlement facts.
3. Evaluate the exact operation and purpose. Only a permit enables the owner to attempt the domain mutation; the owner revalidates critical invariants inside its transaction.
4. Return factual completed, accepted/pending, denied, conflict or unavailable result as appropriate. A request acceptance or notification dispatch is not proof of completion, payment or delivery.

## Idempotency and privacy
For retryable mutations, bind operation identity and request fingerprint to the authenticated scope. Same key plus same authorised intent returns the recorded factual outcome; a different intent is conflict. Recheck permission before disclosing an earlier result; a caller whose authority was revoked must not recover sensitive facts by replay. Do not expose hidden-resource existence or raw provider evidence in error text. Actual protocol, error codes, key lifetime and identity mechanism remain to be selected.

## Example boundary probes — unexecuted
Forged role, cross-organisation object ID, unavailable policy, replay with changed payload and revoked caller reading old idempotent result all yield no protected disclosure or extra effect. [[academy-api-platform-repository-decision-v1.0|D-606]] places the API in Platform `apps/api` initially; later extraction requires separate approval.

**Open:** API protocol, safe error codes, idempotency lifetime, identity mechanism and deployment topology. D-606 resolves initial repository placement only.
