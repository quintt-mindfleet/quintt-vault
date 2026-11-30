---
title: "Academy Build Design — Identity and role operations trace"
version: "0.1"
status: draft
---

# Identity and role operations: operation, record, policy and verification trace

> **Working design — not runnable or complete.** The [[academy-contract-integrity-verification-batch-approval-v1.0|D-560 cohort]] is approved at its stated scope. These new operation traces are proposals; data names are logical, not DDL, and all checks below are unexecuted. Approved requirements and controlled amendments govern.

**Sources:** [[academy-build-identity-role-assignment-detail-v0.1]], [[academy-authorization-architecture-v1.6]], [[academy-build-policy-resource-boundary-matrix-v0.1]].

| Operation | Trusted inputs / context | Candidate records read/written | Required guard and atomicity | Factual output | Candidate verification |
|---|---|---|---|---|---|
| Resolve active context | authenticated actor + selected account and applicable organisation | account link, relationship and current role assignment | verify active membership, distinct B2C/B2B and role restrictions; no client-supplied role becomes authority | scoped context or needs-context/unavailable; no permission granted merely by selection | C-01 spoof account; C-02 switch contexts without transferring history |
| Recommend role | approved candidate templates + current permitted organisation task | template version and minimal authorised relationship facts | persona may recommend only; must not itself assign, widen scope or disclose unrelated candidate information | proposed role, conditions and limitations for human review | C-03 recommendation alone cannot create a role assignment |
| Assign scoped template | authorised human + target + existing template version + desired scope | delegator authority, target relationship and assignment trace | apply applicable policies/conditions; current delegator cannot delegate beyond allowed authority; distinct private reporting data remains private | persist attributable assignment and policy/template version or reject without effect | C-04 attempt assignment outside authority; C-05 reportee requests manager chat |
| Evaluate protected action | trusted actor, purpose, action, resource and current scope | current role/attributes, relationship, entitlement/consent where applicable | explicit restriction and current policy applied at DB and independently at file/tool/service boundary | allow / actual deny / needs context / unavailable; failed check is not allow | C-06 forged role; C-07 pooled stale context; C-08 revoked access before delayed action |
| End or change assignment | authorised actor, assignment reference, reason | assignment status and attributable correction/change evidence | recheck current authority; avoid ordinary audit alteration and re-evaluate later work | end or change scoped assignment; historic evidence remains under retention policy | C-09 removed member cannot use stale delegation |

## Open dependencies and implementation boundary

Template change propagation, policy version history, effect on active sessions, data retention and concrete role-delegation limits remain open. No reporting edge is a general authorisation grant.

Resolve exact field types, per-resource policy, error and transaction interfaces, test fixtures, approved packages and environment before authorising development. Do not infer execution, provider integrations, passed tests or release from this document.
