---
title: "Academy — Operation contracts — Identity, context and policy"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-operation-contracts-identity-policy-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-identity-account-access-detailed-specification-v1.8]]", "[[academy-postgresql-enforcement-policy-design-v1.2]]", "[[academy-cross-system-service-contracts-v1.2]]", "[[academy-component-specification-authoring-plan-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/08_Contracts/academy-operation-contracts-identity-policy-v1.0.md"
tags: [academy, developer-requirements, operation-contracts, locked]
---

# Operation contracts — Identity, context and policy

> **Founder-approved selected requirements authoring (D-461), not permission to build or use systems.** Existing approved sources take precedence; this document records approved bounded details, not amendments to other locked sources. Candidate checks are unexecuted. Component/record names are logical, not mandated services or tables. The completed programme and tutor-script files remain locked inputs, not subject to routine re-review.

## Shared contract rules

The sender and recipient below are logical responsibilities, not prescribed network topology. For each operation independently verify actual actor, purpose, resource, current scope and applicable privacy/consent/entitlement; return only minimum authorised facts. `confirmed`, `pending`, `denied`, `needs-context`, `unavailable` and `uncertain` describe meanings, not approved protocol codes. Record appropriate minimal trace; a correlation reference does not grant permission. Each actual denied persona request stays denied and routes via Nex to Founder.

## Operations

| Operation | Sender → recipient; trusted inputs | Required output / independently authorised effect | Failure, retry and source |
|---|---|---|---|
| Establish context | Requesting experience/service → SYS-01/03. Inputs: actual authenticated actor and chosen account; organisation/role/task only where applicable. | Verify trusted identity, active account and current relationship; return minimum scoped context, not a grant. | Missing/stale/conflicting facts → needs-context or unavailable, block dependent work. Never reuse prior actor context in pooled connection. SC-01/T01. |
| Evaluate protected operation | Caller → policy and each data/action boundary. Inputs: actor, purpose, operation/resource, current role/relationship, entitlement, restrictions and applicable privacy/consent. | Independently authorise exact operation; explicit restriction wins; default deny. Return scoped result without extra data. | Actual persona denial stays denied and routes via Nex/Founder; unavailable check is not an allow or automatically a denial. SC-02/T02/T03. |
| Change address or role | Authorised account actor → SYS-01/03; current address proof, approved B2B delegation as applicable and requested change. | Apply A-before-B proofs and current account/organisation checks; ordinary toggle only between verified addresses in secure session. | Competing changes cannot violate address uniqueness/two-address limit. Exact race, codes and canonicalisation remain open. IA-04/05/14. |
| Enforce downstream | Protected consumer → PostgreSQL for protected data and independently to file, service or tool boundary. Inputs: trusted current actor/action/scope. | Each applicable boundary enforces its own authority; PostgreSQL enforces applicable policies for data it holds. | Failure blocks affected access; a successful UI check or database check alone does not grant file/tool access. EP-01–03. |

## Design and candidate checks

**State changes:** only separately authorised actions may change identity/role; record appropriate attribution and prevent duplicate or conflicting effects. No selected identity provider, pool, credential format, protocol, transaction scope or implementation of RLS is implied.

**Candidate checks (unexecuted):** forged client role/tenant cannot authorise protected database or file access (SC-T02); missing or stale role context blocks access (SC-T01); a persona denied access goes to Founder review, unlike a merely unavailable check (SC-T03).

## Remaining decisions and authority

Open technical, privacy, retention, operating and provider choices cannot be settled by these logical descriptions. Obtain the relevant decisions and qualified review before operational use. No real records, provider, environment, model, database, tests or learner activity were accessed or run. The earlier [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG assessment amendment]] remains separately pending.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded developer-facing requirements; no operational activity. |
| v1.0 | 2026-11-23 | Founder approved this selected authoring artifact (D-461); open technical choices and later operational authority remain separate. |
