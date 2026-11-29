---
title: "Academy — Component Specification: CMP-04: Accounts, organisation verification and delegation"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-component-spec-accounts-organisations-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-system-and-component-architecture-v1.1]]", "[[academy-logical-data-lifecycle-specification-v1.2]]", "[[academy-cross-system-service-contracts-v1.2]]", "[[academy-component-specification-authoring-plan-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/System-Specifications/academy-component-spec-accounts-organisations-v1.0.md"
tags: [academy, component, specification, developer-requirements, locked]
---

# Component specification — CMP-04: Accounts, organisation verification and delegation

> **Founder-approved selected developer-facing authoring (D-460), not implementation or permission to build.** This adds bounded operational detail to the existing approved logical sources; it does not amend them. Logical components do not imply separate services, APIs, tables or technology choices. Source obligations take precedence; unresolved design matters stay open.

**Governing selected sources:** [[academy-identity-account-access-detailed-specification-v1.8|IA-01/03/11/14/18/21]]; [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-01–03/23–24]]; [[academy-logical-data-lifecycle-specification-v1.2|LD-01/03]]. The system-design starting point is [[academy-system-and-component-architecture-v1.1|A11]]; details and checks below are limited to the stated scope, not a full source audit.

## Operations and boundaries

| Operation | Necessary trusted facts / actor | Required outcome | Failure, exception or unresolved design |
|---|---|---|---|
| Maintain distinct accounts | Verified person/account and direct or organisation context | Keep each direct/sponsored account and its records distinct; email uniqueness and active-context controls apply. | A common person or sponsor does not authorise history transfer. IA-01/03; LD-01. |
| Verify organisation | Registrant, organisation and minimum suitable evidence submitted for authorised review | Quintuple verifies organisation and registrant authority before paid organisation actions and invitations; free exploration remains subject to email rules. | Missing evidence/delay is communicated; no timeout-based approval. Founder-directed 24 working hours is not a demonstrated service level. IA-11; OE-01/02. |
| Delegate / replace | Verified owner, requested role and explicit scope | Owner may appoint/remove administrators and delegate defined authority; admins do not appoint peers by default. Replacement of unavailable owner needs Quintuple verification and separate decision. | Delegation is not ownership transfer; no automatic grant or replacement. IA-14. |
| Correct/delete/export | Authorised request, identity, scope, purpose and necessary review | Route identity-sensitive correction/deletion to Quintuple; independently review retention and sponsored boundaries. Export only approved, authorised fields and audit the export. | No default raw assessment answers, Tutor chats or private faculty notes for sponsor; no automatic deletion or indefinite retention. IA-18/21; OE-24. |

## Invariants and data boundaries

- Organisation payment or ownership does not automatically give access to a learner's individual private data. Sponsor views require purpose, current organisation relationship and independently authorised scope.
- Collect only suitable necessary verification evidence, with lawful basis, retention and alternatives subject to qualified review; do not invent a universal PAN/GST or other document requirement.
- Account recovery, owner-unavailable verification and privacy requests need defined human processes and authority before use; no personnel or support capacity is implied.

## Candidate acceptance scenarios — not executed

1. Email-verified organisation awaiting Quintuple verification → paid invitations unavailable; free exploration follows its own applicable rules (IA-T13/OE-T01).
2. Administrator attempts to appoint peer or acquire ownership without authority → deny, route to authorised owner/process (IA-T16).
3. Sponsor requests raw learner answers or private Tutor chats → do not provide by default (OE-T03/T24).
4. Account deletion requested while sponsored records or required retention may apply → verify identity and route for review, not blanket deletion (IA-T21).

## Dependencies and decision boundary

The later data dictionary must define independently authorised facts, relationships, lifecycle and retention; later contracts must define trusted ownership, concurrency, duplicate prevention and honest outcomes without changing the requirements above. Privacy/security review, specific model and provider choices, exact schema, protocols and operational design are separate. Required tests and Founder approval of development remain later. Programme and tutor-script source files are complete/locked inputs, not reopened by this draft.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded developer-facing component responsibilities, exceptions and candidate scenarios. |
| v1.0 | 2026-11-23 | Founder approved this selected component authoring or working plan (D-460); build, operational actions and later outputs remain separate. |
