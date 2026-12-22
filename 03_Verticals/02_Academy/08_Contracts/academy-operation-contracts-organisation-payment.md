---
title: "Academy — Operation contracts — Organisation, invitation, entitlement and payment"
type: vertical-kb
status: locked
version: v1.3
supersedes: "Prior locked revision v1.2; removed after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-organisation-programme-entitlement-detailed-specification]]", "[[academy-payments-communications-detailed-specification]]", "[[academy-cross-system-service-contracts]]", "[[academy-component-specification-authoring-plan]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/08_Contracts/academy-operation-contracts-organisation-payment.md"
tags: [academy, developer-requirements, operation-contracts, locked]
---

# Operation contracts — Organisation, invitation, entitlement and payment

> **D-547 clock reconciliation:** invitations expire 168 elapsed hours from Academy issue/queue, not confirmed delivery. Evidence, exact boundary inclusivity and recovery remain open. [[academy-invitation-seven-elapsed-days-controlled-amendment-v1.0|D-547]] and [[academy-fde-bundle-deliberate-start-controlled-amendment-v1.0|D-546]] prevail over older conflicting wording. No implementation or test is authorised.

> **D-541 clock reconciliation:** this controlled successor applies the Founder-approved timing amendment at stated scope; other source approvals, unresolved choices and independent review gates remain unchanged. [[academy-programme-and-invitation-clock-controlled-amendment-v1.0|D-541]] prevails. No implementation or test is implied.

> **Founder-approved selected requirements authoring (D-461), not permission to build or use systems.** Existing approved sources take precedence; this document records approved bounded details, not amendments to other locked sources. Candidate checks are unexecuted. Component/record names are logical, not mandated services or tables. The completed programme and tutor-script files remain locked inputs, not subject to routine re-review.

## Shared contract rules

The sender and recipient below are logical responsibilities, not prescribed network topology. For each operation independently verify actual actor, purpose, resource, current scope and applicable privacy/consent/entitlement; return only minimum authorised facts. `confirmed`, `pending`, `denied`, `needs-context`, `unavailable` and `uncertain` describe meanings, not approved protocol codes. Record appropriate minimal trace; a correlation reference does not grant permission. Each actual denied persona request stays denied and routes via Nex to Founder.

## Operations

| Operation | Sender → recipient; trusted inputs | Required output / independently authorised effect | Failure, retry and source |
|---|---|---|---|
| Verify organisation | Organisation representative → SYS-03; required information, registrant authority and minimum verification evidence. | Quintuple-authorised reviewer determines verified status; return factual status and necessary next step. | Missing information/delay not auto-approval; 24-working-hour direction is not proven SLA. IA-11; OE-01/02. |
| Issue/cancel/expire invitation | Authorised org actor → SYS-03 → SYS-04; verified organisation, current delegated scope, eligible address, payment, seat and programmes. | One invitation/reservation may hold AG/FDE; the 168-hour elapsed period begins at Academy issue/queue, not delivery (D-547); expiry or cancellation before acceptance releases. | Duplicate/associated address rejected safely; resend is new with fresh checks. Race-safe effect required; actual transaction mechanism open. SC-03/T04. |
| Accept and start programme | Invited learner → SYS-03/04; valid invitation, distinct sponsored account and relevant entitlement/prerequisites. | Sponsored AG one-year validity begins at that learner’s acceptance; FDE bundle validity begins when the learner deliberately starts FDE after eligibility is confirmed (D-546). Independent activation and access checks remain. Direct AG starts at purchase. D-541. | Expired/racing acceptance cannot invent access; exact boundary/time precision undecided. SC-04/T05. |
| Verify payment / determine access | Provider evidence or authorised manual verification → SYS-10, then SYS-04; verified fact and applicable purchase/seat scope. | Return payment and entitlement results separately; no completion or role qualification inferred. | Duplicate callback cannot duplicate effect; uncertain result needs reconciliation, no unnecessary repeat-payment demand. SC-05/T06. |
| Remove/credit programme | Authorised org actor → SYS-04; programme-specific approved weights and paid-progress evidence. | Calculate full/half/none under thresholds; preserve other entitlements; same-programme halves may combine. | Suspension is not removal; valuation, rounding, expiry, accounting and correction mechanics open. OE-13–16. |

## Design and candidate checks

**Change and retry discipline:** a correlation reference is not an idempotency key. Retain attributable attempts and establish safe atomic effects/reconciliation later; do not promise a distributed transaction or provider behaviour. Return no private account evidence to an inviting organisation merely because an address is ineligible.

**Candidate checks (unexecuted):** final-seat concurrency prevents duplicates (SC-T04); sponsored AG validity starts at that learner’s valid acceptance while activation/access checks remain independent; bundle FDE starts when the learner starts FDE (SC-T05); payment-success/access-delay is communicated truthfully and investigated (SC-T06).

## Remaining decisions and authority

Open technical, privacy, retention, operating and provider choices cannot be settled by these logical descriptions. Obtain the relevant decisions and qualified review before operational use. No real records, provider, environment, model, database, tests or learner activity were accessed or run. The earlier [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG assessment amendment]] remains separately pending.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded developer-facing requirements; no operational activity. |
| v1.0 | 2026-11-23 | Founder approved this selected authoring artifact (D-461); open technical choices and later operational authority remain separate. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.1 | 2026-11-23 | Apply approved D-541 programme and invitation clock rules at stated scope; preserve the predecessor and all separate gates. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.2 | 2026-11-23 | Correct inherited SC-T05 candidate check to match D-541; v1.1 preserved. No tests executed. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.3 | 2026-11-23 | Apply D-547 elapsed invitation duration; preserve predecessor and independent review gates. |


## Filename consolidation record

This canonical file retains the latest locked revision and its approved in-file version metadata. Earlier files in this version family were deleted after comparison; no duplicate or archive copies remain in the Vault. This filename cleanup does not change the recorded contract decisions or approval scope.
