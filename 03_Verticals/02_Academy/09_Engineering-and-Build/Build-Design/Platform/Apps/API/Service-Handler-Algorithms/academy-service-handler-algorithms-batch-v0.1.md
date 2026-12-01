---
title: "Academy — Service Handler Algorithms"
version: "0.1"
status: draft
---

# Service handler algorithms — 25 ordered designs

> **Later decision update:** [[academy-prestart-credit-india-calendar-decision-v1.0|D-646]] selects the India-time anniversary and leap-day mapping for the specified D-604 credit; earlier statements below that its calendar is undecided are historical. [[academy-credit-redemption-capability-hold-decision-v1.0|D-647]] holds affected redemption until the D-605 committed-effect boundary is enforceable. Trusted removal-time evidence, precision, unknown outcomes and other stated gates remain open. This update does not approve the surrounding draft or execute tests.

**Working approval:** [[academy-service-handler-algorithms-approval-v1.0|D-638]] approves this batch at its stated working scope; physical controls, implementation and verification remain open.

Following [[academy-logical-api-message-contracts-approval-v1.0|D-637]], these ordered service-handler designs turn the approved-scope [[academy-logical-api-message-contracts-batch-v0.1|L28 logical messages]] and [[academy-commit-boundary-specifications-batch-v0.1|T24 transaction cuts]] into actionable check → guarded transition → result → recovery sequences. They are proposed algorithms, not executable code, a final service split, a wire protocol, SQL, a new grant or development approval. Existing controlled sources and later decisions prevail. The API remains initially inside Platform `apps/api` under D-606.

## Common algorithm and non-atomic boundary

1. Parse only the selected operation's allowed logical inputs; authenticate actor independently and resolve server-owned account/context. A claimed role, scope, time, price, provider result, object reference or model response is not evidence of authority.
2. For each protected read/action resolve current purpose, actor, role, relationship, restrictions, resource, consent, entitlement and source state as applicable. If required policy or mandatory protected trace is unavailable, block the affected work; indeterminate is not an actual denial. Check disclosure separately even when returning a stored result.
3. Mutations use a scoped operation key bound to actor, operation, scope and canonical intent; same-key changed intent conflicts and an identical retry reconciles the original outcome. Protect secrets; secure fingerprinting, retention and actual concurrency remain open. The handler must recheck current state at the protected decision/commit, not trust preflight, stale queue payloads or client timestamps.
4. A proposed owning-domain cut commits the business fact, attributable result, required trace and recoverable downstream intent together when feasible, or uses a separately designed proven equivalent. External providers, object storage, tools and independently owned domains are not magically in the same transaction. Preserve distinct local, remote and human-decision outcomes; resolve an unknown before unsafe replay.
5. Return only authorised supported fields. Maintain safe indeterminate/conflict/pending states without leaking account existence or sensitive reasons. Each actual persona denial remains denied and has an individual Nex-to-Founder review obligation. Required legal/privacy duties and human decisions are independent of a technical success result.

The sequences specify conditional logical behavior, not the selected transaction mechanism, physical role, policy implementation, time precision, deployment, staffing or provider. Tests and examples are **unexecuted**. Before implementation, decide and verify cross-domain consistency/revocation, accessible error handling, data retention and each operation's unresolved gates. Do not operate on live accounts, send messages or process payments from this design alone.

## A29-01 — Select account context

**Trace:** [[academy-logical-api-message-contracts-batch-v0.1#L28-01 — Select account context|L28-01]]. **Logical owner:** Auth.

1. **Resolve and check:** Authenticate caller; resolve the requested account and current actor-to-account relationship. If context or required policy is unavailable, stop without disclosing other account details.
2. **Guard and act:** If relationship and purpose are permitted, bind the selected account and category to server-controlled session context. Do not copy roles or sponsor authority into an unverified client token.
3. **Disclose or hand off:** Return the authorised context reference and category only; every later protected use re-resolves the current relationship and permissions.
4. **Race / uncertainty:** A concurrent revocation makes a later use fail even if selection succeeded; unrelated personal account data remains separate.

**Remaining design gate:** Session context lifetime, representation, disclosure and refresh semantics.

## A29-02 — Start address verification

**Trace:** [[academy-logical-api-message-contracts-batch-v0.1#L28-02 — Start address verification|L28-02]]. **Logical owner:** Auth / Communications.

1. **Resolve and check:** Authenticate and authorise the account; validate the proposed association and A-first requirement, two-address limit and applicable uniqueness without revealing another account.
2. **Guard and act:** Guard the current account/association state and persist a purpose-bound verification flow plus recoverable dispatch intent or a proven equivalent. Do not mark B verified when issuing the flow.
3. **Disclose or hand off:** Return the permitted flow/status, then dispatch independently via an approved channel; provider acceptance remains separate from proof.
4. **Race / uncertainty:** If source commit or dispatch is uncertain, resolve each separately before retry; challenge material never enters general logs.

**Remaining design gate:** Canonicalisation, reservation, proof expiry, rate limits and provider.

## A29-03 — Complete address proof

**Trace:** [[academy-logical-api-message-contracts-batch-v0.1#L28-03 — Complete address proof|L28-03]]. **Logical owner:** Auth.

1. **Resolve and check:** Resolve exact flow, actor and association; validate protected proof and A-first/B-own-proof requirements, current timing and applicable B2B approval.
2. **Guard and act:** At the owning transition recheck association/version, eligibility and proof binding; commit verified association, proof decision, attributable result and required trace or a proven equivalent.
3. **Disclose or hand off:** Return confirmed verification only from the committed authorised association; do not echo proof or reveal another account’s status.
4. **Race / uncertainty:** If association is released or approval withdrawn before commit, reject stale transition. Reconcile uncertain commit before retry.

**Remaining design gate:** Proof consumption, provider integration, uniqueness and transaction strategy.

## A29-04 — Assign scoped role

**Trace:** [[academy-logical-api-message-contracts-batch-v0.1#L28-04 — Assign scoped role|L28-04]]. **Logical owner:** Auth / Organisations.

1. **Resolve and check:** Authenticate an authorised human; resolve approved role-template version, target, exact scope, current delegable grant and explicit restrictions.
2. **Guard and act:** Guard current assigner authority and relevant assignment/template versions; commit attributable scoped grant and required trace using owning boundary or proven equivalent.
3. **Disclose or hand off:** Return assignment reference and state only to an authorised viewer. A persona suggestion and reporting relationship are not grants.
4. **Race / uncertainty:** A revoked assigner cannot create the grant or automatically read an old stored result; conflict or unknown commit is reconciled.

**Remaining design gate:** Delegation, overlapping grants, correction and concurrency model.

## A29-05 — Read organisation review state

**Trace:** [[academy-logical-api-message-contracts-batch-v0.1#L28-05 — Read organisation review state|L28-05]]. **Logical owner:** Organisations.

1. **Resolve and check:** Authenticate requester and resolve exact organisation, permitted purpose, current relationship and view scope.
2. **Guard and act:** Read review state and allowed next-step category from authoritative current source; pending is not verified and a missing source is indeterminate.
3. **Disclose or hand off:** Filter each field by the current viewer; exclude protected reviewer evidence and avoid distinguishing nonexistent from unauthorised organisations where disclosure would enumerate.
4. **Race / uncertainty:** If source or required policy is unavailable, withhold affected fields rather than assuming verification or a denial.

**Remaining design gate:** Status taxonomy, view matrix, error design and source freshness.

## A29-06 — Create purchase intent

**Trace:** [[academy-logical-api-message-contracts-batch-v0.1#L28-06 — Create purchase intent|L28-06]]. **Logical owner:** Commercial / Payments.

1. **Resolve and check:** Authenticate buyer and resolve current authorised account or organisation, programme/seat selection and approved offer and terms. Validate quantity only when applicable.
2. **Guard and act:** Derive price, currency and permitted scope from approved commercial facts; guard selected offer version and persist order intent and operation identity. Do not initiate a charge on unapproved terms.
3. **Disclose or hand off:** Return authorised order state and approved terms reference; purchase intent is neither verified payment nor entitlement.
4. **Race / uncertainty:** Same key with changed programme/quantity conflicts. Unknown local commit is resolved before creating a second intent; provider effects are separate.

**Remaining design gate:** Offer catalogue, tax, price, terms, currency, key scope and provider.

## A29-07 — Reconcile payment status

**Trace:** [[academy-logical-api-message-contracts-batch-v0.1#L28-07 — Reconcile payment status|L28-07]]. **Logical owner:** Payments.

1. **Resolve and check:** Authenticate current viewer and bind authorised order or attempt to merchant and exact provider attempt; fetch only independently authenticated provider evidence under permitted access.
2. **Guard and act:** Compare event identity, amount/currency and provider status with local observations. Commit a verified payment fact and fulfilment intent only when supported; retain conflicting evidence for review.
3. **Disclose or hand off:** Return payment and fulfilment as distinct authorised states. A request for status does not charge, refund or itself grant access.
4. **Race / uncertainty:** Timeout remains unknown; reconcile provider and local commit separately before any unsafe retry. Duplicate or forged callbacks cannot create a verified payment.

**Remaining design gate:** Provider contract, authentication, event ordering, finance review and safe status taxonomy.

## A29-08 — Issue sponsored invitation

**Trace:** [[academy-logical-api-message-contracts-batch-v0.1#L28-08 — Issue sponsored invitation|L28-08]]. **Logical owner:** Organisations.

1. **Resolve and check:** Verify authorised sponsor, exact organisation/pool, current organisation review, paid programme scope and recipient rules. Resolve capacity from the owning pool.
2. **Guard and act:** Under a guarded capacity boundary reserve the available seat, create pending invitation and record original issue/queue instant with recoverable notice intent; two contenders cannot both take the final seat.
3. **Disclose or hand off:** Return authorised invitation and issue state. Dispatch and delivery are separate; 168 elapsed hours begin at issue/queue, not provider delivery.
4. **Race / uncertainty:** Resolve an unknown claim/issue from owning records before repeat. Failed or delayed email does not silently restart the clock.

**Remaining design gate:** Pool model, clock precision, isolation, recipient proof and notification provider.

## A29-09 — Accept sponsored invitation

**Trace:** [[academy-logical-api-message-contracts-batch-v0.1#L28-09 — Accept sponsored invitation|L28-09]]. **Logical owner:** Organisations / Entitlements.

1. **Resolve and check:** Authenticate the intended claimant and independently resolve eligible account, current invitation, reserved claim and trusted decision time.
2. **Guard and act:** Guard the pending invitation and claim; accept strictly before issue/queue plus 168 elapsed hours. Commit accepted transition, allocation and sponsored AG start evidence in one approved boundary or a proven equivalent.
3. **Disclose or hand off:** Return acceptance and start only when all required owning facts cohere. Email delivery is not acceptance; FDE/FQP clocks do not start from this action.
4. **Race / uncertainty:** Acceptance, cancellation and expiry have one winner. If outcome is unknown reconcile source, claim and start before retry; stale expiry cannot release accepted claim.

**Remaining design gate:** Cross-domain ownership, claimant proof, clock precision and concurrency.

## A29-10 — Check entitlement and programme eligibility

**Trace:** [[academy-logical-api-message-contracts-batch-v0.1#L28-10 — Check entitlement and programme eligibility|L28-10]]. **Logical owner:** Entitlements / Assessment.

1. **Resolve and check:** Authenticate actor and resolve exact account, action, programme/version, current relationship and applicable verified evidence.
2. **Guard and act:** Evaluate current programme entitlement, restrictions and prerequisite or pre-check for the requested action. An FDE bundle requires verified full AG completion; experienced FDE FQP has its distinct pre-check.
3. **Disclose or hand off:** Return permitted eligible/ineligible/indeterminate information only. This read does not reserve a seat or start programme time; recheck at actual start.
4. **Race / uncertainty:** Missing or stale source means indeterminate, not an invented pass or denial; no protected details about another account are exposed.

**Remaining design gate:** Pre-check decision, reason visibility, freshness and permissible cache.

## A29-11 — Initiate bundle FDE

**Trace:** [[academy-logical-api-message-contracts-batch-v0.1#L28-11 — Initiate bundle FDE|L28-11]]. **Logical owner:** Entitlements / Learning.

1. **Resolve and check:** Authenticate learner; confirm deliberate initiation, current paid bundle entitlement and verified full AG completion. A pending certificate after full completion alone is not a blocker.
2. **Guard and act:** Guard the existing programme-start record and current eligibility; commit actual start and a one-year Asia/Kolkata anniversary expiry, Feb 29 to Feb 28, plus required evidence.
3. **Disclose or hand off:** Return the recorded start/expiry only after confirmed commit and current disclosure check; previews and invitations do not initiate study.
4. **Race / uncertainty:** On retry resolve original start, never move it forward. If eligibility or commit is unknown, hold and reconcile.

**Remaining design gate:** Clock precision, trusted evidence, concurrency and correction.

## A29-12 — Initiate paid FQP

**Trace:** [[academy-logical-api-message-contracts-batch-v0.1#L28-12 — Initiate paid FQP|L28-12]]. **Logical owner:** Entitlements / Qualifications.

1. **Resolve and check:** Authenticate learner; confirm deliberate initiation, verified paid programme and original faculty/assessor/combined pathway. Resolve current pathway eligibility and distinct experienced FDE pre-check where applicable.
2. **Guard and act:** Guard current start and evidence; commit the original paid FQP start and one-year India-local anniversary expiry with required trace.
3. **Disclose or hand off:** Return actual committed start/expiry to the authorised learner; qualification does not assign an operational role and complimentary timing remains open.
4. **Race / uncertainty:** Retry returns existing authorised result without restart; unknown payment, eligibility or commit stays unresolved.

**Remaining design gate:** Pre-check details, clock precision, paid pathways and complimentary offer.

## A29-13 — Record formal removal and credit decision

**Trace:** [[academy-logical-api-message-contracts-batch-v0.1#L28-13 — Record formal removal and credit decision|L28-13]]. **Logical owner:** Programme owner / Entitlements.

1. **Resolve and check:** Authenticate an authorised human decision-maker; resolve exact account/programme, current state, formal removal decision and progress evidence. Do not infer removal from suspension.
2. **Guard and act:** Commit the attributable formal removal under the owning boundary, then determine credit using authoritative evidence and approved scope; if cross-owner effects cannot share a boundary, leave determination separately pending.
3. **Disclose or hand off:** For ordinary applicable removal use ≤20% full, >20–50% half, >50% none. D-604 separately covers paid sponsored FDE bundle or paid sponsored FQP pre-start with no paid unit complete: full same-programme credit for one year and original FQP pathway; no cash refund or fictional start.
4. **Race / uncertainty:** Missing progress or decision evidence holds credit determination, not a fabricated outcome. Exact D-604 calendar/leap-day computation remains open.

**Remaining design gate:** Removal authority, progress cutoff, credit valuation, correction and D-604 calendar calculation.

## A29-14 — Commit credit redemption

**Trace:** [[academy-logical-api-message-contracts-batch-v0.1#L28-14 — Commit credit redemption|L28-14]]. **Logical owner:** Entitlements / Payments.

1. **Resolve and check:** Authenticate actor and resolve exact programme, approved purchase context and each proposed credit contributor; require same original FQP pathway where applicable.
2. **Guard and act:** At commit guard all contributors together or use a proven equivalent: a full credit or both halves must each be unconsumed and strictly before their own expiry, with scope and authority current.
3. **Disclose or hand off:** Return consumption only after confirmed commit; a request or reservation does not consume. A later unused half remains independently valid if an earlier half expires.
4. **Race / uncertainty:** Concurrent attempts cannot consume the same contributor twice; an unknown outcome is reconciled before repeat. Do not infer valuation or payment settlement.

**Remaining design gate:** Reservation, value, payment terms, transaction/isolation and time precision.

## A29-15 — Read authorised lesson

**Trace:** [[academy-logical-api-message-contracts-batch-v0.1#L28-15 — Read authorised lesson|L28-15]]. **Logical owner:** Curriculum / Entitlements.

1. **Resolve and check:** Authenticate and resolve current account, requested lesson/version, source state, purpose, entitlement or approved preview and independent file permission.
2. **Guard and act:** Read the published version only after all applicable checks; verify current source state at use rather than treating a stored object URL as permission.
3. **Disclose or hand off:** Return the minimum authorised content. First two AG/FDE lessons are free preview for verified email with text/prepared audio, not AI teaching.
4. **Race / uncertainty:** A withdrawn source or unavailable mandatory policy blocks affected content; stale URL/cache cannot establish fresh authority.

**Remaining design gate:** Content delivery, object capability, caching, preview rules and response taxonomy.

## A29-16 — Record learning progress

**Trace:** [[academy-logical-api-message-contracts-batch-v0.1#L28-16 — Record learning progress|L28-16]]. **Logical owner:** Learning.

1. **Resolve and check:** Authenticate learner; resolve account, programme/unit version and attributable activity. Independently establish that the activity qualifies under applicable rules.
2. **Guard and act:** Guard the activity identity and current source version; commit one progress fact with operation result and required trace, or a proven equivalent. Client percentage is not the authority.
3. **Disclose or hand off:** Return only the confirmed progress outcome; no formal assessment pass or completion is implied by a progress write.
4. **Race / uncertainty:** A lost acknowledgement is resolved from the original event; duplicate attempts cannot double-count qualifying activity.

**Remaining design gate:** Qualifying-event rules, source versions, idempotency and correction.

## A29-17 — Create bounded evidence upload

**Trace:** [[academy-logical-api-message-contracts-batch-v0.1#L28-17 — Create bounded evidence upload|L28-17]]. **Logical owner:** Assessment / protected-file service.

1. **Resolve and check:** Authenticate learner and verify current attempt, evidence purpose and permitted declared object characteristics. Check independent file-service authority.
2. **Guard and act:** Create a scoped staging intent and capability only under approved size/type, storage and validation policies. Untrusted bytes stay staged until required inspection and owning-domain linkage.
3. **Disclose or hand off:** Return a protected short-scope upload mechanism if selected; staging or upload is not a formal submission.
4. **Race / uncertainty:** On uncertain capability or upload status inspect staged object identity; do not disclose it to a different actor. A bearer link may remain valid until actual expiry/invalidation.

**Remaining design gate:** Capability type/lifetime, size/type limits, scanning, storage and revocation.

## A29-18 — Finalise assessment submission

**Trace:** [[academy-logical-api-message-contracts-batch-v0.1#L28-18 — Finalise assessment submission|L28-18]]. **Logical owner:** Assessment.

1. **Resolve and check:** Authenticate learner; resolve current attempt, exact staged object versions, readiness/integrity and applicable submission rules at the decision point.
2. **Guard and act:** Guard attempt/version and finalisation identity; commit submission and protected receipt with exact linked evidence and required trace, or a proven equivalent.
3. **Disclose or hand off:** Return an authorised receipt only if the final submission was established. Staged files and a client timestamp are not proof of timely acceptance.
4. **Race / uncertainty:** A timeout or missing evidence requires source reconciliation; no duplicate finalisation, automatic fail or fabricated receipt.

**Remaining design gate:** Cutoff, resubmission, version integrity, inspection and correction.

## A29-19 — Record independent human assessment

**Trace:** [[academy-logical-api-message-contracts-batch-v0.1#L28-19 — Record independent human assessment|L28-19]]. **Logical owner:** Assessment / assigned human.

1. **Resolve and check:** Authenticate current assigned independent human, exact submission, standard and evidence versions. For formal FDE FC1–FC8 verify the ZIP and recorded Professional Review and relevant actual run/test evidence.
2. **Guard and act:** Guard assignment and current decision version; commit the attributable human decision and rationale reference with protected evidence and required trace. An automated recommendation cannot substitute.
3. **Disclose or hand off:** Return only viewer-authorised outcome/fields. Neither automatic average nor a mandatory invented live demo is introduced.
4. **Race / uncertainty:** Revoked/conflicted assessor cannot commit; correction preserves provenance under a separately approved process. Unknown decision is reconciled.

**Remaining design gate:** Human availability, independence/conflict review, evidence and correction.

## A29-20 — Read credential status

**Trace:** [[academy-logical-api-message-contracts-batch-v0.1#L28-20 — Read credential status|L28-20]]. **Logical owner:** Credentials / Qualifications.

1. **Resolve and check:** Authenticate requester or apply a separately approved verification route; resolve exact credential/completion and permitted disclosure purpose.
2. **Guard and act:** Read the independently evidenced completion, credential issuance and delivery states; do not infer one from another.
3. **Disclose or hand off:** Return only allowed fields; project ZIP, recording and private rationale are excluded by default. Qualification does not itself grant an operational role.
4. **Race / uncertainty:** Delivery unknown or failed does not cause duplicate issuance; unavailable source is not confirmation.

**Remaining design gate:** Public verification, field policy, recipient proof and correction/revocation.

## A29-21 — Start persona task

**Trace:** [[academy-logical-api-message-contracts-batch-v0.1#L28-21 — Start persona task|L28-21]]. **Logical owner:** Persona coordination / Auth.

1. **Resolve and check:** Authenticate requester; resolve exact persona, task, purpose, scope, source, consent and current safety control. Verify each recipient/tool independently before transfer or action.
2. **Guard and act:** If an actual persona request is denied, keep it denied and durably record each individual Nex-to-Founder review obligation or a proven equivalent. Missing context or unavailable check is indeterminate, not a fabricated denial.
3. **Disclose or hand off:** For permitted work, record attributable task and required protected trace before dispatch; accepted task is not completed external work.
4. **Race / uncertainty:** Required trace/policy outage blocks affected action. A denial review is not blanket permission; no learner data goes to an unapproved provider or fallback.

**Remaining design gate:** Persona identities, trace durability, provider terms, consent and task statuses.

## A29-22 — Inspect persona task or tool outcome

**Trace:** [[academy-logical-api-message-contracts-batch-v0.1#L28-22 — Inspect persona task or tool outcome|L28-22]]. **Logical owner:** Persona coordination / tool owner.

1. **Resolve and check:** Authenticate viewer; resolve current relationship, task scope, purpose and output classification before reading protected facts.
2. **Guard and act:** Compare task state with separately evidenced tool/provider effect and scoped pause state; a model statement is not proof of external action.
3. **Disclose or hand off:** Return only permitted factual task and effect states with authorised output, treating unknown as unknown.
4. **Race / uncertainty:** A timeout after dispatch remains uncertain until provider evidence resolves it; completed effects are not undone by a later pause.

**Remaining design gate:** External evidence, cancellation guarantees, filtering and recipient permissions.

## A29-23 — Withdraw persona request

**Trace:** [[academy-logical-api-message-contracts-batch-v0.1#L28-23 — Withdraw persona request|L28-23]]. **Logical owner:** Persona coordination / Governance.

1. **Resolve and check:** Authenticate requester and verify withdrawal authority and exact current task/safety state.
2. **Guard and act:** Guard withdrawal and stop unstarted stoppable work; separately record each in-flight remote effect as stopped, completed, unstoppable or unknown based on evidence.
3. **Disclose or hand off:** Return factual state only. Preserve every actual denial’s Nex-to-Founder obligation; withdrawal does not roll back completed effects.
4. **Race / uncertainty:** Resolve remote uncertainty before unsafe retry; scoped pause restart needs Founder approval and fresh checks, never automatic replay.

**Remaining design gate:** Cancellation, in-flight reconciliation, trace retention and restart interface.

## A29-24 — Request support handoff

**Trace:** [[academy-logical-api-message-contracts-batch-v0.1#L28-24 — Request support handoff|L28-24]]. **Logical owner:** Support / Auth.

1. **Resolve and check:** Authenticate actor and resolve exact case, current permitted purpose and limited context; verify learner approval by default or applicable controlled human exception for private conversation access.
2. **Guard and act:** Persist a scoped handoff request and required protected trace or equivalent only when the recipient is independently authorised for each disclosed source.
3. **Disclose or hand off:** Return case/handoff state without exposing transcripts, recordings or unrelated account data by default. Acceptance does not prove completed human support.
4. **Race / uncertainty:** Missing consent, authority or mandatory trace blocks affected disclosure; a human exception does not transfer to a persona.

**Remaining design gate:** Case permission matrix, exception authority, staffing and safe notification.

## A29-25 — Request privacy action

**Trace:** [[academy-logical-api-message-contracts-batch-v0.1#L28-25 — Request privacy action|L28-25]]. **Logical owner:** Privacy / relevant data owners.

1. **Resolve and check:** Accept a restricted request and verify identity or authorised representation, exact account and requested scope before disclosing account-specific facts.
2. **Guard and act:** Record an attributable case and route for qualified legal/privacy review of applicable rights, exemptions, holds and processor/backup obligations; request receipt is not approval of blanket deletion.
3. **Disclose or hand off:** Return only an appropriately authorised acknowledgement and case state. Track primary, derivative, processor and backup outcomes separately.
4. **Race / uncertainty:** A hold or unknown processor response prevents an unsupported full-deletion claim; active legal duties require qualified review rather than indefinite silent delay.

**Remaining design gate:** Proof, representation, legal basis, deadlines, holds, staffing and processor terms.

## Scope and remaining work

These 25 algorithms cover the selected L28 interactions, not every Academy operation or a verified exhaustive requirement inventory. They do not settle physical transaction isolation, API protocol, stable technology versions, detailed infrastructure, operational staffing, legal decisions or executed tests. D-603/604/605, the invitation 168-hour rule, mandatory independent human assessment, privacy and individual persona-denial review remain unchanged. India is the learner-data storage and AI-processing target with the limited fictional-project exception. Complete Tech PMO and obtain explicit Founder approval before development in a separate chat; frontend/onboarding and release remain separate decisions.
