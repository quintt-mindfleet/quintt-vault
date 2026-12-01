---
title: "Academy — API and cross-module contract"
version: "0.1"
status: draft
---

# API and cross-module contract

> **Current decision update:** [[academy-api-platform-repository-decision-v1.0|D-606]] decides the API remains inside Platform initially. Earlier open-status language below is historical; later extraction needs a separate decision.

**Existing PMO items advanced:** BD-APP02, BD-P01. Sources: [[academy-build-api-operation-envelope-matrix-v0.1]]; [[academy-cross-domain-handoff-details-batch-v0.1]]. Controlled authorities and later amendments prevail. This is a working design, not final design approval or implementation authority.

**Boundary:** API accepts a request, authenticates the actor, validates shape and routes to the owning module; it is not an independent source of payment, entitlement or assessment truth. A logical command carries target account/organisation/programme scope, requested operation, purpose, request ID and, for retryable mutations, an idempotency key. Client-supplied role or scope is only a request; derive trusted identity and policy inputs independently.

**Outcomes:** distinguish completed, accepted/pending, validation error, denied, conflict and dependency-indeterminate without leaking whether a protected account/resource exists. Preserve internal reason/correlation separately under restricted access. A repeated key with the same authorised scope and payload returns the original outcome; same key with different intent is a conflict. Idempotency scope, expiry and privacy-preserving response design need final review. A timeout is not proof the domain transaction failed.

**Contract evolution:** publish an explicit version and compatible field semantics before consumers depend on them; events carry stable identity and provenance, not implicit authority. Prefer domain references and minimum fields, not copies of full records; consumers re-evaluate policy and source state when needed. Logical `apps/api` remains within Platform; a separate API repository remains an unanswered decision. Unexecuted: forged client role, changed-scope idempotency key, stale version, dependency timeout, unauthorised resource enumeration. Open: transport, actual protocol, rate limits and runtime.
