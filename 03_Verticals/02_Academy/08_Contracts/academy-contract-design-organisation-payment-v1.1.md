---
title: "Academy — Detailed operation contracts — organisation, seats and payment"
type: vertical-kb
status: locked
version: v1.1
supersedes: "[[academy-contract-design-organisation-payment-v1.0]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-operation-contracts-organisation-payment-v1.0]]", "[[academy-data-design-entitlement-payment-v1.1]]", "[[academy-developer-design-shared-conventions-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/08_Contracts/academy-contract-design-organisation-payment-v1.1.md"
tags: [academy, developer-design, authoring, locked]
---

# Detailed operation contracts — organisation, seats and payment

> **Founder-approved design at stated scope (D-463); not approved executable SQL, API protocol, physical topology or authority to build.** Approved requirements govern; proposed structures and open decisions retain their stated qualifications. Candidate checks are unexecuted. No real data, environment, services or programme/script files were accessed or changed.

## Scope, types and envelope

The approved [[academy-operation-contracts-organisation-payment-v1.0|logical operation contract]] remains authoritative. The [[academy-developer-design-shared-conventions-v1.1|shared conventions]] define the proposed envelope, status meanings, trusted context, privacy and retry rules. `!` means required for the operation; `?` conditional. `uuid`, `instant`, `text`, `uuid[]` and enum values describe candidate shape only. Transport, routes, versioning and status mappings remain open. `idempotency_key` applies to state-changing operations under those conventions even where not repeated in the row.

| Operation | Proposed payload (untrusted) | Sender → recipient and independent checks | Proposed result / effect | Failure / retry boundary |
|---|---|---|---|---|
| `organisation.submit_verification` | `organisation_id uuid!`, `evidence_ref uuid?` | Authorised registrant → verification; identity and evidence scope checked. | `pending`, `verification_ref uuid` after acceptance; not verified until authorised human decision. | Missing evidence → `needs_context`; 24 working hours not automatic approval. IA-11. |
| `invitation.issue` | `organisation_id uuid!`, `address text!`, `programme_ids uuid[]!`, `idempotency_key text!` | Owner/admin or specifically delegated coordinator → invitation/seat; check verification, payment, email eligibility, seat and selected entitlements. | `invitation_id uuid`, `reservation_id uuid`, `expires_at instant` calculated under approved seven-day rule. | Generic address refusal; duplicate and final-seat race cannot duplicate effects; exact deadline boundary open. SC-03. |
| `invitation.accept` | `invitation_id uuid!`, `account_id uuid!`, `idempotency_key text!` | Invited learner → org/entitlement; verify invitation still valid and distinct B2B account eligibility. | `confirmed` acceptance and scoped eligible enrolment fact, not paid programme start. | Expiry/cancellation race → one controlled transition, no contradictory acceptance/reservation; no history merge. SC-04. |
| `invitation.cancel_or_expire` | `invitation_id uuid!`, `reason text!`, `idempotency_key text!` | Authorised cancellation or controlled expiry → invitation/seat. | Record actual cancellation/expiry; release unaccepted reservation once. | Accepted state must not be silently undone by an expiry worker. Resend requires new invitation and fresh checks; exact race policy open. OE-05. |
| `payment.confirm` | `purchase_ref uuid!`, `provider_event_ref text?`, `verification_evidence_ref uuid?`, `idempotency_key text!` | Trusted provider adapter or authorised manual verifier → payments; verify origin and purchase. | Verified/uncertain payment fact; entitlement evaluated separately. | Forged success not trusted; duplicate messages retain attempts but not duplicate effects; unknown outcome → `uncertain`, reconcile. SC-05. |
| `programme.start` | `account_id uuid!`, `programme_version_id uuid!`, `idempotency_key text!` | Authorised learner → entitlement; accepted sponsored invitation and access prerequisites where applicable. | Explicit start fact and one-year validity for that programme. | Purchase/preview/acceptance not start; start event and clock precision remain open. OE-10. |
| `entitlement.remove` | `seat_id uuid!`, `programme_id uuid!`, `reason_ref uuid!`, `idempotency_key text!` | Authorised organisation actor → entitlement; verify approved paid-progress weights and scope. | End requested programme entitlement, calculate programme credit; retain seat if other entitlement remains. | At ≤20% full, >20–50% half, >50% none; suspension is not removal. Precision, price and credit expiry open. OE-13–16. |

## Examples, boundaries and verification

**Request example:** `{"operation":"invitation.issue","request_id":"<uuid>","idempotency_key":"<opaque-key>","payload":{"organisation_id":"<uuid>","address":"learner@example.invalid","programme_ids":["<uuid>"]}}`. Response only after reservation is confirmed: `{"outcome":"confirmed","result":{"invitation_id":"<uuid>","reservation_id":"<uuid>","expires_at":"<instant>"}}`; markers are illustrative and must be replaced in a later implementation.

**Boundary:** reservation/issuance state must be atomic within the chosen database, protected against concurrent attempts; email delivery and payment provider are separate external effects. A returned `pending` never implies invitation delivery, payment verification or access. No provider, HTTP protocol or refund policy is selected.

**Unexecuted checks:** last-seat race; acceptance versus expiry; duplicate notification; delayed access; removal at 20% and 50% thresholds. SC-T04–06, OE-T13/14.

## Status and dependencies

Type choices, authority context, transaction/transport mechanics and access policies require Founder design discussion and qualified security/privacy review. Do not implement unresolved decisions by guessing, and do not silently amend locked sources. The separately pending [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG assessment amendment]] is not part of this proposal. No local environment, provider contact, testing, production access or release is authorised.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted developer-facing design proposal; not implemented or tested. |
| v1.0 | 2026-11-23 | Founder approved the selected design at its stated scope (D-463); candidate checks and open choices remain. |
| v1.1 | 2026-11-23 | Applied Founder-approved metadata-only lineage correction (D-469); v1.0 preserved; substantive requirements and open choices unchanged. |
