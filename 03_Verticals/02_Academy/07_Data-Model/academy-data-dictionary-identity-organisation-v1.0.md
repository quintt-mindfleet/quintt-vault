---
title: "Academy — Data dictionary — Identity, account and organisation"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-data-dictionary-identity-organisation-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-identity-account-access-detailed-specification-v1.8]]", "[[academy-organisation-programme-entitlement-detailed-specification-v1.3]]", "[[academy-logical-data-lifecycle-specification-v1.2]]", "[[academy-component-specification-authoring-plan-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Data-Model/academy-data-dictionary-identity-organisation-v1.0.md"
tags: [academy, developer-requirements, data-dictionary, locked]
---

# Data dictionary — Identity, account and organisation

> **Founder-approved selected requirements authoring (D-461), not permission to build or use systems.** Existing approved sources take precedence; this document records approved bounded details, not amendments to other locked sources. Candidate checks are unexecuted. Component/record names are logical, not mandated services or tables. The completed programme and tutor-script files remain locked inputs, not subject to routine re-review.

## Logical record dictionary

R means a logically necessary fact for the named record or transition; C means conditional when applicable. These are functional needs, not physical column choices, a legal basis, or permission to collect data.

| Logical record and relationships | Facts and conditionality | Invariants, lifecycle and access |
|---|---|---|
| Account → organisation (sponsored only) | R: account reference, direct/sponsored context and state; C: sponsored organisation. | Separate direct and each sponsored account/history; no implicit transfer. IA-01; LD-01. |
| Address association → account | R: address, account, active/secondary and verification state; C: qualifying use/verification time and B2B approval. | Each associated address belongs to at most one account; max two addresses per account, one active. A-before-B verification; 30-day unused expiry and 15-day renewal apply. IA-04–10. |
| Organisation verification | R: organisation, verification status, authorised reviewer and decision time; C: necessary evidence reference. | Verify organisation and registrant before paid actions; direction of 24 working hours is not automatic approval. IA-11/21. |
| Role assignment/delegation | R: actual actor, account/org context, role/scope and state; C: authorising owner and validity if applicable. | Role is not blanket entitlement; owner appoints admins; no default admin peer appointment. IA-03/14. |
| Trusted request context | R: actor, operation, purpose, account and relevant scope; C: org, persona/service, entitlement or consent as required. | Re-establish current context per request; never carry another actor's authority through pooled context. SC-01/02. |
| Correction or address release | R: request, scope, authorised decision and outcome; C: necessary identity evidence or notice. | No automatic account deletion, history transfer or fixed release period. IA-10/18. |

## Relationships, lifecycle and safeguards

A person may have several distinct accounts, each address associated with at most one account. An organisation may have scoped owner/delegate assignments. Do not model a cross-account person link as a data-access grant. Preserve verification/change provenance, subject to lawful handling; canonicalisation, recovery implementation, evidence retention, rights and address reservation remain open.

**Unexecuted scenarios:** two sponsored and one personal account remain isolated (LD-T01); expired secondary cannot recover until reverified (LD-T02); admin cannot appoint a peer by default (IA-T16).

## Remaining decisions and authority

Open technical, privacy, retention, operating and provider choices cannot be settled by these logical descriptions. Obtain the relevant decisions and qualified review before operational use. No real records, provider, environment, model, database, tests or learner activity were accessed or run. The earlier [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG assessment amendment]] remains separately pending.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded developer-facing requirements; no operational activity. |
| v1.0 | 2026-11-23 | Founder approved this selected authoring artifact (D-461); open technical choices and later operational authority remain separate. |
