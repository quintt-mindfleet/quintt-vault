---
title: "Academy — Level 4 clock reconciliation and evidence bulk batch"
version: "1.2"
status: locked
supersedes: "[[academy-level4-clock-reconciliation-and-evidence-bulk]]"
---

# Level 4 bulk batch: programme clocks, invitations and evidence

> **D-547 clock reconciliation:** invitations expire 168 elapsed hours from Academy issue/queue, not confirmed delivery. Evidence, exact boundary inclusivity and recovery remain open. [[academy-invitation-seven-elapsed-days-controlled-amendment-v1.0|D-547]] and [[academy-fde-bundle-deliberate-start-controlled-amendment-v1.0|D-546]] prevail over older conflicting wording. No implementation or test is authorised.

> **D-546 controlled clarification:** The eligible learner deliberately initiates FDE to start its one-year bundle period. First paid-activity access alone was not selected; interaction and trustworthy event evidence remain open. [[academy-fde-bundle-deliberate-start-controlled-amendment-v1.0|D-546]] governs over conflicting older wording; no implementation or testing is authorised.

> **Founder-approved working design (D-542), at stated scope.** Candidate operations, structures, scenarios and communications remain proposals; unresolved choices and independent review gates remain. No implementation, test or release authorised.

## Scope and authority

This Level 4 consolidation is Founder-approved at its stated working-design scope, not an approval of new options or an implementation. [[academy-programme-and-invitation-clock-controlled-amendment-v1.0|D-541]] is the approved rule and overrides conflicting clock wording in previous workpacks at its stated scope. [[academy-l2-paid-programme-start-validity-and-expiry|Paid validity L2]], [[academy-organisation-programme-entitlement-detailed-specification|Organisation specification]], [[academy-data-design-entitlement-payment|Entitlement data]] and [[academy-contract-design-organisation-payment|Organisation/payment contracts]] are controlled successors. They preserve the underlying source history; this batch is a reading and design aid, not a silent change to an approved predecessor.

| Case | Approved validity anchor | Independent conditions |
|---|---|---|
| Direct AG alone or AG component of direct AG + FDE | The learner's AG purchase date and time, for one year. | Trustworthy purchase evidence and authorised access still need checking; a browser assertion is not payment proof. |
| Sponsored prepaid AG, alone or in AG + FDE | That learner's invitation acceptance, for one year; not the organisation's earlier bulk purchase. | Valid invitation, separate sponsored account, verified organisation, applicable payment and seat/entitlement checks remain. |
| FDE component of direct or sponsored AG + FDE | When that learner starts FDE, for one year. | FDE study beyond approved preview requires verified full AG completion and applicable access. D-546 selects deliberate learner initiation after eligibility is confirmed; the interaction and trustworthy event evidence remain open. |
| Seven-day invitation | 168 elapsed hours from Academy issue/queue, not provider acceptance or delivery (D-547). | Failed or delayed delivery can coexist with a running period; issue does not prove receipt. Boundary and recovery policy remain open. |

Free preview does not start these paid programme periods. No new rule is inferred for complimentary, FQP or other products. Payment verification, invitation acceptance, validity, activation and access are distinct facts; they do not automatically prove one another. D-547 selects the invitation calculation only; annual anniversary arithmetic, timezone display, legal terms, migration, refund and exception policy remain open.

## 1. Corrected read-across for existing Level 4 work

| Existing working extraction | Apply this D-541 read-across rather than the historical clock statement | Remaining work |
|---|---|---|
| [[academy-level4-state-integrity-and-decisions-bulk-batch|State and integrity]] S04/S06 and decision table | Invitation issue means Academy issue/queue; direct AG begins at purchase, sponsored AG at acceptance, bundle FDE when started. The old universal learner-start options are not the AG decision. | FDE interaction and event evidence, date arithmetic, expiry boundary and races. |
| [[academy-level4-privacy-recovery-and-decision-pack-bulk|Privacy and recovery pack]] decision table | Earlier learner-start alternatives are historical for AG; D-546 selects deliberate learner initiation after eligibility is confirmed for FDE. D-547 selects 168 elapsed hours from issue/queue. | Confirm lawful/operational wording and independent expert review. |
| [[academy-level4-operation-contract-record-trace-bulk|Operation and record trace]] `programme.start` and `invitation.issue` | Do not use learner `programme.start` as the universal trigger for direct or sponsored AG. Issue/queue initiates the invitation clock without asserting delivery. | Derive trustworthy events and contract outcomes; operation names and fields are candidate designs. |
| [[academy-level4-founder-decision-and-status-bulk|Founder decision/status aid]] | Earlier universal learner-start and invitation calculation alternatives are historical. D-546 selects deliberate FDE start after eligibility; D-547 selects 168 elapsed invitation hours. | Refresh future decision aids from current sources. |
| [[academy-level4-relationship-constraints-bulk|Relationship constraints]] and [[academy-level4-operation-input-output-bulk|Operation input/output]] | Their D-540 notices are narrowed by D-541: sponsored AG is acceptance, and bundle FDE is learner start; invitation is issue/queue. Do not infer purchase for every programme. | Retain constraints and shapes only to the extent consistent with D-541. |
| [[academy-level4-communications-message-consolidation-bulk|Communications consolidation]] and [[academy-payments-communications-detailed-specification|Payments/communications specification]] | Old text about validity or delivery cannot be used as current messaging where it conflicts with D-541. The communications catalogue and actual wording remain drafts. | Controlled message/specification reconciliation, notification accessibility and provider behaviour remain open. |
| [[academy-level4-end-to-end-evidence-scenarios-bulk|End-to-end scenarios]] and other prior Level 4 packs | Reinterpret any conflicting expected results under D-541; keep old results as historical design examples, not executed tests. | Detailed case-by-case reconciliation remains; this map does not claim all historical occurrences are catalogued. |

## 2. Logical facts and state transitions

These are proposed logical requirements, not physical columns, a selected event bus or an instruction to implement.

| Transition | Minimum information to establish | Proposed effect or safe handling | Concurrency / evidence boundary |
|---|---|---|---|
| Direct AG purchase | Authorised learner/account, AG product or bundle, trusted purchase evidence and relevant purchase instant once evidence rules are defined. | Associate the direct AG validity anchor with that purchase; do not wait for first lesson or use a client claim as proof of payment. | Duplicated or delayed callbacks must not create duplicate entitlements; uncertain provider outcome remains pending reconciliation. The event and evidence that prove purchase are undecided. |
| Organisation buys prepaid seats | Verified organisation, applicable purchase/payment approval, seat quantity and eligible products. | Track available capacity subject to current rules; do not start a learner's sponsored AG at the organisation bulk purchase. | Distinguish payment, availability and reservation; handle duplicates and unknown outcomes without inventing provider success. |
| Invitation issue/queue | Current authorised issuer and organisation, eligible recipient, selected programmes, verified payment and available seat. | Issue/queue the invitation and record its attributable issue instant; its seven-day period starts there. A notification may then have an independent outcome. | Reservation and issue need a consistent result; no claim of delivery. Exact atomic boundary and durable dispatch design remain open. |
| Invitation delivery attempt | The particular invitation, intended authorised recipient, dispatch and provider outcome if available. | Communicate truthful delivery status only if evidenced; delivery delay does not move the D-541 issue anchor. | Retry, failure, address change and recovery need policy. Do not silently reset the clock or claim an undelivered email was received. |
| Sponsored acceptance | Invited learner, current valid invitation, correct organisation/seat/programme and applicable account/authority checks. | Record accepted fact and learner's sponsored AG validity anchor at acceptance. Preserve independent activation/access checks and separate account history. | A cancellation, expiry or competing acceptance must produce one consistent authorised outcome. Exact boundary/inclusivity and event evidence are open. |
| Invitation expired/cancelled before acceptance | Current invitation and reservation status and the applicable event. | Release reservation under existing rules; do not create an acceptance or sponsored AG start without valid acceptance. | A resend after expiry is a new invitation with fresh eligibility and availability checks; its issue/queue starts its own period. |
| FDE bundle learner start | Correct learner, FDE entitlement, applicable eligible programme/version, start fact and current permissions. | Associate a one-year FDE validity anchor when that learner starts FDE; retain verified full AG completion gate for FDE study beyond preview. | The interaction, trustworthy timestamp and handling of interruption or duplicates remain open. Preview alone does not start the clock. |
| Expiry / suspension / removal | Programme-specific entitlement and approved status/evidence, appropriate authorised actor and effective event. | Apply existing expiry, suspension or removal rules without treating them as equivalent. Preserve independent earned-certificate access rules. | Do not assume pause, renewal, refund or credit changes; apply formal removal credit policy only where applicable. |
| Corrections / disputes | Original event and subject, authority, reason and evidence. | Route to an authorised human and preserve traceable original and correction under applicable rules. | No silent financial, evidence or audit rewrite; actual remedies, retroactivity and communication are undecided. |

## 3. Candidate cross-boundary operation shapes

All are logical design candidates; no new role grant, endpoint, implementation or background job is selected. Actor and target references must be verified at each boundary, not trusted from a request alone.

| Operation / interaction | Input and independent checks | Success evidence / truthful alternative |
|---|---|---|
| Reconcile direct purchase to AG | Verified payment/purchase source, learner/account, product and replay protection; validate provenance. | AG entitlement linked to a supported purchase anchor. If purchase time or outcome cannot be established, show a pending/review status rather than inventing an instant or granting access. |
| Issue sponsored invitation | Organisation, permitted actor, recipient, chosen AG/FDE, payment approval and capacity. | One invitation and reservation with attributable issue/queue fact and a seven-day rule; external message receipt remains separate. Failure/uncertainty must not be described as delivered. |
| Accept invitation | Learner identity, invitation, validity, seat and selected entitlements; recheck current state. | One authorised acceptance and sponsored AG anchor. Expired/cancelled/ambiguous boundary is refused or routed to review under the ultimately approved policy; do not assert an outcome for an undecided exact boundary. |
| Record bundle FDE start | Learner, corresponding entitlement/version, current permissions and defined start evidence once selected. | One attributable FDE start and one-year validity. D-546 selects deliberate learner initiation after eligibility is confirmed; the screen and trustworthy event evidence are not yet defined. |
| Reconcile delivery outcome | Invitation reference, current address/authorisation and evidenced provider response. | Record only observed outcome independently of invitation issue. Late or duplicated responses do not rewrite the issue time. Resend and corrective notification need approved policy. |
| Inspect learner status | Verified learner/account and appropriate access. | Show authorised, known programme-specific facts; if anchor or expiry is not reliable, show truthful review/pending status instead of a fabricated date. No sponsor access to private learning evidence follows. |
| Inspect organisation seat status | Owner/admin or specifically delegated scope under existing source rules. | Show only permitted organisation and seat facts; no raw answers, private chats or faculty notes merely because of status access. |
| Correct a clock-related record | Original evidence, specifically authorised reviewer, reason and applicable safeguards. | Preserve original and traceable correction; downstream effects, notices and financial remedies require independently approved policy. |

## 4. Communication content requirements — not approved templates

| Situation | Minimum truthful content to design | Do not imply |
|---|---|---|
| Direct purchase confirmed | Which AG programme is purchased, applicable one-year purchase anchor and known status; distinguish FDE bundle start and prerequisite where relevant. | FDE starts at AG purchase; payment succeeded solely because browser returned. |
| Invitation issued | Invitation's intended recipient, organisation, applicable invitation deadline once calculable and how to seek help. | Email has been delivered or opened, or that a queue retry silently extends the period. |
| Invitation delivery uncertain | An authorised operational status and safe recovery route when outcome is known to be uncertain. | Provider failure cancels or restarts the invitation clock automatically. |
| Sponsored acceptance | Learner's sponsored AG acceptance anchor and separate account context, with FDE rule where relevant. | Acceptance alone satisfies every activation/access condition or transfers personal history. |
| FDE eligibility/start | Distinguish free preview, verified full AG completion prerequisite, actual FDE start and one-year validity. | Certificate must already be issued, preview is FDE start, or first paid-activity access alone is the selected trigger. |
| Expiry/removal/correction | Relevant authorised programme and status, available next step and independently established certificate access. | Automatic renewal, refund, permanent retention or a financial correction not approved. |

Existing notice preferences, essential notices and accessibility obligations remain applicable; channels, exact copy, deadlines and delivery handling require separate approval.

## 5. Candidate verification scenarios — unexecuted

1. A direct AG buyer purchases and opens a paid lesson later: AG anchor is purchase, not lesson opening; untrusted client success alone does not establish purchase.
2. A direct bundle buyer previews FDE, later completes AG and subsequently starts FDE: AG anchor is purchase; preview is not FDE start; FDE anchor is the learner's actual FDE start.
3. An organisation buys seats in January, issues an invitation in April, and a learner accepts in April: the organisation purchase is not that learner's sponsored AG anchor; acceptance is.
4. A sponsored bundle learner accepts and later starts FDE: sponsored AG starts at acceptance; FDE starts later when started, subject to the existing completion prerequisite for later study.
5. An invitation is queued but the email provider delays or fails: the seven-day clock begins at Academy issue/queue; do not say the recipient received it or silently restart time.
6. An invitation expires before acceptance and is reissued: release the prior reservation under existing rules and use a new invitation with fresh checks and its own issue anchor.
7. Acceptance and cancellation/expiry compete: no duplicate seat or conflicting acceptance; exact boundary behaviour is not invented before selection.
8. Payment confirmation arrives late, is duplicated, or conflicts with provider evidence: preserve events and reconcile; never derive a fabricated purchase instant or duplicate financial effect.
9. A learner has separate personal and sponsored accounts: correct account-specific anchors apply and history is not automatically merged.
10. FDE is attempted without verified full AG completion: preview remains governed by existing preview rules; later study is blocked despite bundle purchase or invitation acceptance.
11. An authorised progress correction after removal is requested: preserve the original fact and credit decision; independently review the consequences instead of automatically recalculating a refund.
12. A sponsor asks for raw evidence while viewing seat status: the report scope does not authorise the object or private faculty notes.

These scenarios are designs only, not test results. Before executable tests, select the unresolved time and evidence rules, develop fixtures and expected boundary outcomes, and obtain independent authorisation/review.

## 6. Remaining decisions and closure boundaries

FDE start interaction and trustworthy event evidence; acceptable proof and instant of purchase and acceptance; annual arithmetic, timezone display and invitation boundary inclusivity; issue/queue durability and delivery recovery; late event and correction handling; migration/retroactivity; financial, legal and exception terms; and communications copy remain open. Onboarding fields, mandatory steps and screens remain deferred. Legal, privacy, accessibility, security, operational and financial review, detailed data/contracts, implementation, testing and release are independent gates. This batch does not assert full reconciliation of the vault or Level 4 completion.


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.1 | 2026-11-23 | Apply D-546 FDE start clarification at stated scope; predecessor and separate review gates preserved. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.2 | 2026-11-23 | Apply D-547 elapsed invitation duration; preserve predecessor and independent review gates. |


## Filename consolidation record

The approved latest revision is preserved at its existing version. Its earlier working-tree revision files were removed after their approved contents were incorporated into this latest revision; their histories remain available in Git. This filename consolidation does not change any decision, approval scope, or authority.
