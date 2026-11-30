---
title: "Academy Contract Pack — 01 — Identity, context and role contract pack"
version: "0.1"
status: draft
---

# 01 — Identity, context and role contract pack

> **Working contract pack, not a final protocol or permission to build.** Applies [[academy-operation-record-policy-evidence-batch-approval-v1.0|D-561]] at its stated scope. Fields are logical references, not a selected schema; candidate checks are unexecuted. Approved source requirements and later controlled decisions govern.

**Source anchors:** [[academy-build-auth-operation-record-policy-trace-v0.1]], [[academy-role-template-reporting-and-persona-recommendation-decision-v1.0]], [[academy-contract-design-identity-policy-v1.1]].

| Candidate operation | Request facts (untrusted until checked) | Trusted facts and owner checks | Proposed factual result | Guard / atomicity |
|---|---|---|---|---|
| Resolve account context | account_ref; optional organisation_ref; purpose | authenticated human/service identity, current account link, role/relationship facts | context_ref or needs-context/denied/unavailable; no account history copied | active account/relationship required; tenant, role and actor supplied by client are never trusted; selected context is not a permission |
| Recommend role | target_ref, relevant intended responsibilities and candidate scope | requester/persona scope, existing approved template and assignment matrix | recommendation_ref with scope, conditions and limitations; no assignment | persona may only suggest an existing permitted template; keep private manager information out of context |
| Assign role | target_ref, template_version_ref, requested_scope, idempotency key | authenticated authorised human, current delegator authority, organisation membership | attributable assignment_ref and effective template version, or safe denial/conflict | grant must stay within approved existing delegation and current scope; preserve prior audit |
| Evaluate protected action | operation, resource_ref, purpose and applicable context_ref | current actor/persona/service identity, assignment/relationship, restriction and applicable entitlement/consent | allow, actual deny, needs-context or unavailable; minimum safe reason | each DB/file/tool/action boundary checks independently; protected action blocks if required check or trace unavailable |

## Cross-boundary and verification notes

A role template supplies standard policies upon authorised assignment; reporting does not propagate manager private data or full rights. Re-evaluate prior to delayed execution and after revocation. Candidate cases: cross-org forged claim, manager-private read, persona-only assignment, missing context and stale pooled connection. Exact policy storage, template rollout and allowed delegation matrix remain open.

The contract is transport-neutral; authentication context is constructed server-side and each downstream data, file, tool and action boundary is separately enforced. Local transactions cannot guarantee external effects. Trace correlation does not provide idempotency. No package, physical schema, provider, developer sequence, test result or release is selected here.
