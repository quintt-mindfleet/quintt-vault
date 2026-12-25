---
title: "Academy — Level 4 relationship and integrity design bulk batch"
version: "1.0"
status: locked
supersedes: "[[academy-level4-relationship-and-integrity-design-bulk]]"
---

# Level 4 bulk batch A: relationship and integrity design


> **Founder-approved working design (D-538), at stated scope.** Proposed structures and operations remain candidates; scenarios are unexecuted, earlier business options remain unselected, and no implementation, test or release is authorised.

## Scope and design status

This draft develops the relationship gaps in the [[academy-level4-data-fields-lifecycle-bulk-batch|43-candidate data extraction]], [[academy-level4-priority-relationships-access-transactions-batch|priority relationship design]] and [[academy-level4-operation-contract-record-trace-bulk|29-operation trace]] (D-537). Existing locked proposals are authoritative only at their stated scope. This is a **conceptual relational design**, not executable SQL, a final table count, new grant or authority to develop. Proposed new relations/names and cardinalities are for review, not adopted source facts. Onboarding remains deferred; legal retention, expert review, operations and release remain open.

`1 → N` means one logical parent may relate to multiple children under the applicable scope. It does **not** imply database cascade, public access, complete referential integrity or that all fields are required at all lifecycle states. The 39 domain and four supporting candidates are existing proposed records; new binding concepts below are additional **unapproved design candidates**, not counted as existing tables.

## 1. Account, organisation and authority

| Relationship | Conceptual cardinality and required fact | Integrity / unresolved decision |
|---|---|---|
| Organisation → sponsored account | Organisation 1 → N sponsored `account`; a direct account has no organisation. | Sponsored account must relate to the applicable organisation, while each direct/sponsored account is independently authorised; no automatic account merge. Organisation membership is not a grant. IA-01/03. |
| Actor ↔ account | One actor can independently hold different authorised account contexts; an account may involve multiple separately authorised actors as applicable. Candidate actor/account binding has **no approved table or cardinality**. | Authenticate actual actor and relationship for each action. Do not introduce global person identity as permission, share histories, or assume credentials uniquely establish an account. |
| Account → address association → proof | Account 1 → up to two associated addresses, at most one active; proof relates to the appropriate account/phase/address where applicable. | Associated address is unique among unreleased associations under current source; active A proof precedes first new B proof. Pending unverified reservation, canonicalisation, proof security and cross-state constraints remain open. IA-04/05. |
| Organisation → verification decisions | One organisation can have a verification request/review history; each decision has independently authorised human and evidence. | Existing `organisation.verification_id` plus `org_verification.organisation_id` may form a creation/reference cycle. **Candidate:** keep an attributable decision history and a current-decision reference or derive current state; select representation only after integrity/concurrency review. Verification is not individual authority. |
| Actor → role assignment → account/organisation/scope | An actor may hold multiple independently scoped role assignments; current applicability is checked per action. | Grant, revoke, transfer and appointment have specific source cells and conditions. A role assignment alone does not prove entitlement; stale assignments, overlapping scopes and unavailable-owner recovery remain open. |

## 2. Programme, entitlement and learning

| Relationship | Proposed conceptual binding | Integrity / unresolved decision |
|---|---|---|
| Programme identity → version | One logical programme identity can have many `programme_version` values. Existing proposal uses `programme_ref text`; candidate stable programme identity is not an approved table. | AG/FDE are distinct programmes. Version source and approval must be traceable; publication does not itself grant access. Determine stable identifier and lifecycle before selecting key/constraint. |
| Account + programme → entitlement | A `programme_entitlement` references account and proposed `programme_id`; for sponsored access, applicable seat relation is also required. | Existing `programme_id` is not automatically `programme_version.id`. Separate verified payment, entitlement activation, actual start, prerequisites and expiry. Distinct programme terms start on their own actual start. |
| Account + programme → enrolled version | **New unapproved candidate:** scoped enrolment/version binding referencing actual account, logical programme and approved version, with effective dates/status, source/approval evidence and reason as needed. | Preserve enrolled version unless approved transition/necessary correction with record/notice. Define when binding occurs, whether preview has one, multiplicity and coexistence before designing fields; no onboarding state is selected. |
| Programme version → lesson revision → script → audio | `programme_version` 1 → N `lesson_version`; lesson → scripts; script → audio revisions; independent approved file/object reference. | Preserve approved English source and script lineage; audio QC/approval/upload are separate facts. One current published sequence position is a candidate invariant, not a selected query/index. Protected objects require separate access. |
| Account + lesson version → activity progress | Progress belongs to actual account, lesson version and activity; multiple activity facts may relate to one account/version. | Same-account/version free progress remains after purchase. Controlled correction preserves applicable evidence and does not silently create formal pass or copy across accounts. Version migration and credit recalculation rules remain open. |

## 3. Seat, payment and formal credit

| Relationship | Proposed conceptual binding | Integrity / unresolved decision |
|---|---|---|
| Organisation → invitation → programme selections | Organisation 1 → N invitations; invitation 1 → N selected `invitation_programme` entries. | Source permits one invitation to carry AG and FDE; selection is not paid start or study permission. Validate verified organisation, actual delegated actor, payment, address and available seat. |
| Invitation → reservation/seat → account | Candidate relation `seat_allocation` can link invitation and, after acceptance, sponsored account. | At most one live reservation per invitation in source proposal. Cancellation/expiry before acceptance releases once; exact race and seven-day edge unresolved. One seat can hold multiple entitlements; final programme removal ends allocation. |
| Purchase → payment record → payment attempts | `payment_record` relates to a purchase and may have N independently traceable `payment_attempt` events. | An attempt is not verified payment; payment is not activation. Duplicate event handling, provider-reference uniqueness, uncertain external effect and reconciliation are unresolved. No payment data disclosed merely from an entitlement ID. |
| Seat + programme + formal removal → credit | Proposed `credit_event` references organisation/seat/programme, removal, approved weight version and paid progress. | ≤20% full, >20–50% half, >50% none; same-programme halves only. Distinguish suspension, authorised correction, removal, credit effect and accounting. Weights, precision, adjustment, value and expiry remain open. |

## 4. Formal assessment, qualification and evidence

| Relationship | Proposed conceptual binding | Integrity / unresolved decision |
|---|---|---|
| Account + programme version + standard → assessment case | `assessment_case` references account, programme version and source `standard_ref`; case can have N revisioned submissions and human assignments. | Identify applicable AG/FDE standard at assessment, preserve actual evidence/receipt and independently authorise objects. `standard_ref text` is not already an approved standard registry or validated version key. |
| Case → assignment → decision → completion | Each human decision is attributable to an authorised assignment and case, while completion verification is a distinct account/programme fact. | No self-assessment; faculty alone is not assessor. Current `completion_verification` does not explicitly reference case/decision/version: define a traceable authoritative evidence path without assuming an invented foreign key or blocking verified completion solely because certificate is pending. |
| Decision → certificate / challenge | Issuance has its own authorised actor and programme requirements; challenge/correction relates to subject and controlled review. | Certificate may be retained independently after B2B departure, subject to applicable checks. Original evidence, correction/revocation, challenge, file access, issuer and retention rules need final design. |
| Candidate pathway → evidence/demonstration | Candidate/pathway/role/version → qualification evidence and, when applicable, separately authorised supervised learner case. | AG FQP and experienced FDE FQP entry are distinct. Real case, supervisor, scope and safeguards must be valid independently; candidate qualification does not confer appointment or learner formal decision authority. |

## 5. Persona, trace and communication integrity

| Relationship | Proposed conceptual binding | Integrity / unresolved decision |
|---|---|---|
| Actor/persona/charter → task → recipient/tool | Named persona, service and human are distinct; task has purpose and relevant scope; handoff links sender and recipient. | Charter or sender permission does not grant recipient/tool access. No default full conversation transfer. Establish current permission independently and minimise context. |
| Task → trace → denial event → review | Each actual denial needs an individual event and Founder review; related retries may be grouped without losing events. | Unavailable check differs from actual denial. Required trace failure stops affected work; no assumed durable queue. Withdrawal stops underlying work, not review; approval is not automatic execution. |
| Source event → dispatch intent → delivery attempts | Existing shared `dispatch_intent` proposes source event and status; an attempt/delivery relationship is a **new unapproved candidate**, not an existing table. | Current recipient and approved communication purpose checked at send; ordinary email active address, narrow B exceptions only. Intent/provider acceptance is not verified delivery; retries and lawful retention need design. Communications catalogue and contract remain draft. |
| Scope → pause/restart evidence | `safety_pause` records relevant scope, authorised pause and Founder restart approval; affected in-flight work has independently factual status. | Stop stoppable effects, flag completed/unstoppable/uncertain effects; do not infer rollback or automatically replay denied/withdrawn actions. Actual recovery mechanism remains open. |

## 6. Transaction and verification design notes

- Protect same-database invariants with a later reviewed transaction/concurrency design; no database transaction proves email delivery, payment, object upload or tool outcome. Retry key, scope and payload fingerprint remain proposed conventions and are not a substitute for current authority.
- Distinguish state facts and transitions: issue vs delivery, payment vs entitlement, preview vs paid start, progress vs formal assessment, human decision vs verified completion vs certificate, denial vs missing context, pause request vs confirmed in-flight outcome.
- **Unexecuted scenarios:** conflicting address claims; final seat vs duplicate invite; acceptance vs expiry; payment callback replay; enrolled version vs material update; wrong assessment standard or stale assessor; invalid object access; 20/50 credit boundaries and authorised corrections; denial queue outage; withdrawn request after decision; send after active address change.
- Before use obtain qualified security/privacy/financial review, approved reporting fields and communications, source-backed business decisions and human operational capacity; identify exact policies, states, keys, retention/disposal and selected implementations. This batch does not establish Level 4 completion or release readiness.


## Filename consolidation record

This canonical file retains the latest locked revision and its approved in-file version metadata. Earlier working-tree revisions in this topic family were removed after comparison; their prior contents remain available in Git history. Filename consolidation does not change the recorded decision, approval scope, or authority.
