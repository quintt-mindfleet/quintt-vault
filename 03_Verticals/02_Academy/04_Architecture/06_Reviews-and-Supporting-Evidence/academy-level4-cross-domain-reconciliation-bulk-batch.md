---
title: "Academy — Level 4 cross-domain reconciliation bulk batch"
version: "1.1"
status: locked
supersedes: "[[academy-level4-cross-domain-reconciliation-bulk-batch]]"
---

# Level 4 bulk batch: cross-domain reconciliation

> **D-541 clock reconciliation:** this controlled successor applies the Founder-approved timing amendment at stated scope; other source approvals, unresolved choices and independent review gates remain unchanged. [[academy-programme-and-invitation-clock-controlled-amendment-v1.0|D-541]] prevails. No implementation or test is implied.

## Purpose and scope

The predecessor reconciliation was Founder-approved (D-529); this controlled successor applies D-541 and connects the three Founder-approved working extractions: [[academy-level4-foundation-and-first-bulk-design-batch|identity and organisation]], [[academy-level4-entitlement-payment-learning-content-bulk-batch|entitlement, payment, learning and content]], and [[academy-level4-assessment-persona-safety-bulk-batch|assessment, qualification, persona and safety]]. D-527 and D-528 approve those extractions at their stated scope, not their unresolved choices or an executable schema, policy or interface. Onboarding is deferred to the frontend/product-experience discussion.

This is a targeted cross-domain design reconciliation, not a fresh audit of the 184 grouped requirements and not proof of exhaustive atomic coverage, physical-schema completeness, implementation readiness, executed tests or release. The approved sources and later controlled successors prevail if any summary here conflicts. [[academy-developer-design-shared-conventions|Shared conventions]], [[academy-logical-data-lifecycle-specification|data lifecycle]], [[academy-postgresql-enforcement-policy-design|enforcement policy]], [[academy-authorization-architecture|Authorization]] and current programme specifications govern the relevant boundaries.

## 1. Shared structure and trust boundaries

The existing conventions already propose `actor_identity`, `object_reference`, `operation_receipt` and `dispatch_intent` in addition to domain records. These are candidates, not a final table list. Their relationship to an actual human identity, account or external object must be resolved; no reference, UUID, UI element or same-organisation match is proof of permission.

| Shared concept | Existing extraction and necessary connection | Unresolved design / safety boundary |
|---|---|---|
| Actor and account | Human, persona and service actors are distinct; direct and sponsored accounts remain separate. Current actor, task, account, organisation and assignment must be established as applicable. | Define identity-provider mapping, current context, actor-to-account/role relations and revocation; pooled connections, jobs and privileged roles cannot reuse forged/stale context. A model is not a credential. |
| Organisation and scope | Sponsored account/seat/entitlement relates to one applicable organisation; organisation roles operate only in separately authorised scope. | B2C scope has no organisation; don't force an organisation tenant for all users or infer access to a person's other accounts. Role and programme entitlement are separate. |
| Programme, version and standard | Proposed `programme_entitlement` references a programme; `lesson_version`, `assessment_case` and certificate involve programme/version or standard references. | Resolve actual programme identity ↔ approved version ↔ enrolled version ↔ applicable assessment standard mapping. Do not silently infer foreign keys, move enrolled learners to a new version, or substitute one programme's standard. |
| Evidence and assets | Proposed `object_reference` can represent a lesson audio object, learner submission or restricted assessment evidence under the applicable scope/version. | Independently authorise file/object access and category, purpose, data location and approved status. A reference or planned asset path is neither permission nor proof an object was uploaded. |
| Results, receipts and external effects | Proposed `operation_receipt` supports scoped retry identity and factual outcomes; `dispatch_intent` can represent an intended external delivery. | Correlation is not permission or idempotency. A queued intent is not delivered email, confirmed payment, completed tool action or durable recovery. Scope, retention, transport and implementation remain open. |
| Trace and decisions | Record minimum authorised actor, action, purpose, relevant scope and factual outcome; individual actual persona denials go to Founder via Nex/Masterpod. | No default transcripts, self-edit by personas or assumed perpetual retention. Authorised traceable correction and lawful disposal are separate; human decisions and action execution are distinct facts. |

## 2. Cross-domain joins, conditions and handoffs

This table traces selected candidate relationships and handoffs, not a complete SQL ERD or a new grant. Conditions must be applied at each affected action, including independently authorised file, tool and communication boundaries.

| Handoff | Source → target facts / candidate records | Independent conditions and unresolved connection |
|---|---|---|
| R01 Account and address → invitation | `account` / `address_association`; `invitation` → `seat_allocation`. | Address association and duplicate invitation checks are separate from seat availability and authorised invitation. Pending never-verified reservation/normalisation and exact race behaviour remain open. |
| R02 Verified organisation → invitation | `organisation` / `org_verification` → `invitation` / reservation; selected `invitation_programme` rows. | Verify organisation, current inviter authority/delegation, applicable payment, address and seat. One learner seat may carry multiple programme entitlements; invitation sent is not proof delivered. |
| R03 Payment → entitlement | `payment_record` / `payment_attempt` → applicable `programme_entitlement`; optional organisation/seat relation. | Trusted payment fact and separately authorised activation are distinct. An uncertain or duplicate external event requires reconciliation; request repetition cannot create duplicate financial or access effects. Current L3AH-05 action cells govern activation. |
| R04 Invitation → sponsored learner | `invitation` and reservation → eligible sponsored `account` / `seat_allocation` / entitlement. | Learner accepts own valid invitation; sponsored AG validity starts at acceptance while eligibility and activation/access checks remain independent; FDE bundle validity starts when the learner starts FDE. Do not merge the personal account or its history. The acceptance/expiry race needs one consistent outcome. |
| R05 Entitlement → study | `programme_entitlement` + `programme_version` + `lesson_version` → `lesson.access`; `learning_progress` remains account/version/activity-scoped. | Verify email, current entitlement, actual lesson, delivery type and programme prerequisites; free preview follows its separate rules. Direct AG validity starts at purchase; purchase alone does not qualify later FDE study. |
| R06 AG completion → FDE study and AG FQP | `assessment_decision` + authorised `completion_verification` → prerequisite check for later FDE learner study and AG FQP study. | Verify full AG requirements and applicable entitlements. A pending certificate alone is not a blocker once completion is verified; purchase, external certificate or progress alone is not verified completion. See [[academy-payment-entitlement-reconciliation-lifecycle|payment/entitlement lifecycle]] and AF-11. |
| R07 Learning → formal assessment | Account, programme/enrolled version, required learning/practice → `assessment_case`, `submission`, authorised `review_assignment` and `assessment_decision`. | Practice and faculty learning are not automatically formal assessment; apply applicable AG/FDE standard and disclosure. Assessor assignment and conflict are independently checked; AI advice is not a decision. |
| R08 Decision → certificate and challenge | Human `assessment_decision` and all requirements → separately authorised `certificate`; subject → `challenge`. | Completion verification, certificate issuance and access are distinct; controlled human correction/revocation and notice apply. Earned B2B certificate can be independently retained after sponsorship without ongoing sponsor-record access. |
| R09 Removal / progress → programme credit | Formal programme removal + applicable paid-content `learning_progress` + approved weight/version → `credit_event`, scoped to programme and seat. | Suspension is not removal; per-programme credit thresholds and same-programme half combination apply. Progress correction must follow D-513; weights, precision, correction ordering and credit accounting are open. |
| R10 Persona → data/tool/human | `task_request` → `handoff` / tool operation → scoped evidence or human support. | Actual actor, recipient, task, data, action and current context are separately checked. No inherited sender privilege, general chat transfer or sponsor data access. Required permission/trace failure stops affected work absent approved safe alternative. |
| R11 Actual persona denial → decision | Each `denial_event` → related `denial_review` and Founder decision; separate authorised execution if still applicable. | Group only related retries, preserving each event. Missing context/outage is not automatically a denial. Withdrawal stops work but does not erase required review; approval does not waive fresh privacy or authority checks. |
| R12 Domain event → communication | Verified account/active address and approved event facts → proposed `dispatch_intent` / scoped delivery status. | Ordinary email targets active address subject only to approved exceptions. Essential notices are distinct from optional engagement. Functional communication batch and delivery contract remain drafts; no queued message is proof of delivery. |
| R13 Incident/pause → recovery | Incident / `safety_pause` → scoped affected work, authorised human review and Founder-approved restart. | Identify completed, stoppable and uncertain in-flight effects. Fresh context on recovery; no automatic replay of denied or withdrawn work. Actual operations, ownership and recovery mechanisms remain to design. |

## 3. Trust, concurrency and information lifecycle

**Authority at point of use.** Authorise actual actor and specific action, scope, assignment, purpose, entitlement and current restrictions. The independently enforced PostgreSQL boundary applies where protected data is held there; independently protect services, file/audio storage, provider/model calls and tools. Design privileged, maintenance, owner/`BYPASSRLS`, background and pooled-connection paths explicitly. No universal bypass or grant follows from this document.

**Atomicity and uncertainty.** For an approved state-changing action, the existing conventions propose a scoped idempotency key and payload fingerprint; a changed payload with the same key conflicts, and current authority is still needed to view a previous result. Within a selected database protect coupled state and uniqueness using a reviewed design. A database transaction does not guarantee an external payment, email, file or model outcome. Preserve actual attempts, distinguish confirmed/pending/denied/needs-context/unavailable/uncertain, and reconcile possible external effects before retry. These are logical conventions, not chosen message guarantees or an implemented queue.

**Lifecycle and location.** For each actual information category document purpose/necessity, responsible owner, access, lawful basis, permitted disclosure, correction, retention, disposal, storage location and provider flow before use. Distinguish payment evidence, protected assessment submissions, optional memory, chats, authorised support context and minimal trace. India remains the governing target for learner-data storage and AI processing; the limited US/EU fictional-project exception is not a general learner-data exception. No blanket retention period, indefinite storage, full-chat capture or onboarding fields are selected.

## 4. Candidate end-to-end cases — not executed

| ID | Case and expected result to specify and test later |
|---|---|
| X01 | One person uses direct and sponsored accounts: account/role/context are independently established; no implicit cross-account history transfer and no sponsor access to private chats. |
| X02 | One verified organisation invites a learner for AG and FDE as the last seat: one eligible seat is reserved, competing calls cannot over-allocate, and payment and email delivery remain independently confirmed facts. |
| X03 | Invite acceptance and expiry race: no incompatible outcomes or double release. Exact clock and transition design remain open. |
| X04 | Trusted payment succeeds but access activation is uncertain: preserve individual evidence, prevent duplicate effects, state what is known and route investigation without asking for repeat payment merely because activation is delayed. |
| X05 | A learner completes free preview and buys a direct bundle: preserve eligible same-account progress, start AG validity at purchase, and begin FDE validity when that learner starts FDE; apply verified full AG completion before later FDE study. |
| X06 | AG completion is verified but certificate is pending: don't block later FDE study solely due to the certificate; recheck all other conditions. A progress marker or AI claim alone cannot produce verification. |
| X07 | A learner submits valid evidence before expiry and an assessor loses assignment before review: preserve evidence/time; only currently authorised human reviews under the applicable standard, without automatically extending general course access. |
| X08 | Formal removal at 20%, >20%, 50%, >50%: use approved weights to calculate full, half, half, none; retain seat if another entitlement remains. Suspension does not produce credit. |
| X09 | Sponsor requests status and raw answers; learner retains an earned certificate after departure: release only independently authorised status and protect raw evidence; certificate retention does not preserve sponsor record access. |
| X10 | Persona handoff to tool has a denial, then the user withdraws: record each actual denial, route review; no inherited authority, automatic execution or replay of withdrawn work. |
| X11 | Required trace fails or external action times out: don't claim persistence or completed effect, block affected work when required, and reconcile the uncertain effect before retry. |
| X12 | A privileged service or file path uses stale scope after role withdrawal: deny protected access via all independently required boundaries; ordinary row-policy existence alone is not verification. |

## 5. Prioritised remaining design decisions and work

These are open items, not an assertion that the Founder has already chosen an answer. Business decisions should be presented as a small consolidated options package when their implications are known; technical/security/legal choices need the relevant specialist review. Some items require both. Do not create policy or a new architecture merely from a missing detail.

| Priority | Open item / decision type | Required next output and dependency |
|---|---|---|
| P1 | **Programme identity, versions and standards — design.** | Source-linked mapping of programme, entitlement, lesson, enrolled version, assessment case and standard, including controlled corrections/migrations. Needed for actual relationships and assessment evidence integrity. |
| P1 | **Trusted identity, scopes and operations — security design.** | Resource-by-action matrix using current role cells and separately scoped data/file/tool access; trusted context, revocation, admin/privileged/pooled paths and failure handling. No new permissions. |
| P1 | **Invitation, payment and actual start — design plus potentially Founder decision.** | Propose exact expiry boundary, start event and clocks, safe concurrency, reconciliation and exceptions with source trace. Present business alternatives only where current authority doesn't decide. |
| P1 | **Privacy, location, retention and authorised access — qualified review.** | Category/purpose/access/lawful basis/retention/location matrix and evidence, with distinct assessment, chat, finance and audit categories; assess rights, disposal and providers before use. |
| P1 | **Denial, trace outage and pause/recovery — design and governance.** | Individual event capture and recovery, uncertainty and human review, safe in-flight handling, current authority and Founder-approved restart; no unsupported durability guarantee. |
| P2 | **Credit and correction — business/financial plus design.** | Approved programme weights, exact precision, rounding, accounting, valuation/expiry and authorised correction ordering. No prices, credit value, tax or refund policy invented. |
| P2 | **Assessment and qualification operation.** | Standard/version-to-evidence mapping, permitted assistance, secure submission/access, qualified assessors, review window, accessible challenge and certificate issuer/recovery. Unknown window remains for human determination, not a promise. |
| P2 | **Communications functional specifications.** | Reconcile required notices, channel/recipient, active-address exceptions, delivery/failure statuses, lawful basis and accessibility with draft batch and delivery contract; obtain appropriate approval. Don't suppress essential notices as optional. |
| P2 | **Owner/recovery/address exceptions.** | Resolve organisation owner replacement, active/only-address withdrawal, pending reservation and proof security while preserving current account and no-override boundaries. |
| P2 | **Operational evidence and release prerequisites.** | Roles, capacity, incident response, recovery, tests and independent review evidence, plus legal/security and release decisions. Candidate scenarios above are not passed tests. |

The ordering is a proposed dependency sequence, not a new blocker register or declaration that all work requires Founder decisions. A later packet should identify actual responsible human roles and review authorities; do not infer named staff, service capacity or a delivery schedule.

## 6. Next delivery batch and status

Prepare the P1 programme/version, resource/action and transaction/timing designs together, using existing Level 1–3 sources and approved design proposals. In parallel develop the privacy and denial/recovery analysis to the point where real decisions can be consolidated. This reconciliation closes neither those dependencies nor Level 4 overall. Current communications remain draft; data and contracts are incomplete at detailed implementation scope; onboarding remains deferred. Development, real data, SQL, external operations, actual tests and release require separate authority.


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.1 | 2026-11-23 | Apply approved D-541 programme and invitation clock rules at stated scope; preserve the predecessor and all separate gates. |


## Filename consolidation record

This canonical file retains the latest locked revision and its approved in-file version metadata. Earlier working-tree revisions in this topic family were removed after comparison; their prior contents remain available in Git history. Filename consolidation does not change the recorded decision, approval scope, or authority.
