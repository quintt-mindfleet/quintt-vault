---
title: "Academy — Component Specification: CMP-01–02: Human and persona identity"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-component-spec-identity-context-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-system-and-component-architecture-v1.1]]", "[[academy-logical-data-lifecycle-specification-v1.2]]", "[[academy-cross-system-service-contracts-v1.2]]", "[[academy-component-specification-authoring-plan-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/System-Specifications/academy-component-spec-identity-context-v1.0.md"
tags: [academy, component, specification, developer-requirements, locked]
---

# Component specification — CMP-01–02: Human and persona identity

> **Founder-approved selected developer-facing authoring (D-460), not implementation or permission to build.** This adds bounded operational detail to the existing approved logical sources; it does not amend them. Logical components do not imply separate services, APIs, tables or technology choices. Source obligations take precedence; unresolved design matters stay open.

**Governing selected sources:** [[academy-identity-account-access-detailed-specification-v1.8|IA-01–12/15]]; [[academy-persona-workforce-coordination-detailed-specification-v1.1|PW-05/06]]; [[academy-logical-data-lifecycle-specification-v1.2|LD-01/02/11]]. The system-design starting point is [[academy-system-and-component-architecture-v1.1|A11]]; details and checks below are limited to the stated scope, not a full source audit.

## Operations and boundaries

| Operation | Necessary trusted facts / actor | Required outcome | Failure, exception or unresolved design |
|---|---|---|---|
| Establish human session | Claimed account and proof of control; independently verified account and associated address | Authenticated actor and selected account; do not infer role, entitlement or organisation from sign-in. | Invalid/expired proof gives no protected session. Exact authentication mechanism and secure-session rules remain open. IA-01/02/04. |
| Add secondary address | Secure signed-in account, active A; applicable B2B approval | Verify active A first; only then add B and send B's own proof. No more than two associated addresses; no use of another account's associated address. | Do not infer proof from invitation, domain or sponsor. Define code attempts, concurrent address reservation and enumeration-safe messages later. IA-05/12. |
| Switch / expire / recover | Account and current verified address facts | Switch between already verified addresses within secure session without fresh code for ordinary toggle. Unused secondary verification expires after 30 days; reminders and 15-day renewal rules apply. An eligible verified/unexpired secondary may support recovery. | Expired secondary cannot recover until reverified. If no eligible route is available, refer to email provider or organisation; no support override. Exact time boundaries and active-only withdrawal case are open. IA-04/06–09. |
| Establish nonhuman task context | Identified persona, human requester where applicable, service, task and purpose | Preserve distinct actual actor and credential identities for the receiving operation; independently verify scope rather than accepting a model's self-assertion. | Missing or unreliable context blocks dependent operation; no inherited privilege. IA-15; PW-05/06. |

## Invariants and data boundaries

- A person may have direct and multiple sponsored accounts, each with its own email and history; do not merge or copy records automatically. One associated email belongs to only one account (IA-01).
- One address is active; ordinary messages go there, subject to specifically approved verification, renewal and recovery exceptions. Address removal requires controlled release before reuse for a new account and never transfers old information (IA-04/10).
- No sign-in, verified email or persona charter alone is authorisation to access a protected lesson, tool or another organisation. A receiving boundary checks current facts independently.
- B2B secondary withdrawal: notify learner and prevent future use; treatment when it is active or the only accessible address remains unresolved (IA-09).

## Candidate acceptance scenarios — not executed

1. Attempt to associate an address already associated with a different account → block association without revealing protected account details (IA-T01/T14).
2. First add B before verifying A → do not add or send B's code; once A and required organisational conditions are satisfied, B must still prove control (IA-T06).
3. Secondary expired and used for recovery → deny recovery through it until reverified; do not invent deadline boundaries (IA-T08/T09).
4. A sender supplies a persona label but no trusted task/actor context → do not treat the label as a credential (PW-T05/T06).

## Dependencies and decision boundary

The later data dictionary must define independently authorised facts, relationships, lifecycle and retention; later contracts must define trusted ownership, concurrency, duplicate prevention and honest outcomes without changing the requirements above. Privacy/security review, specific model and provider choices, exact schema, protocols and operational design are separate. Required tests and Founder approval of development remain later. Programme and tutor-script source files are complete/locked inputs, not reopened by this draft.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded developer-facing component responsibilities, exceptions and candidate scenarios. |
| v1.0 | 2026-11-23 | Founder approved this selected component authoring or working plan (D-460); build, operational actions and later outputs remain separate. |
