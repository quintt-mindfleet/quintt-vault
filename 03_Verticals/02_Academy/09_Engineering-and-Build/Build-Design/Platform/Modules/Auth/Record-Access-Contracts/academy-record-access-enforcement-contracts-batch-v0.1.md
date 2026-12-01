---
title: "Academy — Record Access Enforcement Contracts"
version: "0.1"
status: draft
---

# Record access enforcement — 25 scoped contracts

**Working approval:** [[academy-record-access-enforcement-approval-v1.0|D-632]] approves this batch at its stated working scope; physical policies, implementation and verification remain open.

Following [[academy-record-integrity-specifications-approval-v1.0|D-631]], these contracts connect each [[academy-record-integrity-specifications-batch-v0.1|D22 record specification]] to [[academy-authorization-architecture-v1.6|locked authorisation v1.6]], [[academy-capability-decision-contracts-batch-v0.1|capability decisions]] and independent enforcement paths. Each row identifies a **conditional access design**, not a new grant, complete permission matrix, SQL policy, selected authorisation product or implementation. Existing controlled authority and later amendments prevail; one person can hold multiple independently evaluated grants. A matrix dash means a named role does not grant that action, not a prohibition on another legitimate grant.

## Shared decision and data-path contract

Resolve trusted authenticated human, persona or service; requested operation and purpose; exact resource/account/organisation/cohort/assignment scope; applicable current role template, relationship, entitlement, explicit restrictions, approvals, consent, source state and required audit/trace. Permit only if all applicable conditions are established. Explicit restriction overrides a grant. A client-supplied role, tenant, file key, queue payload or service credential is not proof. An actual denial, missing context and technical unavailability remain distinct; required policy/trace failure blocks affected protected work. For each **actual persona denial**, preserve an individual review obligation via Nex to Founder, even if the underlying request is withdrawn.

API and owning module guard the operation and critical commit; a worker rechecks at actual execution; database, file, retrieval, provider and tool paths require independent controls. The approved initial direction is one PostgreSQL database, but physical roles, RLS choice, version and deployment remain undecided. If RLS is selected, verify owners, superusers/BYPASSRLS, migration roles, security-definer paths, workers and pooled connection reset rather than assuming coverage. A bearer file link may outlive a revocation until it expires or is actually invalidated. Minimise authorised fields; protect restricted references, proof, private chats, answers, payment evidence and rationale from broad logs or metric labels. Synthetic probes are unexecuted; no policy engine, grants, staff or infrastructure are created.

## P23-01 — Account and current context

**Record source:** [[academy-record-integrity-specifications-batch-v0.1#D22-01 — Account and context|D22-01]]. **Controlled authority:** [[academy-authorization-architecture-v1.6|Authorisation v1.6]]; later decisions prevail.

- **Conditional read scope:** An authenticated person may access the specifically linked own account; separately authorised support/administrative actors see only allowed operational scope.
- **Conditional mutation authority:** Only Auth or an independently authorised account-lifecycle operation mutates permitted account fields; identity matching alone is not a merge command.
- **Required current inputs:** Resolve trusted subject, exact account, account category, active session, current relationship, resource purpose and explicit restrictions; evaluate every separate grant on its own.
- **Not a grant / explicit boundary:** An organisation role never exposes B2C or another organisation’s account; no person may have the same associated email on multiple Academy accounts. A claimed shared address is not a merge key or a valid cross-account association.
- **Independent enforcement and race:** API/owner checks and database path independently bind trusted context; reset pooled context and do not trust client-set tenant variables.
- **Synthetic probe — unexecuted:** V18-01: revoke sponsored relationship and retry protected sponsored read; personal account remains separate and unchanged.
- **Remaining decision or implementation gate:** Session, context representation, direct privileged-path controls and safe response design.

## P23-02 — Address association and proof

**Record source:** [[academy-record-integrity-specifications-batch-v0.1#D22-02 — Address association and proof|D22-02]]. **Controlled authority:** [[academy-authorization-architecture-v1.6|Authorisation v1.6]]; later decisions prevail.

- **Conditional read scope:** The account holder sees permitted own address state; approved identity/support actors see only necessary scoped evidence.
- **Conditional mutation authority:** Auth handles addition, verification, switch and release under the approved A-first/B-own-proof and B2B organisation approval rules.
- **Required current inputs:** Check current account/session, existing associations, proof flow, organisation approval when required, address ownership and exact intended operation.
- **Not a grant / explicit boundary:** Delivery is not proof; address association cannot exist on another account, and errors cannot reveal whether another account holds the address.
- **Independent enforcement and race:** Enforce association uniqueness, capacity and active-switch rules under concurrency; protect proof and address independently from broad operational logs.
- **Synthetic probe — unexecuted:** V18-02: A’s proof and B’s notification cannot verify B; failed cross-account claim reveals no other account details.
- **Remaining decision or implementation gate:** Canonicalisation, pending reservation, proof expiry, timing and recovery implementation.

## P23-03 — Role assignment and template

**Record source:** [[academy-record-integrity-specifications-batch-v0.1#D22-03 — Role assignment and approved template|D22-03]]. **Controlled authority:** [[academy-authorization-architecture-v1.6|Authorisation v1.6]]; later decisions prevail.

- **Conditional read scope:** Subject may see permitted own assignments; authorised administrator/auditor sees only approved scoped assignment information.
- **Conditional mutation authority:** Only an authorised human assigner may apply or revoke an approved template in their current delegation and scope.
- **Required current inputs:** Resolve actor, target, actual human authority, exact approved template/version, delegation, requested scope, current assignment state and required audit.
- **Not a grant / explicit boundary:** Persona recommendation alone is not a grant; reporting does not inherit a manager’s private data or permissions; revocation stops later use.
- **Independent enforcement and race:** Guard state at commit, preserve assigner/reason and verify independent policy at API/database and delayed worker boundaries.
- **Synthetic probe — unexecuted:** Revoked administrator retries a role assignment and requests a prior sensitive outcome: neither action is automatically permitted.
- **Remaining decision or implementation gate:** Delegation, overlapping assignments, strong authentication and role review.

## P23-04 — Organisation and relationship

**Record source:** [[academy-record-integrity-specifications-batch-v0.1#D22-04 — Organisation and relationship|D22-04]]. **Controlled authority:** [[academy-authorization-architecture-v1.6|Authorisation v1.6]]; later decisions prevail.

- **Conditional read scope:** Organisation Owner/Admin may see permitted own-organisation profile; Coordinator needs relevant delegation; learner and staff access follows separate applicable roles.
- **Conditional mutation authority:** Authorised organisation/domain actors change scoped relationships and verification state under controlled review and delegation.
- **Required current inputs:** Derive organisation from trusted current relationship and operation purpose; restrict coordinator to delegated cohort/scope and verify current organisation state where required.
- **Not a grant / explicit boundary:** No organisation role grants B2C, another organisation’s data, platform authority or Quintuple faculty/assessor appointment.
- **Independent enforcement and race:** Check owner module and data access path separately; evidence of organisation verification is protected and old approval is not current authority.
- **Synthetic probe — unexecuted:** A coordinator delegated cohort A requests cohort B and another organisation’s records: no disclosure through that delegation.
- **Remaining decision or implementation gate:** Exact relationship model, permitted profile fields and verification exception workflow.

## P23-05 — Seat pool and capacity

**Record source:** [[academy-record-integrity-specifications-batch-v0.1#D22-05 — Seat pool and capacity|D22-05]]. **Controlled authority:** [[academy-authorization-architecture-v1.6|Authorisation v1.6]]; later decisions prevail.

- **Conditional read scope:** Owner/Admin or specifically delegated Coordinator may inspect only permitted seat availability for the current organisation and relevant offer scope.
- **Conditional mutation authority:** Organisations mutates capacity only on authorised commercial facts and reserves capacity through an eligible issuance operation.
- **Required current inputs:** Check organisation verification, approved payment/offer scope, actor delegation, pool revision and permitted action; derive capacity rather than accepting client totals.
- **Not a grant / explicit boundary:** A seat does not grant unrestricted access to learner data, and availability is not a reservation or invitation.
- **Independent enforcement and race:** Use guarded capacity update for concurrent writers and restrict direct pool writes to the owner; do not rely on UI filtering.
- **Synthetic probe — unexecuted:** Two valid issuers contend for a single seat: no more than one reservation commits, regardless of caller privileges.
- **Remaining decision or implementation gate:** Capacity adjustments, delegated scope, concurrency mechanism and owner permissions.

## P23-06 — Seat claim and entitlement links

**Record source:** [[academy-record-integrity-specifications-batch-v0.1#D22-06 — Seat claim and entitlement links|D22-06]]. **Controlled authority:** [[academy-authorization-architecture-v1.6|Authorisation v1.6]]; later decisions prevail.

- **Conditional read scope:** Organisation actors can view approved seat/enrolment status in their scope; a learner sees only their own permitted status.
- **Conditional mutation authority:** Organisations changes claim state only through authorised issue, acceptance, cancellation, expiry or applicable last-entitlement release.
- **Required current inputs:** Match exact pool, invitation, account and programme scope; check current transition and any surviving entitlement before allocation or release.
- **Not a grant / explicit boundary:** A seat claim is not a grant to private learner assessments, another account, or all programme content.
- **Independent enforcement and race:** Independently guard claim and entitlement updates; stale expiry worker must recheck current claim and authority.
- **Synthetic probe — unexecuted:** Remove AG from a seat with a remaining valid FDE entitlement: no unrelated seat release or FDE removal.
- **Remaining decision or implementation gate:** Release semantics, cross-domain consistency, reporting fields and reconciliation.

## P23-07 — Invitation and transition

**Record source:** [[academy-record-integrity-specifications-batch-v0.1#D22-07 — Invitation and terminal transition|D22-07]]. **Controlled authority:** [[academy-authorization-architecture-v1.6|Authorisation v1.6]]; later decisions prevail.

- **Conditional read scope:** Intended recipient may access the permitted invitation flow; authorised organisation actors may view scoped invitation state.
- **Conditional mutation authority:** Organisations issues, accepts, cancels or expires only under the applicable actor, time and seat rules.
- **Required current inputs:** Issue requires verified organisation, applicable payment and available seat; accept requires correct recipient/account and trusted time strictly before issue/queue plus 168 elapsed hours.
- **Not a grant / explicit boundary:** Delivery failure, provider acceptance or possession of a reference does not itself prove acceptance or reset validity.
- **Independent enforcement and race:** Enforce actor at API and domain; atomic/conditional claim transition must arbitrate accept/cancel/expire. Hide protected recipient details from unauthorised callers.
- **Synthetic probe — unexecuted:** At exact 168 hours a pending invitation cannot be accepted; delayed expiry cannot free a previously accepted seat.
- **Remaining decision or implementation gate:** Recipient proof, reissue, trusted clock/precision and transactional controls.

## P23-08 — Order and payment attempt

**Record source:** [[academy-record-integrity-specifications-batch-v0.1#D22-08 — Order and payment attempt|D22-08]]. **Controlled authority:** [[academy-authorization-architecture-v1.6|Authorisation v1.6]]; later decisions prevail.

- **Conditional read scope:** Buyer or properly authorised organisation/finance actor may inspect only permitted order and attempt state.
- **Conditional mutation authority:** Payments initiates and reconciles attempts under independently approved offer, provider and authorised purpose.
- **Required current inputs:** Bind actor, buyer/organisation, offer, order, merchant and current scope; use trusted server-derived price and provider state.
- **Not a grant / explicit boundary:** Client-supplied price, browser success and possession of an order ID do not prove purchase or authorise another account’s data.
- **Independent enforcement and race:** The provider boundary is independent; never expose raw card data, credentials or unrestricted provider payload through logs or sponsor views.
- **Synthetic probe — unexecuted:** A caller changes the client price or references another organisation’s order: no unauthorised charge or disclosure.
- **Remaining decision or implementation gate:** Offer catalogue, provider, exact authorised finance roles and data retention.

## P23-09 — Payment observation and verified fact

**Record source:** [[academy-record-integrity-specifications-batch-v0.1#D22-09 — Payment observation and verified fact|D22-09]]. **Controlled authority:** [[academy-authorization-architecture-v1.6|Authorisation v1.6]]; later decisions prevail.

- **Conditional read scope:** Only Payments and separately authorised finance/reconciliation actors may read the necessary protected verification evidence; consumers receive minimum scoped facts.
- **Conditional mutation authority:** Payments records observations and verified facts after applicable provider authenticity, order, amount and currency checks.
- **Required current inputs:** Resolve actual provider/merchant/event identity and current source state; verify the requesting consumer is authorised for that payment/fulfilment purpose.
- **Not a grant / explicit boundary:** A public callback, client claim or duplicate event is not an unconditional verified payment; fulfilment is independent.
- **Independent enforcement and race:** Protect event authentication and payload at provider intake; consumer checks current verified source and does not gain raw financial evidence from a reference.
- **Synthetic probe — unexecuted:** Forged callback or duplicate valid callback cannot create a verified payment twice or release private payment payloads.
- **Remaining decision or implementation gate:** Provider signatures, event uniqueness scope, finance review and protected evidence.

## P23-10 — Entitlement and activation

**Record source:** [[academy-record-integrity-specifications-batch-v0.1#D22-10 — Entitlement and activation link|D22-10]]. **Controlled authority:** [[academy-authorization-architecture-v1.6|Authorisation v1.6]]; later decisions prevail.

- **Conditional read scope:** Learner may inspect permitted own access state; scoped organisation users may see approved sponsored status; service consumers see the minimum relevant entitlement.
- **Conditional mutation authority:** Only the owning Entitlements operation activates or restricts an entitlement after validating current source evidence and applicable rules.
- **Required current inputs:** Resolve current account, programme/version, relationship, verified paid or approved complimentary source, scope, restriction and target action.
- **Not a grant / explicit boundary:** A verified payment does not itself bypass eligibility; a sponsor role or API response is not a learner entitlement.
- **Independent enforcement and race:** Enforce independently at consuming data, file and service paths and at commit; local activation and remote payment remain separate.
- **Synthetic probe — unexecuted:** Payment verified but activation unavailable: caller sees truthful pending access, not a new payment demand or fabricated grant.
- **Remaining decision or implementation gate:** Offer mapping, scoped ownership, policy mechanism and reconciliation authority.

## P23-11 — Original programme start

**Record source:** [[academy-record-integrity-specifications-batch-v0.1#D22-11 — Original programme start|D22-11]]. **Controlled authority:** [[academy-authorization-architecture-v1.6|Authorisation v1.6]]; later decisions prevail.

- **Conditional read scope:** Learner and approved scoped support/reporting actors see only permitted programme clock facts for their own authorised purpose.
- **Conditional mutation authority:** Entitlements records original start only from its applicable evidenced purchase, acceptance or deliberate eligible initiation; corrections require separate authority.
- **Required current inputs:** Check exact account, programme/pathway, source fact, eligibility, trusted time and D-603 Asia/Kolkata anniversary rule before recording or using expiry.
- **Not a grant / explicit boundary:** An invitation, preview, completion alone, migration time or duplicate event does not start or restart FDE/FQP. Unresolved source time is not a grant.
- **Independent enforcement and race:** At access evaluate current entitlement and trusted decision time independently; retain attributable correction and fail affected check safely if required evidence is unavailable.
- **Synthetic probe — unexecuted:** A learner eligible for FDE views a preview but has not initiated it: no FDE start is created.
- **Remaining decision or implementation gate:** Clock precision, correction authority, complimentary FQP policy and permitted views.

## P23-12 — Removal decision and progress basis

**Record source:** [[academy-record-integrity-specifications-batch-v0.1#D22-12 — Removal decision and progress basis|D22-12]]. **Controlled authority:** [[academy-authorization-architecture-v1.6|Authorisation v1.6]]; later decisions prevail.

- **Conditional read scope:** Organisation Owner/Admin and individually authorised platform/support actors see only permitted sponsored removal and approved progress fields; learners access permitted own facts.
- **Conditional mutation authority:** An authorised scoped removal is recorded by Organisations/Entitlements; Learning supplies independently governed progress evidence.
- **Required current inputs:** Check current actor authority, learner, programme, actual formal removal, verified paid-unit basis and applicable source/cutoff before determination.
- **Not a grant / explicit boundary:** Coordinator cannot remove merely by title; suspension is not removal. Sponsor status reports do not grant raw assessment evidence or unrelated programme control.
- **Independent enforcement and race:** Conditional removal and source-version checks protect races; audit the authorised transition and keep raw evidence separately restricted.
- **Synthetic probe — unexecuted:** A Coordinator attempts formal removal and Owner attempts to view private assessment answers: neither permission follows from that role alone.
- **Remaining decision or implementation gate:** Progress cutoff, authority for correction, grounds and allowed report fields.

## P23-13 — Credit origin and fraction

**Record source:** [[academy-record-integrity-specifications-batch-v0.1#D22-13 — Credit origin and fraction|D22-13]]. **Controlled authority:** [[academy-authorization-architecture-v1.6|Authorisation v1.6]]; later decisions prevail.

- **Conditional read scope:** Authorised organisation/learner views receive only permitted credit status in the correct programme and account context.
- **Conditional mutation authority:** Entitlements creates or corrects a credit only from an authorised determination and known origin, subject to approved expiry and applicable terms.
- **Required current inputs:** Check formal removal, programme, paid sponsorship where D-604 applies, completed paid-unit evidence, origin, each expiry and original FQP pathway.
- **Not a grant / explicit boundary:** D-604 does not automatically cover direct purchases, complimentary FQP or suspension; unresolved credit calculation is not redeemed, and credit is not a cash refund.
- **Independent enforcement and race:** Protect origin and per-fraction state from cross-organisation access; do not use null/unknown expiry as indefinitely valid.
- **Synthetic probe — unexecuted:** Paid sponsored FQP pre-start exception has same FQP/original pathway; direct purchase does not automatically qualify for that exception.
- **Remaining decision or implementation gate:** D-604 calendar calculation, offers, valuation, expiry calculation and correction.

## P23-14 — Redemption and contributors

**Record source:** [[academy-record-integrity-specifications-batch-v0.1#D22-14 — Redemption and contributors|D22-14]]. **Controlled authority:** [[academy-authorization-architecture-v1.6|Authorisation v1.6]]; later decisions prevail.

- **Conditional read scope:** An actor with applicable organisation/commercial authority can inspect permitted availability only within that scope.
- **Conditional mutation authority:** Entitlements commits an authorised redemption after checking all contributor facts and approved settlement conditions.
- **Required current inputs:** At commit recheck actor, same programme and FQP pathway, each fraction’s unconsumed state and validity strictly before its own expiry.
- **Not a grant / explicit boundary:** A reservation or pre-expiry request is not a commit; one expired half cannot be consumed with a valid later half.
- **Independent enforcement and race:** Guard all contributor claims atomically or with an equivalent proven mechanism; independently protect Payments and reconcile unknown effects.
- **Synthetic probe — unexecuted:** Two concurrent redemptions contend for one half: at most one consumes it, and an unused later half survives earlier expiry.
- **Remaining decision or implementation gate:** Reservation, valuation, payment coupling, transaction isolation and scope.

## P23-15 — Curriculum version and review

**Record source:** [[academy-record-integrity-specifications-batch-v0.1#D22-15 — Curriculum version and review|D22-15]]. **Controlled authority:** [[academy-authorization-architecture-v1.6|Authorisation v1.6]]; later decisions prevail.

- **Conditional read scope:** Learners read only published material within current entitlement or approved preview; assigned faculty and content reviewers get independently approved relevant scope.
- **Conditional mutation authority:** Curriculum’s authorised publisher/reviewer changes exact content version and publication state under current rights and source approval.
- **Required current inputs:** Resolve approved version, intended audience, authorised publisher, classification, current publication/withdrawal and independently permitted asset access.
- **Not a grant / explicit boundary:** Review of V1 does not approve V2; source ID or index hit does not grant entitlement or rights to publish.
- **Independent enforcement and race:** Check ownership at database and file/retrieval boundaries; stale cache or event cannot make withdrawn source newly accessible.
- **Synthetic probe — unexecuted:** Withdrawn lesson remains in an index: a new request does not return it on index membership alone.
- **Remaining decision or implementation gate:** Source rights, publication authority, version transitions and cache invalidation.

## P23-16 — Learning activity and snapshot

**Record source:** [[academy-record-integrity-specifications-batch-v0.1#D22-16 — Learning activity and snapshot|D22-16]]. **Controlled authority:** [[academy-authorization-architecture-v1.6|Authorisation v1.6]]; later decisions prevail.

- **Conditional read scope:** A learner accesses permitted own progress; Owner/Admin may see approved sponsored programme reporting fields; Coordinator or faculty requires delegated/assigned scope.
- **Conditional mutation authority:** Learning writes attributable qualifying activity and corrections through authorised domain operations.
- **Required current inputs:** Resolve account, programme/version, unit evidence, current relationship and reporting purpose; evaluate approved fields rather than granting access to source evidence.
- **Not a grant / explicit boundary:** Progress does not establish formal assessment pass; an organisation cannot access another organisation or B2C progress through sponsor role.
- **Independent enforcement and race:** Data access and reporting projection must independently apply scope; duplicate write is idempotently handled and corrections retain provenance.
- **Synthetic probe — unexecuted:** Sponsor requests B2C progress or raw assessment details through a progress report: neither is returned by the sponsor grant.
- **Remaining decision or implementation gate:** Qualifying events, approved report fields, correction authority and group suppression.

## P23-17 — Protected file reference

**Record source:** [[academy-record-integrity-specifications-batch-v0.1#D22-17 — Protected file reference|D22-17]]. **Controlled authority:** [[academy-authorization-architecture-v1.6|Authorisation v1.6]]; later decisions prevail.

- **Conditional read scope:** Assigned independent reviewer or other actor with explicit current domain and file authority may read the exact permitted object/version; learner owns only permitted own evidence.
- **Conditional mutation authority:** The owning domain authorises staging and final linkage; file service enforces its own scoped writes, reads and dispositions.
- **Required current inputs:** Verify actor, relationship/assignment, exact source, version, purpose, classification, lifecycle, restrictions and applicable consent at protected use.
- **Not a grant / explicit boundary:** An object key, uploaded file, API permission or unexpired bearer URL is not by itself a fresh grant; a signed URL may remain usable until expiry.
- **Independent enforcement and race:** If immediate revocation is required, do not issue a capability that cannot meet it; use a rechecking mechanism or other proven control. Trace and scan policies remain independently required when applicable.
- **Synthetic probe — unexecuted:** Reviewer assignment is revoked while a download waits: a new read cannot proceed via stale assignment or unbounded object access.
- **Remaining decision or implementation gate:** Signed-link choice and revocation, scanning, object policy and retention.

## P23-18 — Assessment submission and version

**Record source:** [[academy-record-integrity-specifications-batch-v0.1#D22-18 — Assessment submission and version|D22-18]]. **Controlled authority:** [[academy-authorization-architecture-v1.6|Authorisation v1.6]]; later decisions prevail.

- **Conditional read scope:** Learner sees own permitted submission; assigned independent assessor may access exact assigned evidence. Sponsor may see only approved status and final outcome.
- **Conditional mutation authority:** Assessment records final submission and correction only through applicable learner/human workflow and evidence checks.
- **Required current inputs:** Bind current actor, exact learner/account, programme/attempt, evidence version, assignment, purpose and protected file authority.
- **Not a grant / explicit boundary:** Uploading a file is not submission; organisation funding is not permission to read raw answers or private tutor conversations.
- **Independent enforcement and race:** API, Assessment, file and database checks are independent; stale references cannot confer authority and unverified commit stays unknown.
- **Synthetic probe — unexecuted:** Sponsor asks for a project ZIP when entitled only to assessment status: raw evidence is not disclosed.
- **Remaining decision or implementation gate:** Submission/correction rules, exact reviewer rights and protected storage.

## P23-19 — Human reviewer assignment

**Record source:** [[academy-record-integrity-specifications-batch-v0.1#D22-19 — Human reviewer assignment|D22-19]]. **Controlled authority:** [[academy-authorization-architecture-v1.6|Authorisation v1.6]]; later decisions prevail.

- **Conditional read scope:** Approved assignment participants and authorised operational actors can inspect only the specific assignment and required minimal context.
- **Conditional mutation authority:** An authorised Quintuple actor assigns or revokes an eligible human reviewer to specific work under current policy.
- **Required current inputs:** Check approved reviewer eligibility, independence, non-self-assessment, exact submission, assignment state and source version.
- **Not a grant / explicit boundary:** Faculty is not automatically assessor; an organisation sponsor cannot appoint or assign Quintuple faculty/assessors for AG/FDE.
- **Independent enforcement and race:** Assignment is checked anew at data/file handoff; a queue message or an assessor role alone is insufficient to expose evidence.
- **Synthetic probe — unexecuted:** Faculty without separate assessor grant/assignment requests a submission: no reviewer evidence is disclosed.
- **Remaining decision or implementation gate:** Appointment authority, eligibility evidence, reassignment and privacy controls.

## P23-20 — Human assessment decision

**Record source:** [[academy-record-integrity-specifications-batch-v0.1#D22-20 — Human assessment decision|D22-20]]. **Controlled authority:** [[academy-authorization-architecture-v1.6|Authorisation v1.6]]; later decisions prevail.

- **Conditional read scope:** Assigned human reviewer and other permitted actors view only authorised decision and evidence; learners see permitted own outcome, sponsor sees approved final status only.
- **Conditional mutation authority:** An assigned independent authorised human records the formal assessment outcome; controlled corrections retain original decision evidence.
- **Required current inputs:** Check current reviewer assignment, independence, applicable standard/version, matching evidence and required trace at decision time.
- **Not a grant / explicit boundary:** AI recommendation and a test run are not a human pass; FDE human considers ZIP and recorded Professional Review together with relevant actual run/test evidence.
- **Independent enforcement and race:** Enforce at Assessment and protected data boundaries; prevent stale or self-assessment assignments and do not expose detailed rationale without independent authority.
- **Synthetic probe — unexecuted:** A persona suggests pass or an assessor attempts own submission: no formal human outcome is recorded.
- **Remaining decision or implementation gate:** Outcome corrections/appeals, staffing and exact disclosure policy.

## P23-21 — Completion evaluation and credential

**Record source:** [[academy-record-integrity-specifications-batch-v0.1#D22-21 — Completion evaluation and credential|D22-21]]. **Controlled authority:** [[academy-authorization-architecture-v1.6|Authorisation v1.6]]; later decisions prevail.

- **Conditional read scope:** Learner may access own earned certificate; organisation actors may see approved sponsored completion status, while other credential verification is independently scoped.
- **Conditional mutation authority:** Authorised Qualification/Assessment workflow records completion and issues credentials after applicable verified human outcomes and programme requirements.
- **Required current inputs:** Resolve source completion, current authorised issuer, credential identity and recipient proof; certificate delivery and verification use separate checks.
- **Not a grant / explicit boundary:** FQP qualification alone does not assign a role; pending AG certificate alone does not block otherwise eligible FDE after verified full AG completion.
- **Independent enforcement and race:** Distinct data and file boundaries protect the credential and private underlying review. Duplicate issue or delivery timeout cannot create a second issuance.
- **Synthetic probe — unexecuted:** Former sponsored learner presents independently verified credential access: no continuing access to organisation learning records follows.
- **Remaining decision or implementation gate:** Recipient recovery, public verification fields, issuance and correction authority.

## P23-22 — Persona denial and Founder review

**Record source:** [[academy-record-integrity-specifications-batch-v0.1#D22-22 — Persona denial and Founder review|D22-22]]. **Controlled authority:** [[academy-authorization-architecture-v1.6|Authorisation v1.6]]; later decisions prevail.

- **Conditional read scope:** Nex and authorised Founder review actors may inspect the minimum protected denial evidence needed for the specific review; other actors need separate authority.
- **Conditional mutation authority:** Persona/Governance records each actual denial, Nex routes and only Founder records the request-specific review decision under the controlled process.
- **Required current inputs:** Check actual denial versus missing context/technical unavailable, original request identity, review actor and any subsequent independent permission/consent checks.
- **Not a grant / explicit boundary:** Grouping related retries does not remove individual obligations; Founder decision does not itself execute a task or override privacy; Super Admin is not Founder for this review.
- **Independent enforcement and race:** Keep protected denial event and each route/decision trace separately durable; prevent queue acceptance from being reported as review completion.
- **Synthetic probe — unexecuted:** Three related and one unrelated denials stay four obligations; withdrawal preserves review and a non-Founder cannot substitute for the Founder.
- **Remaining decision or implementation gate:** Grouping, route reliability, staffing, restricted evidence and retention.

## P23-23 — Privacy disposition and holds

**Record source:** [[academy-record-integrity-specifications-batch-v0.1#D22-23 — Privacy disposition and holds|D22-23]]. **Controlled authority:** [[academy-authorization-architecture-v1.6|Authorisation v1.6]]; later decisions prevail.

- **Conditional read scope:** Only authorised privacy/data owner actors may inspect scoped case, identity/representation evidence, decision and permitted destination status.
- **Conditional mutation authority:** Record-specific actions occur only after current authorised decision, applicable legal review and hold checks, with each data owner/processor enforcing its own boundary.
- **Required current inputs:** Verify request scope, independently authenticated or verified representation, current legal basis and hold, exact record version, destination, current permission and trace.
- **Not a grant / explicit boundary:** A request is not blanket deletion authority, and missing acknowledgement does not establish deletion. Personalisation withdrawal does not erase separately governed records automatically.
- **Independent enforcement and race:** Gate each physical action by owner and hold, track primary, derivative, processor and backup separately, and escalate statutory obligations rather than inventing deadlines.
- **Synthetic probe — unexecuted:** Source removed while processor response is unknown: case cannot claim complete external deletion or expose a different account’s case.
- **Remaining decision or implementation gate:** Legal basis, deadlines, representation, holds, processor obligations and staffing.

## P23-24 — Domain work intent and receipt

**Record source:** [[academy-record-integrity-specifications-batch-v0.1#D22-24 — Domain work intent and receipt|D22-24]]. **Controlled authority:** [[academy-authorization-architecture-v1.6|Authorisation v1.6]]; later decisions prevail.

- **Conditional read scope:** Only authorised producer, consumer, worker and operational actors may access minimal work/event references for their independent purpose.
- **Conditional mutation authority:** Producing domain commits an eligible fact and recoverable intent; consumer owns its receipt and local effect; workers operate under separately scoped identity.
- **Required current inputs:** Authenticate producer, validate event type/version/scope, current source, actor relationship and applicable consent/entitlement before each protected effect.
- **Not a grant / explicit boundary:** An outbox entry, queue lease, event payload or service credential is not user authority; dead-letter or queue acceptance is not business completion.
- **Independent enforcement and race:** Protect direct database, worker, transport and downstream tool boundaries independently; duplicates cannot double-apply and stale grants cannot supersede newer revocations.
- **Synthetic probe — unexecuted:** A queued job carries an old grant after revocation: it cannot disclose protected material using the stale event alone.
- **Remaining decision or implementation gate:** Worker identity, broker, fencing, event retention and emergency operational access.

## P23-25 — Operation idempotency and reconciliation

**Record source:** [[academy-record-integrity-specifications-batch-v0.1#D22-25 — Operation idempotency and reconciliation|D22-25]]. **Controlled authority:** [[academy-authorization-architecture-v1.6|Authorisation v1.6]]; later decisions prevail.

- **Conditional read scope:** An actor may retrieve only the prior result they are currently authorised to view; authorised reconciliation staff see minimum scoped case evidence.
- **Conditional mutation authority:** Owning domain writes operation identity/fingerprint and outcome; authorised operator reconciles uncertain source/provider facts within their scope.
- **Required current inputs:** Bind actor, operation, account/organisation scope and canonical intent; recheck current permission on every result lookup and before remediation.
- **Not a grant / explicit boundary:** Correlation is not a grant or proof of no external side effect; a changed intent under the same key is a conflict, not a different authorised request.
- **Independent enforcement and race:** Atomic/conditional local dedupe must not be confused with external exactly-once. Do not expose raw keys or sensitive payloads in generic logs.
- **Synthetic probe — unexecuted:** Role revoked after committed request: result lookup does not bypass current permission; payment timeout is reconciled before repeat charge.
- **Remaining decision or implementation gate:** Key scope and retention, fingerprint, operator authority, provider guarantees and safe errors.

## Scope and sequencing

The 25 examples are not exhaustive permissions, approved role changes, implemented policies or a project-completion percentage. D-603 programme-year expiry, the invitation 168-hour elapsed rule, the D-604 specified pre-start credit exception and D-605 committed-redemption validity apply at their stated scopes. Independent human assessment, mandatory legal/privacy safeguards, request-specific persona-denial review and Founder-approved restart remain. Finish non-frontend design and stable technology/version review before detailed infrastructure; complete Tech PMO and obtain explicit Founder approval before development in a separate chat. Frontend/onboarding and release are separately decided.
