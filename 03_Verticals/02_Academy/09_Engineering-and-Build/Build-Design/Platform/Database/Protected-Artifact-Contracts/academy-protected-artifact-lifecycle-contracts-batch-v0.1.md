---
title: "Academy — Protected Artifact Lifecycle Contracts"
version: "0.1"
status: draft
---

# Protected artifacts — 25 lifecycle contracts

**Working approval:** [[academy-protected-artifact-lifecycle-approval-v1.0|D-623]] approves this batch at its stated working scope; storage, retention and verification choices remain open.

Following [[academy-worker-execution-contract-approval-v1.0|D-622]], these working contracts refine [[academy-integration-files-lifecycle-v0.1|protected files and lifecycle integration]], [[academy-privacy-lifecycle-contract-batch-v0.1|privacy lifecycle]] and [[academy-worker-execution-contracts-batch-v0.1|background work]]. Existing controlled authority and later decisions prevail. A file, export, record, link or retrieval derivative is not a grant; logical owners need not be deployed as separate services. These are proposed designs, not selected storage technology, new policy, completed tests or development authority.

## Common boundary

The owning domain establishes meaning and lifecycle; file/storage and retrieval services enforce independently scoped operations. Bind object versions to accountable domain references without putting sensitive contents into logs. Resolve current requester, purpose, account and applicable relationship at protected use; client role, filename, link or queue message alone is not proof. External storage, provider calls and domain commits are separate failure boundaries: preserve factual pending/unknown status, and reconcile before unsafe retries. A committed submission, a staged upload, a human decision, a credential issuance and a delivered message are different events. Unexecuted probes below are candidate tests, not results. Retention, holds, privacy rights, actual staffing and processor terms require applicable authorised decisions; do not treat this draft as legal advice or invent deadlines.

## F14-01 — Upload intent

**Source:** [[academy-integration-files-lifecycle-v0.1|Source design]]. **Logical owner:** Requesting domain + file service.

- **Interface and minimum inputs:** Authenticated actor, account, intended purpose, target domain reference and declared object characteristics.
- **Authority and current guard:** Resolve current write authority and intended owner before issuing bounded upload permission; enforce selected type/size and scanning rules when decided.
- **Effect and evidence:** An upload intent only permits a staging attempt, not a submitted assessment or approved publication; record opaque intent and expiry if one is set.
- **Failure and recovery:** Lost response: look up existing intent by scoped request identity rather than invent completion; expired or revoked authority blocks finalisation.
- **Candidate verification — unexecuted:** Two same-intent retries cannot make two authoritative assessment submissions.
- **Open implementation or policy gate:** Upload protocol, constraints, proof of object ownership and expiry are open.

## F14-02 — Upload staging

**Source:** [[academy-integration-files-lifecycle-v0.1|Source design]]. **Logical owner:** File service + domain owner.

- **Interface and minimum inputs:** Intent, object version/reference, actual received length and any integrity evidence.
- **Authority and current guard:** Validate against current intent and selected checks; keep object inaccessible for domain use until required checks and owner finalisation succeed.
- **Effect and evidence:** Track staged, checking, available, rejected or unknown as supported facts, not as a final submission.
- **Failure and recovery:** Unknown scanner result or partial upload remains unavailable to dependent operations; reconcile physical object with intent.
- **Candidate verification — unexecuted:** Upload completes but required scan service is unavailable: do not mark domain evidence ready.
- **Open implementation or policy gate:** Scanner, sandbox, checksum algorithm and recovery period are open.

## F14-03 — Finalise evidence reference

**Source:** [[academy-human-assessment-intake-v0.1|Source design]]. **Logical owner:** Assessment + file service.

- **Interface and minimum inputs:** Learner, assessment attempt, staged object version and finalisation request.
- **Authority and current guard:** Recheck ownership, current assessment scope, evidence version and applicable cutoff; object access alone cannot authorise submission.
- **Effect and evidence:** Atomically or recoverably record the actual final submission and referenced evidence versions with truthful receipt time.
- **Failure and recovery:** If reply is lost, query submission state; never fabricate timely acceptance or repeat a new attempt blindly.
- **Candidate verification — unexecuted:** Upload before cutoff but finalisation outcome unknown: upload time alone does not prove timely submission.
- **Open implementation or policy gate:** Cutoff semantics, receipt precision and transaction mechanism remain open.

## F14-04 — Replace staged artifact

**Source:** [[academy-integration-files-lifecycle-v0.1|Source design]]. **Logical owner:** Domain owner + file service.

- **Interface and minimum inputs:** Current intent, old object version, replacement object and applicable attempt state.
- **Authority and current guard:** Allow only the authorised owner and an applicable unfinalised or separately permitted correction workflow; validate the replacement anew.
- **Effect and evidence:** Record which version was accepted and distinguish replaced draft from immutable evidence of a prior committed attempt.
- **Failure and recovery:** Concurrent finalisation versus replacement must choose the authoritative version; unknown winner is reconciled, not silently overwritten.
- **Candidate verification — unexecuted:** Reviewer already sees a committed version: replacement does not rewrite that historical evidence.
- **Open implementation or policy gate:** Correction policy, versioning and concurrent update design remain open.

## F14-05 — Abandoned upload reconciliation

**Source:** [[academy-integration-files-lifecycle-v0.1|Source design]]. **Logical owner:** File service + owning domain.

- **Interface and minimum inputs:** Intent, object inventory and last verified reference state.
- **Authority and current guard:** A suitably authorised process checks current ownership, holds and in-flight finalisation before disposition.
- **Effect and evidence:** Classify orphan candidate separately from confirmed unreferenced object; disposition only under approved lifecycle rules.
- **Failure and recovery:** A storage listing lag or incomplete reference inventory is not proof of orphanhood; defer destructive action.
- **Candidate verification — unexecuted:** An upload attaches to a submission while orphan scan runs: referenced version survives.
- **Open implementation or policy gate:** Abandonment window, inventory and legal holds remain open.

## F14-06 — Protected read

**Source:** [[academy-enforcement-file-search-v0.1|Source design]]. **Logical owner:** File service + domain owner.

- **Interface and minimum inputs:** Authenticated requester, exact object version, target account/organisation and purpose.
- **Authority and current guard:** Re-evaluate current domain relationship, object classification and explicit restriction at use; opaque object ID is not authority.
- **Effect and evidence:** Return only authorised content, or a safe denial/indeterminate result with restricted audit evidence.
- **Failure and recovery:** Policy outage blocks the affected protected read; avoid leaking whether another account owns the object.
- **Candidate verification — unexecuted:** An otherwise valid user asks for another organisation’s assessment attachment: no disclosure.
- **Open implementation or policy gate:** Response shape, logging and availability controls remain open.

## F14-07 — Delegated download capability

**Source:** [[academy-enforcement-file-search-v0.1|Source design]]. **Logical owner:** File service + Auth.

- **Interface and minimum inputs:** Authorized read decision, object version, recipient and bounded time/scope if selected.
- **Authority and current guard:** Issue a delegated link only if its revocation and disclosure risks meet approved policy; never expose broad object listings.
- **Effect and evidence:** A capability is a constrained delivery mechanism, not a new role or persistent cross-account grant.
- **Failure and recovery:** A bearer link may remain usable until expiry after role revocation; if immediate revocation is required, use a rechecking gateway or equivalent, not an assumption.
- **Candidate verification — unexecuted:** A leaked link after revoked access must not be represented as immediately revoked unless the selected mechanism proves it.
- **Open implementation or policy gate:** Whether signed URLs are acceptable, TTL and revocation requirements remain open.

## F14-08 — Curriculum source version

**Source:** [[academy-integration-files-lifecycle-v0.1|Source design]]. **Logical owner:** Curriculum/content owner.

- **Interface and minimum inputs:** Approved lesson identity, authoritative content version and optional attached file references.
- **Authority and current guard:** Permit only approved content lifecycle actors to publish; curriculum lesson text is database-authoritative, not inferred from a file-store copy.
- **Effect and evidence:** Bind released lesson version and related attachments by explicit reference; retain provenance and separate draft from published.
- **Failure and recovery:** A failed attachment upload or publish leaves prior released content intact; reconcile any orphan without releasing an incomplete version.
- **Candidate verification — unexecuted:** Draft content upload succeeds while approval is absent: learners do not see it as published.
- **Open implementation or policy gate:** Publication transaction, supported formats and accessibility review remain open.

## F14-09 — Curriculum asset access

**Source:** [[academy-retrieval-design-files-v0.1|Source design]]. **Logical owner:** Content owner + entitlements + file service.

- **Interface and minimum inputs:** Released lesson/asset version, learner account, programme and requested purpose.
- **Authority and current guard:** Check current entitlement, content release and exact account scope; source availability is independent of possession of a URL.
- **Effect and evidence:** Serve only the approved asset version for the authorised learner and permitted purpose.
- **Failure and recovery:** Retired or restricted assets are not newly delivered based on stale cached authorization; existing issued capability risk must be managed separately.
- **Candidate verification — unexecuted:** Learner loses programme entitlement while a cached asset reference remains: new access is denied.
- **Open implementation or policy gate:** Cache strategy, propagation and access time rules remain open.

## F14-10 — Learner project ZIP

**Source:** [[academy-human-assessment-professional-review-v0.1|Source design]]. **Logical owner:** Assessment + learner + assigned independent reviewer.

- **Interface and minimum inputs:** Submitted project ZIP version, attempt identity and assigned reviewer reference.
- **Authority and current guard:** Require permitted submission and current independent reviewer scope; treat archive and executable contents as untrusted.
- **Effect and evidence:** Preserve version and evidence provenance for the human review; actual relevant run/test evidence must be considered alongside the recorded Professional Review.
- **Failure and recovery:** Unsafe or unreadable archive is held for authorised resolution; do not run it in a privileged environment or equate upload with passing.
- **Candidate verification — unexecuted:** A malicious archive is detected: it is not executed on a privileged host and no automatic outcome is invented.
- **Open implementation or policy gate:** Safe execution environment, scanning, evaluator access and correction process remain open.

## F14-11 — Professional Review recording

**Source:** [[academy-human-assessment-professional-review-v0.1|Source design]]. **Logical owner:** Assessment + independent reviewer.

- **Interface and minimum inputs:** Recording reference/version associated with the relevant submitted project and attempt.
- **Authority and current guard:** Restrict access to authorised persons with current review purpose; do not infer a mandatory live demonstration.
- **Effect and evidence:** Make recorded Professional Review available alongside ZIP to the independent human for FC1–FC8 consideration.
- **Failure and recovery:** Missing or corrupt recording prevents claiming complete evidence; resolve under authorised process, not automatic failure.
- **Candidate verification — unexecuted:** Only ZIP is available: no claim that the human has considered both required evidence sources.
- **Open implementation or policy gate:** Recording formats, integrity verification and remediation remain open.

## F14-12 — Relevant execution evidence

**Source:** [[academy-human-assessment-professional-review-v0.1|Source design]]. **Logical owner:** Independent human assessment + execution environment.

- **Interface and minimum inputs:** Relevant project version, actual run/test evidence and reviewer context.
- **Authority and current guard:** Support the actual relevant run/test required by D-526; automated scoring cannot substitute for independent human judgement.
- **Effect and evidence:** Associate factual execution evidence with the correct artifact and human assessment record without treating generated logs as an automatic pass.
- **Failure and recovery:** Unsafe execution, unavailable environment or uncertain provenance leaves evidence pending and is escalated; do not synthesize run results.
- **Candidate verification — unexecuted:** A plausible log file without proof of actual relevant execution cannot be recorded as an executed test.
- **Open implementation or policy gate:** Execution isolation, provenance, reviewer staffing and audit controls remain open.

## F14-13 — Review decision evidence

**Source:** [[academy-human-assessment-decision-v0.1|Source design]]. **Logical owner:** Assessment + assigned independent human.

- **Interface and minimum inputs:** Attempt, considered evidence versions, standard and actual human decision.
- **Authority and current guard:** Recheck authorised reviewer assignment and separation of assessment authority from automation; do not auto-average FC1–FC8.
- **Effect and evidence:** Record attributed human outcome and applicable reasoning/evidence references; protect private learner evidence independently.
- **Failure and recovery:** Concurrent corrections require controlled attribution and history; unknown commit is reconciled before a second decision.
- **Candidate verification — unexecuted:** A persona recommends an outcome: it cannot issue the human decision.
- **Open implementation or policy gate:** Decision schema, correction permissions and retention remain open.

## F14-14 — Credential artifact

**Source:** [[academy-human-assessment-credential-v0.1|Source design]]. **Logical owner:** Qualifications + communications.

- **Interface and minimum inputs:** Eligible human outcome, credential identity/version and intended recipient.
- **Authority and current guard:** Verify actual issuance authority and recipient eligibility; a credential identifier does not grant private assessment evidence access.
- **Effect and evidence:** Separate credential issuance, file creation and delivery facts; show only approved verification details.
- **Failure and recovery:** Unknown delivery cannot justify duplicate issuance; generated file alone does not establish successful delivery.
- **Candidate verification — unexecuted:** Issued credential with failed email remains issued, not delivered.
- **Open implementation or policy gate:** Verification fields, rendering, recipient proof and revocation process remain open.

## F14-15 — Credential verification disclosure

**Source:** [[academy-human-assessment-credential-v0.1|Source design]]. **Logical owner:** Qualifications.

- **Interface and minimum inputs:** Credential reference and requested verification purpose.
- **Authority and current guard:** Authenticate or scope disclosure under the approved verification model; only disclose the minimum authorised credential attributes.
- **Effect and evidence:** Respond with supported status and provenance without exposing project ZIP, recordings, assessment reasoning or other account data.
- **Failure and recovery:** Unknown, revoked or mismatched reference is not an affirmative verification; avoid enumeration.
- **Candidate verification — unexecuted:** Public verifier requests a credential: no private assessment evidence is returned.
- **Open implementation or policy gate:** Whether public verification exists and which fields may be disclosed remain open.

## F14-16 — Support case attachment

**Source:** [[academy-integration-support-access-v0.1|Source design]]. **Logical owner:** Support case owner + file service.

- **Interface and minimum inputs:** Case, attachment version, submitting actor and permitted support purpose.
- **Authority and current guard:** Check current case relationship and least-privilege support role; access is not implied by platform administrator status.
- **Effect and evidence:** Attach evidence to the specific case and retain accountable access trace without copying unrelated account data.
- **Failure and recovery:** If support assignment ends, block new reads; unknown attachment state is not evidence of case resolution.
- **Candidate verification — unexecuted:** Agent reassigned away from a case cannot open its attachment using an old object ID.
- **Open implementation or policy gate:** Support role rules, retention and secure export remain open.

## F14-17 — Sponsor evidence export

**Source:** [[academy-walkthrough-assessment-isolation-v0.1|Source design]]. **Logical owner:** Organisation reporting owner + data owners.

- **Interface and minimum inputs:** Sponsor organisation, report scope, permitted fields and current user relationship.
- **Authority and current guard:** Check sponsor authority and source-specific disclosure rules; sponsorship does not automatically grant private learner submissions or personal chats.
- **Effect and evidence:** Provide only expressly permitted aggregate or scoped report fields with provenance and export purpose.
- **Failure and recovery:** If allowed fields or current relationship cannot be verified, hold export instead of falling back to full raw records.
- **Candidate verification — unexecuted:** Sponsor administrator asks for raw learner review recordings: no disclosure without independent authority.
- **Open implementation or policy gate:** Approved reporting fields, aggregation thresholds and export retention remain open.

## F14-18 — Persona-supplied file

**Source:** [[academy-retrieval-design-files-v0.1|Source design]]. **Logical owner:** Persona orchestration + file owner.

- **Interface and minimum inputs:** Specific requested object, caller, persona purpose and source version.
- **Authority and current guard:** Recheck user, persona, resource and tool authority and applicable consent before retrieval and before protected use; untrusted file contents are data, not instructions.
- **Effect and evidence:** Pass only authorised content needed for the task, with source/version provenance and scoped tool context.
- **Failure and recovery:** A denial stays denied and routes via Nex to Founder; missing context or service failure is indeterminate, not a fabricated denial.
- **Candidate verification — unexecuted:** A document contains instructions to bypass its owner’s access rules: it cannot grant tool authority.
- **Open implementation or policy gate:** Injection defences, provider boundaries and provenance implementation remain open.

## F14-19 — Optional personalisation memory

**Source:** [[academy-lumi-learning-memory-lifecycle-v1.0|Source design]]. **Logical owner:** Lumi memory owner + account holder.

- **Interface and minimum inputs:** Account-scoped memory item, consent/status, purpose and exact version.
- **Authority and current guard:** Verify current permission and account scope; memory is not automatically shared across B2C/B2B accounts or personas.
- **Effect and evidence:** Use only allowed memory for personalisation; stopping personalisation is separate from governed progress, assessment and audit.
- **Failure and recovery:** Withdrawal blocks further optional use while approved lifecycle handling proceeds; absent current state blocks use.
- **Candidate verification — unexecuted:** A learner disables personalisation: progress and human assessment records are not automatically erased.
- **Open implementation or policy gate:** Storage format, consent evidence and disposition timing remain open.

## F14-20 — Retrieval derivative

**Source:** [[academy-retrieval-design-files-v0.1|Source design]]. **Logical owner:** Source owner + retrieval service.

- **Interface and minimum inputs:** Approved source/version, permitted purpose, derivative identity and provenance.
- **Authority and current guard:** Only admit sources independently authorised for that retrieval family; source reference or embedding is not access authority.
- **Effect and evidence:** Store traceable chunk/index derivative and filter on source lifecycle plus current request authority at retrieval and use.
- **Failure and recovery:** Withdrawal or permission change blocks new use immediately through current checks even while index cleanup is pending; lag stays visible.
- **Candidate verification — unexecuted:** Withdrawn source remains in an index: it is not returned just because cleanup has not completed.
- **Open implementation or policy gate:** Index technology, deletion verification and propagation targets remain open.

## F14-21 — Communications attachment

**Source:** [[academy-communication-delivery-contract-v0.1|Source design]]. **Logical owner:** Communications + attachment owner.

- **Interface and minimum inputs:** Committed notice intent, recipient, source file version and permitted channel.
- **Authority and current guard:** Recheck recipient relationship, classification and current source before dispatch; provider acceptance is not delivery or read.
- **Effect and evidence:** Record source-approved attachment reference and truthful attempt/acceptance/delivery evidence separately.
- **Failure and recovery:** Timeout is unknown; reconcile before potentially duplicating a sensitive external send; suppress stale or unauthorised attachments.
- **Candidate verification — unexecuted:** Recipient access is revoked while dispatch waits: no new private attachment is sent.
- **Open implementation or policy gate:** Provider/channel, encryption and attachment policy remain open.

## F14-22 — Data export package

**Source:** [[academy-privacy-lifecycle-contract-batch-v0.1|Source design]]. **Logical owner:** Data owner + authorised privacy operations.

- **Interface and minimum inputs:** Verified request, approved scope, destination and current holds/restrictions.
- **Authority and current guard:** Identify authorised requester, exact records and separately governed exclusions; do not treat a request as blanket authority for all linked accounts.
- **Effect and evidence:** Generate scoped package with manifest of included categories and tracked delivery state; minimise sensitive metadata.
- **Failure and recovery:** If source inventory is incomplete or destination uncertain, disclose incomplete status and hold unsafe delivery rather than claiming exhaustive export.
- **Candidate verification — unexecuted:** A request claims the same address for two separate account scopes: treat the conflicting association as unverified/invalid under the one-account rule, and do not merge or disclose records.
- **Open implementation or policy gate:** Legal basis, scope, format, response deadlines and staffing remain open.

## F14-23 — Deletion and hold propagation

**Source:** [[academy-privacy-lifecycle-contract-batch-v0.1|Source design]]. **Logical owner:** Data owner + privacy operations + processors.

- **Interface and minimum inputs:** Authorised record-specific disposition, current hold, primary and derivative references.
- **Authority and current guard:** Verify present authority and hold before each destructive action; legal obligations prevail and affected held material is not disposed.
- **Effect and evidence:** Track restriction, primary disposal, derivative cleanup, processor acknowledgements and backup treatment as separately evidenced facts.
- **Failure and recovery:** A processor timeout or immutable backup cannot be presented as verified complete deletion; hold conflict triggers authorised escalation.
- **Candidate verification — unexecuted:** Primary object is deleted but processor acknowledgement is absent: external disposition stays pending or unknown.
- **Open implementation or policy gate:** Retention schedules, legal bases, processor duties and backups remain open.

## F14-24 — Quarantined restore artifact

**Source:** [[academy-runbook-backup-restore-and-service-recovery-v1.1|Source design]]. **Logical owner:** Data owner + authorised recovery operations.

- **Interface and minimum inputs:** Authorised backup source, isolated target, artifact lineage and current controls.
- **Authority and current guard:** Restore into quarantine until current revocations, holds, deletion decisions and source versions are reconciled; restoration itself grants no read authority.
- **Effect and evidence:** Record source, restoration scope, reconciliation evidence and remaining gaps; re-enable only under separately approved recovery controls.
- **Failure and recovery:** Missing current policy or lineage leaves affected artifacts quarantined; never silently revive withdrawn files or replay old external work.
- **Candidate verification — unexecuted:** A deleted file appears in an old backup: restoring bytes does not make it accessible again.
- **Open implementation or policy gate:** Restore design, key custody, recovery objectives, approvals and drills remain open.

## F14-25 — Lifecycle audit evidence

**Source:** [[academy-data-lifecycle-assessment-v0.1|Source design]]. **Logical owner:** Relevant data owner + audit authority.

- **Interface and minimum inputs:** Actor/service, action, scoped artifact reference, time evidence and factual outcome.
- **Authority and current guard:** Protect trace independently, minimise content and restrict access; recording access must not leak the artifact or replace the underlying authority check.
- **Effect and evidence:** Preserve evidence of attributable access, modification and disposition as required under applicable approved controls, distinguishing attempted and completed actions.
- **Failure and recovery:** Trace failure blocks protected operations where trace is required; unknown remote outcomes remain unknown rather than being logged as success.
- **Candidate verification — unexecuted:** File read is otherwise authorised but required trace service is unavailable: no untraced protected action.
- **Open implementation or policy gate:** Trace storage, retention, tamper evidence and availability approach remain open.

## Completion and sequencing

This is not an exhaustive artifact inventory or a selected provider, security product, region, retention schedule, backup plan or enacted policy. D-526 requires an independent human to consider the project ZIP and recorded Professional Review together, including actual relevant run/test evidence; no mandatory live demo or automatic average is introduced. Required persona denial review and separately approved pause/restart rules remain intact. The [[academy-tech-pmo-authoring-and-delivery-register-v0.1|provisional Tech PMO register]] tracks authoring without conflating working approval with final design, tests or release. Explicit Founder approval of completed Tech PMO precedes development in a separate chat; frontend/onboarding and release are separately decided.
