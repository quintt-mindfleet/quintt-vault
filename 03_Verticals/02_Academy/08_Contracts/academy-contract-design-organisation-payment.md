---
title: "Academy — Detailed operation contracts — organisation, seats and payment"
type: vertical-kb
status: locked
version: v1.6
supersedes: "Prior locked revision v1.5; removed after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-operation-contracts-organisation-payment]]", "[[academy-data-design-entitlement-payment]]", "[[academy-developer-design-shared-conventions]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/08_Contracts/academy-contract-design-organisation-payment.md"
tags: [academy, developer-design, authoring, locked]
---

# Detailed operation contracts — organisation, seats and payment

> **D-553 controlled clarification:** In paid direct/sponsored AG FQP and FDE FQP, the one-year period begins with the eligible candidate’s deliberate FQP start. FQP credits are limited to their original FQP role pathway; halves combine only in the same programme and pathway while both are valid. [[academy-fqp-start-and-credit-pathway-controlled-amendment-v1.0|D-553]] governs. Event evidence, actual offers and implementation remain open.

> **D-552 controlled clarification:** Eligible same-programme half credits combine only while both are valid; each retains its own originating expiry. The same formal-removal bands apply to eligible paid sponsored AG FQP/FDE FQP with the approved pathway weights; D-553 selects deliberate eligible paid FQP start and original-role-pathway-only credit use; actual offers and technical details remain open. [[academy-fqp-and-half-credit-expiry-controlled-amendment-v1.0|D-552]] governs. No implementation or test is authorised.

> **D-547 controlled clarification:** invitation expiry is exactly 168 elapsed hours after Academy issue/queue, not confirmed delivery. D-549 selects valid-before/expired-at-or-after; event evidence, race handling and recovery remain open. [[academy-invitation-seven-elapsed-days-controlled-amendment-v1.0|D-547]] governs; no test or build is authorised.

> **D-546 controlled clarification:** In direct or sponsored AG + FDE bundles, FDE validity begins when the eligible learner deliberately initiates FDE. First paid-activity access alone was not selected as the trigger. Interaction, evidence and exact clock details remain open; [[academy-fde-bundle-deliberate-start-controlled-amendment-v1.0|D-546]] governs over older conflicting wording. No build or test is authorised.

> **D-541 controlled clock update.** Direct learner AG validity begins at AG purchase, including the AG component of a direct AG + FDE bundle. For sponsored prepaid learners, AG begins when that learner accepts the invitation, not at the organisation’s earlier bulk purchase. FDE in an AG + FDE learner bundle, direct or sponsored, begins when the learner starts FDE. Each remains one year; free preview does not start a clock. Apply payment verification, acceptance, access authority and FDE prerequisites independently. The seven-day invitation period begins when Academy issues/queues the invitation, not at confirmed delivery. Earlier clock statements in predecessor documents are historical. Details and separate gates: [[academy-programme-and-invitation-clock-controlled-amendment-v1.0|D-541 clock amendment]].


> **Founder-approved design at stated scope (D-463); not approved executable SQL, API protocol, physical topology or authority to build.** Approved requirements govern; proposed structures and open decisions retain their stated qualifications. Candidate checks are unexecuted. No real data, environment, services or programme/script files were accessed or changed.

## Scope, types and envelope

The approved [[academy-operation-contracts-organisation-payment|logical operation contract]] remains authoritative. The [[academy-developer-design-shared-conventions|shared conventions]] define the proposed envelope, status meanings, trusted context, privacy and retry rules. `!` means required for the operation; `?` conditional. `uuid`, `instant`, `text`, `uuid[]` and enum values describe candidate shape only. Transport, routes, versioning and status mappings remain open. `idempotency_key` applies to state-changing operations under those conventions even where not repeated in the row.

| Operation | Proposed payload (untrusted) | Sender → recipient and independent checks | Proposed result / effect | Failure / retry boundary |
|---|---|---|---|---|
| `organisation.submit_verification` | `organisation_id uuid!`, `evidence_ref uuid?` | Authorised registrant → verification; identity and evidence scope checked. | `pending`, `verification_ref uuid` after acceptance; not verified until authorised human decision. | Missing evidence → `needs_context`; 24 working hours not automatic approval. IA-11. |
| `invitation.issue` | `organisation_id uuid!`, `address text!`, `programme_ids uuid[]!`, `idempotency_key text!` | Owner/admin or specifically delegated coordinator → invitation/seat; check verification, payment, email eligibility, seat and selected entitlements. | `invitation_id uuid`, `reservation_id uuid`, `expires_at instant` calculated as 168 elapsed hours from Academy issue/queue, not confirmed delivery (D-547). | Generic address refusal; duplicate and final-seat race cannot duplicate effects; trustworthy event evidence and race handling open. SC-03. |
| `invitation.accept` | `invitation_id uuid!`, `account_id uuid!`, `idempotency_key text!` | Invited learner → org/entitlement; verify invitation still valid and distinct B2B account eligibility. | `confirmed` acceptance and scoped eligible enrolment fact; sponsored AG validity begins at this acceptance under D-541, while FDE begins when the learner starts FDE. Access and activation checks remain independent. | Expiry/cancellation race → one controlled transition, no contradictory acceptance/reservation; no history merge. SC-04. |
| `invitation.cancel_or_expire` | `invitation_id uuid!`, `reason text!`, `idempotency_key text!` | Authorised cancellation or controlled expiry → invitation/seat. | Record actual cancellation/expiry; release unaccepted reservation once. | Accepted state must not be silently undone by an expiry worker. Resend requires new invitation and fresh checks; exact race policy open. OE-05. |
| `payment.confirm` | `purchase_ref uuid!`, `provider_event_ref text?`, `verification_evidence_ref uuid?`, `idempotency_key text!` | Trusted provider adapter or authorised manual verifier → payments; verify origin and purchase. | Verified/uncertain payment fact; entitlement evaluated separately. | Forged success not trusted; duplicate messages retain attempts but not duplicate effects; unknown outcome → `uncertain`, reconcile. SC-05. |
| `programme.start` | `account_id uuid!`, `programme_version_id uuid!`, `idempotency_key text!` | Authorised learner → entitlement; accepted sponsored invitation and access prerequisites where applicable. | Record the learner’s deliberate FDE start after eligibility is confirmed and one-year FDE validity under D-541/D-546. Direct AG validity is anchored to purchase; sponsored AG validity is anchored to that learner’s invitation acceptance, not this operation. | Preview does not start validity. FDE start interaction and trustworthy event evidence, other anchors and clock precision remain open. OE-10; D-541. |
| `entitlement.remove` | `seat_id uuid!`, `programme_id uuid!`, `reason_ref uuid!`, `idempotency_key text!` | Authorised organisation actor → entitlement; verify approved paid-progress weights and scope. | End requested programme entitlement, calculate programme credit; retain seat if other entitlement remains. | At ≤20% full, >20–50% half, >50% none; suspension is not removal. D-551 approves exact-fraction weights at stated scope. D-549/D-552 set individual expiry and apply the bands to eligible paid sponsored FQP; D-553 selects deliberate eligible paid FQP start and same-pathway-only FQP credits; specific offer, trustworthy start evidence, value, transaction and credit-consumption race remain open. OE-13–16. |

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
| v1.2 | 2026-11-23 | D-541 controlled programme/invitation clock clarification at stated scope; predecessor preserved. Access, review, test and release gates remain separate. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.3 | 2026-11-23 | Apply D-546 deliberate FDE start clarification; preserve predecessor and independent design and review gates. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.4 | 2026-11-23 | Apply D-547 elapsed invitation duration at stated scope; preserve predecessor and independent review gates. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.5 | 2026-11-23 | Apply Founder-approved D-552 FQP applicability and individual half-credit expiry; preserve predecessor and outstanding detail. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.6 | 2026-11-23 | Apply D-553 paid FQP deliberate start and same-role-pathway credit restriction; preserve predecessor and remaining safeguards. |


## Filename consolidation record

This canonical file retains the latest locked revision and its approved in-file version metadata. Earlier files in this version family were deleted after comparison; no duplicate or archive copies remain in the Vault. This filename cleanup does not change the recorded contract decisions or approval scope.
