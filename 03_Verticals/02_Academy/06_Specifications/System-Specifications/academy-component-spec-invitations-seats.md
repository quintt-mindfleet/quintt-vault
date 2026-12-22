---
title: "Academy — Component Specification: CMP-05/07: Invitations, seat allocation and credits"
type: vertical-kb
status: locked
version: v1.1
supersedes: "Prior locked revision v1.0; removed after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-system-and-component-architecture-v1.1]]", "[[academy-logical-data-lifecycle-specification]]", "[[academy-cross-system-service-contracts]]", "[[academy-component-specification-authoring-plan]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/System-Specifications/academy-component-spec-invitations-seats.md"
tags: [academy, component, specification, developer-requirements, locked]
---

# Component specification — CMP-05/07: Invitations, seat allocation and credits

> **D-547 clock reconciliation:** invitations expire 168 elapsed hours from Academy issue/queue, not confirmed delivery. Evidence, exact boundary inclusivity and recovery remain open. [[academy-invitation-seven-elapsed-days-controlled-amendment-v1.0|D-547]] and [[academy-fde-bundle-deliberate-start-controlled-amendment-v1.0|D-546]] prevail over older conflicting wording. No implementation or test is authorised.

> **Founder-approved selected developer-facing authoring (D-460), not implementation or permission to build.** This adds bounded operational detail to the existing approved logical sources; it does not amend them. Logical components do not imply separate services, APIs, tables or technology choices. Source obligations take precedence; unresolved design matters stay open.

**Governing selected sources:** [[academy-organisation-programme-entitlement-detailed-specification|OE-04/05/12–18]]; [[academy-identity-account-access-detailed-specification|IA-12/13]]; [[academy-cross-system-service-contracts|SC-03/04]]. The system-design starting point is [[academy-system-and-component-architecture-v1.1|A11]]; details and checks below are limited to the stated scope, not a full source audit.

## Operations and boundaries

| Operation | Necessary trusted facts / actor | Required outcome | Failure, exception or unresolved design |
|---|---|---|---|
| Issue invitation | Verified organisation, authorised owner/admin or specifically delegated coordinator, eligible address, applicable payment, seat and selected programme entitlements | Reserve one learner seat for the invitation, which can include AG and FDE; issue for exactly 168 elapsed hours from Academy issue/queue, not delivery (D-547). | Already-associated addresses and duplicate pending invitations rejected without exposing account details. IA-12/13; OE-04/05. |
| Expire / cancel / resend | Current invitation/reservation and authorised event | Expiry or cancellation before acceptance releases reservation; expired learner directed to organisation representative. Resend is a new invitation and reservation with fresh checks and its own 168-hour elapsed expiry from issue/queue. | Define race-safe acceptance/expiry, transaction boundaries and time precision; no claim an implementation exists. OE-05; SC-03. |
| Remove programme entitlement | Authorised formal removal, affected programme, approved paid-content progress weights | 0–20% inclusive yields full credit; >20–50% inclusive half; >50% none. A seat may retain other programme entitlement; final removal ends allocation. | Suspension is not formal removal; do not calculate credit from generic progress. Credit value, precision, expiry and reversal remain open. OE-13/14/16. |
| Apply credit and assign seat | Same-programme credit fact, eligible learner seat and selected entitlements | Two halves for the same programme may combine; programme credit may contribute to its eligible bundle component only. | A credit is not the other programme entitlement, standalone FDE purchase or access. Recheck prerequisites and available credit. OE-15. |

## Invariants and data boundaries

- The reservation is not a confirmed enrolment, qualification or automatic access grant. No organisation can appoint Quintuple faculty by issuing an invitation.
- Programme-specific weighted paid-content definitions must be set before sale; weights, credit financial valuation and expiration are not chosen here.
- Organisation nomination/complimentary allowance under OE-18 is separate from qualification and later assignment; implement its source rules as a separately detailed flow, not as implicit access from seat possession.

## Candidate acceptance scenarios — not executed

1. Two simultaneous eligible invitations for the last seat → no duplicate reservation effect; actual concurrency mechanism remains open (SC-T04).
2. Cancel before acceptance, then resend → release old reservation; perform new checks and issue a new seven-day invitation (OE-T05).
3. Formal removal at 20%, just over 20%, 50% and just over 50% → full, half, half, none respectively (OE-T13).
4. AG removed from a seat that still carries FDE → calculate only AG credit; retain seat/FDE entitlement subject to current access checks (OE-T14).

## Dependencies and decision boundary

The later data dictionary must define independently authorised facts, relationships, lifecycle and retention; later contracts must define trusted ownership, concurrency, duplicate prevention and honest outcomes without changing the requirements above. Privacy/security review, specific model and provider choices, exact schema, protocols and operational design are separate. Required tests and Founder approval of development remain later. Programme and tutor-script source files are complete/locked inputs, not reopened by this draft.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded developer-facing component responsibilities, exceptions and candidate scenarios. |
| v1.0 | 2026-11-23 | Founder approved this selected component authoring or working plan (D-460); build, operational actions and later outputs remain separate. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.1 | 2026-11-23 | Apply D-547 elapsed invitation duration; preserve predecessor and independent review gates. |


## Filename consolidation record

This canonical file retains the latest locked revision and its approved in-file version metadata. Earlier files in this version family were deleted after comparison; no duplicate or archive copies remain in the Vault. This filename cleanup does not change requirements or approval scope.
