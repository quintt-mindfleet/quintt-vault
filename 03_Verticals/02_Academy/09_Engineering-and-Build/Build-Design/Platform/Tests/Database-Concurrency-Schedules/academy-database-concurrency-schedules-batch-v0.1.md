---
title: "Academy — Database Concurrency Verification Schedules"
version: "0.1"
status: draft
---

# Database concurrency verification — 25 proposed schedules

> **Later decision update:** [[academy-prestart-credit-india-calendar-decision-v1.0|D-646]] selects the India-time anniversary and leap-day mapping for the specified D-604 credit; earlier statements below that its calendar is undecided are historical. [[academy-credit-redemption-capability-hold-decision-v1.0|D-647]] holds affected redemption until the D-605 committed-effect boundary is enforceable. Trusted removal-time evidence, precision, unknown outcomes and other stated gates remain open. This update does not approve the surrounding draft or execute tests.

**Working approval:** [[academy-database-concurrency-schedules-approval-v1.0|D-640]] approves this batch at its stated working scope; all schedules remain unexecuted and expiry-at-commit proof remains open.

Following [[academy-postgresql-integrity-design-approval-v1.0|D-639]], these schedules turn [[academy-postgresql-integrity-design-batch-v0.1|K30 candidate integrity designs]] into repeatable, controlled transaction interleavings. They identify fixtures, barrier ordering, outcomes and evidence to capture; they are not executed tests, executable harness code, selected PostgreSQL version/isolation/DDL, provider verification, permission for live access or development approval. Controlled sources and later decisions prevail.

## Proposed harness and execution controls

After separately authorised development, use an isolated test database, restricted synthetic fixtures, independent real connections T1/T2/T3, controlled barriers at the specified application/DB boundary and provider simulators; never run against real learner records, charges or unsolicited destinations. Hold each barrier until the competing action is demonstrably at the specified point; record transaction IDs, connection role, actual isolation, lock/statement order, source versions, clock readings, commit/abort acknowledgement and safe final state. Protect credentials, payment details, proof, private conversations and assessment evidence. Inspect authoritative rows via a separately authorised test observer, not only API responses. Run both winner orderings where relevant, including rollback/timeout/worker retry, and require an independent reviewer of the recorded revision, configuration and outcomes. All schedules below are **unexecuted**; their expected outcomes are requirements, not results.

A mockable application clock is useful to test business comparisons, but it cannot establish when a real PostgreSQL commit became durable. A delay, crash, asynchronous commit, remote effect or independently committed authority invalidates assumptions based only on a request timestamp or preflight. If an external dependency or current policy/required protected trace is unavailable, the affected operation remains blocked or indeterminate; do not fabricate an actual denial. Actual persona denials retain individual Nex-to-Founder review. Separate local commits, provider observations, notification delivery and human decisions.

## Evidence on the expiry-at-commit gap

D-605 requires all contributing credit to be valid strictly before its own expiry **when redemption commits**. A transaction acquiring locks and reading a clock before `COMMIT` is not by itself proof that the durable commit occurred before expiry. For a concrete version-specific counterexample, the [PostgreSQL 17 source at commit 2a350f0a](https://github.com/postgres/postgres/blob/2a350f0a3f6883556e53db1a7cf975d87c9b75fa/src/backend/access/transam/xact.c) gets the transaction stop timestamp and writes the commit record before the synchronous `XLogFlush`/transaction commit marking in the shown ordinary commit path. The [same source revision’s configuration documentation](https://github.com/postgres/postgres/blob/2a350f0a3f6883556e53db1a7cf975d87c9b75fa/doc/src/sgml/config.sgml) says `track_commit_timestamp` is off by default and set only at server start. This is evidence about that source revision, **not a selection of PostgreSQL 17**, a guarantee about every version/configuration or a measured runtime result. Neither a transaction-stop timestamp nor a provider acknowledgement alone proves wall-clock durable completion before expiry. `synchronous_commit` and crash/replication semantics require separate review.

Before implementation, define the authoritative meaning and evidence for the actual redemption commit, choose a mechanism that satisfies D-605 without converting a request or reservation into redemption, demonstrate clock trust/precision and delayed-commit/failover behavior, and determine safe reconciliation of unknown outcomes. Do not silently redefine the Founder’s rule or present a pre-commit check, stored PostgreSQL commit timestamp, post-hoc notification or client response as a solution. Until proven, the delayed-commit schedules are **open design gates**, not failed product tests or a claimed compliant implementation. Invitation acceptance has its own strict 168-hour boundary and must independently resolve the corresponding timing gap.

## C31-01 — Account and context

**Trace:** [[academy-postgresql-integrity-design-batch-v0.1#K30-01 — Account and context|K30-01]].

- **Synthetic fixture:** Create distinct direct account A and sponsored account B for the same synthetic person; current B relationship is active.
- **Barrier schedule:** T1 selects B and pauses after reading relationship. T2 revokes B’s relationship and commits. Resume T1, then attempt a protected B read with the selected context; separately read A as its owner.
- **Expected invariant:** The later protected B read is blocked or indeterminate under the selected revocation-consistency contract; A remains distinct. No data merge or deletion is caused by identity matching.
- **Evidence / oracle:** Observe authoritative relationship revision, account IDs, permitted response and protected access trace; independently inspect absence of cross-account mutation.
- **Open before executable verification:** Cross-owner relationship freshness and in-flight read boundary.

## C31-02 — Address association and proof

**Trace:** [[academy-postgresql-integrity-design-batch-v0.1#K30-02 — Address association and proof|K30-02]].

- **Synthetic fixture:** One account A has one associated address; two unused synthetic addresses B and C; a second account X exists.
- **Barrier schedule:** T1 and T2 each add B or C to A concurrently after both have observed one association; separately, T3 and T4 claim the same unused address on A and X. In another run submit A proof and only B delivery evidence.
- **Expected invariant:** At most two associated addresses on A, and a single current owner for the same associated address; A proof and delivery cannot verify B.
- **Evidence / oracle:** Read authoritative association states and protected proof decisions after both commits/aborts; do not print addresses or proof secrets in logs.
- **Open before executable verification:** Associated-state predicate, pending reservation, canonicalisation and physical serialization.

## C31-03 — Role assignment and approved template

**Trace:** [[academy-postgresql-integrity-design-batch-v0.1#K30-03 — Role assignment and approved template|K30-03]].

- **Synthetic fixture:** Human H has an approved scoped delegable grant G and requests a permissible assignment; subject and template version are synthetic.
- **Barrier schedule:** T1 reads G and pauses before assignment commit. T2 revokes G and commits. Resume T1 and try to commit, then request the old result with H after revocation.
- **Expected invariant:** The stale assignment cannot commit without independently current authority; H cannot retrieve a protected stored result merely because it exists.
- **Evidence / oracle:** Compare grant revision, assigner authority at the protected decision, assignment facts and access trace; avoid assuming serialisation across independent owners.
- **Open before executable verification:** Revocation consistency between Auth and the assignment boundary.

## C31-04 — Organisation and relationship

**Trace:** [[academy-postgresql-integrity-design-batch-v0.1#K30-04 — Organisation and relationship|K30-04]].

- **Synthetic fixture:** Organisation O is pending review and has a current relationship R; no verified decision exists.
- **Barrier schedule:** T1 captures pending revision and prepares approval. T2 revokes or supersedes the relevant relationship/review revision and commits. Resume stale T1; separately advance simulated time and deliver a notification.
- **Expected invariant:** A stale approval cannot reverse the committed revocation; time and notification alone do not make pending review verified.
- **Evidence / oracle:** Inspect authoritative organisation/relationship revisions and attributable decision records, not notification status.
- **Open before executable verification:** Exact review authority, relationship-state transition and cross-owner consistency.

## C31-05 — Seat pool and capacity

**Trace:** [[academy-postgresql-integrity-design-batch-v0.1#K30-05 — Seat pool and capacity|K30-05]].

- **Synthetic fixture:** Pool P has capacity one and no claims; two authorised issuers request the last seat.
- **Barrier schedule:** T1 and T2 both read pool P before either attempts a reservation. Release both at the mutation barrier and commit any successful transaction.
- **Expected invariant:** Exactly one reservation commits if both requests are otherwise valid and the service is available; the other conflicts or retries without exceeding capacity. If a dependency fails, at most one commits.
- **Evidence / oracle:** Read pool capacity, reserved/allocated counts and every live claim; counts and claim set must agree after both transactions finish.
- **Open before executable verification:** Pool counter/slot model, transaction isolation and lock protocol for every mutation path.

## C31-06 — Seat claim and entitlement links

**Trace:** [[academy-postgresql-integrity-design-batch-v0.1#K30-06 — Seat claim and entitlement links|K30-06]].

- **Synthetic fixture:** One pending invitation has a reserved claim; a separate allocated claim has two valid programme entitlements.
- **Barrier schedule:** T1 accepts the pending invitation while T2 expires or cancels it; coordinate both after their first state read. Separately T3 removes only one of the two programme entitlements.
- **Expected invariant:** One terminal invitation transition wins and the associated claim is allocated or released once; the allocated seat with one remaining valid entitlement is not released.
- **Evidence / oracle:** Compare invitation terminal state, claim, pool counts and current programme links, including stale-worker attempts.
- **Open before executable verification:** Lock ordering, link cardinality, cancellation rights and cross-domain consistency.

## C31-07 — Invitation and terminal transition

**Trace:** [[academy-postgresql-integrity-design-batch-v0.1#K30-07 — Invitation and terminal transition|K30-07]].

- **Synthetic fixture:** Set issue instant t0 to 2026-01-01T00:00:00Z, expiry to t0 plus 168 elapsed hours; start with a pending reserved invitation.
- **Barrier schedule:** Run separate acceptance attempts just before and exactly at expiry under a controllable test clock. In a second run pause after the last time check until the candidate transaction crosses expiry before commit.
- **Expected invariant:** Exact-boundary or later acceptance cannot be confirmed. An earlier attempt crossing the required acceptance boundary cannot be claimed valid solely from its earlier clock check; expected result remains blocked until the physical boundary is designed.
- **Evidence / oracle:** Record controlled clock readings and the actual authoritative transition/commit evidence separately; assert stale expiry never releases an already valid accepted claim.
- **Open before executable verification:** Prove the actual acceptance/commit-time boundary with trusted clock, transaction and durable evidence; mock time alone cannot do so.

## C31-08 — Order and payment attempt

**Trace:** [[academy-postgresql-integrity-design-batch-v0.1#K30-08 — Order and payment attempt|K30-08]].

- **Synthetic fixture:** Approved synthetic offer has one server-owned price/currency and programme P; operation key K is scoped to a buyer.
- **Barrier schedule:** T1 sends K for P with a bogus client price. Concurrent T2 sends K for a different programme or quantity. In a separate run provider accepts the attempt but response is lost.
- **Expected invariant:** Only approved server-derived offer may establish order terms; K with changed intent conflicts. A remote timeout is unknown and causes no unsafe second charge.
- **Evidence / oracle:** Inspect order, operation fingerprint and provider-simulator attempt IDs separately; no raw payment credentials in test evidence.
- **Open before executable verification:** Offer catalogue, fingerprint semantics, provider idempotency and failure injection.

## C31-09 — Payment observation and verified fact

**Trace:** [[academy-postgresql-integrity-design-batch-v0.1#K30-09 — Payment observation and verified fact|K30-09]].

- **Synthetic fixture:** Synthetic provider simulator has one real attempt and one signed occurrence E with matching merchant, amount and currency.
- **Barrier schedule:** T1 and T2 simultaneously deliver E; T3 sends a forged event or a valid event with a mismatched amount. Deliver an older observation after a newer one.
- **Expected invariant:** At most one verified payment fact for E; forged or mismatched observations cannot establish payment, and order of arrival does not overwrite verified truth without reconciliation.
- **Evidence / oracle:** Inspect restricted observation identities, verified fact, fulfilment intent and separate provider simulator record; never log raw signatures or payloads.
- **Open before executable verification:** Provider identity/authentication semantics, observation ordering and review policy.

## C31-10 — Entitlement and activation link

**Trace:** [[academy-postgresql-integrity-design-batch-v0.1#K30-10 — Entitlement and activation link|K30-10]].

- **Synthetic fixture:** A synthetic order has one verified payment; its entitlement is not active.
- **Barrier schedule:** T1 commits verified payment and required fulfilment intent, then simulate consumer crash before entitlement activation. T2 redelivers the same intent while another worker retries.
- **Expected invariant:** Payment remains verified; at most one authorised matching activation is applied. Failure or unknown source holds fulfilment without charging again.
- **Evidence / oracle:** Inspect payment, producer intent, consumer receipt and entitlement separately; establish exact relation between local effects, no assertion of cross-domain atomicity.
- **Open before executable verification:** Activation identity, durable intent, source freshness and cross-owner consistency.

## C31-11 — Original programme start

**Trace:** [[academy-postgresql-integrity-design-batch-v0.1#K30-11 — Original programme start|K30-11]].

- **Synthetic fixture:** Create four fixtures: direct AG purchase, sponsored prepaid AG acceptance, eligible bundle FDE, and eligible paid FQP. Each has no prior start.
- **Barrier schedule:** For direct AG and sponsored AG process the actual triggering fact; for FDE/FQP concurrently submit two deliberate initiation operations for the same eligible enrolment. Separately open preview without initiation.
- **Expected invariant:** Each qualifying programme has one original start at its specified trigger; duplicate initiation cannot reset it and preview creates no FDE/FQP start. Apply one-year Asia/Kolkata anniversary and Feb 29→Feb 28.
- **Evidence / oracle:** Compare original start source, trusted instant, expiry and operation result; include a leap-day fixture and no-clock-before-trigger check.
- **Open before executable verification:** Enrolment/start identity, timezone implementation/version, time precision and correction.

## C31-12 — Removal decision and progress basis

**Trace:** [[academy-postgresql-integrity-design-batch-v0.1#K30-12 — Removal decision and progress basis|K30-12]].

- **Synthetic fixture:** Synthetic learner has a programme and attributable progress evidence; one fixture is suspended, another has authorised formal removal.
- **Barrier schedule:** T1 snapshots qualifying progress and pauses; T2 attempts to add or correct qualifying evidence around the removal decision. Separately process suspension without a formal removal decision.
- **Expected invariant:** Suspension alone creates no removal or credit. The formal determination uses the approved decision-time evidence/cutoff; if ordering or snapshot is unresolved it remains pending rather than inventing a result.
- **Evidence / oracle:** Compare decision evidence, progress version, effective time, snapshot and separate credit state; identify whichever commit won under the eventually approved cutoff.
- **Open before executable verification:** Business cutoff, correction, human authority and cross-domain consistency.

## C31-13 — Credit origin and fraction

**Trace:** [[academy-postgresql-integrity-design-batch-v0.1#K30-13 — Credit origin and fraction|K30-13]].

- **Synthetic fixture:** Fixtures include paid sponsored FDE before start with no paid unit complete, paid sponsored FQP with original pathway, and an excluded direct/complimentary case.
- **Barrier schedule:** T1 and T2 concurrently process the same valid formal removal and credit determination. Separately evaluate each excluded fixture and a second half with a later expiry.
- **Expected invariant:** At most one credit origin for the same authorised issuance; qualifying sponsored pre-start case receives full same-programme credit, FQP keeps original pathway, and excluded cases do not receive this exception automatically. No fictional start or cash refund.
- **Evidence / oracle:** Inspect removal, decision, credit origin and each fraction with independent expiry; exact D-604 leap/calendar computation stays unresolved.
- **Open before executable verification:** Credit issuance identity, price/value, calendar calculation and excluded-case handling.

## C31-14 — Redemption and contributors

**Trace:** [[academy-postgresql-integrity-design-batch-v0.1#K30-14 — Redemption and contributors|K30-14]].

- **Synthetic fixture:** Two eligible half credits H1/H2 have different expiries; H1 expires at instant E and H2 later. Two independent operation keys compete for the same pair.
- **Barrier schedule:** Run T1 and T2 against H1/H2 concurrently; also start a separate transaction before E, pause after its last time check and let its attempted durable commit cross E. Do not manipulate a production system clock.
- **Expected invariant:** At most one valid consumption; any redemption committed at or after E is invalid under D-605, while unused H2 remains independently valid. A pre-commit clock read is insufficient proof; if the design cannot establish the actual boundary, no supported confirmed redemption may be claimed.
- **Evidence / oracle:** Capture all fraction/redemption states, locks, operation records and separately established authoritative commit-time evidence. A fake application clock or PostgreSQL reported commit timestamp alone cannot prove durable completion before E.
- **Open before executable verification:** A reviewed design must resolve what authoritative commit means and prove strict timing; reservation, expiry computation, settlement and safe recovery remain open.

## C31-15 — Curriculum version and review

**Trace:** [[academy-postgresql-integrity-design-batch-v0.1#K30-15 — Curriculum version and review|K30-15]].

- **Synthetic fixture:** Curriculum version V1 and its manifest are approved; draft V2 differs and is not approved.
- **Barrier schedule:** T1 prepares publication of V1 and pauses. T2 updates the draft or attempts publication of V2 without a matching approval; resume T1.
- **Expected invariant:** V1 can only publish its approved immutable manifest; V2 cannot be silently substituted under V1’s approval.
- **Evidence / oracle:** Inspect approval’s exact version/manifest, published reference and downstream intent independently; content retrieval still checks source authority.
- **Open before executable verification:** Version identity, immutable artifact storage and review decision consistency.

## C31-16 — Learning activity and snapshot

**Trace:** [[academy-postgresql-integrity-design-batch-v0.1#K30-16 — Learning activity and snapshot|K30-16]].

- **Synthetic fixture:** A synthetic learner completes one qualifying activity occurrence E; current snapshot is at version N.
- **Barrier schedule:** T1 and T2 concurrently write the same occurrence E with distinct transport deliveries; T3 rebuilds snapshot from N while a separate authorised correction commits.
- **Expected invariant:** One qualifying occurrence is counted once; a stale snapshot rebuild cannot overwrite a later correction without explicit version-aware reconciliation.
- **Evidence / oracle:** Inspect occurrence identity, source revisions, snapshot basis and protected correction record; no learner answers in general test logs.
- **Open before executable verification:** Occurrence identity, snapshot revision strategy and correction policy.

## C31-17 — Protected file reference

**Trace:** [[academy-postgresql-integrity-design-batch-v0.1#K30-17 — Protected file reference|K30-17]].

- **Synthetic fixture:** A staged synthetic project ZIP has not passed required validation; reviewer R currently has assignment A.
- **Barrier schedule:** T1 attempts to link or serve the ZIP before validation. T2 revokes A before a fresh download capability is issued; separately retain an already issued bearer link for its configured lifetime.
- **Expected invariant:** Unvalidated object is not usable evidence. Revoked reviewer cannot get a fresh authorised link; no claim is made that already downloaded bytes or unexpired bearer links are recalled.
- **Evidence / oracle:** Compare staging/validation, assignment revision, file-domain authorisation and simulated object-provider access; never distribute real learner evidence.
- **Open before executable verification:** Validation and link capability semantics, revocation, storage service and provider behavior.

## C31-18 — Assessment submission and version

**Trace:** [[academy-postgresql-integrity-design-batch-v0.1#K30-18 — Assessment submission and version|K30-18]].

- **Synthetic fixture:** One assessment attempt has required staged object versions; finalisation has not occurred.
- **Barrier schedule:** T1 and T2 submit the same finalisation concurrently; in another run remove readiness of a required object before commit. Simulate lost final response.
- **Expected invariant:** At most one supported finalisation/receipt for the same eligible attempt; missing required evidence cannot yield a confirmed submission. An upload time alone is not a timely receipt.
- **Evidence / oracle:** Inspect attempt revision, final submission, exact evidence versions and receipt; resolve unknown before retry.
- **Open before executable verification:** Finalisation identity, cutoff, readiness consistency and resubmission policy.

## C31-19 — Human reviewer assignment

**Trace:** [[academy-postgresql-integrity-design-batch-v0.1#K30-19 — Human reviewer assignment|K30-19]].

- **Synthetic fixture:** Synthetic reviewer R has an eligible assignment to one submission; no decision exists.
- **Barrier schedule:** T1 loads R’s assignment for a protected evidence handoff and pauses; T2 revokes or changes the assignment and commits; resume T1.
- **Expected invariant:** No new evidence handoff or decision may use the stale revoked assignment without another independently valid current grant; prior transmitted bytes are not claimed recalled.
- **Evidence / oracle:** Inspect current assignment version, handoff/decision records and file access authorization; review logs contain references, not assessment content.
- **Open before executable verification:** Revocation propagation, independent reviewer conflict rules and file path enforcement.

## C31-20 — Human assessment decision

**Trace:** [[academy-postgresql-integrity-design-batch-v0.1#K30-20 — Human assessment decision|K30-20]].

- **Synthetic fixture:** Formal FDE submission includes a project ZIP and recorded Professional Review; the assigned independent human has not yet made a decision.
- **Barrier schedule:** T1 submits an AI pass recommendation without a human decision; T2 attempts human decision with missing relevant actual run/test evidence; then a genuine authorised human records a supported decision in a separate run.
- **Expected invariant:** AI output alone and missing required review evidence cannot establish a human pass. A supported human decision is attributable and a correction does not silently overwrite it.
- **Evidence / oracle:** Inspect assignment, human decision, standard version, both evidence refs, actual run/test evidence and append-only correction provenance.
- **Open before executable verification:** Assessment staffing, evidence retention, independent review and correction policy.

## C31-21 — Completion evaluation and credential

**Trace:** [[academy-postgresql-integrity-design-batch-v0.1#K30-21 — Completion evaluation and credential|K30-21]].

- **Synthetic fixture:** Verified AG completion exists with no credential yet; eligible FDE bundle entitlement exists.
- **Barrier schedule:** T1 checks FDE eligibility while certificate is pending. T2 and T3 concurrently issue the same credential identity; simulate delivery failure after issue.
- **Expected invariant:** Verified completion can support FDE eligibility despite pending certificate; at most one credential for the same approved issuance identity; delivery failure does not undo issue or trigger duplicate issue.
- **Evidence / oracle:** Compare completion, eligibility, issuance identity and delivery attempts separately; no public release of private assessment evidence.
- **Open before executable verification:** Issuance/reissue identity, verification audience and correction.

## C31-22 — Persona denial and Founder review

**Trace:** [[academy-postgresql-integrity-design-batch-v0.1#K30-22 — Persona denial and Founder review|K30-22]].

- **Synthetic fixture:** Four distinct actual-denial occurrences are generated: three related and one unrelated. One task is later withdrawn.
- **Barrier schedule:** T1 persists the four occurrences and obligations; T2 redelivers one occurrence; T3 groups the three related ones and withdraws one underlying task; interrupt route delivery.
- **Expected invariant:** Four individual review obligations remain, not one grouped obligation or five duplicates; withdrawal stops underlying work but does not erase review. Required trace/route outage blocks affected action and is not a fabricated denial.
- **Evidence / oracle:** Inspect protected denial IDs, occurrence dedupe, per-event review intents, grouping, Nex routing and Founder decisions independently.
- **Open before executable verification:** Event durability, review grouping, route recovery, retention and human capacity.

## C31-23 — Privacy disposition and holds

**Trace:** [[academy-postgresql-integrity-design-batch-v0.1#K30-23 — Privacy disposition and holds|K30-23]].

- **Synthetic fixture:** Verified synthetic case targets primary record, derivative and processor copy; a hold may be active and a backup can contain an old grant.
- **Barrier schedule:** T1 prepares a disposition action and pauses before its current-hold check. T2 applies an authorised hold or updates scope. Separately restore an older backup to isolated quarantine with revoked access.
- **Expected invariant:** The current hold blocks affected action, subject to approved consistency semantics. Missing processor acknowledgement prevents a blanket completed-deletion claim; restored old grants stay inaccessible until current controls are reconciled.
- **Evidence / oracle:** Compare decision, hold version, per-destination action and acknowledgement plus quarantine status; do not place private data into evidence.
- **Open before executable verification:** Legal/hold consistency, processor contracts, backup and restore authority.

## C31-24 — Domain work intent and receipt

**Trace:** [[academy-postgresql-integrity-design-batch-v0.1#K30-24 — Domain work intent and receipt|K30-24]].

- **Synthetic fixture:** Producer emits occurrence E to consumer C; downstream remote simulator can accept an action then lose response.
- **Barrier schedule:** T1 commits source fact and required intent. T2/C commits local receipt/effect then crashes before acknowledging delivery. Redeliver E and simulate a remote timeout after a possible send.
- **Expected invariant:** C applies at most one local effect for E under its actual receipt identity. Remote effect stays unknown and is reconciled before unsafe repeat; an event is not current authorisation.
- **Evidence / oracle:** Inspect producer event, intent, consumer receipt, local effect and remote simulator separately; inspect actual access policy at execution.
- **Open before executable verification:** Occurrence scope, receipt transaction, broker behavior, provider idempotency and retention.

## C31-25 — Operation idempotency and reconciliation

**Trace:** [[academy-postgresql-integrity-design-batch-v0.1#K30-25 — Operation idempotency and reconciliation|K30-25]].

- **Synthetic fixture:** Actor A has current permission, operation key K and request intent P; a provider simulator supports a possible remote charge.
- **Barrier schedule:** T1 and T2 concurrently submit K/P; T3 submits K with changed intent Q. After the original outcome is stored, revoke A and request the result; separately lose the provider response.
- **Expected invariant:** At most one local business operation for K/P; K/Q conflicts; revoked A cannot disclose a protected stored result. Possible remote charge is unknown until reconciled, not automatically repeated.
- **Evidence / oracle:** Compare scoped key, secure fingerprint, local transaction/outcome, current permission and independent provider record without storing raw secrets.
- **Open before executable verification:** Key scope, canonicalization, secure fingerprint, retention and remote reconciliation.

## Delivery boundary

These 25 schedules sample the K30 records and are not exhaustive performance, security, recovery or concurrency coverage. They do not select infrastructure or versions, establish staffed operators, pass product tests or approve a complete design. D-603/604/605 and 168-hour invitations retain their scopes; D-604 calendar calculation remains open. The 34-item inventory stays provisional and in progress. Completed Tech PMO and explicit Founder approval precede development in a separate chat; frontend/onboarding and release remain separate decisions.
