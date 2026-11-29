---
title: "Academy — Component Specification: CMP-03: Policy decisions and independent enforcement"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-component-spec-policy-enforcement-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-system-and-component-architecture-v1.1]]", "[[academy-logical-data-lifecycle-specification-v1.2]]", "[[academy-cross-system-service-contracts-v1.2]]", "[[academy-component-specification-authoring-plan-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/System-Specifications/academy-component-spec-policy-enforcement-v1.0.md"
tags: [academy, component, specification, developer-requirements, locked]
---

# Component specification — CMP-03: Policy decisions and independent enforcement

> **Founder-approved selected developer-facing authoring (D-460), not implementation or permission to build.** This adds bounded operational detail to the existing approved logical sources; it does not amend them. Logical components do not imply separate services, APIs, tables or technology choices. Source obligations take precedence; unresolved design matters stay open.

**Governing selected sources:** [[academy-identity-account-access-detailed-specification-v1.8|IA-03/15–17/26–30]]; [[academy-postgresql-enforcement-policy-design-v1.2|EP-01–03]]; [[academy-cross-system-service-contracts-v1.2|SC-01/02/10]]. The system-design starting point is [[academy-system-and-component-architecture-v1.1|A11]]; details and checks below are limited to the stated scope, not a full source audit.

## Operations and boundaries

| Operation | Necessary trusted facts / actor | Required outcome | Failure, exception or unresolved design |
|---|---|---|---|
| Establish trusted request | Actual actor, action, resource, purpose, account/organisation and relevant role/relationship | Obtain current applicable entitlement, restrictions and consent/privacy facts from authorised sources; a client/model claim is not proof. | Missing context is not allow; distinguish missing facts, actual denial and unavailable checks. IA-03/15/28–30; SC-01/02. |
| Evaluate protected operation | Trusted request plus applicable policy and current facts | Default deny; explicit restriction overrides a grant. Independently authorise each read, advice, request, action and recipient handoff. | A role, sponsor payment, source persona permission or Founder review alone is not an unrestricted grant. IA-15/16. |
| Enforce at boundary | Authorised data/action and scope | Applicable policies on protected PostgreSQL data are enforced in PostgreSQL; file, service and tool/action boundaries independently enforce their own controls. | A hidden UI button, prompt, sender assertion or database policy alone cannot protect another boundary. EP-01–03. |
| Process interruption or denial | Actual decision/outage, minimal actor/purpose/scope | Actual denied persona request stays denied and routes via Nex to Founder with each event; related retries may group without merging unrelated requests. | Failed required permission/trace blocks affected protected work absent separately approved safe process; no outage-to-allow. IA-16; PW-07/14; SG-44. |

## Invariants and data boundaries

- After request-specific Founder approval, separately authorised execution must recheck privacy, consent, organisation, context and authority. Withdrawal stops underlying work but not the denial review obligation.
- A user's entitlement expiry interrupts only access depending on that entitlement, not every unrelated authorised function; a paused capability follows the separate Founder-approved restart rule.
- The exact trust propagation, policy storage, DB roles and credentials, queue durability and outage recovery are not selected. This specification does not grant privileges or define physical policy code.

## Candidate acceptance scenarios — not executed

1. Sender is authorised but recipient lacks permission → no inherited access; actual persona denial is retained and routed (IA-T17–19).
2. Required permission or trace check unavailable → affected protected interaction stays blocked; outage is not silently labelled an allow or automatically an actual denial (PW-T14).
3. Founder approved a request but consent is withdrawn → do not execute; preserve appropriate denial-review trace (PW-T09).
4. Attempt protected database read without application route, and separately an unauthorised file request → each relevant boundary must enforce independently (SC-T02).

## Dependencies and decision boundary

The later data dictionary must define independently authorised facts, relationships, lifecycle and retention; later contracts must define trusted ownership, concurrency, duplicate prevention and honest outcomes without changing the requirements above. Privacy/security review, specific model and provider choices, exact schema, protocols and operational design are separate. Required tests and Founder approval of development remain later. Programme and tutor-script source files are complete/locked inputs, not reopened by this draft.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded developer-facing component responsibilities, exceptions and candidate scenarios. |
| v1.0 | 2026-11-23 | Founder approved this selected component authoring or working plan (D-460); build, operational actions and later outputs remain separate. |
