---
title: "Academy — Organisation Seat and Invitation Lifecycle"
type: vertical-kb
status: locked
version: v1.5
supersedes: "Prior locked revision v1.4; removed from the Vault working tree after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-organisation-programme-entitlement-detailed-specification]]", "[[academy-identity-account-access-detailed-specification]]", "[[academy-cross-system-service-contracts]]", "[[academy-postgresql-enforcement-policy-design]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/Organisation-and-Learner-Access/academy-organisation-seat-invitation-lifecycle.md"
tags: [academy, a12, organisation, logical-contract, locked]
---

# Academy — Organisation Seat and Invitation Lifecycle

> **D-553 controlled clarification:** In paid direct/sponsored AG FQP and FDE FQP, the one-year period begins with the eligible candidate’s deliberate FQP start. FQP credits are limited to their original FQP role pathway; halves combine only in the same programme and pathway while both are valid. [[academy-fqp-start-and-credit-pathway-controlled-amendment-v1.0|D-553]] governs. Event evidence, actual offers and implementation remain open.

> **D-552 controlled clarification:** Eligible same-programme half credits combine only while both are valid; each retains its own originating expiry. The same formal-removal bands apply to eligible paid sponsored AG FQP/FDE FQP with the approved pathway weights; D-553 selects deliberate eligible paid FQP start and original-role-pathway-only credit use; actual offers and technical details remain open. [[academy-fqp-and-half-credit-expiry-controlled-amendment-v1.0|D-552]] governs. No implementation or test is authorised.

> **D-549 controlled amendment:** Invitation acceptance is valid before the 168-hour expiry and expired at/after it; programme years use the approved anniversary rule; eligible unused programme credit expires at the removed learner’s original same-programme expiry; Founder or Platform Super Admin may approve a special programme-access extension individually. Details, limitations and unresolved cases: [[academy-founder-clock-credit-and-exception-decisions-v1.0|D-549]]. [[academy-founder-solo-stage-review-timing-decision-v1.0|D-550]] governs optional external-review timing without waiving mandatory obligations or substantive safeguards.

> **D-547 controlled clarification:** invitation expiry is exactly 168 elapsed hours after Academy issue/queue, not confirmed delivery. D-549 selects before-expiry validity; event evidence, race handling and recovery remain open. [[academy-invitation-seven-elapsed-days-controlled-amendment-v1.0|D-547]] governs; no test or build is authorised.

> **D-546:** FDE validity in a direct or sponsored AG + FDE bundle starts when the eligible learner deliberately initiates FDE. Interaction and trustworthy evidence remain open; [[academy-fde-bundle-deliberate-start-controlled-amendment-v1.0|D-546]] governs.

> **D-541 controlled clock update.** Direct learner AG validity begins at AG purchase, including the AG component of a direct AG + FDE bundle. For sponsored prepaid learners, AG begins when that learner accepts the invitation, not at the organisation’s earlier bulk purchase. FDE in an AG + FDE learner bundle, direct or sponsored, begins when the learner starts FDE. Each remains one year; free preview does not start a clock. Apply payment verification, acceptance, access authority and FDE prerequisites independently. The seven-day invitation period begins when Academy issues/queues the invitation, not at confirmed delivery. Earlier clock statements in predecessor documents are historical. Details and separate gates: [[academy-programme-and-invitation-clock-controlled-amendment-v1.0|D-541 clock amendment]].


> **Founder-approved initial logical authoring (D-444), not an amendment to other locked sources, API, schema or implementation.** Existing approved requirements govern. Steps describe obligations and candidate transitions, not a selected technical design or claims of a working system. Synthetic scenarios are unexecuted. Independent privacy/security/accessibility review, development and release remain separate.
## Purpose and approved anchors

Make the selected organisation invitation-to-departure handoff understandable before choosing database transactions. [[academy-organisation-programme-entitlement-detailed-specification|Organisation v1.3]] OE-01–07/10/13–17, [[academy-identity-account-access-detailed-specification|Identity v1.8]] IA-11–15/26, [[academy-cross-system-service-contracts|Contracts v1.2]] SC-03/04 and [[academy-postgresql-enforcement-policy-design|Policy v1.2]] EP-02/03 govern. This selected flow supplements, does not replace, those requirements.

| Step and accountable actor | Facts/conditions to check | Expected logical outcome and exception |
|---|---|---|
| Verify organisation — Quintuple | Verify organisation and registrant authority with suitable necessary evidence; 24 working hours starts after required information, using published working calendar. | Explain missing information/delay. Time passing does not verify or allow paid actions; exact working hours, holidays and capacity remain open. |
| Request invitation — authorised owner/admin or specifically delegated coordinator | Current verification, applicable payment approval, available learner seat, selected programme entitlements and eligible address. | One invitation reserves one seat, possibly with multiple entitlements; not a start, study permission or a second seat per programme. Deny or safely explain if checks fail. |
| Validate address and issue | Reject already-associated address including an inactive or expired-but-associated secondary and prevent duplicate pending invitation. | Privacy-safe next step; do not disclose another account's details. Pending/unverified address handling and atomicity remain to be designed. |
| Accept, cancel or expire | Acceptance uses separate sponsored account; 168-hour elapsed expiry begins at Academy issue/queue, not confirmed delivery; acceptance is valid before expiry and expired at or after it (D-549). | Cancel/expiry before acceptance releases reservation; resend after expiry is new with fresh checks. Race ordering and trustworthy event evidence remain open. |
| Sponsored programme validity | Verified accepted sponsored invitation, eligible programme and independent access checks. | Sponsored AG validity starts when that learner accepts; FDE validity begins when that learner starts FDE. Organisation bulk purchase and free preview do not by themselves start the sponsored learner’s AG clock. D-546 selects deliberate start after eligibility; FDE event evidence and timezone remain open. D-541. |
| Suspend or formally remove | Authorised scoped actor; separate per-programme progress and entitlement facts. | Suspension does not automatically generate credit or pause validity. Formal removal determines and issues eligible credit under the weighted paid-content bands without additional case-by-case approval; unused credit expires at the removed learner’s original same-programme expiry (D-549). D-552 applies the bands to eligible paid sponsored FQP pathways; same-programme halves combine only while both remain valid and retain individual expiries. AG removal can leave the same seat with FDE active; final entitlement removal ends allocation. |
| Departure and certificate | Independent earned certificate and learner identity; current organisation access. | Preserve independently retainable certificates under applicable rules, without retaining sponsor access to private records. Delivery/verification and privacy are unresolved. |

## Candidate examples — not executed

- Competing final-seat invitations must not produce two confirmed reservations. Define a safe concurrency strategy, trace and reconciliation; do not assume an implementation.
- Formal programme removal at 20% produces one full programme credit; just above 20% through 50% half; above 50% none. Use approved programme-specific paid-content weights, not overall progress. Weights, precision, credit valuation, trustworthy paid FQP start evidence, specific offer and role-pathway application mechanics remain open (D-553).
- Stopping sponsored entitlement mid-session stops dependent access, not independently authorised access. No automatic certificate revocation or transfer of personal history.

## Unresolved authoring and authority

Define event ownership, trusted facts, affected-user notices, cancellation/acceptance races, correction and retention with proper review. No new clock, API, refund, transaction protocol or production environment is decided. No development or operation follows from this draft.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted selected current-source authoring trace and open design dependencies; no operation or test performed. |
| v1.0 | 2026-11-23 | Founder approved this selected authoring artifact at stated scope (D-444); unresolved details, unexecuted checks and separate release authority remain. |
| v1.1 | 2026-11-23 | D-541 controlled programme/invitation clock clarification at stated scope; predecessor preserved. Access, review, test and release gates remain separate. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.2 | 2026-11-23 | Apply D-547 elapsed invitation duration at stated scope; preserve predecessor and independent review gates. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.3 | 2026-11-23 | Apply Founder D-549 rules and D-550 review-timing scope; preserve predecessor, unresolved details and applicable safeguards. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.4 | 2026-11-23 | Apply Founder-approved D-552 FQP applicability and individual half-credit expiry; preserve predecessor and outstanding detail. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.5 | 2026-11-23 | Apply D-553 paid FQP deliberate start and same-role-pathway credit restriction; preserve predecessor and remaining safeguards. |


## Filename consolidation record

This canonical file retains the latest locked revision (v1.5) and its approved in-file version metadata. All earlier working-tree copies in this version family were deleted after comparison; they are not retained elsewhere in the Vault. This filename cleanup does not change the approved requirements or scope.
