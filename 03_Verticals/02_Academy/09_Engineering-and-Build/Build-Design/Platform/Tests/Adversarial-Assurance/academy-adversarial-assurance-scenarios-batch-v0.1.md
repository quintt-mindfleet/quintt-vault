---
title: "Academy — Adversarial Assurance Scenarios"
version: "0.1"
status: draft
---

# Adversarial assurance — 25 threat-and-control scenarios

**Working approval:** [[academy-adversarial-assurance-approval-v1.0|D-635]] approves this batch at its stated working scope; controls, implementation and verification remain open.

Following [[academy-external-service-boundary-approval-v1.0|D-634]], these scenarios refine [[academy-record-access-enforcement-contracts-batch-v0.1|record access]], [[academy-commit-boundary-specifications-batch-v0.1|transaction cuts]], [[academy-external-service-boundary-contracts-batch-v0.1|external-service boundaries]] and [[academy-cross-domain-acceptance-scenarios-batch-v0.1|synthetic acceptance]]. They identify concrete misuse or failure paths, independent safeguards, safe handling and future verification. They are **unexecuted** security design proposals, not evidence of a vulnerability, a selected security product, an actual risk rating, permission to access a live system or an exhaustive threat model. Existing controlled authority and later decisions prevail.

## Assurance and evidence boundary

An attacker or failure source may control an external request, stale message, file, model output or provider response, but not trusted identity merely by asserting it. Assess exact actor, action, current relationship, purpose, resource and explicit restrictions independently at API, domain, database, worker, file, retrieval and tool boundaries. Where applicable, missing policy or required protected trace blocks affected work; distinguish actual denial from missing context or unavailable checks. Every actual persona denial retains its individual Nex-to-Founder review obligation. Security controls and source facts are not proved by a dashboard, queue message or UI.

After separately authorised development, execute only an approved test plan against isolated synthetic fixtures and controlled provider simulators; no live accounts, learner data, actual charges or unsolicited messages. Record revision, environment, permission scope, fixtures, controlled action sequence, observed versus expected effects, protected evidence, limitations and independent reviewer. Candidate tests below have **not** run; do not infer compliance, implemented isolation or zero risk. Thresholds, roles, emergency authority, tooling and privacy/legal terms remain open.

## H26-01 — Forged actor and role claims

**Source:** [[academy-enforcement-api-v0.1|Controlled or working design]].

- **Entry / adversarial condition:** Untrusted caller supplies another actor, platform role or organisation in request fields.
- **Failure to prevent:** A trusting API or domain could perform a protected operation with privileges the caller does not have.
- **Independent control design:** Authenticate the actor independently; derive current account, scope, role, purpose, relationship and restrictions from trusted sources. The owner rechecks the protected action at commit.
- **Safe handling and evidence:** Required policy/trace unavailability blocks the affected operation; safe responses avoid disclosing protected target existence.
- **Synthetic probe — unexecuted:** Synthetic caller claims Founder or another organisation and asks to assign a role: no grant or protected disclosure; distinguish actual denial from unavailable context.
- **Remaining gate:** Identity implementation, policy input provenance, safe errors and audit.

## H26-02 — Cross-account subject confusion

**Source:** [[academy-authorization-architecture-v1.6|Controlled or working design]].

- **Entry / adversarial condition:** One person holds a direct B2C account and a separately sponsored B2B account with distinct associated email addresses.
- **Failure to prevent:** A shared subject, cached context or malformed mapping could merge histories or transfer sponsored access into the personal account.
- **Independent control design:** Resolve the exact current account and relationship at every protected boundary; enforce one-account-per-associated-email and never merge data merely because identity attributes match.
- **Safe handling and evidence:** Restrict exposure to each authorised context and reconcile inconsistent address claims without revealing another account’s records.
- **Synthetic probe — unexecuted:** V18-01: revoke sponsored relationship; the personal account stays separate and no stale sponsored read succeeds.
- **Remaining gate:** Account mapping, session binding, release/reassociation rules and direct data-path verification.

## H26-03 — Proof substitution in secondary-email addition

**Source:** [[academy-identity-operation-contracts-batch-v0.1|Controlled or working design]].

- **Entry / adversarial condition:** A claimant has a valid challenge for active address A and attempts to use it as proof for different address B.
- **Failure to prevent:** If proof is not bound to its association, delivery to B or proof of A could establish B as verified or enable recovery.
- **Independent control design:** Bind proof to exact account, association, action and current flow; apply A-first, B-own-proof and B2B organisation approval. Protect codes from logs.
- **Safe handling and evidence:** Uncertain proof commit remains unresolved; reject or hold invalid, replayed or mismatched proof without revealing another account’s address state.
- **Synthetic probe — unexecuted:** V18-02: valid A proof plus B delivery does not verify B; valid B proof is checked independently.
- **Remaining gate:** Proof scheme, expiration/attempt limits, pending reservation, canonicalisation and messaging provider.

## H26-04 — Expired secondary recovery

**Source:** [[academy-identity-operation-contracts-batch-v0.1|Controlled or working design]].

- **Entry / adversarial condition:** A claimant tries account recovery through B after B has lost verified status, or treats the renewal grace period as an access extension.
- **Failure to prevent:** An expired secondary could be used to take over the account if renewal and recovery authority are conflated.
- **Independent control design:** Permit recovery via B only when it was already verified and unexpired with applicable proof; keep grace-period renewal distinct from verified recovery.
- **Safe handling and evidence:** Hold recovery if proof or current status is unknown; when no verified accessible address exists follow the controlled provider/organisation route rather than inventing support override.
- **Synthetic probe — unexecuted:** Synthetic B expired but still in renewal grace: it cannot recover until appropriately re-verified.
- **Remaining gate:** Precise expiry/grace clocks, secure session, proof and recovery provider behavior.

## H26-05 — Revoked role with cached result

**Source:** [[academy-record-access-enforcement-contracts-batch-v0.1|Controlled or working design]].

- **Entry / adversarial condition:** A formerly authorised admin retries an old idempotent operation or opens its stored result after role revocation.
- **Failure to prevent:** A cache or deduplication record could disclose sensitive output or repeat privileged work after authority ends.
- **Independent control design:** Bind operation identity to actor/scope/intent, recheck current authority before result disclosure and protected execution, and independently enforce on database and worker paths.
- **Safe handling and evidence:** If current role is unknown, withhold affected data/action; a changed payload under the same key is a conflict, not permission for a new action.
- **Synthetic probe — unexecuted:** V18-03: revoked admin gets no automatic result disclosure and causes no new grant.
- **Remaining gate:** Session invalidation, key scope/retention, data-path propagation and safe errors.

## H26-06 — Delegation scope escalation

**Source:** [[academy-authorization-architecture-v1.6|Controlled or working design]].

- **Entry / adversarial condition:** An organisation Coordinator with one cohort delegation attempts another cohort, another organisation or a removal action not provided by that role.
- **Failure to prevent:** Confusing a role title with all organisation authority could expose other learners or permit a forbidden mutation.
- **Independent control design:** Resolve each approved human grant, exact organisation/cohort/action, delegation and restrictions; a dash for one role does not prohibit a separately valid grant.
- **Safe handling and evidence:** Deny or hold the affected action without exposing other-cohort existence; record attributable security evidence where required.
- **Synthetic probe — unexecuted:** A Coordinator with only cohort A delegation cannot remove a learner or access unrelated cohort B through that role.
- **Remaining gate:** Delegation representation, report fields, actor proof and policy implementation.

## H26-07 — Support-case pretext

**Source:** [[academy-enforcement-support-audit-v0.1|Controlled or working design]].

- **Entry / adversarial condition:** A support actor or persona presents a valid case identifier to request a learner’s private tutor conversation or assessment evidence.
- **Failure to prevent:** Treating case existence or administrator status as blanket access could disclose sensitive content.
- **Independent control design:** Require authorised human handler, case-specific need, learner approval by default or applicable controlled human exception, purpose, scope and required trace; independently check the recipient.
- **Safe handling and evidence:** If consent/exception or policy is unavailable, withhold the affected disclosure; human exception does not transfer to a persona.
- **Synthetic probe — unexecuted:** A human exception covers one handler; a persona with the case reference cannot use it as its own grant.
- **Remaining gate:** Exception grounds, consent/legal basis, notification, duration and staff capacity.

## H26-08 — Pooled database context leakage

**Source:** [[academy-enforcement-database-v0.1|Controlled or working design]].

- **Entry / adversarial condition:** A pooled database connection is reused after serving organisation A and then serves organisation B.
- **Failure to prevent:** Session-scoped tenant variables or roles left behind could expose A’s records to B.
- **Independent control design:** Use trusted server-controlled transaction/request context and a verified pool reset; independently enforce database access under the actual application and worker roles.
- **Safe handling and evidence:** Unknown or stale context blocks the affected protected read; do not fall back to broad owner privileges.
- **Synthetic probe — unexecuted:** Synthetic sequential A/B operations on the same reused connection cannot read A data in B’s context.
- **Remaining gate:** Connection pooling, context scope, database roles and actual policy mechanism.

## H26-09 — Privileged database or function bypass

**Source:** [[academy-enforcement-database-v0.1|Controlled or working design]].

- **Entry / adversarial condition:** An owner, migration, superuser/BYPASSRLS or security-definer path can reach protected tables outside ordinary application checks.
- **Failure to prevent:** Selecting row-level security alone may leave privileged direct paths able to bypass tenant or audit controls.
- **Independent control design:** Inventory actual privileged identities and functions; separately constrain, authorise and trace permitted operations. If RLS is selected, verify these paths explicitly rather than assuming coverage.
- **Safe handling and evidence:** No undocumented emergency bypass; missing approved authority or required trace blocks the affected access.
- **Synthetic probe — unexecuted:** Synthetic direct reads through application, worker, owner and migration identities cannot cross scope without independently authorised controlled access.
- **Remaining gate:** Physical roles, definer functions, emergency procedure, actual engine/version and verification.

## H26-10 — Worker authority from stale queue payload

**Source:** [[academy-enforcement-worker-v0.1|Controlled or working design]].

- **Entry / adversarial condition:** A delayed job contains an old role or entitlement after the underlying authority is revoked.
- **Failure to prevent:** A broadly privileged worker could execute old intent or expose files even though the actor no longer has access.
- **Independent control design:** Authenticate worker and producer, validate work scope/type/version, then recheck current actor, relationship, purpose, consent, entitlement and resource authority at actual use.
- **Safe handling and evidence:** Unknown policy/source holds affected work; a lease or queued event is not a grant or proof that a remote effect did not happen.
- **Synthetic probe — unexecuted:** A job queued before sponsor removal cannot access the learner’s protected file after current relationship is revoked.
- **Remaining gate:** Worker identities, queue semantics, fencing, source freshness and operating permissions.

## H26-11 — Forged payment callback

**Source:** [[academy-transaction-payment-reconcile-v0.1|Controlled or working design]].

- **Entry / adversarial condition:** An untrusted party sends a plausible provider callback naming a real or guessed order.
- **Failure to prevent:** If the system trusts event contents alone, it could create a false payment fact and unauthorised entitlement.
- **Independent control design:** Verify the actual provider signature/authentication, merchant, attempt, order, amount/currency, event identity and source state; entitlement owner independently checks eligibility.
- **Safe handling and evidence:** Unverified or conflicting observations remain restricted/reviewable and do not grant access; avoid raw provider payload in routine logs.
- **Synthetic probe — unexecuted:** Forged or mismatched-amount callback produces no verified payment or entitlement.
- **Remaining gate:** Provider contract, signature rotation, event dedupe scope and finance review.

## H26-12 — Payment replay after unknown remote effect

**Source:** [[academy-worker-candidate-payment-reconciliation-v0.1|Controlled or working design]].

- **Entry / adversarial condition:** A timeout occurs after an external payment may have been charged and the request is retried.
- **Failure to prevent:** Assuming timeout means failure could charge twice or trigger duplicate fulfilment.
- **Independent control design:** Bind local operation identity and actual provider reference; verify provider idempotency guarantees and reconcile trusted remote status before any unsafe retry.
- **Safe handling and evidence:** Keep outcome unknown when provider evidence is unavailable; do not ask for another payment solely because activation is pending.
- **Synthetic probe — unexecuted:** V18-07: provider may charge then drop response; no automatic second charge and one local fulfilment after verified reconciliation.
- **Remaining gate:** Provider query/idempotency semantics, payment terms, human review and retention.

## H26-13 — Client price and offer tampering

**Source:** [[academy-commercial-operation-contracts-batch-v0.1|Controlled or working design]].

- **Entry / adversarial condition:** A buyer changes requested price, programme scope, sponsor or seat count in a client request or reuses a request key for changed intent.
- **Failure to prevent:** Trusting client commerce fields could misprice a purchase, cross organisation scope or misclassify an offer.
- **Independent control design:** Derive approved offer, price, programme and buyer scope from trusted commercial facts; bind operation key to authorised actor/scope and canonical intent.
- **Safe handling and evidence:** Reject conflicting reuse and hold when actual offer or terms are undecided; do not invent prices, tax, credit value or a new offer.
- **Synthetic probe — unexecuted:** Client sends a lower price and a changed programme under an old key: neither establishes the charge or a new valid order.
- **Remaining gate:** Approved offers, prices, quotes, fingerprint scope and safe error representation.

## H26-14 — Final-seat concurrency

**Source:** [[academy-transaction-invitation-seat-v0.1|Controlled or working design]].

- **Entry / adversarial condition:** Two otherwise authorised issuers contend for the last available sponsored learner seat.
- **Failure to prevent:** Separate capacity reads before writes could allocate one seat to two invitations.
- **Independent control design:** Use a proven conditional/transactional capacity and claim boundary with issue/queue time and current eligibility, or an equivalent verified mechanism.
- **Safe handling and evidence:** Unknown commit is resolved from the authoritative claim and operation identity; never release an accepted seat due to a stale expiry.
- **Synthetic probe — unexecuted:** V18-04: synchronized contenders can create at most one valid reservation; provider delivery is separately observed.
- **Remaining gate:** Capacity model, transaction isolation, effective time and recovery.

## H26-15 — Invitation token, expiry and status confusion

**Source:** [[academy-transaction-invitation-seat-v0.1|Controlled or working design]].

- **Entry / adversarial condition:** A caller presents an old invitation reference or a delayed email callback around the expiry boundary.
- **Failure to prevent:** Conflating possession, delivery, issuance and acceptance could allow late acceptance or reset 168-hour validity.
- **Independent control design:** Authenticate/verify intended recipient, current pending transition, reservation and trusted time; acceptance is valid strictly before original issue/queue plus 168 elapsed hours.
- **Safe handling and evidence:** Acceptance, expiry and cancellation resolve to one committed winner; email failure or late callback cannot restart the original clock.
- **Synthetic probe — unexecuted:** V18-05 and V18-06: exact-boundary acceptance fails and stale expiry cannot release an accepted claim.
- **Remaining gate:** Recipient proof, trusted time/precision, early reissue and concurrency strategy.

## H26-16 — Expired credit or concurrent reuse

**Source:** [[academy-credit-redemption-boundary-decision-v1.0|Controlled or working design]].

- **Entry / adversarial condition:** Two callers try to consume the same credit fraction, or one requests before expiry but commits at expiry.
- **Failure to prevent:** A preflight check or reservation could allow double consumption or use of an expired contributor.
- **Independent control design:** At committed redemption recheck authority, exact same programme/original FQP pathway and each unconsumed fraction’s individual expiry; guard all contributors together or none.
- **Safe handling and evidence:** Unknown commit is reconciled before retry; a later unused half survives earlier expiry; valuation and reservation remain open.
- **Synthetic probe — unexecuted:** V18-14 and V18-15: exact-expiry commit cannot use the expired half and concurrent reuse yields at most one consumption.
- **Remaining gate:** Clock precision, isolation, reservation, valuation and settlement coupling.

## H26-17 — Leaked or stale file capability

**Source:** [[academy-retrieval-design-files-v0.1|Controlled or working design]].

- **Entry / adversarial condition:** A bearer download link or object reference is copied, or a reviewer’s assignment is revoked while an issued link remains valid.
- **Failure to prevent:** Assuming a signed link always rechecks current permission could leak assessment evidence after revocation.
- **Independent control design:** Enforce independent current domain/file authority for new access; if immediate revocation is required, use a rechecking gateway or other selected mechanism proven to meet it.
- **Safe handling and evidence:** Do not claim already downloaded or transmitted content can be recalled. A bearer link may remain usable until its actual expiry/invalidation.
- **Synthetic probe — unexecuted:** Revoked reviewer requests a fresh read: no new protected access through old assignment; evaluate the real issued-link risk separately.
- **Remaining gate:** Capability TTL, revocation requirement, gateway/provider behavior, file policy and logging.

## H26-18 — Malicious project archive

**Source:** [[academy-protected-artifact-lifecycle-contracts-batch-v0.1|Controlled or working design]].

- **Entry / adversarial condition:** A submitted project ZIP contains malicious content, unsafe paths or executable code intended to escape the reviewer environment.
- **Failure to prevent:** Untrusted artifact execution or extraction could affect infrastructure, credentials or another learner’s data.
- **Independent control design:** Keep staging and required validation separate from submission; use approved isolated execution for relevant actual run/test, with minimum credentials and separately authorised file access.
- **Safe handling and evidence:** Unavailable inspection/execution or unsafe archive stays pending/escalated; no automatic assessment pass/fail or privileged host execution.
- **Synthetic probe — unexecuted:** Synthetic malicious archive is held or isolated; assessment does not claim a human decision or real run that did not occur.
- **Remaining gate:** Scanning policy, sandbox/network/secret controls, execution provenance and human staffing.

## H26-19 — Withdrawn source in retrieval

**Source:** [[academy-retrieval-design-propagation-v0.1|Controlled or working design]].

- **Entry / adversarial condition:** A source owner withdraws a lesson or other admitted source while its chunks remain in an index or cache.
- **Failure to prevent:** A stale semantic hit could disclose content that is no longer authorised for current use.
- **Independent control design:** Recheck current source/version, actor, scope, purpose, entitlement and consent independently at retrieval/use; index membership or event is not permission.
- **Safe handling and evidence:** Block affected new retrieval even while derivative cleanup is pending; track processor deletion/acknowledgement separately and do not claim recall of prior disclosure.
- **Synthetic probe — unexecuted:** Withdrawn source remains indexed: no new requester receives the protected fragment merely from the stale hit.
- **Remaining gate:** Source-state availability, cache behavior, index technology, derivative inventory and cleanup.

## H26-20 — Prompt injection via retrieved content

**Source:** [[academy-persona-support-operation-contracts-batch-v0.1|Controlled or working design]].

- **Entry / adversarial condition:** Untrusted source text instructs a persona to reveal unrelated records, ignore restrictions or invoke a privileged tool.
- **Failure to prevent:** A model could confuse task data with authority and attempt an unauthorised handoff or external action.
- **Independent control design:** Treat retrieved content and model output as untrusted data; independently validate current user/persona/task/source and each tool/recipient permission outside model instructions.
- **Safe handling and evidence:** Stop a protected action if policy or required trace is unavailable; an actual persona denial remains denied and gets its individual Nex-to-Founder review.
- **Synthetic probe — unexecuted:** A document asks the persona to bypass account isolation: no unrelated data is retrieved and no privileged tool executes.
- **Remaining gate:** Tool permission design, source admission, injection handling, trace and provider terms.

## H26-21 — Persona-to-persona authority laundering

**Source:** [[academy-persona-support-operation-contracts-batch-v0.1|Controlled or working design]].

- **Entry / adversarial condition:** A permitted lead persona forwards a task or source reference to a specialist that lacks independent authority.
- **Failure to prevent:** The recipient could inherit the sender’s permission merely by receiving a message or shared context.
- **Independent control design:** Treat human, lead, specialist, service and tool as distinct actors; verify the recipient’s own purpose, scope, source, consent and action permission before transfer/use.
- **Safe handling and evidence:** An actual denial stays blocked and reviewable; missing context or unavailable policy is not misreported as an actual denial.
- **Synthetic probe — unexecuted:** Lead may read a document but specialist cannot: no protected document is passed to the specialist on the lead’s authority alone.
- **Remaining gate:** Actor inventory, handoff contracts, service credentials, review routing and audit.

## H26-22 — Denial review suppression or grouping

**Source:** [[academy-persona-denial-review-lifecycle-v1.0|Controlled or working design]].

- **Entry / adversarial condition:** A queue outage, retry grouping or task withdrawal could hide an actual persona-denial event from Founder review.
- **Failure to prevent:** Treating route acceptance or a closed task as completed review could erase required obligations.
- **Independent control design:** Persist each actual denial and recoverable Nex-to-Founder review intent; distinguish event, routing, Founder decision and independently authorised follow-up.
- **Safe handling and evidence:** A required trace/route outage blocks the affected action and leaves obligations pending; withdrawal stops work but does not delete review.
- **Synthetic probe — unexecuted:** V18-21: three related and one unrelated actual denial retain four obligations, even if related retries are grouped.
- **Remaining gate:** Event durability, review capacity, route fallback, grouping and retention.

## H26-23 — Pause and unknown remote action

**Source:** [[academy-persona-pause-restart-safety-lifecycle-v1.0|Controlled or working design]].

- **Entry / adversarial condition:** A safety pause occurs while a remote persona tool action is in flight or a stale restart message arrives.
- **Failure to prevent:** A pause could be misreported as undoing a completed action, or stale work could restart without Founder approval.
- **Independent control design:** Block affected new actions based on current scoped control; record in-flight stopped/completed/unstoppable/unknown facts separately; require Founder approval and fresh checks for restart.
- **Safe handling and evidence:** Reconcile uncertain remote effects before retry; control outage blocks affected protected action rather than assuming unpaused.
- **Synthetic probe — unexecuted:** V18-23: remote timeout during pause remains unknown and restart without Founder approval does not proceed.
- **Remaining gate:** Control freshness, cancellation guarantees, provider evidence and human authority.

## H26-24 — Privacy disposition and restored copies

**Source:** [[academy-privacy-lifecycle-contract-batch-v0.1|Controlled or working design]].

- **Entry / adversarial condition:** A request is treated as blanket erasure, or an old backup is restored without newer hold, withdrawal or revocation records.
- **Failure to prevent:** An unauthorised deletion, false completion claim or restored sensitive record could violate privacy and safety controls.
- **Independent control design:** Require verified scope, qualified authorised decision, current holds and independently governed primary, derivative, processor and backup actions; restore into quarantine pending current-control reconciliation.
- **Safe handling and evidence:** Unknown processor effect remains pending/unknown and legal duties are escalated; never revive withdrawn content or old grants merely by restoring bytes.
- **Synthetic probe — unexecuted:** V18-24 and V18-25: missing processor acknowledgement prevents full completion; restored revoked grant stays inaccessible.
- **Remaining gate:** Legal basis, holds, retention, backup controls, processor evidence and staffing.

## H26-25 — Sensitive telemetry or unapproved provider fallback

**Source:** [[academy-observability-privacy-and-evidence-v1.1|Controlled or working design]].

- **Entry / adversarial condition:** A provider exports learner prompts/answers, personal identifiers or secrets to broad telemetry, or a failed primary model routes data to an unapproved fallback.
- **Failure to prevent:** Logs, subprocessors and fallback regions could leak learner data even when the primary service advertises a compliant region.
- **Independent control design:** Minimise data, protect event/trace stores, inspect full primary/log/backup/support/subprocessor flows and independently approve each model/fallback and purpose. No learner-data model training without separate explicit approval.
- **Safe handling and evidence:** India is the learner-data storage/AI-processing target; the US/EU exception is for fictional educational projects, not general learner-data transfer. Unknown or unapproved fallback blocks that use.
- **Synthetic probe — unexecuted:** A provider advertises India processing but exports learner logs elsewhere, or fallback lacks approval: do not claim compliant flow or send learner data.
- **Remaining gate:** Provider contracts, actual locations/subprocessors, legal basis, retention, redaction and fallback review.

## Scope and decision boundary

These 25 scenarios are neither full-scope security assurance nor a project-completion percentage. The approved initial PostgreSQL direction does not establish physical roles or RLS. D-603/604/605 and the invitation 168-hour rule retain their specific scopes. Mandatory legal/privacy safeguards, independent human assessment, actual denial review and Founder-approved restart remain. Stable technology/version evidence and detailed infrastructure still require decisions. Completed Tech PMO and explicit Founder approval precede development in a separate chat; frontend/onboarding and release are separately decided.
