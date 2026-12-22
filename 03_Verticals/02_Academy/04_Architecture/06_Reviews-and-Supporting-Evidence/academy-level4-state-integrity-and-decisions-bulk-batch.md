---
title: "Academy — Level 4 state, integrity and decision-preparation bulk batch"
version: "1.3"
status: locked
supersedes: "[[academy-level4-state-integrity-and-decisions-bulk-batch]]"
---

# Level 4 bulk batch: states, integrity and decision preparation

> **D-547 clock reconciliation:** invitations expire 168 elapsed hours from Academy issue/queue, not confirmed delivery. Evidence, exact boundary inclusivity and recovery remain open. [[academy-invitation-seven-elapsed-days-controlled-amendment-v1.0|D-547]] and [[academy-fde-bundle-deliberate-start-controlled-amendment-v1.0|D-546]] prevail over older conflicting wording. No implementation or test is authorised.

> **D-546 controlled clarification:** The eligible learner deliberately initiates FDE to start its one-year bundle period. First paid-activity access alone was not selected; interaction and trustworthy event evidence remain open. [[academy-fde-bundle-deliberate-start-controlled-amendment-v1.0|D-546]] governs over conflicting older wording; no implementation or testing is authorised.

> **D-541 clock reconciliation:** this controlled successor applies the Founder-approved timing amendment at stated scope; other source approvals, unresolved choices and independent review gates remain unchanged. [[academy-programme-and-invitation-clock-controlled-amendment-v1.0|D-541]] prevails. No implementation or test is implied.

## Authority and scope

D-532 records Founder approval of the [[academy-level4-data-fields-lifecycle-bulk-batch|data-field and lifecycle extraction]] at its stated scope. This Founder-approved working extraction (D-533) takes priority paths further: state-dependent facts, constraints, operations, error recovery and decision options. It is a **selected logical design**, not executable tables, exhaustive policies, a change to locked requirements, approval of business choices, or authority to develop, use real data, run tests or release. Onboarding is deferred to the frontend discussion; no onboarding questions or mandatory data are defined.

**Sources:** [[academy-data-design-identity-organisation|identity]], [[academy-data-design-entitlement-payment|entitlement/payment]], [[academy-data-design-content-learning|learning]], [[academy-data-design-assessment-qualification|assessment]], [[academy-data-design-persona-safety|persona/safety]], [[academy-developer-design-shared-conventions|shared conventions]], [[academy-organisation-programme-entitlement-detailed-specification|current organisation]], [[academy-content-learning-delivery-detailed-specification|current learning]], [[academy-assessment-faculty-certificate-detailed-specification|current assessment]], [[academy-persona-workforce-coordination-detailed-specification|current persona coordination]], and [[academy-postgresql-enforcement-policy-design|policy classes]]. Current source conditions and exceptions prevail. The concepts below describe logical facts, not selected column names, enums, foreign keys or physical topology.

## 1. State-dependent facts and integrity paths

| ID / transition | Facts to establish at the transition | Integrity, authority and safe failure | Open physical/operational choices |
|---|---|---|---|
| S01 Account creation / address association | Actual authenticated actor, account kind, relevant organisation if sponsored, address identity and association state. | Direct account has no organisation; sponsored account is scoped to its organisation. One associated address belongs to only one account; at most two associated and one active. A person's separately held accounts do not merge. IA-01/04; EP-01. | Exact canonicalisation, never-verified pending reservation, actor/account mapping and concurrency mechanism. Don't assume an email proves identity or policy authority. |
| S02 Address proof / activation / recovery | Existing active A, required proof phase, B approval if applicable, B verification/eligibility and factual outcome. | First verify A before first new B code; switch only to already eligible verified address. Recovery requires verified unexpired secondary and applicable checks; no support override assumed. Protect proofs, avoid account enumeration. IA-05/08/09. | Code protection, expiry/attempts, secure session, verification order and the active/only-address withdrawal scenario. |
| S03 Verify organisation / invite | Current organisation status, verified actor/delegation, payment eligibility, selected programme(s), address eligibility and available learner seat. | A human verification decision is distinct from request receipt. Owner/admin or specifically delegated coordinator issues; learner role has no grant under that action. One invitation reserves one seat and may carry AG/FDE. OE-01/04; L3AE-06. | Evidence, calendar/capacity, stable programme identity and safe atomic reservation, duplicate scope and notification delivery. |
| S04 Invitation acceptance / cancellation / expiry | Invitation issue time, current valid state, reservation, acting learner/account, cancellation/acceptance/expiry fact. | Invitation expires 168 elapsed hours after Academy issue/queue, not delivery (D-547); before-acceptance cancellation or expiry releases reservation. Learner accepts own valid invitation in separate sponsored account. A resend after expiry is a new invitation with fresh checks. One consistent result must win an acceptance/expiry race. OE-05–07. | Exact time zone, edge inclusivity, race ordering and release/notification mechanism remain open; `expires_at` is a candidate field; evidence and boundary inclusivity remain to be designed. |
| S05 Payment / entitlement activation | Purchase identity, trusted provider evidence or authorised manual verification, individual attempts, organisation/account and selected entitlement scope. | Payment verification, activation, seat, prerequisite and study start are distinct. No client assertion or uncertain event activates access; duplicate callbacks must not duplicate financial or entitlement effects. Invoice-basis custom quote uses manual verification by default before invitation approval. PC-01/03–05; L3AH-05. | Signature, event uniqueness, asynchronous reconciliation, recovery ownership, precision/retention and provider details. Delivery guarantees not assumed. |
| S06 Programme start / validity | Learner's independently authorised account, programme/entitlement, actual start fact and selected programme version where applicable. | Direct AG one-year validity begins at purchase; sponsored AG begins on that learner’s invitation acceptance; FDE in direct or sponsored bundles begins when the learner starts FDE. Free preview does not start paid validity. Activation/access remain independent; FDE later study needs verified full AG completion. OE-09/10. | Define trustworthy start-event evidence, authorised version binding, year/anniversary and time zone/edge, exceptions and notice. Do not automatically start because an entitlement becomes active. |
| S07 Programme/version → lesson/assessment | Programme identity and approved version, authorised enrolled-version binding, lesson revision/script/audio lineage, case and standard/version. | Keep AG/FDE distinct and preserve enrolled version unless approved transition or necessary approved correction with record and notice. Actual source/version and independently authorised object access are necessary; planned audio key is not evidence of an upload. L3AG-02/10–12. | Proposed `programme_id` / `programme_ref` / `programme_version_id` reconciliation and candidate enrolment binding; current published-revision selection, rights, assessment standard compatibility. |
| S08 Progress correction / formal removal | Account, programme/version, completed **paid** activity, approved weight/version, authorised formal removal, attribution and correction evidence. | Formal removal yields full credit at ≤20%, half above 20% through 50%, none above 50%; credits remain programme-specific. Suspension is not removal, and does not automatically pause validity. Preserve other entitlement/seat until final removal. OE-13–16; D-513. | Approved actual weights, numeric precision/rounding, recalculation after authorised correction, concurrency, financial valuation/expiry and accounting. Avoid inventing prices or rollback authority. |
| S09 Submission / decision / qualification | Eligible learner/candidate, case/path and version, disclosed applicable standard, actual evidence receipt/time, human assignment, conflicts and required safeguards. | Actual eligible pre-expiry submission may be human reviewed later without extending general access; interruption is not automatic fail. AG and FDE use their own standards. Formal human decision, verified completion, certificate and candidate appointment remain distinct. FDE ZIP, recorded review and relevant actual run/test remain required. AF-03/06/07/13/14; D-526. | Submission receipt vs external object uncertainty, standards version, reviewer authority/availability, evidence retention, challenge/issuer access and independent storage controls. |
| S10 Persona denial / trace outage | Actual persona request/task, specific policy decision, minimum context, each actual denial and its review route; separately identify a failed check or trace outage. | Every actual denial remains denied and routes through Nex/Masterpod for Founder decision; related retries may group without discarding individual events. Required permission/trace failure stops affected protected work absent separately approved alternative. Do not label every outage an actual denial. PW-07/14. | Event persistence/recovery, queue durability, denial classification, status and minimised evidence require design. No guarantee that failed storage recorded an event. |
| S11 Founder decision / withdrawal / restart | Request-specific human decision, current withdrawal/context/permission and separately authorised action. Pause scope, in-flight effects and Founder restart approval are distinct. | More-info is not permission; withdrawal stops underlying work but not required review. Approval never automatically executes withdrawn work and does not waive current privacy/authority. Stop stoppable effects, flag completed/unstoppable effects, require Founder-approved restart and fresh checks. PW-08/09/15. | Safe ordering of withdrawal vs approval/execution, unknown external effects, propagation, human capacity and recovery. No live switch/queue is implied. |
| S12 Required communications | Source event and factual status, intended recipient and account, purpose, current authorised address/channel, minimally safe content. | Ordinary email goes to current active address except approved secondary verification/renewal/recovery cases. Essential notices are not automatically optional. Queued/provider-accepted is not independently verified delivery. Draft communications must not be called approved. PC-08/10/12. | Functional batch, templates, category rules, sender, provider, delivery uncertainty, lawful basis, accessibility, retention and capacity remain draft/open. |

## 2. Candidate transaction and evidence outlines

These are design patterns to evaluate, not selected database algorithms or approval to implement. Exact trusted-context propagation, keys, isolation and event guarantees remain to be reviewed.

| Path | Local invariant and candidate evidence | Independent boundary / failure response |
|---|---|---|
| Last seat invitation | Propose a single local conditional transition that checks actual seat availability and duplicate scope, records invitation/reservation and scoped retry identity together. Evidence: authorised actor, organisation, selected programme IDs, original issue fact and reservation outcome. | Sending email is external. If failed/uncertain, report known reservation and delivery separately; do not duplicate reservation or expose another account. Race outcomes and deadline computation require review. |
| Accept versus expire | Both compete against a current pending invitation/reservation; candidate conditional transition produces one consistent accepted or released result. | Repeat requests return only authorised factual result. `accepted_at` and `expires_at` do not by themselves decide boundary inclusivity. Define authoritative time and resolution before use. |
| Payment event and activation | Record each trustworthy attempt with purchase linkage and distinguish confirmed/uncertain outcome; separately request authorised activation and record its actual result. | Provider callback, bank receipt and database effects cannot be one transaction. Timeout after possible effect requires reconciliation before retry; no repeat-payment demand solely due to access delay. |
| Progress correction and credit | Record authorised correction with evidence/reason; when a formal removal is evaluated, use applicable approved weight version and documented paid-progress state. | Existing approved D-513 conditions control; whether and how an earlier credit is adjusted remains open. Do not silently recalculate a historical credit or issue a refund. |
| Evidence upload and decision | Distinguish intended upload, independently verified object/receipt and case submission time; reviewer checks current assignment, conflict, applicable standard and evidence. | Object reference or client report is not proof of receipt. If upload or decision state is uncertain, reconcile and avoid duplicates; authorised pre-expiry work may be reviewed after expiry. |
| Denial / outage / withdrawal | Preserve obligation per actual denial and make withdrawal and specific human decision separately attributable. | If trace storage is unavailable, do not claim recording succeeded. Block affected protected work, recover actual-denial review through a separately designed safe process and recheck current authority; don't automatically replay. |

## 3. Business decision options — preparation, not approval

Options below are intentionally limited to **genuinely unresolved choices**. They do not change a source rule or imply the Founder has decided. Technical selection, qualified privacy/security/financial review and communication design remain necessary. These are not all release blockers by default; applicability and priority must be determined for the affected use.

| Topic / fixed rule | Options to assess | Working recommendation for discussion; dependencies |
|---|---|---|
| **FDE bundle start:** the learner’s FDE start begins its one-year period; direct AG starts at purchase and sponsored AG at acceptance. | D-546 selects deliberate learner-initiated FDE start after eligibility is confirmed; first paid activity alone is not selected. | Define the interaction and trusted event evidence with accessibility, time zone and interruption/exception handling. UX and onboarding remain deferred. |
| **Seven-day invitation:** D-547 selects 168 elapsed hours after Academy issue/queue; release before acceptance. | Elapsed time selected; calendar-day cutoff not selected. | Event evidence, boundary inclusivity, timezone display and legal/operational review remain. Handle boundary race and failed delivery transparently. |
| **Programme version changes:** preserve enrolled version absent approved transition/correction. | A. Retain version by default and allow specifically approved cohort/learner transition. B. Automatically move all enrolled learners on publication. | **A is consistent with existing direction**; B would conflict unless a controlled amendment is approved. Define who authorises transition, impact/notice and treatment of progress/evidence. No physical binding is selected. |
| **Credit weights and adjustments:** existing threshold bands apply to programme-specific paid progress. | A. Versioned approved weights and a separately reviewed correction process. B. Estimate using general progress or change old calculations silently. | Assess **A**; B would not satisfy the approved paid-content basis or traceable correction boundary. Weights, precision, valuation, expiry, adjustments and financial/legal treatment still need decisions. |
| **Active/only sponsored address approval withdrawn:** prevent future use and notify learner; current source leaves safe continuity open. | A. Restrict affected address and route to a verified, authorised human process. B. Provide an automatic support override. | Assess **A** without promising a recovery channel that has not been approved; B cannot be assumed under existing no-override boundaries. Security, learner access, evidence, notification and organisation authority need review. |
| **Unknown review window:** show current expected window if established; otherwise say not yet known and route for human determination. | A. Publish a capacity-backed estimate only once determined and update it when changed. B. Invent a fixed timeframe now. | **A follows existing approval**; B is not authorised. Determine realistic capacity and owner separately; no SLA or deadline is selected. |

Approval of this draft, if later given, must not be interpreted as selecting these options. Bring specific decision wording and consequences to the Founder in a bounded package when sufficiently prepared.

## 4. Candidate tests and remaining scope

**Not executed:** last-seat race and retry, invitation boundary/race, authorised payment but unavailable activation, equal retry key with changed payload, separate accounts and stale actor context, verified AG completion with certificate pending, material programme update while enrolled, pre-expiry assessment after entitlement expiry, progress correction before/after removal, threshold boundary/weight version, file/object permissions independent of database, actual persona denial during trace outage, withdrawal before a decision, pause with uncertain external effect, queued notification after active address changes.

To complete the applicable Level 4 design, resolve the selected state/field and workflow gaps, extend the access/resource matrix to actual required actions and information, obtain approved programme weights and necessary business decisions, and complete communications and qualified privacy/security/financial review. Not all proposed records or scenarios imply new components. Onboarding is deferred; no completeness, passed tests, implementation or release is claimed.


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.1 | 2026-11-23 | Apply approved D-541 programme and invitation clock rules at stated scope; preserve the predecessor and all separate gates. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.2 | 2026-11-23 | Apply D-546 FDE start clarification at stated scope; predecessor and separate review gates preserved. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.3 | 2026-11-23 | Apply D-547 elapsed invitation duration; preserve predecessor and independent review gates. |


## Filename consolidation record

The approved latest revision is preserved at its existing version. Its earlier working-tree revision files were removed after their approved contents were incorporated into this latest revision; their histories remain available in Git. This filename consolidation does not change any decision, approval scope, or authority.
