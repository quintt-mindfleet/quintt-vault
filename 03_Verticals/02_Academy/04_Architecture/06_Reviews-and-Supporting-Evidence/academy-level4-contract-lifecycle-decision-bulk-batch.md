---
title: "Academy — Level 4 contract, lifecycle and decision bulk batch"
version: "1.1"
status: locked
supersedes: "[[academy-level4-contract-lifecycle-decision-bulk-batch]]"
---

# Level 4 bulk batch: operation contracts, lifecycle and decisions

> **D-541 clock reconciliation:** controlled successor applies the approved clock rules at stated scope. Other source approvals and unresolved options remain; no implementation or test is authorised. [[academy-programme-and-invitation-clock-controlled-amendment-v1.0|D-541]] governs.

## Scope and authority

The Founder approved the [[academy-level4-priority-relationships-access-transactions-batch|priority relationship/access/transaction extraction]] at its stated scope (D-530). This Founder-approved working extraction (D-531) develops the next layer: selected operation facts and outputs, their state/failure boundaries, communications handoffs and a consolidated decision-preparation package. It is **not an exhaustive API or database**, does not select new authority, protocol, provider or operational policy, and does not authorise a build, real data, tests or release. Onboarding, including the planned payment-stage experience, remains deferred to frontend/product design.

Read the [[academy-developer-design-shared-conventions|shared conventions]], [[academy-contract-design-identity-policy|identity contracts]], [[academy-contract-design-organisation-payment|organisation/payment contracts]], [[academy-contract-design-learning-assessment|learning/assessment contracts]], [[academy-contract-design-persona-safety|persona/safety contracts]], [[academy-organisation-programme-entitlement-detailed-specification|organisation v1.8]], [[academy-assessment-faculty-certificate-detailed-specification|assessment v2.4]], [[academy-postgresql-enforcement-policy-design|policy design]] and actual programme sources. These current sources prevail over this concise extraction. Proposed outcomes below are logical meanings, not selected wire codes or a promise of implementation.

## 1. Common operation envelope and trust

**Untrusted request:** operation and relevant resource references, requested facts and an appropriate request reference; an opaque retry key for an applicable state-changing request. The actual fields and protocol remain proposed in the source contracts. An account, organisation, role, payment result or actor claimed by a client is a request, never authority.

**Independently established context:** authenticated actual human/persona/service, current account/organisation/assignment where applicable, purpose, specific action, restrictions and applicable entitlement/privacy/consent. Check protected database, file, service and tool boundaries independently. Re-establish current authority after revocation and across jobs, handoffs and pooled connections; inspect owner, admin and privileged bypass paths separately.

**Outcome meanings:** `confirmed` only for the effect actually verified; `pending` for a known outstanding process; `denied` for an actual policy refusal; `needs_context` for missing required facts; `unavailable` for an unavailable required check/dependency; `uncertain` where an external effect may have happened but is not established. Distinguish actual persona denial from missing facts/outage, while routing every actual persona denial to Founder through Nex/Masterpod. External messages must not leak account existence or private security detail.

**Retry and evidence:** candidate receipt is scoped to actual actor, operation and relevant account/organisation with request fingerprint; correlation is not authority or itself a retry key. Matching retries may return recorded results only after current access checks; changed payload under the same key conflicts. Retain traceable attempts without duplicating material effects; reconcile an uncertain provider/file/tool effect before retry. Exact retention, atomicity, protocol and delivery guarantees are open.

## 2. Selected connected operation contracts

This is a source-linked working design for selected high-impact paths, not a complete operation catalogue or a role matrix. Source-specific role cells and independently authorised exceptions control.

| Operation / source | Request facts → independent checks | Confirmed fact / minimum response | Failure, retry and remaining detail |
|---|---|---|---|
| `context.establish` / SC-01 | Requested account and, where relevant, requested role/purpose → authenticated actor, account relationship, current organisation and assignment checked independently. | Minimum current scoped context; context reference is not a standing grant. | Forged/stale context or unavailable proof cannot access protected data; reset pooled/jobs context. Exact identity provider, context format and expiry open. |
| `policy.evaluate` / SC-02 | Resource, requested action and purpose → actual actor, current scope, restrictions, role, entitlement and applicable conditions. | Scoped allow/deny result and minimum authorised reason. | Explicit restriction prevails; unavailable facts are not allow. Each affected data, file and tool boundary must enforce separately; no chosen RLS. |
| `invitation.issue` / SC-03, OE-04/05 | Organisation, eligible address and selected programmes → owner/admin or specifically delegated coordinator, current verification, payment, seat and address checks. | Invitation and one reservation when confirmed, with seven-day expiry from Academy issue/queue, not delivery; delivery separately tracked. | Last-seat and duplicate conflicts cannot double-reserve; privacy-safe address refusal. Exact issue instant, pending address and transactional mechanism open. |
| `invitation.accept` / SC-04 | Own invitation and eligible distinct sponsored account → actual learner, valid invitation, scope and current checks. | Scoped accepted fact; sponsored AG validity begins at acceptance, without automatic activation/access or account-history merge. | Acceptance vs expiry/cancel needs one consistent transition; expired invitation requires new issue and fresh checks. Exact boundary/race policy open. |
| `payment.confirm` / SC-05, PC-01/04/05 | Purchase and provider event or manual evidence → validate trusted origin, correct purchase, authorised manual verification when applicable. | Verified, pending or uncertain payment fact, not entitlement or a formal pass. | Preserve distinct attempts; prevent duplicate effects; reconcile uncertain provider result. Paid activation has its own source action and conditions. Actual provider mechanics open. |
| `programme.start` / OE-10 | Account and programme version → actual authorised learner, current applicable entitlement, prerequisites and sponsored acceptance where required. | FDE bundle actual learner start fact, with one-year FDE validity; direct AG validity starts at purchase and sponsored AG at learner acceptance. | Preview does not start validity; precise FDE action, trusted event evidence, time zone/clock and exceptions remain open. |
| `lesson.access` / SC-06 | Account, lesson/version and delivery type → email verification, programme access, scope, entitlement and prerequisites. | Minimum authorised content reference, subject to independent object check. | First two AG/FDE lessons follow free written/prepared-audio rules without teaching Tutor. Later FDE study requires verified full AG completion; certificate may be pending. Metadata/file key alone grants nothing. |
| `progress.record` / OE-11/20 | Account, lesson/version, activity and status → current scoped actor, permitted update and safe retry identity. | Actual saved progress, not assessment outcome. | Failed or uncertain save is not reported saved; preserve same-account/version free progress after purchase and traceable authorised corrections. Credit implications require D-513 conditions. |
| `assessment.submit` / SC-08 | Case, evidence reference and programme version → eligible learner, current case, applicable rules and independent evidence storage checks. | Receipt for actual accepted submission/version/time, not pass. | If upload completion is uncertain reconcile before claiming receipt; pre-expiry eligible submission may be reviewed later without extending general course access. Deadline/receipt mechanics open. |
| `assessment.decide` / AF-03/05 | Case, assignment, outcome and reason → currently assigned authorised independent human, relevant programme standard, required evidence and no self-conflict. | Attributed human decision; verified completion and certificate separately controlled. | AI is advisory; faculty title alone is not assignment. Recheck current assignment at decision, prevent duplicate effects and use controlled correction/challenge. |
| `entitlement.remove` / OE-13–16 | Seat, programme and authorised reason → scoped authorised actor, formal removal, approved weights and relevant paid-progress evidence. | Programme-specific removal and full/half/none credit outcome; preserve seat if another entitlement remains. | Suspension is not removal. Precision, weights, credit value/expiry and correction ordering open; no refund or cross-programme credit inferred. |
| `denial.capture` / SC-19 | Actual denied persona request, actor/task/purpose, minimally scoped reason/context → independent trace and review authority. | Individual denial event and route to Founder, related retry correlation only where justified. | An unavailable check is not automatically denial; trace/queue outage cannot be claimed durable and blocks affected work where required. Recovery of each actual denial remains an obligation. |
| `denial.decide` / SC-10 | Specific review item and authenticated Founder decision → authorised minimum evidence and request scope. | Attributed approve/reject/more-information decision; later action is separate. | More-information grants nothing; withdrawal stops underlying work without erasing review. Separately authorised execution rechecks privacy, consent and current conditions. |
| `safety.pause` / `safety.restart` / SC-12 | Capability/persona/all scope and authorised human → verify pause authority; for restart, Founder approval and current safeguards. | Factual scoped pause/restart state, with known completed/unstoppable effects. | A pending command is not proof all in-flight effects stopped; no automatic replay of denied/withdrawn work. Actual switch, propagation and recovery mechanisms remain open. |

## 3. State, ownership and cross-system evidence

Logical states below describe facts to capture, not an approved state-machine implementation. Sender/recipient are responsibility boundaries, not a new service topology. Every handoff requires current independent authority and minimum data.

| Chain | Fact owner / next consumer | Separations and recovery requirements |
|---|---|---|
| Identity → organisation → invitation | Identity establishes authenticated account/address facts; organisation verifies scope and issues invitation; seat/entitlement evaluates allocation. | Verified email is not verified organisation. Organisation verification does not grant an individual an action; invitation or queued message is not acceptance/delivery. |
| Payment → entitlement → study | Payment authority establishes trusted payment outcome; entitlement checks authorised activation and programme scope; learning evaluates each requested lesson and prerequisite. | Receipt, activation, programme start, course access and completion are distinct. Unknown callback or delayed activation requires reconciliation; external effect is not part of a DB transaction. |
| Study → evidence → decision → certificate | Learning holds scoped progress; assessment receives eligible evidence; assigned human decides; separate authorised process verifies completion/issues certificate. | Practice isn't formal pass, AI isn't assessor, and certificate is not a substitute for completion verification. Secure object access and programme/version/standard linkage remain open. |
| Persona → tool → trace → Founder | Actual task and recipient/tool are independently authorised; trace records minimum factual outcomes; each actual denial is reviewed by Founder through Nex/Masterpod. | Handoff is not privilege inheritance; request-specific approval is not automatic execution. Missing permission or required trace stops affected protected work, absent separately approved alternative. |
| Event → communications | Source establishes a fact; communications independently resolves recipient, current authority and permitted channel, then records an actual attempt/outcome. | `intent`, `queued`, `provider accepted`, independently verified delivery where available, failure and unknown are different facts; none proves another domain's effect. |

## 4. Communications handoff and privacy analysis

The [[academy-communications-specification-batch|communications batch]] and [[academy-communications-delivery-contract|delivery contract]] **remain draft**. This extraction does not approve templates, channels, provider, timing, SLA or legal basis. Existing mandatory requirements remain authoritative; future design must independently authorise the current account/recipient and use the active email for ordinary messages, subject to the explicitly approved secondary verification/renewal/recovery exceptions.

| Source event / draft catalogue | Minimum intended communication fact | Boundary / unresolved design |
|---|---|---|
| [[academy-communications-invitation-seats|Invitation and seat]] | Invitation or reservation status and safe next action for intended recipient. | Don't disclose associated-account existence; expired invitation directs learner to organisation representative. Delivery is not acceptance. |
| [[academy-communications-payment-uncertainty|Payment uncertainty]] | Known payment/access state and route for investigation. | Don't claim activation or ask for repeat payment solely because access is delayed. Never expose raw payment evidence. |
| [[academy-communications-learning-entitlement|Learning and entitlement]] | Relevant access, change or expiry and next action for authorised account. | Preserve independently authorised certificate/assessment access; do not falsely promise continued dependent access. |
| [[academy-communications-assessment-certificate|Assessment and certificate]] | Receipt/outcome and authorised next step where confirmed. Show expected human review window where established; if unknown say unknown and route for authorised human determination. | No invented deadline or automatic outcome; protect answers and private faculty notes; accessible challenge and staffing remain open. |
| [[academy-communications-support-handoff|Support and handoff]] | Factual request/handoff status, receiving route and appropriate available next step. | No unsupported claim that a human has acted, automatic full-chat sharing or guaranteed response. |
| [[academy-communications-safety-denial|Safety and denial]] | Privacy-safe status or service limitation when appropriate. | Every actual persona denial's individual Founder review is separate from user notification; don't reveal sensitive internal detail or claim a pause stopped all effects. |

A message must be relevant and minimised, independently authorised at send time, with protected links checked at use time. Essential notices cannot simply be disabled by an optional-engagement preference. Qualified review must determine lawful basis, field disclosure, retention, recipients, accessibility, provider and incident/notification obligations; no blanket retention is chosen.

## 5. Consolidated decision preparation — no new decisions presumed

Items below group genuinely open choices from approved source boundaries. They are **not yet presented as approved recommendations** and do not reopen already fixed durations, entitlement rules or the 184 grouped reviews. Later provide specific options, impacts and source trace together; distinguish technical and qualified-review work from choices needing Founder authority.

| Topic | Already decided / do not re-ask | What still requires analysis or decision | Primary route |
|---|---|---|---|
| Invitation and paid start clocks | Seven-day invitation from Academy issue/queue; direct AG one year from purchase, sponsored AG from learner acceptance, bundle FDE from learner FDE start. Preview is not paid start. | Exact FDE action and event evidence, boundary/time zone, anniversary, race and supported exception procedure. Compare practical options with fairness, notice and operational effects. | Product/Founder where policy choice; technical and legal review for implementation. |
| Programme version transitions | Keep learner's enrolled version unless approved transition or necessary approved correction with record/notice. | Identity/version binding, approval/notice workflow and effect on progress/assessment; proposed enrolment linkage is not an approved physical table. | Programme authority and technical design; controlled amendment if approved source changes. |
| Credits and financial handling | Formal removal uses existing full/half/none thresholds and programme-specific paid-progress; suspension is distinct. | Approved weights, precision/rounding, correction ordering, value/expiry, financial/accounting and refunds. Don't invent prices or rates. | Programme/Founder decisions as applicable plus financial/legal review. |
| Identity recovery and organisational ownership | Separate accounts; approved verified-address recovery; no assumed support override; organisation owner controls appointments. | Safe handling of active/only address withdrawal, unavailable owner replacement, proof/reservation and support process without weakening approved rules. | Founder/authorised governance plus security/privacy review. |
| Human assessment and support capacity | Human decision and challenge route; show current expected review window, or honestly say unknown and route determination. No fixed SLA approved. | Real staffing, review windows, escalation and accessible communications; no promise until verified and approved. | Accountable human/Founder and operations; qualification and privacy review. |
| Denial/incident recovery and retention | Every actual persona denial goes to Founder; required trace failure blocks affected work; Founder approves restart. | Durable recovery, outage classification, in-flight effects, retention/disposal and responsibilities without claiming a live queue or kill switch. | Security/privacy and governance, with Founder decisions where reserved. |

## 6. Candidate verification and next work

Unexecuted scenarios: concurrent final-seat issue and invitation expiry/acceptance; stale pooled context; verified payment with uncertain activation; same key/different payload; cross-account and cross-org access; valid pre-expiry evidence and withdrawn assessor assignment; exact credit thresholds; changed active address before queued send; provider acceptance without delivery; actual denial during trace failure; withdrawal after approval; pause during uncertain external effect. Record expected and actual outcomes, test fixtures and independent review only after separately authorised test design and execution.

Next bulk work should develop source-linked candidate data fields and lifecycle/access handling across the five existing families, plus the detailed operational alternatives above and communications review as appropriate. Do not claim the current selected contracts or 184 grouped requirements are an exhaustive schema, full API, complete Level 4 or release-ready system. Open privacy, financial, security, operations, communications and decision gates remain.


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.1 | 2026-11-23 | Apply D-541 clock clarification at stated scope; preserve predecessor and independent design/review gates. |


## Filename consolidation record

This canonical file retains the latest locked revision and its approved in-file version metadata. Earlier working-tree revisions in this topic family were removed after comparison; their prior contents remain available in Git history. Filename consolidation does not change the recorded decision, approval scope, or authority.
