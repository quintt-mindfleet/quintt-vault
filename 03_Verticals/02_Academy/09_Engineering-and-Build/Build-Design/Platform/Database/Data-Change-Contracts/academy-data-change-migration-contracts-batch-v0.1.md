---
title: "Academy — Data Change and Migration Contracts"
version: "0.1"
status: draft
---

# Data change and migration — 25 contracts

> **Later decision update:** [[academy-prestart-credit-india-calendar-decision-v1.0|D-646]] selects the India-time anniversary and leap-day mapping for the specified D-604 credit; earlier statements below that its calendar is undecided are historical. [[academy-credit-redemption-capability-hold-decision-v1.0|D-647]] holds affected redemption until the D-605 committed-effect boundary is enforceable. Trusted removal-time evidence, precision, unknown outcomes and other stated gates remain open. This update does not approve the surrounding draft or execute tests.

**Working approval:** [[academy-data-change-migration-approval-v1.0|D-624]] approves this batch at its stated working scope; mappings, approvals, recovery and verification remain open.

Following [[academy-protected-artifact-lifecycle-approval-v1.0|D-623]], this batch refines [[academy-integration-change-sequence-v0.1|delivery and change sequencing]], [[academy-integration-database-integrity-v0.1|database integrity]] and [[academy-protected-artifact-lifecycle-contracts-batch-v0.1|protected-artifact lifecycle]]. It covers initial schema evolution and any later authorised import, backfill, cutover or restoration; it does **not** assert that a production system or legacy dataset exists. Logical contracts and candidate checks are working designs, not approved SQL, a selected engine/tool, executed migration, established staffing, new business policy or permission to develop.

## Common execution envelope — proposal

- The domain owner is authoritative for business meaning; the delivery operator does not acquire user or assessment authority. Record scoped purpose, source/target environment, change version, prior state, owner, approving authority and minimum restricted evidence before any future authorised execution.
- Separate schema version, copied bytes, business record, current permission, external effect and evidence. Use reproducible source-to-target mappings, distinguish unknown from absent, preserve original event IDs and time anchors, and reconcile concurrent changes. A count match by itself is not correctness.
- Validate with synthetic cases before a separately approved operational change; no case below has been run. Unknown commit, provider outcome, missing provenance, invalid control state and incomplete reconciliations remain visible. Do not rerun destructive work or replay external effects merely because a command timed out.
- Security, privacy, legal hold, current withdrawal and controlled decisions apply throughout. Sensitive data must not be copied into unapproved environments; separate nonproduction fixtures from actual learners and external communications. Final controls, approvals and tools remain open.

## M15-01 — Change inventory and authority

**Source:** [[academy-integration-change-sequence-v0.1|Source design]]. **Proposed owner:** Tech PMO / data owner.

- **Inputs and boundary:** Proposed change, source and target scope, controlled requirements, dependencies and approving actor.
- **Authority and invariant:** Classify schema, data, policy, interface and operational impacts; approved working contracts are inputs, not authority to migrate.
- **Proposed mapping or control:** Baseline affected versions, owner, proposed sequence, recovery and verification; record evidence links and unresolved decisions.
- **Failure and recovery:** If authority or scope is unclear, do not execute; separate emergency procedure requires authorised decision.
- **Candidate verification — unexecuted:** A migration proposal conflicts with a locked requirement: controlled requirement wins and the change is held.
- **Remaining gate:** Approval workflow, execution rights and maintenance windows remain open.

## M15-02 — Environment and source inventory

**Source:** [[academy-infra-requirements-data-storage-v0.1|Source design]]. **Proposed owner:** Infra / data owners.

- **Inputs and boundary:** Environment identities, approved sources, data classifications, target and permitted data flows.
- **Authority and invariant:** Prove which source and environment are in scope; do not assume production, existing legacy data or a live import exists.
- **Proposed mapping or control:** Produce a versioned source-to-target inventory and access boundary including processor and backup dependencies.
- **Failure and recovery:** Unknown ownership or data residency blocks the affected transfer; no sensitive data copied to an unapproved environment.
- **Candidate verification — unexecuted:** A source labelled test contains real learner records: classify and stop rather than treating its label as permission.
- **Remaining gate:** Environment design, region, processor terms and data inventory remain open.

## M15-03 — Synthetic fixtures

**Source:** [[academy-local-design-batch-v0.1|Source design]]. **Proposed owner:** Platform test owner / privacy authority.

- **Inputs and boundary:** Test purpose, schema version, synthetic identities and approved nonproduction destination.
- **Authority and invariant:** Use fictitious records and generated credentials, not copied production data; select examples that exercise account and time boundaries.
- **Proposed mapping or control:** Create a repeatable fixture manifest with deterministic references where appropriate and isolated reset procedure.
- **Failure and recovery:** If production-like data is discovered, isolate and escalate according to policy; do not publish or blindly delete required evidence.
- **Candidate verification — unexecuted:** A fixture email accidentally matches a real learner: prevent external delivery and use an approved reserved test domain strategy.
- **Remaining gate:** Fixture tooling, reserved domains, secrets handling and environmental controls remain open.

## M15-04 — Change package compatibility

**Source:** [[academy-integration-api-contracts-v0.1|Source design]]. **Proposed owner:** Domain owner / API consumers.

- **Inputs and boundary:** Old and proposed schema/contract versions, producer and consumer inventory, target deployment plan.
- **Authority and invariant:** Identify readers, writers, workers and external consumers; establish compatibility and independently enforced authorization for each version.
- **Proposed mapping or control:** Propose additive changes before switching consumers and retire old structures only after evidence that required consumers have moved.
- **Failure and recovery:** If old writers cannot represent required new facts, keep the incompatible change gated or use a separately verified transition; do not rely on silent defaults.
- **Candidate verification — unexecuted:** An old consumer ignores a new restriction field: transition cannot permit unrestricted reads.
- **Remaining gate:** Compatibility windows, transport versions and release order remain open.

## M15-05 — Versioned schema execution

**Source:** [[academy-integration-database-integrity-v0.1|Source design]]. **Proposed owner:** Data owner / authorised delivery operator.

- **Inputs and boundary:** Reviewed schema change, dependency version, expected database identity and execution identity.
- **Authority and invariant:** Verify target, privileges, prior schema state and required approval; keep migration privileges separate from application roles.
- **Proposed mapping or control:** Apply ordered, versioned changes with a durable execution result and exact artefact identity, subject to the selected tool and engine.
- **Failure and recovery:** Partial or unknown execution is inspected before retry; do not mark success based only on process exit or rerun destructive SQL blindly.
- **Candidate verification — unexecuted:** Connection drops after a possible commit: inspect actual version and schema before replay.
- **Remaining gate:** Engine, migration tool, locking, privilege and audit implementation remain open.

## M15-06 — Constraints and existing data

**Source:** [[academy-integration-database-integrity-v0.1|Source design]]. **Proposed owner:** Owning domain / database owner.

- **Inputs and boundary:** Candidate constraint, source profile, affected record versions and validation plan.
- **Authority and invariant:** Validate existing data and policy before enforcement; unknown duplicate or invalid facts need resolution, not arbitrary deletion.
- **Proposed mapping or control:** Use a staged compatibility and validation plan that preserves evidence and converges on approved invariants.
- **Failure and recovery:** If validation fails, keep incompatible promotion blocked and open scoped remediation; don't turn an unverified value into an authoritative fact.
- **Candidate verification — unexecuted:** Two associated addresses violate uniqueness: quarantine or remediate under authority rather than choose one by timestamp.
- **Remaining gate:** Constraint timing, remediation authority and target physical model remain open.

## M15-07 — Backfill checkpoint and concurrency

**Source:** [[academy-physical-proposal-shared-v0.1|Source design]]. **Proposed owner:** Owning domain / migration operator.

- **Inputs and boundary:** Source snapshot or stable cursor, transformation version, target scope and progress checkpoint.
- **Authority and invariant:** Use only approved fields and authoritative sources; define handling of writes occurring during the backfill.
- **Proposed mapping or control:** Apply resumable scoped batches with version-aware conditional writes and record counts, rejects and the source watermark.
- **Failure and recovery:** Restart from a durable checkpoint, reconcile possible partial commit and avoid overwriting newer target state; never assume cursor completion proves consistency.
- **Candidate verification — unexecuted:** A newer revocation commits while old grants are backfilled: old state cannot reactivate it.
- **Remaining gate:** Cursor, snapshot isolation, batch size and concurrency mechanism remain open.

## M15-08 — Account isolation mapping

**Source:** [[academy-physical-proposal-identity-v0.1|Source design]]. **Proposed owner:** Auth / data owner.

- **Inputs and boundary:** Account identifiers, account category, scoped owner and verified source associations.
- **Authority and invariant:** Maintain separate B2C and B2B account contexts; address or person matching is not permission to merge histories.
- **Proposed mapping or control:** Map each account to a distinct target reference and document lineage without collapsing identities. A source conflict claiming the same currently associated email across accounts must be held for authorised resolution, not imported as valid.
- **Failure and recovery:** Ambiguous identity mappings remain unresolved under authorised review, with no cross-account access or destructive merge.
- **Candidate verification — unexecuted:** Same learner holds personal and sponsored accounts: migration retains two independent contexts.
- **Remaining gate:** Identifier strategy, proof, mapping review and retention remain open.

## M15-09 — Address and verification evidence

**Source:** [[academy-identity-operation-contracts-batch-v0.1|Source design]]. **Proposed owner:** Auth.

- **Inputs and boundary:** Account, address association state and actual proof/verification records.
- **Authority and invariant:** Preserve associated-address limits and actual proof chronology; invitation delivery does not prove account address verification.
- **Proposed mapping or control:** Transfer verified, pending, released and unknown states only where supported by evidence; preserve association-specific proof references.
- **Failure and recovery:** Conflicting or incomplete proofs are held for approved recovery rather than being inferred from activity or email ownership.
- **Candidate verification — unexecuted:** Address B has no independent proof: do not convert it to verified based on address A.
- **Remaining gate:** Canonicalisation, pending reservations, proof timing and provider migration remain open.

## M15-10 — Roles and scope grants

**Source:** [[academy-physical-proposal-identity-v0.1|Source design]]. **Proposed owner:** Auth / authorised assignment owner.

- **Inputs and boundary:** Assignment, approved role template version, human grant authority, scope and revocation evidence.
- **Authority and invariant:** Reporting relationships, old group membership or successful login do not create private-resource grants.
- **Proposed mapping or control:** Transfer verifiable active assignments and scoped restrictions with source and authorised provenance; re-evaluate current policy at use.
- **Failure and recovery:** Unverifiable, revoked or conflicting assignment does not become active; create a controlled review case.
- **Candidate verification — unexecuted:** Old administrator is revoked before cutover: stale exported grant cannot restore access.
- **Remaining gate:** Assignment mapping, delegations and authority for remediation remain open.

## M15-11 — Organisation seats and invitations

**Source:** [[academy-physical-proposal-organisation-v0.1|Source design]]. **Proposed owner:** Organisations.

- **Inputs and boundary:** Pool capacity, distinct seat claims, invitation issue/queue time, lifecycle and acceptance evidence.
- **Authority and invariant:** Preserve current source state and guard capacity against duplicate allocation; an invitation is not a learner acceptance.
- **Proposed mapping or control:** Maintain invitation identity, reserved/allocated state and original Academy issue/queue instant; expiry is 168 elapsed hours after issue/queue.
- **Failure and recovery:** Resolve accept/cancel/expire races against authoritative state before cutover; delivery failure or migration never restarts the clock.
- **Candidate verification — unexecuted:** An invitation with 167 hours elapsed moves to target: only the original remaining hour remains.
- **Remaining gate:** Clock precision, capacity reconciliation and cutover sequence remain open.

## M15-12 — Payment observations and fulfilment

**Source:** [[academy-physical-proposal-payment-v0.1|Source design]]. **Proposed owner:** Payments / entitlements.

- **Inputs and boundary:** Order, attempt, provider evidence, verified status and existing fulfilment references.
- **Authority and invariant:** Authenticate evidence under the applicable provider contract; order creation, callback arrival and timeout are not proof of payment.
- **Proposed mapping or control:** Map verified payment and fulfilment separately, preserving original transaction identities and factual evidence.
- **Failure and recovery:** Contradictory or unknown provider outcome remains in reconciliation; moving it cannot trigger a second charge or duplicate grant.
- **Candidate verification — unexecuted:** Provider may have charged but source is unknown: import cannot mark failed and automatically recharge.
- **Remaining gate:** Provider contracts, finance review and external evidence access remain open.

## M15-13 — Programme start and expiry

**Source:** [[academy-physical-proposal-entitlements-v0.1|Source design]]. **Proposed owner:** Entitlements.

- **Inputs and boundary:** Programme/account, source type, evidenced purchase or acceptance or deliberate initiation time, rule version.
- **Authority and invariant:** Use the correct approved source for each programme; never create a start from import time or an invitation email.
- **Proposed mapping or control:** Preserve actual original anchor and evaluate programme-year anniversary using Asia/Kolkata, same local date/time, Feb 29 to Feb 28; access is strictly before expiry.
- **Failure and recovery:** Missing anchor or conflicting clock evidence stays unresolved, with affected access decided through authorised process; migration cannot silently extend a year.
- **Candidate verification — unexecuted:** A Feb 29 start maps to Feb 28 next year at the same local time; target cutover time is irrelevant.
- **Remaining gate:** Timestamp precision, historical timezone evidence and correction workflow remain open.

## M15-14 — Removal and credit fractions

**Source:** [[academy-physical-proposal-entitlements-v0.1|Source design]]. **Proposed owner:** Entitlements / authorised commercial owner.

- **Inputs and boundary:** Removal event, verified progress basis, original fractions, programme/pathway and expiry evidence.
- **Authority and invariant:** Preserve threshold and same-programme rules; FQP must retain its original faculty/assessor/combined pathway.
- **Proposed mapping or control:** Carry each fraction and its own expiry and consumption status; D-604 specifies a one-year-after-removal exception only for the specified paid sponsored pre-start cases.
- **Failure and recovery:** Unknown expiry or disputed progress does not become redeemable by assumption; D-605 requires every contributor valid strictly before expiry at committed redemption.
- **Candidate verification — unexecuted:** Two halves have different expiries: after the first expires, the later unused half remains separately available.
- **Remaining gate:** D-604 precise calendar calculation, valuation and reservation remain open.

## M15-15 — Learning progress and versions

**Source:** [[academy-physical-proposal-content-v0.1|Source design]]. **Proposed owner:** Learning / curriculum.

- **Inputs and boundary:** Account, programme/version, qualifying units and evidence basis.
- **Authority and invariant:** Progress follows the correct account and approved unit/version; imported activity is not an automatic formal pass.
- **Proposed mapping or control:** Map attributable events and calculated snapshots with their source/version and cutoff; preserve free-to-paid continuity in the proper account.
- **Failure and recovery:** Unknown unit equivalence or duplicate event is reviewed rather than granting completion; no automatic cross-version migration.
- **Candidate verification — unexecuted:** A personal-account unit is imported alongside sponsored progress: histories stay separate.
- **Remaining gate:** Unit equivalence, completion event and programme version transition remain open.

## M15-16 — Curriculum source and publication

**Source:** [[academy-physical-proposal-content-v0.1|Source design]]. **Proposed owner:** Curriculum.

- **Inputs and boundary:** Authoritative lesson content, exact version, approval/publication evidence and asset references.
- **Authority and invariant:** Database lesson text is authoritative; only the exact reviewed and approved version may be published.
- **Proposed mapping or control:** Transfer source, review, publication and withdrawal as distinct facts with linked asset versions and provenance.
- **Failure and recovery:** Missing approval or mismatched asset holds publication; a withdrawn version is not republished just because it was imported.
- **Candidate verification — unexecuted:** Approval covers v1 but source export contains v2: v2 cannot inherit v1 approval.
- **Remaining gate:** Version mapping, accessibility, publication transition and ownership remain open.

## M15-17 — Assessment evidence and decisions

**Source:** [[academy-physical-proposal-assessment-v0.1|Source design]]. **Proposed owner:** Assessment / independent human reviewer.

- **Inputs and boundary:** Submission receipt, exact evidence versions, reviewer assignment, standard and factual human outcome.
- **Authority and invariant:** FDE independent human must consider the project ZIP and recorded Professional Review together with actual relevant run/test evidence; upload and AI recommendation are not a pass.
- **Proposed mapping or control:** Map accepted submissions, underlying evidence, human assignment and outcome separately with provenance and correction history.
- **Failure and recovery:** Missing evidence, revoked assignment or uncertain source outcome remains unresolved; do not manufacture a human decision or automatic failure.
- **Candidate verification — unexecuted:** A submission has an uploaded ZIP but no recorded review: imported data cannot assert a complete FDE decision.
- **Remaining gate:** Evidence integrity, reviewer records, secure execution and correction policy remain open.

## M15-18 — Qualification and credential

**Source:** [[academy-human-assessment-credential-v0.1|Source design]]. **Proposed owner:** Qualifications / Auth.

- **Inputs and boundary:** Qualification facts, completion decision, issued credential identity and recipient account.
- **Authority and invariant:** Qualification, operational role assignment, credential issuance and delivery are independent; former learner identity must be verified.
- **Proposed mapping or control:** Carry existing credential identity and factual status once; preserve verification scope without importing private evidence into public fields.
- **Failure and recovery:** A missing delivery receipt does not justify issuing a second credential; missing role grant cannot be supplied by qualification alone.
- **Candidate verification — unexecuted:** An FQP completion is present without an assignment: migration must not create an assessor role.
- **Remaining gate:** Credential identity mapping, verification fields and recovery remain open.

## M15-19 — Persona denial and pause state

**Source:** [[academy-physical-proposal-governance-v0.1|Source design]]. **Proposed owner:** Persona / Nex / Founder.

- **Inputs and boundary:** Distinct denial IDs, review intents, request state, pause scope and actual decision evidence.
- **Authority and invariant:** Each actual denial stays denied and routes through Nex to Founder, even if underlying work is withdrawn; indeterminate is not actual denial.
- **Proposed mapping or control:** Preserve every event and individual review obligation, pending routing and request-specific decisions; protect private evidence.
- **Failure and recovery:** If routing cannot be reconciled, keep the obligation pending and the denied operation blocked; pause restart needs Founder approval and fresh checks.
- **Candidate verification — unexecuted:** Four related denials are imported: retain four obligations even if presented as a group.
- **Remaining gate:** Queue transfer, review capacity and evidence retention remain open.

## M15-20 — Consent, withdrawal and holds

**Source:** [[academy-privacy-lifecycle-contract-batch-v0.1|Source design]]. **Proposed owner:** Privacy operations / each data owner.

- **Inputs and boundary:** Current verified consent or permission, withdrawal, lawful hold and disposition records by account and version.
- **Authority and invariant:** Reconcile latest authoritative controls before allowing access or transfer; a historical grant does not override a later withdrawal or hold.
- **Proposed mapping or control:** Transfer separately scoped current restrictions and disposition evidence, minimising personal data and preserving applicable legal duties.
- **Failure and recovery:** If current control state is missing, quarantine affected data; do not claim erasure or permission merely from an old snapshot.
- **Candidate verification — unexecuted:** Backfill snapshot contains old consent but live source has withdrawal: imported personalisation stays disabled.
- **Remaining gate:** Legal review, source-of-truth reconciliation and retention remain open.

## M15-21 — Protected object references

**Source:** [[academy-protected-artifact-lifecycle-contracts-batch-v0.1|Source design]]. **Proposed owner:** File service / domain owner.

- **Inputs and boundary:** Domain reference, object version, classification, lifecycle and integrity evidence.
- **Authority and invariant:** Recheck current ownership, purpose and object existence; an object key or successful byte copy is not a grant or accepted assessment.
- **Proposed mapping or control:** Map references with integrity evidence and source/target identity while leaving files restricted until separately authorised.
- **Failure and recovery:** Missing, corrupt or unverified copies are held and reconciled; never replace a submitted object with a later unrelated version.
- **Candidate verification — unexecuted:** File bytes exist in target but domain reference is missing: it is not treated as a submitted assessment.
- **Remaining gate:** Transfer tooling, checksum, encryption and processor/region approval remain open.

## M15-22 — Derived search indexes

**Source:** [[academy-retrieval-design-files-v0.1|Source design]]. **Proposed owner:** Source owner / retrieval service.

- **Inputs and boundary:** Approved source version, classification, allowed purpose and index provenance.
- **Authority and invariant:** Rebuild or import only admitted sources; each result still needs current source and requester authorization.
- **Proposed mapping or control:** Treat indexes and embeddings as derived, version-bound material, not authority; record lineage and affected source coverage.
- **Failure and recovery:** Unknown withdrawal or source approval blocks affected retrieval; stale index cleanup is tracked separately and cannot justify disclosure.
- **Candidate verification — unexecuted:** An index entry exists for a withdrawn lesson: it is filtered or unavailable even before cleanup finishes.
- **Remaining gate:** Index choice, admission, deletion verification and provider controls remain open.

## M15-23 — Work queues and idempotency history

**Source:** [[academy-worker-execution-contracts-batch-v0.1|Source design]]. **Proposed owner:** Worker / each producing domain.

- **Inputs and boundary:** Committed work identity, state, attempts, consumer receipts and known remote evidence.
- **Authority and invariant:** A queued payload is not current permission; recheck source, authority and any actual external effect before replay.
- **Proposed mapping or control:** Transfer or regenerate only separately authorised recoverable intents with provenance and deduplication history suitable for the selected mechanism.
- **Failure and recovery:** Quarantine uncertain effects and old queues until reconciled; a restored task cannot automatically replay a charge, email or denied persona action.
- **Candidate verification — unexecuted:** A payment job is pending after a remote timeout: cutover does not automatically charge again.
- **Remaining gate:** Queue provider, retention horizon and effect reconciliation process remain open.

## M15-24 — Reconciliation and cutover gate

**Source:** [[academy-integration-database-integrity-v0.1|Source design]]. **Proposed owner:** Domain owners / authorised change authority.

- **Inputs and boundary:** Source and target inventories, scoped totals, failed records, active writes and semantic invariants.
- **Authority and invariant:** Counts are necessary but not proof of correctness; compare per-domain relationships, permissions and factual outcomes under current policy.
- **Proposed mapping or control:** Record signed-off reconciliation evidence, residual exceptions and explicit approval before moving a defined scope to the new path.
- **Failure and recovery:** Unresolved material discrepancies block affected cutover; establish a safe hold or rollback path without concealing statutory obligations.
- **Candidate verification — unexecuted:** Source and target counts match but target has an extra active role: cutover does not pass.
- **Remaining gate:** Acceptance thresholds, approver, downtime and cutover sequencing remain open.

## M15-25 — Rollback and forward recovery

**Source:** [[academy-runbook-backup-restore-and-service-recovery-v1.1|Source design]]. **Proposed owner:** Data owner / authorised recovery operator.

- **Inputs and boundary:** Change version, source/target state, new writes and known external effects after cutover.
- **Authority and invariant:** A schema reversal cannot undo provider charges, delivered messages or disclosed content; preserve current revocations, holds and denial obligations.
- **Proposed mapping or control:** Prefer a verified recovery plan that reconciles post-cutover writes and irreversible effects; quarantine affected scope until its controls are current.
- **Failure and recovery:** If safe rollback is impossible or result is unknown, stop affected operations and invoke authorised forward repair; do not restore old grants or replay external work.
- **Candidate verification — unexecuted:** A charge succeeds after cutover and schema rollback is requested: reconcile the charge rather than initiating it again.
- **Remaining gate:** Backup strategy, RPO/RTO, recovery ownership, drills and approval remain open.

## Scope and release boundary

These 25 contracts are not an exhaustive inventory or a project-completion percentage. Existing D-603 programme-year calculation and invitation 168-hour elapsed rule are distinct; D-604 is limited to its specified paid sponsored pre-start exception, and D-605 applies at committed redemption. D-606 retains the API in Platform initially. Existing required human assessment, privacy obligations and persona-denial review remain. Technology versions, detailed infrastructure, physical design, ownership, actual acceptance evidence and roll-forward/rollback methods require later decisions. Completed Tech PMO and explicit Founder approval precede development in a separate chat; frontend/onboarding and release have separate decisions.
