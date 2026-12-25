---
title: "Academy — Physical data proposal — entitlement, seat and payment"
type: vertical-kb
status: locked
version: v1.5
supersedes: "Prior locked revision v1.4; removed after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-data-dictionary-entitlement-payment]]", "[[academy-developer-design-shared-conventions]]", "[[academy-postgresql-enforcement-policy-design]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Data-Model/academy-data-design-entitlement-payment.md"
tags: [academy, developer-design, authoring, locked]
---

# Physical data proposal — entitlement, seat and payment

> **D-553 controlled clarification:** In paid direct/sponsored AG FQP and FDE FQP, the one-year period begins with the eligible candidate’s deliberate FQP start. FQP credits are limited to their original FQP role pathway; halves combine only in the same programme and pathway while both are valid. [[academy-fqp-start-and-credit-pathway-controlled-amendment-v1.0|D-553]] governs. Event evidence, actual offers and implementation remain open.

> **D-552 controlled clarification:** Eligible same-programme half credits combine only while both are valid; each retains its own originating expiry. The same formal-removal bands apply to eligible paid sponsored AG FQP/FDE FQP with the approved pathway weights; D-553 selects deliberate eligible paid FQP start and original-role-pathway-only credit use; actual offers and technical details remain open. [[academy-fqp-and-half-credit-expiry-controlled-amendment-v1.0|D-552]] governs. No implementation or test is authorised.

> **D-547 controlled clarification:** invitation expiry is exactly 168 elapsed hours after Academy issue/queue, not confirmed delivery. D-549 selects valid-before/expired-at-or-after; event evidence, race handling and recovery remain open. [[academy-invitation-seven-elapsed-days-controlled-amendment-v1.0|D-547]] governs; no test or build is authorised.

> **D-546:** FDE validity in a direct or sponsored AG + FDE bundle starts when the eligible learner deliberately initiates FDE. Interaction and trustworthy evidence remain open; [[academy-fde-bundle-deliberate-start-controlled-amendment-v1.0|D-546]] governs.

> **D-541 controlled clock update.** Direct learner AG validity begins at AG purchase, including the AG component of a direct AG + FDE bundle. For sponsored prepaid learners, AG begins when that learner accepts the invitation, not at the organisation’s earlier bulk purchase. FDE in an AG + FDE learner bundle, direct or sponsored, begins when the learner starts FDE. Each remains one year; free preview does not start a clock. Apply payment verification, acceptance, access authority and FDE prerequisites independently. The seven-day invitation period begins when Academy issues/queues the invitation, not at confirmed delivery. Earlier clock statements in predecessor documents are historical. Details and separate gates: [[academy-programme-and-invitation-clock-controlled-amendment-v1.0|D-541 clock amendment]].


> **Founder-approved design at stated scope (D-463); not approved executable SQL, API protocol, physical topology or authority to build.** Approved requirements govern; proposed structures and open decisions retain their stated qualifications. Candidate checks are unexecuted. No real data, environment, services or programme/script files were accessed or changed.

## Proposed PostgreSQL-oriented records

Notation, common types and trust boundaries are defined in [[academy-developer-design-shared-conventions|shared conventions]]. These are candidate structures, not executable DDL; names, keys and state values are proposals. All references represent relationships, not permission to read. Source authority remains [[academy-data-dictionary-entitlement-payment|approved logical dictionary]].

| Proposed record | Fields and types | Key constraints / rules |
|---|---|---|
| `invitation` | `id uuid PK!`; `organisation_id uuid FK!`; `issuer_actor_id uuid!`; `address_key text!`; `state text!`; `issued_at timestamptz!`; `expires_at timestamptz!`; `accepted_at timestamptz?`; `cancelled_at timestamptz?` | 168-hour elapsed expiry from Academy issue/queue, not confirmed email delivery; no duplicate eligible pending invitation for address under approved scope. Exact event evidence/timezone display and never-verified association handling open; avoid enumeration. |
| `invitation_programme` | `invitation_id uuid FK!`; `programme_id uuid FK!`; `PK(invitation_id,programme_id)` | Selected AG/FDE programme entitlements can share one invitation and one seat; no access before independent checks. |
| `seat_allocation` | `id uuid PK!`; `organisation_id uuid FK!`; `invitation_id uuid FK?`; `account_id uuid FK?`; `state text!`; `created_at timestamptz!`; `ended_at timestamptz?` | Reservation and allocation one lifecycle proposal; at most one live reservation per invitation; one seat may hold several programme entitlements. Final programme removal ends allocation. |
| `programme_entitlement` | `id uuid PK!`; `account_id uuid FK!`; `programme_id uuid FK!`; `seat_id uuid FK?`; `source_ref uuid!`; `state text!`; `start_at timestamptz?`; `expires_at timestamptz?` | Sponsored entitlement requires applicable seat/account relationship. D-541: direct AG starts at purchase; sponsored AG at learner invitation acceptance; FDE bundle component, direct or sponsored, when learner starts FDE. Existing fields/types remain candidates; trustworthy event mapping, exact boundary and exceptions remain open. |
| `completion_verification` | `id uuid PK!`; `account_id uuid FK!`; `programme_id uuid FK!`; `state text!`; `verifier_actor_id uuid?`; `verified_at timestamptz?`; `evidence_ref uuid?` | Verified status requires authorised verifier and full formal requirements; certificate may be pending. No external substitute for FDE learner gate. |
| `credit_event` | `id uuid PK!`; `organisation_id uuid FK!`; `seat_id uuid FK!`; `programme_id uuid FK!`; `removal_ref uuid!`; `weighted_progress numeric!`; `weight_version text!`; `credit_units numeric!`; `decision_actor_id uuid?`; `created_at timestamptz!` | At formal removal only: ≤20% one, >20–50% half, >50% zero; approved weights needed. Eligible same-programme halves combine only while both are valid; each retains its originating removed learner’s original same-programme expiry (D-549/D-552). Eligible paid sponsored FQP uses approved pathway weights. Value, trustworthy FQP start/expiry evidence, race and adjustment remain open. D-553 restricts FQP credits to their original role pathway; track pathway and each half’s original expiry in a reviewed conceptual design. Eligible normal credit is not subject to extra case-by-case approval; actor attribution and a traceable expiry/remaining-fraction design remain to be specified. Fields are candidates, not DDL. |
| `payment_record` | `id uuid PK!`; `purchase_ref uuid!`; `organisation_id uuid FK?`; `account_id uuid FK?`; `provider_ref text?`; `state text!`; `verified_by uuid?`; `verified_at timestamptz?`; `amount numeric?`; `currency text?` | Payment status is not entitlement. Amount/currency conditional on applicable payment, no pricing invented; trusted provider or authorised manual verification. Provider reference uniqueness scope/open. |
| `payment_attempt` | `id uuid PK!`; `payment_id uuid FK!`; `external_event_ref text?`; `received_at timestamptz!`; `outcome text!`; `reconciliation_ref uuid?` | Retain separately traceable attempts; prevent duplicate financial/access effects, not duplicate evidence. External unknown outcome remains uncertain until verified. |

## Transactions, access and validation

**Atomicity and state:** within one database, propose a transaction that verifies org authority, eligible address, seats and payment and records invitation plus one reservation; conditional update/lock must protect last seat and duplicate invitations. Acceptance, cancellation and expiry compete with a conditional state transition so only one outcome wins; D-549 specifies acceptance before expiry, expired at/after; trustworthy event and concurrency handling remain to design. External payment callback is outside this transaction: validate provider provenance and reconcile independently. Store safe retry identity under shared conventions; no blind replay or unsupported refund.

**Access / retention:** only authorised organisation actor gets scoped status and aggregate/provided reports; learner sees own entitlement; payment evidence and credit computations require independent scope. PostgreSQL policies and service/file controls are independent. Retention, credit values, pricing, rounding, start mechanics and payment credentials are unresolved.

**Unexecuted checks:** simultaneous last-seat invites yield no duplicate effects; pending expiry releases reservation once; 20%/50% boundaries produce correct credit; AG removal preserves FDE seat; fake/duplicate payment cannot grant access. SC-T04–06, OE-T13–16.

## Status and dependencies

Type choices, authority context, transaction/transport mechanics and access policies require Founder design discussion and qualified security/privacy review. Do not implement unresolved decisions by guessing, and do not silently amend locked sources. The separately pending [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG assessment amendment]] is not part of this proposal. No local environment, provider contact, testing, production access or release is authorised.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted developer-facing design proposal; not implemented or tested. |
| v1.0 | 2026-11-23 | Founder approved the selected design at its stated scope (D-463); candidate checks and open choices remain. |
| v1.1 | 2026-11-23 | Applied Founder-approved metadata-only lineage correction (D-469); v1.0 preserved; substantive requirements and open choices unchanged. |
| v1.2 | 2026-11-23 | D-541 controlled programme/invitation clock clarification at stated scope; predecessor preserved. Access, review, test and release gates remain separate. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.3 | 2026-11-23 | Apply D-547 elapsed invitation duration at stated scope; preserve predecessor and independent review gates. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.4 | 2026-11-23 | Apply Founder-approved D-552 FQP applicability and individual half-credit expiry; preserve predecessor and outstanding detail. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.5 | 2026-11-23 | Apply D-553 paid FQP deliberate start and same-role-pathway credit restriction; preserve predecessor and remaining safeguards. |


## Filename consolidation record

This canonical file retains the latest locked revision and its approved in-file version metadata. Earlier files in this version family were deleted after comparison; no duplicate or archive copies remain in the Vault. This filename cleanup does not change the recorded design decisions or approval scope.
