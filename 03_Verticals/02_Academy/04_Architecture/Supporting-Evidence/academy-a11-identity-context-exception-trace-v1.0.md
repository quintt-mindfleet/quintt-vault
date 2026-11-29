---
title: "Academy — A11 Identity and Account Context — Selected Exception Trace"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-a11-identity-context-exception-trace-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-identity-account-access-detailed-specification-v1.7]]", "[[academy-cross-system-service-contracts-v1.1]]", "[[academy-postgresql-enforcement-policy-design-v1.1]]", "[[academy-logical-data-lifecycle-specification-v1.1]]", "[[academy-a11-fresh-baseline-journey-and-boundary-review-v1.0]]", "[[academy-fresh-build-legacy-applicability-decision-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/03_Architecture-Reviews/academy-a11-identity-context-exception-trace-v1.0.md"
tags: [academy, a11, fresh-build, source-trace, locked]
---

# Academy — A11 Identity and Account Context — Selected Exception Trace

> **Founder-approved selected current-source authoring review (D-441); not an amendment or evidence of operation.** References identify existing approved logical requirements, not implemented controls. Scenarios are candidate checks, **not executed tests**. This is not an exhaustive source audit or independent legal, privacy or security review. D-435 treats old Academy legacy as historical by default; applicable non-legacy canon and approved fresh requirements remain. Build, live use and release require separate authority.

## Selected source and scope

JF-01 is the approved starting point in [[academy-a11-fresh-baseline-journey-and-boundary-review-v1.0|journey review]]. IA references below are in [[academy-identity-account-access-detailed-specification-v1.7|Identity v1.7]]; SC in [[academy-cross-system-service-contracts-v1.1|Service Contracts]], EP in [[academy-postgresql-enforcement-policy-design-v1.1|Policy]], and LD in [[academy-logical-data-lifecycle-specification-v1.1|Data Lifecycle]].

| ID / selected exception | Source-backed boundary | Draft synthetic check / authoring follow-up |
|---|---|---|
| IDR-01 — separate identities | IA-01/03, SC-01/02, EP-01/02, LD-01/02: direct account and each sponsored account are separate; roles and organisation payment do not imply other access. Persona, human and service identities are attributable, not interchangeable. | Same human switches personal and sponsored contexts; deny stale cross-account scope, including reused connections. Define trusted context binding and expiry without selecting an identity provider. |
| IDR-02 — invitation collision | IA-12/13 and OE-06 reject addresses already associated with an Academy account, including an expired but associated secondary; no private account facts are exposed. | Try an inactive secondary on an invitation: do not reveal another person's status. Define a privacy-safe resolution and independently verify current seat/invitation authority. |
| IDR-03 — secondary recovery | IA-04–10: one active of up to two addresses, scoped verification and specific recovery; a removed address cannot transfer an old account. | A lost active address and eligible verified unexpired secondary follow approved recovery, not unrestricted use of any old address; define secure support and lifecycle evidence. |
| IDR-04 — mid-session change | IA-15/26, SC-02: re-evaluate protected access after relevant entitlement or relationship change; stop entitlement-dependent access while preserving separately authorised access. | Sponsored entitlement ends during a lesson: block dependent reads and retain only independent permissions. Define session recheck and failure communication; no blanket account deletion. |
| IDR-05 — missing scope | IA-27–30 and SC-02: missing vertical/organisation context or conflicting rules blocks affected access; other verticals do not inherit Academy authorisation. | Supply missing context or unavailable required policy check; neither becomes an allow or an actual denial by assumption. Define scope and recovery without bypass. |

**Finding:** Selected requirements express separation and default deny, but actual trusted context, recovery, lifecycle evidence and boundary-specific verification still need authoring and qualified review. Identity v1.7's final inherited-ADR instruction is separately identified in the batch correction proposal; no source amended here.

## Next action

Trace remaining current-source clauses and cross-system exceptions; propose controlled changes only when required. Do not infer final A11 closure or A12, implementation or release approval from this selected review.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted a selected fresh-baseline exception trace with candidate scenarios and open authoring dependencies. |
| v1.0 | 2026-11-23 | Founder approved this selected review at its stated scope (D-441); unresolved work and unexecuted checks remain. |
