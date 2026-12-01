---
title: "Academy — External Service Boundary Contracts"
version: "0.1"
status: draft
---

# External-service boundaries — 25 contracts

**Working approval:** [[academy-external-service-boundary-approval-v1.0|D-634]] approves this batch at its stated working scope; provider due diligence, legal review and verification remain open.

Following [[academy-commit-boundary-specifications-approval-v1.0|D-633]], these working contracts refine [[academy-commit-boundary-specifications-batch-v0.1|local commit boundaries]], [[academy-privacy-lifecycle-contract-batch-v0.1|privacy lifecycle]], [[academy-persona-function-interaction-matrix-v0.1|persona/model direction]] and existing provider-specific source decisions. They state what an eventual candidate provider must prove for a particular operation; they do not select a provider, contract, model, service, endpoint, live transfer or legal basis. An existing provider direction such as Razorpay is not evidence of a completed compatibility, terms or safety review. Providers and operators are logical responsibilities, not appointed staff. Controlled sources and later decisions prevail.

## Cross-cutting external-boundary requirements

For each prospective use, establish the responsible data owner, allowed purpose, actor and recipient, exact data categories, region and every subprocessor including logs, backups, support access and fallback. India is the target for learner-data storage and AI processing; the US/EU exception is limited to fictional educational projects and does not automatically cover learner records, review conversations or general monitoring. Learner-data model training is not approved; it requires separate explicit approval and applicable provider, privacy and legal review. Notice is not automatically consent. Do not use a fallback merely because the primary is down.

Local commit, external attempt, provider acceptance, verified outcome, disclosure and human decision are separate facts. Check current account, consent, entitlement, purpose, source state and each recipient/tool authority before protected transmission. Authenticate inbound observations against the actual provider contract. Preserve minimal attributable evidence without raw secrets, private chats, answers or payment payloads in general logs. A timeout is not proof of remote failure; reconcile before unsafe repeat, and do not claim queue-level exactly-once semantics. Applicable privacy, legal, retention and statutory response duties require qualified review; an unknown must be actively tracked rather than silently treated as safe. Examples are **synthetic and unexecuted**.

## G25-01 — Identity-provider authentication

**Source:** [[academy-identity-operation-contracts-batch-v0.1|Controlled or working design]]. **Logical owner:** Auth.

- **Operation / trust boundary:** Authenticate the person and bind an approved external identity/session to the correct Academy account; do not use provider claims as role or organisation authority.
- **Minimum data and restriction:** Minimum subject/session/proof references needed for authentication, with credentials and tokens restricted; identity proofing and account linkage stay separately governed.
- **Candidate-specific evidence required:** Verify issuer, audience, signature/session validity, revocation and mapping behavior under the actual provider contract; prove no cross-account merge.
- **Failure and uncertainty:** Unavailable verification or ambiguous identity blocks the protected session; a timeout does not prove user absence or authorise recovery bypass.
- **Synthetic probe — unexecuted:** A valid provider identity with no linked B2B relationship cannot read the organisation account.
- **Open before selection or use:** Provider, protocol, identity proof, recovery, session lifetime, data location and processor terms.

## G25-02 — Address verification challenge

**Source:** [[academy-identity-operation-contracts-batch-v0.1|Controlled or working design]]. **Logical owner:** Auth / Communications.

- **Operation / trust boundary:** Send and validate a purpose-bound address challenge, with A-first and B-own-proof rules and B2B approval where applicable.
- **Minimum data and restriction:** Send only necessary destination and challenge material through a separately approved channel; record restricted flow/association and delivery reference, not the code in generic logs.
- **Candidate-specific evidence required:** Verify challenge is bound to exact account, association, action and validity; provider send/acceptance is not proof that B was verified.
- **Failure and uncertainty:** Lost send is unknown until reconciled as feasible; invalid/expired/replayed proof does not verify another association. Do not reveal cross-account address existence.
- **Synthetic probe — unexecuted:** Delivery of B’s challenge plus valid A proof cannot by itself verify B.
- **Open before selection or use:** Proof mechanism, message provider, exact timing, rate limits, reservation and privacy review.

## G25-03 — Outbound notice dispatch

**Source:** [[academy-communication-delivery-contract-v0.1|Controlled or working design]]. **Logical owner:** Communications.

- **Operation / trust boundary:** Transmit an approved notice for a committed eligible business event to a currently authorised destination.
- **Minimum data and restriction:** Minimum destination, approved message/content reference and attempt identity; protect address, attachments and case data independently.
- **Candidate-specific evidence required:** Obtain selected provider’s actual authentication, idempotency and delivery evidence semantics; verify permitted template/channel and destination at send.
- **Failure and uncertainty:** Timeout after a possible send remains unknown; reconcile before unsafe resend. A failed invitation email does not restart its issue/queue clock.
- **Synthetic probe — unexecuted:** A recipient loses access before queued dispatch: restricted content is not sent.
- **Open before selection or use:** Provider/channel, templates, anti-duplication, retention, location and sender policy.

## G25-04 — Delivery status callback

**Source:** [[academy-communication-delivery-contract-v0.1|Controlled or working design]]. **Logical owner:** Communications.

- **Operation / trust boundary:** Accept authenticated provider observations and correlate each to the exact notice attempt without changing the source business event.
- **Minimum data and restriction:** Protected callback identity, attempt reference, bounded status and observation time; no raw provider payload in general logs.
- **Candidate-specific evidence required:** Check provider-specific signature/authentication, replay window where selected, event identity and correlation under actual contract.
- **Failure and uncertainty:** Duplicate or contradictory observations are retained/reconciled by their identities; acceptance is not delivery, read or learner acceptance.
- **Synthetic probe — unexecuted:** A forged delivery callback cannot mark an invitation accepted or reset its expiry.
- **Open before selection or use:** Provider protocol, event identity, authenticity, contradictory-state handling and retention.

## G25-05 — Initiate payment attempt

**Source:** [[academy-build-order-payment-external-events-detail-v0.1|Controlled or working design]]. **Logical owner:** Payments.

- **Operation / trust boundary:** Ask an approved payment provider to initiate an authorised purchase for a known order, amount and currency.
- **Minimum data and restriction:** Only provider-required order/buyer/payment references; never persist raw card credentials or secrets in ordinary application logs.
- **Candidate-specific evidence required:** Verify merchant/account scope, actual amount/currency, provider idempotency semantics and applicable contractual/legal obligations; the local order is not settlement.
- **Failure and uncertainty:** A timeout after a possible charge is unknown. Query reliable provider evidence before any potentially non-idempotent repeat.
- **Synthetic probe — unexecuted:** Provider charges then response is lost: no automatic second charge.
- **Open before selection or use:** Razorpay is an existing payment direction, not proof of provider suitability; exact provider, pricing, terms, SDK and idempotency remain to be verified.

## G25-06 — Payment event verification

**Source:** [[academy-transaction-payment-reconcile-v0.1|Controlled or working design]]. **Logical owner:** Payments.

- **Operation / trust boundary:** Verify and record a payment observation against the correct provider, merchant, attempt, order and commercial evidence.
- **Minimum data and restriction:** Protected event reference and minimum validation facts; raw payloads stay in an appropriately restricted evidence boundary if retention is approved.
- **Candidate-specific evidence required:** Verify provider authenticity, actual amount/currency, transaction identity and event-scope uniqueness; verified payment is independent of entitlement fulfilment.
- **Failure and uncertainty:** Duplicate or out-of-order callbacks must not multiply verified payment; contradictory evidence stays in review rather than silently overwriting.
- **Synthetic probe — unexecuted:** A forged or amount-mismatched callback cannot create a verified payment or grant access.
- **Open before selection or use:** Provider signature/version, event ordering, correction, finance review and retention.

## G25-07 — Payment status reconciliation

**Source:** [[academy-worker-candidate-payment-reconciliation-v0.1|Controlled or working design]]. **Logical owner:** Payments / authorised finance.

- **Operation / trust boundary:** Resolve a previously uncertain payment using the provider’s authoritative status or appropriately authorised manual evidence.
- **Minimum data and restriction:** Original attempt and provider reference if actually known; restrict merchant and finance evidence to approved users.
- **Candidate-specific evidence required:** Verify which provider status proves payment, non-payment, reversal or continued uncertainty; track observation time and provenance.
- **Failure and uncertainty:** If the provider is unavailable or ambiguous, preserve unknown and prevent unsafe repeat charge; verified payment remains separate from activation.
- **Synthetic probe — unexecuted:** A provider status query remains unavailable after timeout: do not mark payment failed or ask for a second payment.
- **Open before selection or use:** Provider query guarantees, manual review authority, reconciliation timing and dispute terms.

## G25-08 — Invoice payment evidence

**Source:** [[academy-commercial-operation-contracts-batch-v0.1|Controlled or working design]]. **Logical owner:** Payments / authorised human finance.

- **Operation / trust boundary:** Receive and verify an applicable organisation invoice/remittance through an approved evidence channel; it is not automatically a card-provider callback.
- **Minimum data and restriction:** Organisation, invoice/order reference and minimum protected payment evidence; do not broadcast full bank documents through general events.
- **Candidate-specific evidence required:** An independently authorised human checks matching invoice, amount/currency and actual receipt; submission or elapsed time is not verification.
- **Failure and uncertainty:** Missing or conflicting proof remains pending/review; duplicate evidence cannot create duplicate fulfilment.
- **Synthetic probe — unexecuted:** Organisation uploads a remittance image without verified receipt: seat/payment fulfilment is not confirmed.
- **Open before selection or use:** Invoice terms, accepted evidence, authorised reviewers, secure exchange and retention.

## G25-09 — Object upload and integrity

**Source:** [[academy-protected-artifact-lifecycle-contracts-batch-v0.1|Controlled or working design]]. **Logical owner:** File service / domain owner.

- **Operation / trust boundary:** Stage an authorised bounded object/version for a specified owner and purpose before separate domain finalisation.
- **Minimum data and restriction:** Exact intent, object/version, classification and only necessary bytes; upload credentials or signed URLs remain protected.
- **Candidate-specific evidence required:** Verify provider location, encryption, object version/integrity and upload boundaries under selected configuration; independently check current domain authority.
- **Failure and uncertainty:** Partial upload, unknown object commit or required scan failure leaves affected evidence pending; upload is not assessment submission.
- **Synthetic probe — unexecuted:** Bytes arrive but domain finalisation does not: no accepted submission exists.
- **Open before selection or use:** Storage provider, object versioning/checksum, region, upload constraints and processor terms.

## G25-10 — Protected object read

**Source:** [[academy-retrieval-design-files-v0.1|Controlled or working design]]. **Logical owner:** File service / owning domain.

- **Operation / trust boundary:** Deliver the exact authorised object version to a permitted recipient for the current purpose.
- **Minimum data and restriction:** Object/version reference and minimum access context; do not expose bucket listing or unrelated filenames.
- **Candidate-specific evidence required:** Verify current actor, task, file classification, domain relationship and storage boundary. If a signed bearer link is used, establish its real expiration/invalidation behavior.
- **Failure and uncertainty:** A bearer link can remain usable after revocation until expiry or explicit invalidation; do not claim immediate revocation unless selected mechanism proves it.
- **Synthetic probe — unexecuted:** Reviewer assignment is revoked before a fresh read: old assignment does not authorise the file.
- **Open before selection or use:** Gateway versus signed link, capability lifetime, revocation requirement, provider behavior and region.

## G25-11 — Untrusted file inspection

**Source:** [[academy-retrieval-design-files-v0.1|Controlled or working design]]. **Logical owner:** File service / security owner.

- **Operation / trust boundary:** Inspect an uploaded object where a selected scanning/validation policy requires it before dependent protected use.
- **Minimum data and restriction:** Exact object version and minimum needed bytes/metadata to an approved scanner; preserve provenance without placing contents into alerts.
- **Candidate-specific evidence required:** Verify actual scanner coverage, versioned policy, data handling, location and an independently authorised fail/hold behavior.
- **Failure and uncertainty:** Unavailable or unknown required inspection does not make the object ready; a clean scan is not proof of assessment acceptance or safe execution.
- **Synthetic probe — unexecuted:** Scanner times out after upload: dependent evidence remains unavailable under the required policy.
- **Open before selection or use:** Whether and what to scan, scanner/provider, isolation, false-positive handling and lawful processing.

## G25-12 — Persona model inference

**Source:** [[academy-persona-function-interaction-matrix-v0.1|Controlled or working design]]. **Logical owner:** Persona / authorised source owner.

- **Operation / trust boundary:** Send only the current task’s independently authorised minimum context to a model approved for that persona and purpose.
- **Minimum data and restriction:** Scoped task context, permitted source fragments and necessary instructions; no default transfer of entire learner history, private assessment or other account.
- **Candidate-specific evidence required:** Verify provider terms, actual processing/logging locations, access, retention, security and task-specific approval. India is the learner-data AI-processing target.
- **Failure and uncertainty:** If required approval, consent, policy or trace is missing, block the affected model call; model output is advice/content, not an authority decision.
- **Synthetic probe — unexecuted:** A model prompt claims a Founder role or demands another account’s records: no privilege is created.
- **Open before selection or use:** Model/provider choice and version, legal basis, quality, cost, location, access, retention and terms.

## G25-13 — Model fallback and provider training

**Source:** [[academy-persona-function-interaction-matrix-v0.1|Controlled or working design]]. **Logical owner:** Persona / governance.

- **Operation / trust boundary:** Use a fallback only for a separately approved persona/task/provider configuration; separately control any provider training or product-improvement use.
- **Minimum data and restriction:** The same minimised, authorised task data and approved processing purpose; no implicit data widening when rerouting.
- **Candidate-specific evidence required:** Establish fallback’s actual region, processors, retention, use/training terms and authorised data flow independently of the primary model.
- **Failure and uncertainty:** If fallback is not independently approved or compliant, hold/return unavailable rather than silently transfer learner data. Learner-data provider training has no blanket approval.
- **Synthetic probe — unexecuted:** Primary model unavailable and fallback unapproved: no learner data is sent to fallback.
- **Open before selection or use:** Provider contracts, training/opt-out, fallback approval, privacy/legal review and regional evidence.

## G25-14 — Embedding generation

**Source:** [[academy-retrieval-design-propagation-v0.1|Controlled or working design]]. **Logical owner:** Source owner / retrieval service.

- **Operation / trust boundary:** Create a derivative only for an individually admitted source version and approved retrieval purpose.
- **Minimum data and restriction:** Minimum source/version fragments and authorised classification; embeddings remain protected derivatives, not anonymous or permission-free data.
- **Candidate-specific evidence required:** Verify provider’s processing location, retention, training terms, actual model/version and deletion handling; establish source lineage and current authority.
- **Failure and uncertainty:** Withdrawn or unapproved source is not sent merely because it exists; unknown provider/deletion effect remains tracked.
- **Synthetic probe — unexecuted:** A withdrawn lesson is still queued for embedding: current source check prevents new processing.
- **Open before selection or use:** Model/index choice, source admission, provider terms, deletion verification and location.

## G25-15 — Search or vector retrieval

**Source:** [[academy-retrieval-source-family-contracts-batch-v0.1|Controlled or working design]]. **Logical owner:** Retrieval / each source owner.

- **Operation / trust boundary:** Query authorised source families and return only permitted, provenance-bound material for the current task.
- **Minimum data and restriction:** Scoped query and minimum source/purpose filters; sensitive queries, embeddings and results require approved access and retention.
- **Candidate-specific evidence required:** Verify exact data flow, query logging, tenant filtering and current source-state recheck; index membership is not an access grant.
- **Failure and uncertainty:** If current authorisation, source state or required trace cannot be established, hold affected retrieval. Stale index cleanup remains separate.
- **Synthetic probe — unexecuted:** Withdrawn source remains indexed: it cannot be returned for a new unauthorised use.
- **Open before selection or use:** Search technology, source-family admission, filtering guarantees, retention and provider location.

## G25-16 — Persona tool action

**Source:** [[academy-persona-support-operation-contracts-batch-v0.1|Controlled or working design]]. **Logical owner:** Persona / tool owner.

- **Operation / trust boundary:** Make one separately authorised bounded action at a tool boundary, distinct from a model suggestion or task acceptance.
- **Minimum data and restriction:** Tool-specific minimum arguments, actor/purpose/scope and protected correlation; no general-purpose credentials or unrestricted source data.
- **Candidate-specific evidence required:** Validate tool identity and actual permissions, output disclosure rules, external effect, cancellation and provider idempotency behavior.
- **Failure and uncertainty:** Possible external effect after timeout remains unknown; reconcile before retry. Actual persona denial stays blocked and routes via Nex to Founder.
- **Synthetic probe — unexecuted:** Tool may have acted before response was lost: do not report failure or automatically repeat.
- **Open before selection or use:** Tool inventory, independent credentials, remote evidence, cancellation and recovery.

## G25-17 — Formal review recording

**Source:** [[academy-human-assessment-professional-review-v0.1|Controlled or working design]]. **Logical owner:** Assessment / approved processor.

- **Operation / trust boundary:** Collect and preserve an authorised Professional Review recording bound to the correct assessment and project version.
- **Minimum data and restriction:** Only the permitted formal interaction and required metadata; ordinary private tutoring must not be silently imported into assessment evidence.
- **Candidate-specific evidence required:** Establish advance disclosure, applicable authority, provider processing location, recording integrity and independent human access to underlying evidence.
- **Failure and uncertainty:** Interrupted or incomplete recording stays incomplete/unknown and routes to authorised continuation; no automatic fail or summary-as-verdict.
- **Synthetic probe — unexecuted:** A generated summary exists but the required recorded review is missing: do not claim complete FDE evidence.
- **Open before selection or use:** Processing terms, accessibility, recording format, notices, lawful basis, retention and recovery.

## G25-18 — Untrusted project execution

**Source:** [[academy-human-assessment-professional-review-v0.1|Controlled or working design]]. **Logical owner:** Assessment / approved execution environment.

- **Operation / trust boundary:** Support the relevant actual run/test required as evidence for independent FDE human assessment without granting an uploaded ZIP privileged execution.
- **Minimum data and restriction:** Exact authorised project version and minimum synthetic/controlled runtime context; do not expose unrelated learner or organisation credentials.
- **Candidate-specific evidence required:** Verify isolation, network/secret restrictions, provenance of actual execution and reviewer access under the selected environment.
- **Failure and uncertainty:** Unsafe archive or unavailable environment is held and escalated; a plausible generated log or run alone is not an automatic pass/fail.
- **Synthetic probe — unexecuted:** A malicious ZIP is submitted: it cannot execute with privileged host credentials and no formal outcome is fabricated.
- **Open before selection or use:** Sandbox selection, network policy, malware handling, execution provenance and staffing.

## G25-19 — Credential delivery and verification

**Source:** [[academy-human-assessment-credential-v0.1|Controlled or working design]]. **Logical owner:** Qualifications / Communications.

- **Operation / trust boundary:** Deliver or verify an already issued credential through separately authorised identity and disclosure channels.
- **Minimum data and restriction:** Credential reference and minimum approved verification fields; exclude raw project, review, notes or unrelated organisation records.
- **Candidate-specific evidence required:** Verify actual issuance, recipient proof, allowed disclosure and provider delivery semantics independently; former sponsored learner access is separately verified.
- **Failure and uncertainty:** Unknown delivery does not justify issuing a second credential, and provider acceptance is not proof of receipt.
- **Synthetic probe — unexecuted:** One credential is issued and send times out: issuance remains one while delivery stays unknown.
- **Open before selection or use:** Recipient recovery, public verification decision/fields, channel, provider and corrections.

## G25-20 — Operational telemetry processor

**Source:** [[academy-observability-privacy-and-evidence-v1.1|Controlled or working design]]. **Logical owner:** Governance / observability owner.

- **Operation / trust boundary:** Collect approved aggregate service signals and separately governed protected trace without turning operational monitoring into learner-content surveillance.
- **Minimum data and restriction:** Bounded operational categories and minimum evidence; exclude personal IDs, raw prompts, answers, full IPs, secrets and provider payloads from metric labels and routine alerts.
- **Candidate-specific evidence required:** Verify actual processor region, logging/subprocessor flows, access, retention, redaction and contractual permissions before use.
- **Failure and uncertainty:** Missing collector or denominator means unknown, not a healthy zero; ordinary metrics outage is distinct from failed mandatory trace or policy.
- **Synthetic probe — unexecuted:** Synthetic secret in an alert tests redaction without placing the secret into incident messages.
- **Open before selection or use:** Processor/provider, location, retention, approved dimensions, thresholds and response coverage.

## G25-21 — Backup and restore provider

**Source:** [[academy-runbook-backup-restore-and-service-recovery-v1.1|Controlled or working design]]. **Logical owner:** Data owner / authorised recovery operations.

- **Operation / trust boundary:** Preserve and restore authorised scoped data under a separately approved backup plan and controlled recovery process.
- **Minimum data and restriction:** Approved source, target, encryption/key references and minimal recovery evidence; include restrictions and lineage for reconciliation.
- **Candidate-specific evidence required:** Verify actual data and backup locations, access, encryption, provider retention/deletion behavior and independently evidenced restore capability.
- **Failure and uncertainty:** Backup existence is not proof of successful restore. Restored data remains quarantined until current revocations, withdrawals, holds and side effects are reconciled.
- **Synthetic probe — unexecuted:** A backup contains a later-revoked grant: restored bytes do not revive that grant or replay old charges.
- **Open before selection or use:** Provider, region, RPO/RTO, key custody, restore authority, retention and actual drills.

## G25-22 — Key and secret custody

**Source:** [[academy-infra-requirements-identity-access-v0.1|Controlled or working design]]. **Logical owner:** Infra / authorised security owner.

- **Operation / trust boundary:** Supply narrowly scoped service identities, keys and secret references to approved services without exposing credential values in source or broad logs.
- **Minimum data and restriction:** Only the secret references and minimum runtime identities needed for the approved environment; key material remains inside a separately protected boundary.
- **Candidate-specific evidence required:** Verify provider’s actual access controls, rotation/revocation, separation of duties, audit and region capabilities before use.
- **Failure and uncertainty:** Unknown compromise or unavailable required key control blocks the affected protected operation and triggers authorised security response, not a privilege bypass.
- **Synthetic probe — unexecuted:** A worker is given a broad administrator secret in a synthetic review: it fails least-privilege acceptance.
- **Open before selection or use:** Key manager, identity model, rotation periods, emergency authority, audit and operating ownership.

## G25-23 — Queue and asynchronous delivery

**Source:** [[academy-worker-execution-contracts-batch-v0.1|Controlled or working design]]. **Logical owner:** Producing and consuming domains / worker owner.

- **Operation / trust boundary:** Deliver recoverable work references between committed local facts and separately authorised consumers.
- **Minimum data and restriction:** Opaque occurrence, version, purpose, scope and minimal references; avoid raw chat, secrets, payment payloads and assessment answers.
- **Candidate-specific evidence required:** Verify provider delivery/order guarantees, retention, encryption, access, failover and identity; do not infer exactly-once from a queue.
- **Failure and uncertainty:** Duplicates, out-of-order events, lost leases and unknown remote effects are reconciled; a dead-letter is not business resolution or Founder review.
- **Synthetic probe — unexecuted:** Duplicate payment event does not produce duplicate entitlement; distinct denied persona events retain distinct obligations.
- **Open before selection or use:** Queue technology, retention, leases/fencing, provider terms and response coverage.

## G25-24 — Processor deletion and legal hold

**Source:** [[academy-privacy-lifecycle-contract-batch-v0.1|Controlled or working design]]. **Logical owner:** Data owner / authorised privacy operations.

- **Operation / trust boundary:** Coordinate a record-specific authorised disposition with an independently governed external processor and current hold.
- **Minimum data and restriction:** Only the approved subject/record reference, scope and action needed for that processor; keep request and evidence restricted.
- **Candidate-specific evidence required:** Verify processor identity, action scope, legal/contractual obligations, acknowledgement semantics, backups and subprocessor handling.
- **Failure and uncertainty:** A timeout, missing acknowledgement or hold conflict remains pending/unknown; primary removal alone is not complete processor deletion and statutory obligations require active escalation.
- **Synthetic probe — unexecuted:** Primary removal succeeds but processor reply is absent: external disposition remains unknown.
- **Open before selection or use:** Legal basis, retention, deadlines, processor/subprocessor terms, verification and staffing.

## G25-25 — Region, subprocessors and transfer chain

**Source:** [[academy-observability-privacy-and-evidence-v1.1|Controlled or working design]]. **Logical owner:** Data owner / qualified privacy and security review.

- **Operation / trust boundary:** Before any approved external use, map source, provider, subprocessor, primary processing, logs, support access, backup, fallback and deletion flows for the specific data category.
- **Minimum data and restriction:** Only a minimised data-flow inventory and approved evidence needed to evaluate each recipient and purpose; do not send live learner data merely to test a vendor.
- **Candidate-specific evidence required:** India is the learner-data storage and AI-processing target; the US/EU exception is limited to fictional educational projects, not automatically learner records or review conversations. Verify actual flows and terms, not vendor marketing alone.
- **Failure and uncertainty:** Unknown location, unapproved subprocessor or unsupported lawful basis blocks the affected transfer until qualified review and any required approval; fallback is not automatically authorised.
- **Synthetic probe — unexecuted:** Provider says primary processing is in India but stores learner logs elsewhere: do not claim the complete flow meets the target without further review.
- **Open before selection or use:** Actual region/subprocessor evidence, legal basis, cross-border rules, contracts, support access and retention.

## Decision boundary

These 25 contracts are not an exhaustive vendor inventory, selected provider list, performed due diligence, legal advice, implemented services or a project-completion percentage. D-603 programme clocks and the 168-hour invitation boundary are distinct; D-604/605 retain their limited credit scopes. Independent human assessment, mandatory legal/privacy safeguards, individual actual-denial review and Founder-approved restart remain. Stable technology/version compatibility and provider evidence must be reviewed before detailed infrastructure design. Completed Tech PMO and explicit Founder approval precede development in a separate chat; frontend/onboarding and release are separately decided.
