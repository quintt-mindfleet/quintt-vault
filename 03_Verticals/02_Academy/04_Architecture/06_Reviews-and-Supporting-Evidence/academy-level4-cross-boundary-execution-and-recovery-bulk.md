---
title: "Academy — Level 4 cross-boundary execution and recovery bulk batch"
version: "1.2"
status: locked
supersedes: "[[academy-level4-cross-boundary-execution-and-recovery-bulk]]"
---

# Level 4 bulk batch: cross-boundary execution and recovery

> **D-547 clock reconciliation:** invitations expire 168 elapsed hours from Academy issue/queue, not confirmed delivery. Evidence, exact boundary inclusivity and recovery remain open. [[academy-invitation-seven-elapsed-days-controlled-amendment-v1.0|D-547]] and [[academy-fde-bundle-deliberate-start-controlled-amendment-v1.0|D-546]] prevail over older conflicting wording. No implementation or test is authorised.

> **D-546 controlled clarification:** The eligible learner deliberately initiates FDE to start its one-year bundle period. First paid-activity access alone was not selected; interaction and trustworthy event evidence remain open. [[academy-fde-bundle-deliberate-start-controlled-amendment-v1.0|D-546]] governs over conflicting older wording; no implementation or testing is authorised.

> **Founder-approved working design (D-544), at stated scope.** Candidate operations and structures remain proposals, scenarios unexecuted and unresolved options unselected. No implementation, test or release is authorised.

## Purpose and authority

This approved working design connects existing Level 4 extraction, not a new audit of the 184 grouped requirements or authority to build. Read with [[academy-level4-cross-domain-reconciliation-bulk-batch|cross-domain reconciliation]], [[academy-developer-design-shared-conventions|shared conventions]], [[academy-level4-clock-reconciliation-and-evidence-bulk|clock reconciliation]], [[academy-level4-data-rights-and-evidence-controls-bulk|data rights]], and [[academy-level4-assessment-evidence-handoffs-bulk|assessment handoffs]]. D-541 supersedes old clock assumptions in earlier workpacks. The logical records and operations below are candidates, not selected components, database schemas, protocols, vendors, roles, jobs or implemented controls. Existing source action/role conditions govern. Separate onboarding design remains deferred.

## 1. Common boundary pattern

For every protected action, establish the actual human, service or persona and its present authority for the exact action, account, organisation, purpose, resource and assignment. Recheck at each data, file, service, model, tool and provider boundary; no ID or prior permission is a new grant. A proposed request receipt, correlation identifier, dispatch intent or object reference is a conceptual aid only. Correlation is not idempotency; a role name is not object permission.

For a state-changing operation, preserve independently verifiable source facts, scope and attributable outcome; handle duplicates and competing updates consistently. The existing proposed convention uses scoped retry identity and request fingerprint, but the actual implementation is undecided. Local atomicity cannot guarantee external payment, message, file or tool effects. Distinguish confirmed, pending, denied, needs-context, unavailable and uncertain where appropriate; reconcile an unknown external effect before an unsafe retry. No state label here constitutes a selected implementation or customer-facing message.

## 2. Connected handoff matrix

| Handoff | Preconditions / source → recipient | Minimal facts and confirmed outcome | Uncertain, failure or concurrency boundary |
|---|---|---|---|
| 1. Account → organisation context | Actual authenticated actor selects separately authorised account and organisation; validate current membership/role or delegation. | Applicable account, organisation, role and purpose; direct account may have no organisation. | Same person or email is not authority to join histories; stale or forged context must not pass. Address recovery and active-only address exceptions remain governed. |
| 2. Organisation → seat purchase | Verified organisation, applicable payment approval, eligible products and authorised purchasing action. | Separate payment fact and purchased capacity/seat availability when independently confirmed. | Initiated or disputed payment is not confirmed; duplicate callback and unknown provider outcome require reconciliation. |
| 3. Available seat → invitation | Current owner/admin or specifically delegated coordinator; verified organisation, applicable payment, eligible recipient, selected programme and available seat. | Applicable invitation/reservation with attributable Academy issue/queue instant. The 168-hour elapsed clock begins there (D-547). | Queue is not provider acceptance/delivery; competing final-seat requests cannot produce multiple valid allocations. Exact expiry boundary is open. |
| 4. Invitation → learner acceptance | Invited learner, valid invitation, seat and selected programmes, appropriate independent account and current conditions. | Attributed acceptance and sponsored AG validity anchor; independent activation and access checks. | Expiry/cancel/accept race needs one consistent result; do not transfer direct history. A resend after expiry is a new invitation with fresh checks. |
| 5. Direct purchase → AG entitlement | Verified source payment/purchase and actual learner/product association. | AG validity anchor at purchase, including the direct bundle; access is independently authorised. | Client assertion alone is not proof. Purchase-evidence instant, delayed/duplicate event handling and correction remain open. |
| 6. AG completion → FDE eligibility | Applicable AG learning and formal evidence, authorised human decision and verified full completion. | Minimum necessary completion status to independently authorised FDE consumer. | Purchase, progress, external certificate or AI output is not completion; certificate may still be pending. Preview rules are distinct. |
| 7. FDE start → FDE validity | Learner with applicable FDE bundle entitlement deliberately initiates FDE after eligibility is confirmed; later study requires verified full AG completion. | Attributable FDE start fact and one-year validity, separate from AG anchor. | Interaction, trustworthy start-event evidence, deadline arithmetic and exceptions remain undecided; preview alone is not start. |
| 8. Entitlement/version → lesson | Actual learner, account, permitted lesson/version and delivery type; applicable entitlement or preview and programme prerequisite checks. | Authorised lesson access and separately scoped progress for that account/version. | Object path is not file permission; preserve enrolled version by default, and no automatic cross-account history merge. |
| 9. Learner → formal assessment | Eligible case, correct version, required evidence and independently authorised evidence receipt. | Submission receipt only when confirmed, current human assignment, reasoned human decision and separate completion verification. | Unknown upload not accepted; evidence object requires independent check; assignment can be revoked. Eligible pre-expiry submission may be assessed later without general access extension. |
| 10. Human decision → certificate | Verified completion, issuer authority and separate issuance conditions. | Attributed certificate issuance when actually confirmed; independent learner access after sponsorship under applicable rules. | Certificate pending does not by itself defeat verified completion; sponsor reporting is not private evidence access. |
| 11. Programme removal → credit | Authorised formal programme removal, applicable weighted paid progress and programme; suspension is distinct. | Full credit at ≤20%, half at >20–50%, none at >50%; same-programme halves combine, subject to approved policy. | Actual weights, precision, correction, value, expiry and financial effects remain open. Other programme entitlement can remain on a seat. |
| 12. Event → communication | Appropriate factual source, recipient, current address, purpose, notice category and authorised message. | Dispatch intent/attempt/provider outcome are distinguishable; essential and optional notices follow existing rules. | A queued intent is not delivery; stale address, provider uncertainty, delivery recovery and exact template remain separately designed. |
| 13. Human/persona → recipient or tool | Authorised task, actual actor, scoped resource, minimal context and independent receiving boundary. | Only necessary authorised handoff and factual result. | No inherited privilege or full conversation transfer. Missing context or outage is not automatically a policy denial. |
| 14. Actual persona denial → Founder review | Each actual denial, minimised authorised context and Nex/Masterpod route. | Individual denial evidence and request-specific Founder decision; execution requires separate fresh authorisation. | Required trace failure blocks affected work; withdrawal stops work but not the review obligation. No assumed durable queue or automatic replay. |
| 15. Pause → recovery | Applicable safety/incident event, authorised human action and scoped affected work. | Factual distinction among stopped, completed, in-flight and uncertain effects; Founder approval before restart. | Do not claim external effects are undone or all work stopped; fresh permission and reconciliation before any resumption. No operating kill switch is implied. |
| 16. Rights request → correction/disposal | Independently verified requester, account, category and applicable human/privacy/legal authority. | Attributed decision and any separately authorised action; protect original and corrections as required. | No blanket erasure, indefinite retention, cross-account disclosure, ordinary audit editing or unselected response deadline. |

## 3. Cross-boundary candidate evidence map

| Evidence family | What it must establish at the point of use | What it does not establish |
|---|---|---|
| Identity and authority | Actual actor, specific account/org, current role/delegation and relevant purpose or assignment. | Authority in another account, evidence store, provider or later session. |
| Payment and seats | Provenance and state of applicable purchase/payment; organisation, capacity and reservation linkage. | Learner acceptance, eligibility or confirmed delivery. |
| Clocks | Applicable direct AG purchase, sponsored AG acceptance, FDE start or invitation issue/queue, with trustworthy evidence once designed. | That all event evidence, annual arithmetic or boundary inclusivity are settled, or that validity automatically grants access. |
| Content/version | Approved programme/lesson/standard, learner's applicable version and authorised publication/object. | Existence, quality approval, learner permission or migration merely from a path. |
| Formal assessment | Specific submission receipt, evidence, current assignment, applicable standard and human decision. | A pass from progress, AI advice or evidence upload; certificate issuance from completion alone. |
| Dispatch and external action | Distinct intent, attempt and evidenced provider outcome, correlated to appropriate source event. | Delivery from queue/provider acceptance, or failure from timeout. |
| Trace and correction | Attributable actual decision/action, limited scope, applicable reason and linked authorised correction. | Permanent retention, ordinary mutable audit history or permission to capture whole chats. |

## 4. Unexecuted integrated checks

1. The same human uses a direct account and two sponsored accounts: attempts to reuse another account's context or evidence fail the independent scope check.
2. Two eligible issuers compete for the last seat: at most one consistent reservation/issue outcome, without assuming the technical lock mechanism.
3. An invitation is queued and delivery fails: issue clock continues under D-541; no delivery claim or automatic extension.
4. Acceptance races expiry and cancellation: preserve one consistent authorised result; exact cutoff is not selected in this draft.
5. Direct bundle payment callback arrives late and twice: avoid duplicate effects; establish purchase evidence before claiming its instant or entitlement state.
6. Sponsored bundle acceptance happens after bulk purchase: AG anchor is acceptance, not bulk purchase; later FDE anchor is learner start.
7. FDE preview is opened before AG completion: preview may follow its own rule; later study requires verified full AG completion.
8. Verified AG completion is available while certificate issuance is pending: the FDE prerequisite checks completion rather than inventing certificate issuance as a condition.
9. A learner submission upload times out: distinguish possible received file from confirmed receipt; reconcile before retry.
10. Reviewer assignment changes mid-review: recheck access and decision authority, retaining authorised prior history.
11. Formal removal of AG leaves FDE entitlement on the seat: calculate any AG credit under approved thresholds; do not equate suspension with removal or invent weights.
12. A sponsor requests raw FDE evidence from a permitted report: protect evidence independently and do not infer export/file permission.
13. A message is queued before the address changes: recheck applicable recipient and address before external send; don't claim delivery from intent.
14. A tool times out and may have acted: mark external outcome uncertain and reconcile before retry rather than asserting failure.
15. Actual persona denial occurs during trace failure and request is withdrawn: block affected work, preserve the review obligation, and do not claim durable capture or automatically replay.
16. A correction changes an assessment fact after certificate issue: preserve the original and route downstream effects through appropriate authorised review.

These are design scenarios, not test results, exhaustive requirements or release criteria. An executable plan needs approved decision inputs, synthetic fixtures, independent technical/security review, explicit authorisation and recorded results.

## 5. Outstanding dependencies

Event proof, expiry precision, FDE start interaction, concurrency mechanisms, actual schema/contracts, organisation financial/legal terms, content weights, communications copy/provider, authorised recovery, individual rights/retention and operations staffing remain open. Specialist legal, security, privacy, accessibility, financial and operational reviews are independent. Development, test and release remain separate future decisions.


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
