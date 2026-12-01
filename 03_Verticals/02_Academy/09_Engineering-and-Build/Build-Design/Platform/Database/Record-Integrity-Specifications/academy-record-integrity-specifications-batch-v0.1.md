---
title: "Academy — Record Integrity Specifications"
version: "0.1"
status: draft
---

# Record integrity — 25 candidate specifications

> **Later decision update:** [[academy-prestart-credit-india-calendar-decision-v1.0|D-646]] selects the India-time anniversary and leap-day mapping for the specified D-604 credit; earlier statements below that its calendar is undecided are historical. [[academy-credit-redemption-capability-hold-decision-v1.0|D-647]] holds affected redemption until the D-605 committed-effect boundary is enforceable. Trusted removal-time evidence, precision, unknown outcomes and other stated gates remain open. This update does not approve the surrounding draft or execute tests.

**Working approval:** [[academy-record-integrity-specifications-approval-v1.0|D-631]] approves this batch at its stated working scope; physical schema, implementation and verification remain open.

Following [[academy-state-transition-contracts-approval-v1.0|D-630]], these specifications refine the [[academy-physical-design-proposal-batch-v0.1|eight working physical design proposals]], [[academy-state-transition-contracts-batch-v0.1|25 logical transition contracts]] and [[academy-domain-event-contracts-batch-v0.1|event contracts]]. Each identifies candidate fields, key/integrity semantics, ownership, concurrent failure boundaries and an **unexecuted** probe. They are not approved DDL, a selected engine/version, actual tables, complete entity coverage or authority to develop. Logical groupings may map to one, multiple or no physical tables after detailed design; existing controlled requirements and later decisions prevail.

**Further working detail:** [[academy-postgresql-integrity-design-batch-v0.1|25 PostgreSQL integrity strategies]] are approved at working scope (D-639) and propose keys, constraints and concurrency mechanisms; implementation and expiry-at-commit proof remain open.

## Field notation and enforcement discipline

`R` means semantically required **for the stated committed fact**, not that a particular database column is already approved `NOT NULL`. `C` means conditionally required when the described fact exists or the relevant scope applies; unknown must not be treated as an affirmative fact, a default success or an indefinitely valid expiry. Names and identifiers are illustrative; actual types, nullability, relationship enforcement, precision, status enums, index predicates and storage location require approved physical design. References can point across independently owned boundaries and are not automatically SQL foreign keys; provenance must be independently checked.

Candidate keys and uniqueness statements describe needed semantics, not approved index definitions. Use version-aware conditional updates/constraints or an equivalent proven transaction for same-owner races; a count-before-write check or application-only assertion is insufficient where concurrency matters. Cross-domain commits and external effects are independently reconciled. Restrict direct, owner, migration, worker, pooled and privileged database paths; if row-level security is later selected, prove those actual paths rather than assuming owner/superuser coverage. Independently enforce file, API, provider and tool boundaries. Minimise data and keep secrets, raw payment payloads, private chats and assessment evidence out of broad logs or event labels. Retention, correction, legal holds, region, tooling and execution rights remain open.

## D22-01 — Account and context

**Source:** [[academy-physical-proposal-identity-v0.1|Controlled or working design]]. **Logical owner:** Auth.

- **Candidate facts:** `account_ref` R; `category` R; `lifecycle_state` R; `organisation_ref` C for applicable sponsored context; `revision` R. Actor/session references remain distinct.
- **Key and integrity proposal:** Candidate key: opaque account reference. Each account is its own B2C or B2B context; an associated email cannot belong to multiple accounts, and an identity or address claim cannot merge histories.
- **Business / boundary invariant:** Organisation link must resolve under Organisations ownership and current relationship; account revision supports guarded updates, not cross-record authorisation.
- **Access and minimisation:** Auth writes; permitted users and services read only their independently authorised account scope. Avoid addresses, tokens or chat content in the core record.
- **Concurrency / correction:** A shared subject or address must not merge personal and sponsored progress; stale context must not override a revoked relationship.
- **Synthetic probe — unexecuted:** V18-01: revoke sponsored relationship; personal history remains separate and sponsored protected reads require fresh permission.
- **Remaining gate:** Account categories, actual relations, identifier format and physical separation.

## D22-02 — Address association and proof

**Source:** [[academy-physical-proposal-identity-v0.1|Controlled or working design]]. **Logical owner:** Auth.

- **Candidate facts:** `association_ref`, `account_ref`, protected `address_value_ref`, `association_state` R; `comparison_key` C after canonicalisation decisions; `proof_ref` C only when a proof decision exists; `active` R.
- **Key and integrity proposal:** Candidate key association reference; enforce at most two currently associated addresses per account, at most one active and a currently associated address belonging to at most one account. Pending reservation semantics remain undecided.
- **Business / boundary invariant:** Proof must reference this exact association; verify B independently after applicable A-first conditions. Delivering a notice does not establish proof.
- **Access and minimisation:** Restrict address and proof references separately; comparison keys are sensitive and require approved canonicalisation/key management, not an assumed anonymous hash.
- **Concurrency / correction:** Concurrent claims or active switches must be protected by selected atomic/conditional controls; counts checked before a write alone are insufficient.
- **Synthetic probe — unexecuted:** V18-02: A proof cannot verify B; separate valid B proof may succeed if other conditions pass.
- **Remaining gate:** Associated-state predicate, pending uniqueness, proof timing, key protection and correction.

## D22-03 — Role assignment and approved template

**Source:** [[academy-physical-proposal-identity-v0.1|Controlled or working design]]. **Logical owner:** Auth.

- **Candidate facts:** `assignment_ref`, `subject_ref`, `template_version_ref`, `scope_ref`, authorised `assigner_ref`, `effective_evidence` R; `revocation_evidence` C when revoked.
- **Key and integrity proposal:** Candidate key assignment reference. Template version must refer to an approved template; enforce valid scoped assignment transitions with attributable corrections, not an invented global role uniqueness.
- **Business / boundary invariant:** Role grants require an authorised human and exact approved scope. Reporting relationship, qualification and persona suggestion are not assignment authority.
- **Access and minimisation:** Auth and approved assignment actors mutate; ordinary viewers cannot inspect unrelated scopes or grant themselves a template.
- **Concurrency / correction:** A stale grant or cached result must not revive a later revocation; concurrency compares current assignment/version.
- **Synthetic probe — unexecuted:** V18-03: revoked admin cannot read a previously stored sensitive result without fresh authorisation.
- **Remaining gate:** Delegation matrix, overlap rules, effective/revoked precision and retention.

## D22-04 — Organisation and relationship

**Source:** [[academy-physical-proposal-organisation-v0.1|Controlled or working design]]. **Logical owner:** Organisations.

- **Candidate facts:** `organisation_ref`, `review_state`, `revision` R; separate relationship includes `relationship_ref`, `account_ref`, `organisation_ref`, `relationship_state` R and `decision_ref` C for evidenced decisions.
- **Key and integrity proposal:** Candidate keys organisation and relationship refs; enforce valid account/organisation links and state-specific evidence, with no inference from email-domain matching.
- **Business / boundary invariant:** Pending review cannot become verified by time; current active relationship is checked independently before sponsor access.
- **Access and minimisation:** Organisations owns review and relationship changes; protect verification evidence and scope sponsor reads to authorised records.
- **Concurrency / correction:** Older approval or relationship events cannot restore later revoked state; conflicts stay pending for authorised review.
- **Synthetic probe — unexecuted:** An organisation pending review never becomes verified merely because a timer or notification completed.
- **Remaining gate:** Relationship cardinality, verification evidence, exception authority and permitted sponsor fields.

## D22-05 — Seat pool and capacity

**Source:** [[academy-physical-proposal-organisation-v0.1|Controlled or working design]]. **Logical owner:** Organisations.

- **Candidate facts:** `pool_ref`, `organisation_ref`, `programme_offer_scope_ref`, authorised `capacity`, `revision` R; capacity-change evidence C when changed.
- **Key and integrity proposal:** Candidate key pool reference. Capacity derives from approved facts; ensure reserved plus allocated claims never exceed applicable pool capacity using a mechanism proven under concurrency.
- **Business / boundary invariant:** An account or invitation is not itself a capacity unit; one seat may support multiple programme entitlements within the approved model.
- **Access and minimisation:** Only permitted organisation/domain actors mutate the scoped pool; expose aggregates only to authorised viewers.
- **Concurrency / correction:** Competing last-seat claims must contend on the same capacity authority. Unknown capacity blocks new reservation rather than assuming free seats.
- **Synthetic probe — unexecuted:** V18-04: concurrent final-seat requests produce at most one valid reservation.
- **Remaining gate:** Capacity adjustments, pool/offer mapping, isolation and correction.

## D22-06 — Seat claim and entitlement links

**Source:** [[academy-physical-proposal-organisation-v0.1|Controlled or working design]]. **Logical owner:** Organisations.

- **Candidate facts:** `claim_ref`, `pool_ref`, `claim_state`, `revision` R; `invitation_ref` C for reserved issue; `learner_account_ref` C when allocated; programme entitlements linked separately.
- **Key and integrity proposal:** Candidate key claim reference; guard one allocation of an individual capacity unit and enforce valid claim-to-pool and claim-to-invitation relations.
- **Business / boundary invariant:** Reserved → allocated only on valid acceptance; release a pending reservation on winning cancellation/expiry, or an allocated seat only under applicable lifecycle rules.
- **Access and minimisation:** Protect learner and organisation scope; claim data does not confer access to assessment, payment or private conversations.
- **Concurrency / correction:** Acceptance vs expiry/cancel must have one winner; an accepted seat is not freed by a delayed stale expiry. A seat remains while another valid programme entitlement remains.
- **Synthetic probe — unexecuted:** V18-06 and V18-11: terminal race has one winner and removing only AG leaves the FDE seat intact.
- **Remaining gate:** Seat-to-entitlement cardinality, pool adjustment and final-entitlement release rules.

## D22-07 — Invitation and terminal transition

**Source:** [[academy-physical-proposal-organisation-v0.1|Controlled or working design]]. **Logical owner:** Organisations.

- **Candidate facts:** `invitation_ref`, `organisation_ref`, `claim_ref`, `recipient_ref`, programme scope, `issued_at`, `revision`, `state` R; terminal decision/time C on a terminal transition.
- **Key and integrity proposal:** Candidate key invitation reference; source state transition and seat-claim update must be atomically or equivalently guarded; issue/queue establishes the original 168-hour elapsed expiry.
- **Business / boundary invariant:** Accept only strictly before expiry with fresh checks; issue, email delivery and learner acceptance are independent facts.
- **Access and minimisation:** Access only for authorised organisation/recipient; notification payload and delivery evidence are separately protected.
- **Concurrency / correction:** Accept/cancel/expire contend on one pending state; duplicate messages cannot reset the original clock or release an accepted seat.
- **Synthetic probe — unexecuted:** V18-05: issue 1 March 09:00 UTC, expire 8 March 09:00 UTC; acceptance at the boundary is invalid.
- **Remaining gate:** Clock precision, early reissue, time trust and terminal-transition correction.

## D22-08 — Order and payment attempt

**Source:** [[academy-physical-proposal-payment-v0.1|Controlled or working design]]. **Logical owner:** Payments.

- **Candidate facts:** `order_ref`, buyer/scope, approved `offer_ref`, amount/currency evidence, `order_state` R; `attempt_ref` R per attempted payment; provider reference C only when actually known.
- **Key and integrity proposal:** Candidate keys order and attempt references. Bind attempts to exact order and merchant scope; do not impose unreviewed provider event uniqueness or one-attempt policy.
- **Business / boundary invariant:** Order intent and attempted charge do not prove payment, fulfilment or entitlement; client amount and price are not authoritative.
- **Access and minimisation:** Payments and authorised finance access minimum order data; no raw card details, credentials or raw provider payload in ordinary operational logs.
- **Concurrency / correction:** An unknown attempt cannot be reclassified as failed merely to retry; reconcile provider effect before another unsafe charge.
- **Synthetic probe — unexecuted:** V18-07: provider may charge before timeout; local state stays unknown until trusted evidence.
- **Remaining gate:** Provider, offer/valuation, amount/currency evidence, attempt policy and payment terms.

## D22-09 — Payment observation and verified fact

**Source:** [[academy-physical-proposal-payment-v0.1|Controlled or working design]]. **Logical owner:** Payments.

- **Candidate facts:** `observation_ref`, `attempt_ref`, provider-scope/event reference, authenticity result, bounded observed state and observation time R; `verified_fact_ref` C only after validation.
- **Key and integrity proposal:** Candidate key observation reference; provider event dedupe scope must follow selected provider/account contract. A verified fact links correct order, merchant, amount/currency and evidence.
- **Business / boundary invariant:** Verified payment and entitlement fulfilment are separate. Callback time is not automatically actual purchase time; conflicts remain visible.
- **Access and minimisation:** Raw provider evidence is restricted; consumer receives only permitted fact references and must independently check scope.
- **Concurrency / correction:** Duplicates cannot create duplicate verified facts or entitlements; contradictory and out-of-order evidence is reconciled, not silently overwritten.
- **Synthetic probe — unexecuted:** V18-07 and V18-08: duplicate observation yields one fact and failed fulfilment does not undo payment.
- **Remaining gate:** Provider authenticity, event uniqueness, purchase-time proof, retention and finance review.

## D22-10 — Entitlement and activation link

**Source:** [[academy-physical-proposal-entitlements-v0.1|Controlled or working design]]. **Logical owner:** Entitlements.

- **Candidate facts:** `entitlement_ref`, `account_ref`, `programme_version_ref`, state and revision R; organisation and pathway refs C when applicable; `source_fact_ref` R for an evidence-based activation.
- **Key and integrity proposal:** Candidate key entitlement reference; candidate uniqueness must respect actual product scope and correction rules rather than a guessed global account/programme constraint.
- **Business / boundary invariant:** Verified payment can support eligible fulfilment but is not unconditional access; entitlement, programme start and current access check are separate.
- **Access and minimisation:** Entitlements controls writes; readers verify current account, purpose, programme, restrictions and scope independently.
- **Concurrency / correction:** Replay or activation timeout cannot produce duplicate equivalent grant; stale activation cannot override later suspension/removal.
- **Synthetic probe — unexecuted:** V18-08: confirmed payment and failed activation remain separately confirmed/pending.
- **Remaining gate:** Actual offer mapping, activation uniqueness, correction and concurrent fulfilment.

## D22-11 — Original programme start

**Source:** [[academy-physical-proposal-entitlements-v0.1|Controlled or working design]]. **Logical owner:** Entitlements.

- **Candidate facts:** `start_ref`, `entitlement_ref`, `source_type`, source evidence, actual `start_instant`, calculation rule/version and provenance R; expiry C until established from valid evidence.
- **Key and integrity proposal:** Candidate key start reference; enforce one attributable original anchor per entitlement except an explicitly controlled correction, preserving historical provenance.
- **Business / boundary invariant:** Direct AG uses verified purchase, sponsored prepaid AG acceptance, eligible FDE/FQP deliberate initiation; D-603 computes same Asia/Kolkata local date/time next year, Feb 29 → Feb 28, strict expiry.
- **Access and minimisation:** Account/entitlement owner may read only permitted clock details; trusted time and source evidence are independently protected.
- **Concurrency / correction:** Duplicate events cannot reset the anchor; unknown timestamp is not filled from receipt time or migration time.
- **Synthetic probe — unexecuted:** V18-09 and V18-10: FDE start waits for deliberate initiation; leap-day FQP expires at the correct local anniversary.
- **Remaining gate:** Clock precision, trusted source, correction authority and complimentary FQP timing.

## D22-12 — Removal decision and progress basis

**Source:** [[academy-record-contract-credit-v0.1|Controlled or working design]]. **Logical owner:** Organisations / Learning / Entitlements.

- **Candidate facts:** `removal_ref`, entitlement scope, authorised decision, `removed_at`, revision R; progress numerator/denominator, weight version and cutoff evidence C only when established.
- **Key and integrity proposal:** Candidate key removal reference; link one attributable current determination to each applicable removal with controlled correction history, not repeated independent determinations on redelivery.
- **Business / boundary invariant:** Suspension is not removal. Standard applicable bands are ≤20% full, >20–50% half, >50% none using exact basis; D-604 exception has its own scope.
- **Access and minimisation:** Only authorised actors access removal and permitted progress evidence; sponsor reporting does not grant raw assessment records.
- **Concurrency / correction:** Uncertain progress/cutoff remains pending; no inferred cash refund or unrelated entitlement removal. Concurrent changes use source-version checks.
- **Synthetic probe — unexecuted:** V18-12: verified FDE 17/34 is exactly half; preserve exact fraction rather than rounded threshold input.
- **Remaining gate:** Progress cutoff, qualifying unit mapping, corrections, credit valuation and offers.

## D22-13 — Credit origin and fraction

**Source:** [[academy-physical-proposal-entitlements-v0.1|Controlled or working design]]. **Logical owner:** Entitlements.

- **Candidate facts:** `fraction_ref`, origin/removal reference, programme, fraction kind/state and applicable expiry evidence R when issued; FQP pathway C when FQP; D-604 calendar result may remain unresolved before issuance.
- **Key and integrity proposal:** Candidate key fraction reference; preserve each origin, expiry and pathway independently. No generic index may merge later and earlier halves or treat null expiry as valid.
- **Business / boundary invariant:** D-604 full credit is limited to specified paid sponsored FDE bundle or paid sponsored FQP pre-start formal removal with no paid unit completed, expires one year after removal; precise calendar calculation remains open.
- **Access and minimisation:** Organisation/learner views expose only permitted credit facts; do not store arbitrary cash value as an approved term.
- **Concurrency / correction:** Unresolved expiry holds affected issuance/redemption; one unused later half is not expired when another half expires.
- **Synthetic probe — unexecuted:** V18-13 and V18-14: specific exception without fictional start; later unused half retains its own expiry.
- **Remaining gate:** D-604 exact calendar/leap calculation, value, offer, correction and fraction structure.

## D22-14 — Redemption and contributors

**Source:** [[academy-credit-redemption-boundary-decision-v1.0|Controlled or working design]]. **Logical owner:** Entitlements / Payments.

- **Candidate facts:** `redemption_ref`, authorised scope, target programme/pathway, commit instant/state R when committed; separate `contributor_ref` rows bind each fraction and observed expiry.
- **Key and integrity proposal:** Candidate key redemption and contributor identities; guard each fraction against more than one committed consumption and commit all eligible contributors together or none.
- **Business / boundary invariant:** Each contributing fraction must match same programme/pathway and be valid strictly before its own expiry at committed redemption; request or reservation alone is not commitment.
- **Access and minimisation:** Cross-domain payment remains a separate effect; authorise access to recorded results and avoid disclosing unrelated organisation credit.
- **Concurrency / correction:** Concurrent redemptions contend for the same fraction; unknown commit is looked up before retry. Do not invent a reservation or valuation policy.
- **Synthetic probe — unexecuted:** V18-14 and V18-15: exact-expiry request fails to commit, while concurrent reuse consumes at most once.
- **Remaining gate:** Isolation, redemption-to-payment coupling, reservation, pricing and precision.

## D22-15 — Curriculum version and review

**Source:** [[academy-physical-proposal-content-v0.1|Controlled or working design]]. **Logical owner:** Curriculum.

- **Candidate facts:** `source_ref`, `version_ref`, lesson/programme scope, authoritative content reference, author/classification and version state R; `review_ref`/`publication_ref` C after corresponding decisions.
- **Key and integrity proposal:** Candidate keys source/version and review/publication refs; bind review to exact immutable version and require an authorised publication decision for that version.
- **Business / boundary invariant:** Curriculum database owns lesson text; an object or embedding is a derivative, not publication or access authority.
- **Access and minimisation:** Read/write only through authorised content scope and independent file/retrieval checks; do not put restricted lesson content into generic events.
- **Concurrency / correction:** Version update cannot inherit prior approval, and late publication or stale index cannot undo a later withdrawal.
- **Synthetic probe — unexecuted:** A review of V1 followed by a V2 edit cannot authorise publication of V2.
- **Remaining gate:** Author/reviewer roles, source rights, immutability mechanism and programme version transition.

## D22-16 — Learning activity and snapshot

**Source:** [[academy-physical-proposal-content-v0.1|Controlled or working design]]. **Logical owner:** Learning.

- **Candidate facts:** `activity_ref`, account/programme/unit-version scope, qualifying evidence reference and occurrence R; `snapshot_ref`, basis/revision C as a derived view.
- **Key and integrity proposal:** Candidate key activity occurrence and snapshot scope/version; deduplicate the same qualifying occurrence while keeping distinct events and evidence.
- **Business / boundary invariant:** A client assertion alone is not qualifying completion; progress snapshot is not a formal human pass and must not merge B2C/B2B accounts.
- **Access and minimisation:** Access scoped to learner and approved purposes; sponsor reporting must not expose underlying private evidence by default.
- **Concurrency / correction:** Late events and corrections must not overwrite newer authoritative state; lost acknowledgement does not justify duplicate progress.
- **Synthetic probe — unexecuted:** V18-01 and V18-17: separate account progress and one effect after save retry.
- **Remaining gate:** Qualifying events, correction/version policy, cutoff and physical projection.

## D22-17 — Protected file reference

**Source:** [[academy-integration-files-lifecycle-v0.1|Controlled or working design]]. **Logical owner:** Owning domain / file service.

- **Candidate facts:** `object_ref`, `object_version_ref`, owner/purpose, classification and staging/validation state R; integrity and domain linkage C when evidenced.
- **Key and integrity proposal:** Candidate key exact object version reference, not a global public key or access grant; domain linkage must resolve to the exact committed version.
- **Business / boundary invariant:** Upload, scan, domain finalisation and assessment submission are distinct; a bearer URL can outlive permission until expiry unless a selected control enforces revocation.
- **Access and minimisation:** Restrict file access independently by actor, purpose and current source; avoid secrets, raw file contents or broadly enumerable names in logs.
- **Concurrency / correction:** Partial upload or scanner unknown stays unavailable where required; orphan cleanup checks references/holds and cannot race a valid finalisation into deletion.
- **Synthetic probe — unexecuted:** V18-16 and V18-18: cached reference is not access authority; staged bytes are not a submission.
- **Remaining gate:** Object store, scan/size rules, checksum, link lifetime, retention and disposal.

## D22-18 — Assessment submission and version

**Source:** [[academy-physical-proposal-assessment-v0.1|Controlled or working design]]. **Logical owner:** Assessment.

- **Candidate facts:** `submission_ref`, assessment/learner/programme scope, `submission_version_ref`, exact evidence-version references and actual receipt evidence R only for committed submission.
- **Key and integrity proposal:** Candidate key submission and version refs; bind the review to a real committed submission and exact evidence; do not infer a final receipt from an uploaded file.
- **Business / boundary invariant:** Draft/upload, committed submission, eligibility and human review are different facts; timely evidence may be reviewed after expiry under applicable rules.
- **Access and minimisation:** Assessment, learner and authorised independent reviewer have separately governed access; sponsor has no automatic raw evidence access.
- **Concurrency / correction:** Unknown finalisation is reconciled before retry. Correction/resubmission must not silently replace evidence previously considered by a reviewer.
- **Synthetic probe — unexecuted:** V18-18: a staged file with lost finalisation response is not a confirmed accepted receipt.
- **Remaining gate:** Cutoff, receipt precision, version correction and evidence integrity.

## D22-19 — Human reviewer assignment

**Source:** [[academy-human-assessment-assignment-v0.1|Controlled or working design]]. **Logical owner:** Assessment / authorised assignment actor.

- **Candidate facts:** `assignment_ref`, submission/assessment reference, reviewer identity, standard version, assignment status and authority evidence R; revocation/time C when applicable.
- **Key and integrity proposal:** Candidate key assignment reference; assignment must bind exact reviewer and review scope; qualification alone is not proof of a current assignment or independence.
- **Business / boundary invariant:** Reviewer must be authorised and independent under applicable programme rules; no automatic persona or self-assessment decision.
- **Access and minimisation:** Protect reviewer identity and evidence under assessment access rules, rechecking file access at actual handoff.
- **Concurrency / correction:** Revocation/reassignment must defeat stale queued handoff, and concurrent decisions must use current source version.
- **Synthetic probe — unexecuted:** Revoked reviewer cannot open the protected evidence through an old assignment reference.
- **Remaining gate:** Assignment rules, reviewer staffing, conflicts, reassignment and version semantics.

## D22-20 — Human assessment decision

**Source:** [[academy-physical-proposal-assessment-v0.1|Controlled or working design]]. **Logical owner:** Assessment / assigned independent human.

- **Candidate facts:** `decision_ref`, assignment/submission, standard/version, actual human outcome, decision-time evidence and protected rationale/evidence refs R for a committed decision.
- **Key and integrity proposal:** Candidate key decision reference; bind exact evidence versions and preserve attributable corrections rather than overwriting original human action.
- **Business / boundary invariant:** FDE FC1–FC8 human review considers ZIP and recorded Professional Review together with relevant actual run/test evidence; no mandatory live demo or automatic average.
- **Access and minimisation:** Raw evidence and rationale remain protected; a learner or sponsor receives only independently authorised result fields.
- **Concurrency / correction:** Model recommendation cannot substitute for human outcome; missing evidence, stale assignment or unknown commit remains pending/review.
- **Synthetic probe — unexecuted:** V18-19: missing review or no independent decision cannot produce a confirmed human pass.
- **Remaining gate:** Appeal/correction, standard transitions, safe execution and evidence retention.

## D22-21 — Completion evaluation and credential

**Source:** [[academy-physical-proposal-assessment-v0.1|Controlled or working design]]. **Logical owner:** Assessment / Qualifications.

- **Candidate facts:** `completion_ref`, account/programme/version, supporting human outcome and required learning evidence R for verified completion; `credential_ref`/issuance evidence C only after authorised issue.
- **Key and integrity proposal:** Candidate key completion and credential references; guard duplicate issue for the same approved issuance identity while preserving legitimate correction/reissue decisions as separately governed.
- **Business / boundary invariant:** Verified AG completion supports bundle FDE eligibility even with certificate pending; completion, credential issue, delivery and operational role are separate facts.
- **Access and minimisation:** Credential verification exposes only authorised attributes, not private project, review recording or assessment rationale.
- **Concurrency / correction:** Unknown delivery does not create a second issuance; stale completion must be reconciled against corrections before new use.
- **Synthetic probe — unexecuted:** V18-09 and V18-20: pending certificate does not block otherwise eligible FDE and failed delivery does not undo issue.
- **Remaining gate:** Issue/reissue identity, verification fields, role assignment and correction.

## D22-22 — Persona denial and Founder review

**Source:** [[academy-physical-proposal-governance-v0.1|Controlled or working design]]. **Logical owner:** Persona / Governance / Nex / Founder.

- **Candidate facts:** `denial_ref`, task/action/scope, actual denial evidence and source revision R; separate routing attempts and `founder_decision_ref` C when actually recorded.
- **Key and integrity proposal:** Candidate key unique actual denial event; related grouping is separate and cannot replace individual event/obligation records. Duplicate delivery of one event is not a new denial.
- **Business / boundary invariant:** Every actual persona denial stays denied and routes through Nex to Founder for request-specific review. Missing context/technical indeterminate is not actual denial.
- **Access and minimisation:** Protect rationale and task data; permission to view or group reviews is not permission to execute the original task.
- **Concurrency / correction:** Withdrawal stops underlying work but retains review; route failure remains pending. Founder decision does not override consent or permit unverified external execution.
- **Synthetic probe — unexecuted:** V18-21 and V18-22: four distinct denials remain four obligations; revoked consent prevents follow-up.
- **Remaining gate:** Durability, grouping rules, human capacity, route fallback and retention.

## D22-23 — Privacy disposition and holds

**Source:** [[academy-privacy-lifecycle-contract-batch-v0.1|Controlled or working design]]. **Logical owner:** Data owner / authorised privacy operations.

- **Candidate facts:** `case_ref`, verified scope and authorised decision reference R once established; each action has `record_version_ref`, destination category, state and hold check R; external acknowledgement C when known.
- **Key and integrity proposal:** Candidate keys case and per-destination action; distinguish unknown verification, legal decision, hold and processor outcome rather than applying a default delete flag.
- **Business / boundary invariant:** A request is not blanket deletion authority. Source, derivative, processor and backup outcomes remain separate; withdrawal of personalisation does not erase other governed facts automatically.
- **Access and minimisation:** Case contents and evidence require independently authorised restricted access and applicable data-location controls.
- **Concurrency / correction:** A later hold or unknown processor result blocks affected completion; preserve applicable statutory duties and escalation rather than treating pending as a deadline waiver.
- **Synthetic probe — unexecuted:** V18-24: primary removal with missing processor acknowledgement is not completed external deletion.
- **Remaining gate:** Applicable law, representation, retention, deadlines, legal holds, processor duties and staffing.

## D22-24 — Domain work intent and receipt

**Source:** [[academy-physical-proposal-shared-v0.1|Controlled or working design]]. **Logical owner:** Producing and consuming domains.

- **Candidate facts:** `producer_ref`, occurrence identity/type/version, aggregate/source revision, permitted scope and intent state R; consumer receipt has consumer and exact occurrence refs R with effect reference C when committed.
- **Key and integrity proposal:** Candidate uniqueness is producer plus actual event occurrence and, separately, consumer plus occurrence for local receipt; scope and version must be verified. Names are logical, not a global table mandate.
- **Business / boundary invariant:** Commit source fact and required recoverable intent atomically or via proven equivalent; consumer receipt and its local effect likewise. Event payload is not a fresh permission.
- **Access and minimisation:** Minimise and protect event references; no raw secrets, private conversations, assessments or provider payloads in generic events.
- **Concurrency / correction:** Duplicate, delayed or reordered deliveries cannot double-apply or override newer revocation; unknown remote effect is reconciled, not blindly retried.
- **Synthetic probe — unexecuted:** V18-07 and V18-21: duplicate provider event produces no duplicate local effect; distinct denial events remain distinct.
- **Remaining gate:** Queue/broker, dedupe identity scope, retention horizon, transaction mechanism and dead-letter response.

## D22-25 — Operation idempotency and reconciliation

**Source:** [[academy-physical-proposal-shared-v0.1|Controlled or working design]]. **Logical owner:** Owning domain / authorised reconciliation operator.

- **Candidate facts:** `operation_ref`, actor/scope, operation type, request-key reference, request fingerprint and lifecycle R; authoritative outcome ref C when actually known; restricted reconciliation case C for unknown/conflict.
- **Key and integrity proposal:** Candidate unique identity binds key to authorised actor, scope and operation; exact scope, canonical fingerprint and retention must be approved. Changed intent conflicts rather than silently sharing outcome.
- **Business / boundary invariant:** A key, correlation ID or stored result is not authority; reading a prior result requires current permission and local deduplication is not exactly-once remote execution.
- **Access and minimisation:** Avoid raw payloads/secret-bearing key values in generic logs; reconciliation evidence has separate restricted access.
- **Concurrency / correction:** A timeout after a possible commit or remote effect remains unknown until the owning source/provider resolves it; do not send another unsafe external request.
- **Synthetic probe — unexecuted:** V18-03 and V18-07: revoked actor cannot read stored outcome; possible prior charge is not automatically retried.
- **Remaining gate:** Fingerprint, key retention, concurrency, legal retention and escalation authority.

## Completion boundary

These records are scoped design inputs, not exhaustive business inventory, selected technology, implemented schema, executed verification or an overall completion percentage. Programme clocks follow D-603; the invitation uses 168 elapsed hours from issue/queue. D-604's exception and D-605's committed-redemption boundary retain their exact scopes. Mandatory privacy/legal safeguards, independent human assessment, individual actual persona-denial review and Founder-approved restart remain. Technology/version and detailed infrastructure decisions are still required. Explicit Founder approval of completed Tech PMO and separate frontend/onboarding discussion precede development in another chat; release is separately decided.
