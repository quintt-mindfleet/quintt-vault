---
title: "Academy — PostgreSQL Integrity Design"
version: "0.1"
status: draft
---

# PostgreSQL integrity design — 25 candidate strategies

> **Later decision update:** [[academy-prestart-credit-india-calendar-decision-v1.0|D-646]] selects the India-time anniversary and leap-day mapping for the specified D-604 credit; earlier statements below that its calendar is undecided are historical. [[academy-credit-redemption-capability-hold-decision-v1.0|D-647]] holds affected redemption until the D-605 committed-effect boundary is enforceable. Trusted removal-time evidence, precision, unknown outcomes and other stated gates remain open. This update does not approve the surrounding draft or execute tests.

**Working approval:** [[academy-postgresql-integrity-design-approval-v1.0|D-639]] approves this batch at its stated working scope; physical choices and expiry-at-commit proof remain open.

Following [[academy-service-handler-algorithms-approval-v1.0|D-638]], these proposals refine [[academy-record-integrity-specifications-batch-v0.1|D22 records]], [[academy-commit-boundary-specifications-batch-v0.1|T24 commit cuts]], [[academy-record-access-enforcement-contracts-batch-v0.1|P23 access]] and [[academy-service-handler-algorithms-batch-v0.1|A29 handlers]]. They turn logical invariants into concrete candidate keys, constraints and concurrent-write strategies. The approved initial direction is one PostgreSQL database, not a selected version, DDL, schema, migration tool, managed service, isolation level or RLS implementation. Names and illustrative data structures are logical, not actual tables or development authority; a selected alternative must prove equivalent invariants.

**Further working detail:** [[academy-temporal-decision-evidence-contracts-batch-v0.1|25 temporal decision and evidence contracts]] are approved at working scope (D-641) and distinguish time anchors, candidate commit evidence and unresolved implementation gates; they do not redefine D-605.

## Physical-design discipline

Primary keys identify records, not authorisation; foreign keys enforce only co-located references and do not freeze current external authority. Proposed `UNIQUE` and partial unique predicates require explicit semantics for NULLs, lifecycle states, scope and correction. `CHECK` constraints use explicit `NOT NULL` where needed because SQL unknown is not a failing check. PostgreSQL partial-index predicates must use stable row values, not moving wall-clock time; expiry and current authority are checked at the actual protected decision point. Avoid unreviewed triggers/functions or privileged roles that bypass domain checks and trace.

For each cross-row invariant, every permitted mutation path—including workers, migrations and emergency paths—must participate in the same approved locking/conditional-update protocol or a database-enforced equivalent; a read-then-count without serialization is insufficient. Determine lock ordering, transaction boundary, error handling, deadlock/retry policy and appropriate isolation against the eventual schema. Where facts span independent owners, document their consistency and revocation behavior; do not claim atomicity across providers, object stores or independently committed databases. A DB transaction cannot undo a remote action. Unknown local commits and external effects must be reconciled separately before unsafe replay.

Access control, protection of proof and personal data, required protected trace and controlled direct DB/owner/worker/migration paths remain independent obligations. If RLS is selected later, explicitly test actual owner, superuser/BYPASSRLS, security-definer and pooled-session paths. No candidate probe below was executed; concrete version, actual constraints and concurrency behavior require authorised future verification on synthetic data.

## K30-01 — Account and context

**Trace:** [[academy-record-integrity-specifications-batch-v0.1#D22-01 — Account and context|D22-01]]. **Logical owner:** Auth.

- **Candidate relational shape:** Account(account_id PK, category, state, revision, organisation_ref conditional); actor/session and email association stay separate.
- **Proposed database / ownership constraint:** Require supported category/state and category-specific organisation reference by an explicit state constraint; never use person identity or email as the account primary key.
- **Atomicity and concurrency strategy:** Guard changes by account revision; sponsor relationship is independently resolved from its current owner before protected use. A same-person match is not a merge operation.
- **Synthetic probe — unexecuted:** A direct and sponsored account for one person retain distinct keys and histories; revoking sponsor relationship blocks sponsored access without deleting the personal account.
- **Remaining physical-design gate:** Allowed account categories, trusted relationship consistency and correction.

## K30-02 — Address association and proof

**Trace:** [[academy-record-integrity-specifications-batch-v0.1#D22-02 — Address association and proof|D22-02]]. **Logical owner:** Auth.

- **Candidate relational shape:** Association(association_id PK, account_id, protected_address_key, state, active, revision); proof decision is a separate protected record referencing this exact association.
- **Proposed database / ownership constraint:** Candidate partial UNIQUE on protected_address_key for the approved associated-state predicate; another on account_id WHERE active, with explicit non-null and active-implies-associated checks. Address comparison keys require controlled canonicalisation and protection.
- **Atomicity and concurrency strategy:** Serialize add/release/switch by locking account row; after lock count associated addresses and enforce ≤2, then write with unique indexes in the same transaction. Recheck proof B, A-first and current B2B approval at verification.
- **Synthetic probe — unexecuted:** Two concurrent claims of the same address cannot both associate it; two adds cannot create three associations; delivered B message plus A proof cannot verify B.
- **Remaining physical-design gate:** Associated-state and pending reservation predicates, canonicalisation, locking protocol, proof expiry and B2B consistency.

## K30-03 — Role assignment and approved template

**Trace:** [[academy-record-integrity-specifications-batch-v0.1#D22-03 — Role assignment and approved template|D22-03]]. **Logical owner:** Auth.

- **Candidate relational shape:** Assignment(assignment_id PK, subject_ref, approved_template_version_ref, scope_ref, assigner_ref, status, revision); approved template version separately owned.
- **Proposed database / ownership constraint:** Require non-null attributable assigner, version and scope for a committed grant; validate referenced approved version and permitted lifecycle. Do not invent global uniqueness of role titles or subjects.
- **Atomicity and concurrency strategy:** Lock or conditionally update the assignment/version for revoke and correction; independently recheck current assigner delegation at grant and actor authority at each later protected use.
- **Synthetic probe — unexecuted:** A concurrent revoke and stale grant cannot make an old assignment active again; overlap is handled under the applicable delegation model.
- **Remaining physical-design gate:** Template approval linkage, delegation, overlap, versioning and cross-domain authority.

## K30-04 — Organisation and relationship

**Trace:** [[academy-record-integrity-specifications-batch-v0.1#D22-04 — Organisation and relationship|D22-04]]. **Logical owner:** Organisations.

- **Candidate relational shape:** Organisation(organisation_id PK, review_state, revision); Relationship(relationship_id PK, account_ref, organisation_id, state, revision, decision_ref conditional).
- **Proposed database / ownership constraint:** Require organisation/account references and state-dependent decision evidence; use foreign keys only if ownership/deployment permits, otherwise validate and reconcile remote references. Do not infer verification from email domain.
- **Atomicity and concurrency strategy:** Transition pending to verified only with an authorised decision and current revision; conditional updates reject stale approval after revocation.
- **Synthetic probe — unexecuted:** A pending organisation never becomes verified merely because time passes or a notification arrives.
- **Remaining physical-design gate:** Relationship cardinality, evidence model, legal entity changes and cross-owner consistency.

## K30-05 — Seat pool and capacity

**Trace:** [[academy-record-integrity-specifications-batch-v0.1#D22-05 — Seat pool and capacity|D22-05]]. **Logical owner:** Organisations.

- **Candidate relational shape:** Pool(pool_id PK, organisation_ref, offer_scope_ref, capacity, reserved_count, allocated_count, revision) as a candidate aggregate representation.
- **Proposed database / ownership constraint:** Require all counts and capacity non-null and non-negative; enforce reserved_count + allocated_count ≤ capacity. Counts must be reconcilable to authoritative claim records, not treated as independently editable facts.
- **Atomicity and concurrency strategy:** Lock one pool row or use a conditional update on its version/capacity; increment reservation and insert the claim in the same local transaction. Protect all claim/capacity write paths and reconcile counts before release.
- **Synthetic probe — unexecuted:** Two concurrent final-seat claims cannot both commit; lowering capacity below committed claims is rejected or separately resolved, not silently allowed.
- **Remaining physical-design gate:** Count-vs-slot representation, pool/offer mapping, adjustment authority and actual isolation.

## K30-06 — Seat claim and entitlement links

**Trace:** [[academy-record-integrity-specifications-batch-v0.1#D22-06 — Seat claim and entitlement links|D22-06]]. **Logical owner:** Organisations / Entitlements.

- **Candidate relational shape:** Claim(claim_id PK, pool_id, state, invitation_ref conditional, learner_ref conditional, revision); claim-to-entitlement links separately identify programme facts.
- **Proposed database / ownership constraint:** Require state-dependent invitation for a reserved claim and learner for allocated claim; candidate unique active claim per individual capacity unit if units are materialised. Do not assume one entitlement per seat.
- **Atomicity and concurrency strategy:** Guard state transition on expected current state; change reserved/allocated pool counts and claim together, locking pool before claim consistently. Cross-domain entitlement links require separate validated recovery if not local.
- **Synthetic probe — unexecuted:** Acceptance and release cannot both win; removing only one programme does not release the seat while another valid linked entitlement remains.
- **Remaining physical-design gate:** Claim cardinality, unit model, cross-domain consistency and lock ordering.

## K30-07 — Invitation and terminal transition

**Trace:** [[academy-record-integrity-specifications-batch-v0.1#D22-07 — Invitation and terminal transition|D22-07]]. **Logical owner:** Organisations.

- **Candidate relational shape:** Invitation(invitation_id PK, claim_id, state, issue_at, revision, accepted_at conditional, terminal_reason conditional).
- **Proposed database / ownership constraint:** Require original issue_at for pending/terminal issuance; state-dependent accepted_at for accepted and correct winner evidence. A static CHECK cannot enforce that a row is presently unexpired as time advances.
- **Atomicity and concurrency strategy:** Lock the invitation and claim; check pending state and trusted decision time strictly before issue_at plus 168 elapsed hours for acceptance, or at/after it for expiry. Commit the winning transition and matching claim atomically or via proven equivalent. A pre-commit clock read alone does not prove durable acceptance before expiry; the implementation must resolve and verify that timing gap.
- **Synthetic probe — unexecuted:** At the exact 168-hour boundary acceptance fails; a later expiry worker cannot release an already accepted seat. Pause a transaction between the last time check and commit across expiry and verify the approved boundary is not violated.
- **Remaining physical-design gate:** Clock source/precision, evidence for the actual acceptance boundary, lock ordering and cancellation policy.

## K30-08 — Order and payment attempt

**Trace:** [[academy-record-integrity-specifications-batch-v0.1#D22-08 — Order and payment attempt|D22-08]]. **Logical owner:** Payments.

- **Candidate relational shape:** Order(order_id PK, buyer_scope_ref, approved_offer_version_ref, currency, price evidence, state); Attempt(attempt_id PK, order_id, provider_scope_ref, provider_attempt_ref conditional).
- **Proposed database / ownership constraint:** Require positive or otherwise approved amount/currency and immutable approved-offer evidence as applicable; candidate unique provider-scope plus provider-attempt identity only where the provider contract guarantees that identity.
- **Atomicity and concurrency strategy:** Create a local order and operation result under a scoped idempotency guard. A remote provider call is outside the local transaction; record attempt status independently and resolve ambiguity before unsafe repeat.
- **Synthetic probe — unexecuted:** Client-provided lower price does not become the approved amount; a lost provider response cannot be treated as a failed charge.
- **Remaining physical-design gate:** Offer/pricing rules, zero-value offers, provider identifier scope and payment terms.

## K30-09 — Payment observation and verified fact

**Trace:** [[academy-record-integrity-specifications-batch-v0.1#D22-09 — Payment observation and verified fact|D22-09]]. **Logical owner:** Payments.

- **Candidate relational shape:** Observation(observation_id PK, provider_scope, occurrence_id, attempt_ref, observed_status, evidence_ref); VerifiedPayment(payment_id PK, attempt_ref, verified evidence).
- **Proposed database / ownership constraint:** Candidate UNIQUE(provider_scope, occurrence_id) only after verifying actual provider identity semantics; protect raw payload separately. Require correlated authenticated merchant, amount and currency evidence before verified fact.
- **Atomicity and concurrency strategy:** Deduplicate verified occurrence and commit applicable fact plus fulfilment intent locally; separate conflicting/out-of-order observations for reconciliation rather than overwriting stronger evidence by arrival time.
- **Synthetic probe — unexecuted:** A forged or duplicate callback produces no false or duplicate verified payment; remote charge and local observation can remain separately unknown.
- **Remaining physical-design gate:** Signature/provider event guarantees, status ordering, reconciliation and merchant scope.

## K30-10 — Entitlement and activation link

**Trace:** [[academy-record-integrity-specifications-batch-v0.1#D22-10 — Entitlement and activation link|D22-10]]. **Logical owner:** Entitlements.

- **Candidate relational shape:** Entitlement(entitlement_id PK, account_ref, programme_scope, state, source_ref, revision); activation link references verified qualifying source.
- **Proposed database / ownership constraint:** Require attributable source and correct scope for active paid entitlement, but do not assume a single global entitlement per person or transfer between accounts.
- **Atomicity and concurrency strategy:** Guard current entitlement and source evidence when activating. Where payment and entitlement have separate owners, use durable intent and reconciliation; do not claim distributed atomicity.
- **Synthetic probe — unexecuted:** Verified payment with failed activation remains paid and pending fulfilment; a raw callback alone grants nothing.
- **Remaining physical-design gate:** Source ownership, activation identity, multiple entitlements and cross-domain consistency.

## K30-11 — Original programme start

**Trace:** [[academy-record-integrity-specifications-batch-v0.1#D22-11 — Original programme start|D22-11]]. **Logical owner:** Entitlements / Learning.

- **Candidate relational shape:** ProgrammeStart(start_id PK, account_ref, programme_scope, start_kind, start_at, expiry_at, source_evidence_ref, revision).
- **Proposed database / ownership constraint:** Candidate UNIQUE on the approved start identity, e.g. account/programme/eligible entitlement instance, only after re-entry semantics are decided. Require actual start evidence and expiry for committed one-year starts.
- **Atomicity and concurrency strategy:** Conditionally insert the original start after current eligibility checks; calculate D-603 expiry using Asia/Kolkata local anniversary and Feb 29→Feb 28. Replays must return the same confirmed original start.
- **Synthetic probe — unexecuted:** AG direct purchase starts at purchase; sponsored prepaid AG at invitation acceptance; bundle FDE and paid FQP start only at eligible deliberate initiation. Access is valid strictly before expiry.
- **Remaining physical-design gate:** Start identity for repeat enrolment, timezone library/version, precision and correction.

## K30-12 — Removal decision and progress basis

**Trace:** [[academy-record-integrity-specifications-batch-v0.1#D22-12 — Removal decision and progress basis|D22-12]]. **Logical owner:** Programme owner / Learning.

- **Candidate relational shape:** Removal(removal_id PK, account_ref, programme_scope, human_decision_ref, effective_at, progress_snapshot_ref conditional, revision).
- **Proposed database / ownership constraint:** Require the authorised formal decision and its applicable progress evidence for an ordinary determination; explicitly distinguish suspension and D-604 eligible pre-start cases where no start is invented.
- **Atomicity and concurrency strategy:** Guard programme state/revision and snapshot relevant evidence at the decision boundary; calculate and store credit determination separately if ownership or evidence is unresolved.
- **Synthetic probe — unexecuted:** Suspension never becomes formal removal by default; missing ordinary progress evidence does not create a made-up credit outcome.
- **Remaining physical-design gate:** Decision authority, progress cutoff, snapshot correction and pre-start linkage.

## K30-13 — Credit origin and fraction

**Trace:** [[academy-record-integrity-specifications-batch-v0.1#D22-13 — Credit origin and fraction|D22-13]]. **Logical owner:** Entitlements / Commercial.

- **Candidate relational shape:** CreditOrigin(origin_id PK, programme_scope, original_pathway conditional, removal_ref, decision_ref); Fraction(fraction_id PK, origin_id, fraction_kind, expires_at, state, revision).
- **Proposed database / ownership constraint:** A confirmed fraction requires attributable eligible origin, same-programme scope and its own expiry; FQP carries its original pathway. Model eligible full or half explicitly without defaulting unknown expiry.
- **Atomicity and concurrency strategy:** Guard issuance against duplicate origin/decision as defined by approved issuance identity. D-604 grants eligible paid sponsored pre-start cases full credit for one year, but do not pick its unresolved calendar calculation.
- **Synthetic probe — unexecuted:** Suspension or an ineligible pre-start case cannot create credit; one later half retains its own expiry after another half expires.
- **Remaining physical-design gate:** Credit issuance identity, valuation, precise D-604 expiry calculation and correction.

## K30-14 — Redemption and contributors

**Trace:** [[academy-record-integrity-specifications-batch-v0.1#D22-14 — Redemption and contributors|D22-14]]. **Logical owner:** Entitlements / Payments.

- **Candidate relational shape:** Redemption(redemption_id PK, purchase_context_ref, programme_scope, pathway conditional, state); Contributor(redemption_id, fraction_id) with fraction consumption identity.
- **Proposed database / ownership constraint:** UNIQUE(fraction_id) for committed consumption if represented as immutable committed contributor; for reservations or reversals use a separately defined active predicate/ledger and policy. Require a full credit or two eligible halves with matching scope.
- **Atomicity and concurrency strategy:** Lock contributor fractions in deterministic order and verify each is unconsumed and valid at the authoritative redemption commit. Insert redemption and all consumption facts in one transaction or proven equivalent. A clock read before SQL COMMIT is not evidence that the transaction committed before expiry; this candidate does not yet solve that timing gap.
- **Synthetic probe — unexecuted:** Two redemptions cannot consume one fraction; at its expiry a half cannot contribute and the later unused half survives. Pause the transaction after its pre-commit time check until after expiry: it must not be reported as a valid committed redemption.
- **Remaining physical-design gate:** Prove a commit-time enforcement/evidence design satisfying D-605 despite delay between clock check and durable commit; reservation, reversal/correction, settlement, trusted time, physical model and lock ordering remain open.

## K30-15 — Curriculum version and review

**Trace:** [[academy-record-integrity-specifications-batch-v0.1#D22-15 — Curriculum version and review|D22-15]]. **Logical owner:** Curriculum.

- **Candidate relational shape:** CurriculumVersion(version_id PK, source_ref, version_label, content_manifest_ref, lifecycle, review_decision_ref conditional).
- **Proposed database / ownership constraint:** Require an approved human review decision bound to the exact immutable version and manifest before publishing; uniqueness must be scoped to the actual source/version scheme.
- **Atomicity and concurrency strategy:** Guard publication against expected version; publish immutable version reference with decision and recoverable propagation intent. Changed draft requires its own approval, not a silent manifest replacement.
- **Synthetic probe — unexecuted:** A draft edited after review cannot be exposed as the approved version merely by retaining the same source identifier.
- **Remaining physical-design gate:** Version identity, immutable storage, review authority and withdrawal propagation.

## K30-16 — Learning activity and snapshot

**Trace:** [[academy-record-integrity-specifications-batch-v0.1#D22-16 — Learning activity and snapshot|D22-16]]. **Logical owner:** Learning.

- **Candidate relational shape:** Activity(activity_id PK, account_ref, programme_version_ref, unit_version_ref, occurrence_ref, qualification evidence); Snapshot(snapshot_id PK, source_version, basis_ref).
- **Proposed database / ownership constraint:** Candidate UNIQUE on owning source plus real occurrence identity once event semantics are selected; a snapshot is a derived versioned result, not a substitute for evidence.
- **Atomicity and concurrency strategy:** Commit qualifying activity and source revision under a guarded identity; update/rebuild snapshots from authorised facts and protect concurrent duplicate occurrence.
- **Synthetic probe — unexecuted:** Retry after lost acknowledgement cannot double-count an activity; a stale snapshot cannot silently override a later correction.
- **Remaining physical-design gate:** Qualifying event identity, weighting, version migration and correction.

## K30-17 — Protected file reference

**Trace:** [[academy-record-integrity-specifications-batch-v0.1#D22-17 — Protected file reference|D22-17]]. **Logical owner:** Protected-file service / domain.

- **Candidate relational shape:** FileReference(file_id PK, owner_scope_ref, purpose, object_version_ref, validation_state, revision); submission links exact versions separately.
- **Proposed database / ownership constraint:** Require immutable object/version and ownership/purpose for usable evidence; a DB reference cannot validate or revoke external object bytes. Keep sensitive object keys and provider credentials protected.
- **Atomicity and concurrency strategy:** Conditionally move staged to usable only after required validation; verify current domain/file permission when issuing access. Reconcile remote object deletion and DB state separately.
- **Synthetic probe — unexecuted:** Uploaded ZIP without required validation is not ready evidence; revoked reviewer cannot obtain a new authorised link, though an old bearer link may persist.
- **Remaining physical-design gate:** Object versioning, inspection, scan policy, access mechanism and retention.

## K30-18 — Assessment submission and version

**Trace:** [[academy-record-integrity-specifications-batch-v0.1#D22-18 — Assessment submission and version|D22-18]]. **Logical owner:** Assessment.

- **Candidate relational shape:** Submission(submission_id PK, attempt_ref, learner_ref, state, revision, receipt_ref conditional); SubmissionEvidence(submission_id, exact_file_version_ref, purpose).
- **Proposed database / ownership constraint:** Require current attempt and relevant required ready evidence for finalisation; candidate UNIQUE finalisation identity only after resubmission policy is approved. Staging is not final submission.
- **Atomicity and concurrency strategy:** Lock attempt/submission and recheck exact evidence readiness and current authority; commit final transition, linked versions and receipt together or a proven equivalent.
- **Synthetic probe — unexecuted:** Uploaded files before cutoff do not prove a finalisation at cutoff; retry after lost commit cannot create a duplicate final submission.
- **Remaining physical-design gate:** Cutoff, submission/resubmission identity, readiness consistency and external object races.

## K30-19 — Human reviewer assignment

**Trace:** [[academy-record-integrity-specifications-batch-v0.1#D22-19 — Human reviewer assignment|D22-19]]. **Logical owner:** Assessment.

- **Candidate relational shape:** ReviewAssignment(assignment_id PK, submission_ref, human_reviewer_ref, status, independence_evidence_ref, revision).
- **Proposed database / ownership constraint:** Require attributable human and applicable assignment/independence evidence; do not impose unapproved one-reviewer-global uniqueness or let qualification alone imply operational role.
- **Atomicity and concurrency strategy:** Revoke/reassign via guarded revision; decision commit and file handoff recheck current assignment and independent authority. Cross-system revocation must have a documented consistency rule.
- **Synthetic probe — unexecuted:** A revoked reviewer cannot make a new decision or obtain a new protected file through a stale assignment.
- **Remaining physical-design gate:** Reviewer conflicts, assignment overlap, authority freshness and staffing.

## K30-20 — Human assessment decision

**Trace:** [[academy-record-integrity-specifications-batch-v0.1#D22-20 — Human assessment decision|D22-20]]. **Logical owner:** Assessment.

- **Candidate relational shape:** AssessmentDecision(decision_id PK, submission_ref, assignment_ref, standard_version_ref, human_outcome, rationale_ref, evidence_refs, decision_at).
- **Proposed database / ownership constraint:** Require a real assigned independent human decision and immutable versioned evidence. For FDE FC1–FC8, link ZIP, recorded Professional Review and relevant actual run/test evidence; do not require an unapproved live demo or automatic average.
- **Atomicity and concurrency strategy:** Guard assignment/status and submission revision when writing; append attributable correction rather than silently overwriting prior decision. Model recommendation is separate.
- **Synthetic probe — unexecuted:** An AI pass or missing human decision cannot produce a confirmed human pass; concurrent revoked assignment cannot decide.
- **Remaining physical-design gate:** Independence verification, execution environment, corrections, privacy and retention.

## K30-21 — Completion evaluation and credential

**Trace:** [[academy-record-integrity-specifications-batch-v0.1#D22-21 — Completion evaluation and credential|D22-21]]. **Logical owner:** Assessment / Qualifications.

- **Candidate relational shape:** Completion(completion_id PK, account_ref, programme_version_ref, supporting_decision_ref, status); Credential(credential_id PK, completion_ref, issuance_identity, state).
- **Proposed database / ownership constraint:** Require qualifying supported completion evidence. Candidate UNIQUE on approved issuance identity, not blindly on account/programme; correction or reissue has a distinct governed identity.
- **Atomicity and concurrency strategy:** Guard current completion at issue and persist issuance with recoverable notice intent; delivery is independently observed. Verified AG completion is usable for FDE even when certificate pending.
- **Synthetic probe — unexecuted:** Delivery failure does not undo issuance or create a second credential; pending certificate alone does not invalidate verified AG completion.
- **Remaining physical-design gate:** Issue/reissue identity, public verification, correction and delivery policy.

## K30-22 — Persona denial and Founder review

**Trace:** [[academy-record-integrity-specifications-batch-v0.1#D22-22 — Persona denial and Founder review|D22-22]]. **Logical owner:** Governance / Persona.

- **Candidate relational shape:** Denial(denial_id PK, actual_occurrence_ref, task_ref, actor_ref, decision_evidence_ref); ReviewObligation(denial_id, state, Founder_decision_ref conditional), routing attempts separate.
- **Proposed database / ownership constraint:** UNIQUE actual occurrence identity under its producer scope and one obligation per actual denial; related grouping references individual records and cannot replace them. Indeterminate is not an actual denial.
- **Atomicity and concurrency strategy:** Commit actual denial and required review intent/obligation together or via proven equivalent; route through Nex and retain each until request-specific Founder decision. Do not replay withdrawn work.
- **Synthetic probe — unexecuted:** Four distinct denials retain four obligations even if three are grouped; duplicated delivery of one occurrence is not a fifth denial.
- **Remaining physical-design gate:** Occurrence identity, durability, grouping, Nex/Founder routing, retention and trace availability.

## K30-23 — Privacy disposition and holds

**Trace:** [[academy-record-integrity-specifications-batch-v0.1#D22-23 — Privacy disposition and holds|D22-23]]. **Logical owner:** Privacy / data owner.

- **Candidate relational shape:** PrivacyCase(case_id PK, requester_scope, verification_state, decision_ref conditional); Action(action_id PK, case_id, target_version_ref, destination, state, hold_check_ref).
- **Proposed database / ownership constraint:** Do not store blanket deleted=true as proof of all actions. Each authorised action and destination has separate state; unknown processor/backup acknowledgement is not completion.
- **Atomicity and concurrency strategy:** Before each destructive action check current hold and authorised decision; record local outcome and external attempt separately. Restore to quarantine and reapply current restrictions before release.
- **Synthetic probe — unexecuted:** A primary deletion plus missing processor acknowledgement cannot become full completion; restoring an old backup cannot revive revoked access.
- **Remaining physical-design gate:** Legal basis, hold consistency, retention, processor evidence, quarantine and statutory duties.

## K30-24 — Domain work intent and receipt

**Trace:** [[academy-record-integrity-specifications-batch-v0.1#D22-24 — Domain work intent and receipt|D22-24]]. **Logical owner:** Producer / consumer domains.

- **Candidate relational shape:** Intent(producer_scope, occurrence_id, type_version, source_revision, state); Receipt(consumer_scope, producer_scope, occurrence_id, effect_ref conditional).
- **Proposed database / ownership constraint:** UNIQUE producer occurrence identity in its actual scope and UNIQUE(consumer_scope, producer_scope, occurrence_id) for a local receipt; versions and source revision must be checked. Do not make global identity assumptions.
- **Atomicity and concurrency strategy:** Commit originating fact plus required intent locally; consumer commits receipt and local effect together. Recheck current authority/source before protected work; external effect is separately reconciled.
- **Synthetic probe — unexecuted:** Duplicate delivery produces at most one corresponding local effect for that consumer; two genuinely distinct persona denial occurrences remain distinct.
- **Remaining physical-design gate:** Broker, retention horizon, occurrence scope, version handling and remote idempotency.

## K30-25 — Operation idempotency and reconciliation

**Trace:** [[academy-record-integrity-specifications-batch-v0.1#D22-25 — Operation idempotency and reconciliation|D22-25]]. **Logical owner:** Owning domain.

- **Candidate relational shape:** Operation(actor_scope, operation_type, scope_ref, key_ref, fingerprint, state, outcome_ref conditional); ReconciliationCase(case_id PK, operation_ref, remote_attempt_ref conditional, state).
- **Proposed database / ownership constraint:** Candidate UNIQUE(actor_scope, operation_type, scope_ref, key_ref) after precise tenant/key semantics are approved. Canonical fingerprint binds intent without exposing secrets; different intent with same key conflicts.
- **Atomicity and concurrency strategy:** Atomically claim key and commit or recover outcome in the owning boundary; require current authority to read outcome. Protect concurrent first claims, and reconcile unknown remote outcome before unsafe retry.
- **Synthetic probe — unexecuted:** Same key/different payload conflicts; revoked caller cannot read stored sensitive result; potential charge after timeout is not automatically repeated.
- **Remaining physical-design gate:** Canonicalisation, secure fingerprint, scope, retention, concurrency and reconciliation authority.

## Decision and delivery boundary

The 25 selected logical records are not the full data inventory. Validate actual PostgreSQL version/support, schema, grants, index predicates, physical transaction isolation, deployment and measurements before implementation. D-603/604/605 and the 168-hour invitation rule retain their defined scopes; the precise D-604 credit-expiry calculation is still open. Mandatory privacy/legal safeguards, independent human assessment, individual actual-denial review and Founder-approved restart are unchanged. The 34 provisional Tech PMO items remain in progress; completed Tech PMO requires explicit Founder approval before development in a separate chat. Frontend/onboarding and release are separate decisions.
