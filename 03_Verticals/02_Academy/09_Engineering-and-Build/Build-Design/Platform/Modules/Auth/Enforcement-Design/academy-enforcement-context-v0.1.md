---
title: "Academy Access Enforcement Design — Trusted actor and request context"
version: "0.1"
status: draft
---

# Trusted actor and request context

**Working enforcement design.** Controlled authority [[academy-authorization-architecture-v1.6]] and applicable later amendments prevail. Sources: [[academy-authorization-architecture-v1.6]]; [[academy-auth-detail-policy-evaluation-v0.1]]. Proposed interfaces are not new grants, physical implementation, executed tests or development authority.

## Proposed logical contract
`ResolveContext` receives an authenticated connection and untrusted account, organisation and programme selections. Return an internal context containing verified subject, distinct acting service/persona if present, selected account, current relationship evidence, purpose, resource/action request and correlation. A selection is not authority. Auth supplies identity and assignments; Organisations supplies relationship; resource owners supply relevant classification and entitlement facts. The client must not set verified role, tenant or policy result in trusted context.

## Evaluation and failure
An exact actor–action–resource–purpose decision requires applicable permission, scope, relationship, entitlement and conditions. Explicit restriction overrides a grant; default is deny. Missing required facts yields needs-context, unavailable authoritative input yields indeterminate; both block the protected operation. Roles and skills do not independently grant all resources. Human, persona, lead/specialist, service and model are distinct; each handoff must be separately assessed. Do not reveal existence of another account/resource in external errors.

## Example boundary probes — unexecuted
Change client organisation ID while keeping the same session: another organisation's facts cannot be read. Hold both learner and faculty assignments: evaluate each in its own scope. Use a service credential claiming a human identity: reject the forged identity. Missing policy data cannot become allow. Open: identity provider, session lifetime, policy representation and source freshness.
