---
title: "Academy — Data dictionary — Invitations, seats, entitlements and payment"
type: vertical-kb
status: locked
version: v1.1
supersedes: "Prior locked revision v1.0; removed after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-organisation-programme-entitlement-detailed-specification]]", "[[academy-payments-communications-detailed-specification]]", "[[academy-logical-data-lifecycle-specification]]", "[[academy-component-specification-authoring-plan]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Data-Model/academy-data-dictionary-entitlement-payment.md"
tags: [academy, developer-requirements, data-dictionary, locked]
---

# Data dictionary — Invitations, seats, entitlements and payment

> **D-541 clock reconciliation:** this controlled successor applies the Founder-approved timing amendment at stated scope; other source approvals, unresolved choices and independent review gates remain unchanged. [[academy-programme-and-invitation-clock-controlled-amendment-v1.0|D-541]] prevails. No implementation or test is implied.

> **Founder-approved selected requirements authoring (D-461), not permission to build or use systems.** Existing approved sources take precedence; this document records approved bounded details, not amendments to other locked sources. Candidate checks are unexecuted. Component/record names are logical, not mandated services or tables. The completed programme and tutor-script files remain locked inputs, not subject to routine re-review.

## Logical record dictionary

R means a logically necessary fact for the named record or transition; C means conditional when applicable. These are functional needs, not physical column choices, a legal basis, or permission to collect data.

| Logical record and relationships | Facts and conditionality | Invariants, lifecycle and access |
|---|---|---|
| Invitation and reservation | R: organisation, authorised issuer, eligible address, selected programmes, issue time and state; C: acceptance/cancellation/expiry time. | One invitation reserves one seat and expires seven days after Academy issue/queue (not confirmed delivery); cancellation/expiry releases unaccepted reservation. Resend is new with fresh checks. LD-04; OE-04/05. |
| Seat allocation | R: organisation, allocation reference and state; C: invitation or learner, release/end and cause. | One seat can hold AG/FDE; prevent duplicate reservation effects; concurrency mechanism open. OE-14. |
| Programme entitlement/enrolment | R: account, programme/version, entitlement source and state; C: paid start/expiry and sponsored invitation acceptance. | Direct AG one-year validity begins at purchase; sponsored AG at that learner’s invitation acceptance; FDE in a direct or sponsored bundle begins when the learner starts FDE. Preview does not start validity; activation and access checks remain independent. D-541. OE-09–11. |
| Completion verification | R: learner/account, programme and verified completion status; C: authorised verifier/evidence reference when verified. | Full AG completion includes formal requirements, certificate may be pending; no external substitute for FDE learner study. CD-04; AF-27/28. |
| Removal and credit | R: programme, seat, authorised removal, approved weighted paid-progress basis and band; C: credit and application when earned/used. | ≤20% full, >20–50% half, >50% none; credits per programme, suspension not removal. OE-13–16. |
| Payment fact and outcome | R: purchase, verifier/provider as applicable, verified/uncertain status and factual processing result; C: reconciliation evidence if needed. | Payment is not entitlement or completion; retain attempts and prevent duplicate effects. PC-03–05; SC-05. |

## Relationships, lifecycle and safeguards

Organisation → invitation/reservation → seat → programme entitlements; payment and verified completion remain independently sourced facts. Historical changes and corrections must be traceable, subject to lawful retention. Amounts, weights, rounding, credit valuation/expiry, exact start/expiry clocks and concurrency mechanics are open.

**Unexecuted scenarios:** competing final-seat invitations cannot create duplicate effects (SC-T04); 20%, above 20%, 50%, above 50% yield full/half/half/none (LD-T05); delayed activation does not justify repeat payment (SC-T06).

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


## Filename consolidation record

This canonical file retains the latest locked revision and its approved in-file version metadata. Earlier files in this version family were deleted after comparison; no duplicate or archive copies remain in the Vault. This filename cleanup does not change the recorded design decisions or approval scope.
