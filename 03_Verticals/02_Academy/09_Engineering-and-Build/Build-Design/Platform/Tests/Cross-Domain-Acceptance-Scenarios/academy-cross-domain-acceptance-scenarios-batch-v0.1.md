---
title: "Academy — Cross-Domain Acceptance Scenarios"
version: "0.1"
status: draft
---

# Cross-domain acceptance — 25 scenario specifications

**Working approval:** [[academy-cross-domain-acceptance-approval-v1.0|D-627]] approves these specifications at their stated working scope; none has been executed and coverage remains incomplete.

Following [[academy-api-interaction-contracts-approval-v1.0|D-626]], these proposed scenarios expand the working [[academy-synthetic-acceptance-batch-v0.1|D-584 synthetic acceptance packs]] and [[academy-api-interaction-contracts-batch-v0.1|logical API interaction contracts]]. Each identifies reproducible fixture, actions, expected boundary, negative control and evidence needs. They remain **unexecuted design specifications**: no product code, real account, learner data, provider call, test environment or test result is claimed. No tooling, implementation, legal/business policy or release is authorised. Controlled requirements and later decisions prevail.

## Future execution discipline

Execute only after separately authorised development and an approved verification plan, using isolated fictitious fixtures, fake credentials and simulated external effects. Prevent outbound messages or real charges. A controlled clock must reflect the relevant trusted source and support the required precision; concurrency scenarios must synchronise at the actual contention boundary rather than merely sending sequential requests. Reset each fixture independently and compare authoritative records with response and downstream evidence, not only HTTP success. Counts refer to distinct business facts unless explicitly called attempts. Unknown, denied, unavailable and pending remain distinct. Do not expose raw personal data, credentials, answers, private chats or payment payloads in general logs.

For each future run record code/configuration revision, authorised environment, fixture and clock configuration, test/actor identity, ordered actions, observed versus expected facts, protected evidence references, limitations and independent reviewer. A failed prerequisite or missing observation is not a pass. Actual commands, transports, coverage criteria, operator assignment and pass/release authority are not selected here. These 25 scenarios refine examples; they are neither complete coverage nor a completion percentage.

## V18-01 — Separate personal and sponsored contexts

**Source:** [[academy-identity-operation-contracts-batch-v0.1|Controlled or working design]]. **Status:** unexecuted.

- **Synthetic setup:** Synthetic person has personal account P and sponsored account S, each with different progress and a current session.
- **Action sequence:** Select P and read its progress; select S and read its progress; revoke the S organisation relationship and attempt the same S read.
- **Expected observations:** Each authorised view contains only its own account’s progress; after revocation a fresh protected S read is blocked, without changing P.
- **Negative control:** An attempted association of the same email to both accounts is invalid under the one-account rule; an earlier selection or cached account reference does not merge histories or create access.
- **Evidence to capture:** Capture contextual decisions and authorised aggregate record references, not email, tokens or lesson content.
- **Open before future execution:** Context/session binding, role evidence and safe error semantics.

## V18-02 — Address verification bound to the correct association

**Source:** [[academy-identity-operation-contracts-batch-v0.1|Controlled or working design]]. **Status:** unexecuted.

- **Synthetic setup:** Synthetic account has valid verified A and an eligible pending B with independently generated proof flows.
- **Action sequence:** Deliver the B notice; attempt B verification with A proof; then in a fresh eligible fixture supply B’s own valid proof.
- **Expected observations:** Delivery and A proof alone do not verify B; the separate B proof may verify B only after all current conditions pass.
- **Negative control:** No account can learn another account’s address association from a rejected attempt.
- **Evidence to capture:** Preserve synthetic flow IDs in restricted evidence and actual proof-decision statuses, never proof secrets in logs.
- **Open before future execution:** Proof implementation, timing, pending reservation and normalisation.

## V18-03 — Revoked role cannot reuse stored result

**Source:** [[academy-api-interaction-contracts-batch-v0.1|Controlled or working design]]. **Status:** unexecuted.

- **Synthetic setup:** An authorised synthetic admin commits one scoped operation with a request identity; its role is then revoked.
- **Action sequence:** Retry the identical operation and request the previously stored outcome using the old session.
- **Expected observations:** No new effect is created; retrieval of the earlier result requires current authorisation and is not automatically disclosed.
- **Negative control:** Changing payload under the original key is a conflict, not a second authorised operation.
- **Evidence to capture:** Compare committed effect count and access decisions; keep result contents restricted.
- **Open before future execution:** Idempotency scope, retention, revocation propagation and response design.

## V18-04 — Last sponsored seat under concurrency

**Source:** [[academy-synthetic-acceptance-invitation-v0.1|Controlled or working design]]. **Status:** unexecuted.

- **Synthetic setup:** One verified synthetic organisation has one eligible available seat and two authorised independent issue requests.
- **Action sequence:** Synchronise both contenders at the reservation boundary; release both, then inspect committed claims and invitation identities.
- **Expected observations:** At most one reservation/issue commits for that seat; a failure or unknown is reported as such, not a fabricated second invitation.
- **Negative control:** Repeat on a clean fixture with reversed scheduling; do not assume a particular lock algorithm or mail delivery.
- **Evidence to capture:** Record race coordination, source state, committed claim count and both outcomes.
- **Open before future execution:** Isolation model, accepted contention fixture and operational retries.

## V18-05 — Invitation exact expiry and delayed delivery

**Source:** [[academy-synthetic-acceptance-invitation-v0.1|Controlled or working design]]. **Status:** unexecuted.

- **Synthetic setup:** Two fresh eligible fixtures have issue/queue at 2027-03-01 09:00 UTC, expiry 2027-03-08 09:00 UTC, and a later email observation.
- **Action sequence:** Attempt acceptance at 08:59 UTC in fixture A and at 09:00 UTC in fixture B; inspect delivery and reservation state separately.
- **Expected observations:** A may accept if all checks pass; B cannot accept at expiry. Original issue/queue time, not email delivery, determines both clocks.
- **Negative control:** Accepted seat cannot subsequently be released by a stale expiry worker; failed delivery does not reset the invitation.
- **Evidence to capture:** Capture trusted synthetic time, invitation transitions, seat outcome and separate notice observations.
- **Open before future execution:** Clock control, timestamp precision, delivery and contention mechanism.

## V18-06 — Accept versus cancel/expiry race

**Source:** [[academy-transaction-invitation-seat-v0.1|Controlled or working design]]. **Status:** unexecuted.

- **Synthetic setup:** A fresh pending invitation and reservation are eligible just before expiry; independent acceptance and cancellation contenders have appropriate authority.
- **Action sequence:** Contend on the same invitation and claim; inspect winner, terminal transition and allocation; separately run expiry at the exact boundary.
- **Expected observations:** Only one valid terminal transition wins; an accepted allocation is not released by a losing stale cancellation or expiry.
- **Negative control:** At or after the boundary, acceptance cannot win even if expiry worker is delayed.
- **Evidence to capture:** Record actual commit ordering and both outcomes without assuming FIFO delivery.
- **Open before future execution:** Atomic transition design, trusted clock and cancellation permission.

## V18-07 — Payment timeout and reconciliation

**Source:** [[academy-synthetic-acceptance-payment-v0.1|Controlled or working design]]. **Status:** unexecuted.

- **Synthetic setup:** Synthetic order and provider simulator are configured to commit an external charge while the local response is lost.
- **Action sequence:** Initiate once; report local uncertainty; query simulated provider evidence; re-run reconciliation and fulfilment handling.
- **Expected observations:** Initial timeout is unknown, not verified failure; after trusted evidence the payment is verified once and separately eligible fulfilment is evaluated once.
- **Negative control:** No automatic second charge; duplicate provider observations do not multiply confirmed payments or entitlements.
- **Evidence to capture:** Store simulated provider outcome, local attempt, reconciliation and fulfilment identities in restricted evidence.
- **Open before future execution:** Provider authentication, event keys, correction and finance ownership.

## V18-08 — Verified payment but delayed entitlement

**Source:** [[academy-commercial-operation-contracts-batch-v0.1|Controlled or working design]]. **Status:** unexecuted.

- **Synthetic setup:** Synthetic purchase has verified payment but fulfilment service is deliberately unavailable.
- **Action sequence:** Process verified payment, attempt entitlement activation, restore the dependency, and reconcile the original intent.
- **Expected observations:** Payment stays confirmed while access is pending/unknown; after eligible recovery, only one entitlement effect is recorded.
- **Negative control:** Never ask for a second payment solely because activation failed; no automatic access when independent eligibility is absent.
- **Evidence to capture:** Compare payment fact, fulfilment attempts and final entitlement record with matching source reference.
- **Open before future execution:** Consumer receipt, atomicity, fulfilment mapping and dependency recovery.

## V18-09 — Direct bundle separate start clocks

**Source:** [[academy-synthetic-acceptance-clocks-v0.1|Controlled or working design]]. **Status:** unexecuted.

- **Synthetic setup:** Synthetic direct AG+FDE bundle payment is verified on 2027-04-10 10:30 UTC; later full AG completion is verified with certificate pending.
- **Action sequence:** Inspect clocks after purchase and after AG completion; deliberately initiate eligible FDE on 2027-12-01 12:00 UTC.
- **Expected observations:** AG begins at the evidenced purchase; FDE has no start until the deliberate eligible initiation, even if certificate is still pending.
- **Negative control:** A preview, invitation or completion alone must not start FDE; replay must not reset the start.
- **Evidence to capture:** Capture purchase, verified completion, initiation and distinct anchor references.
- **Open before future execution:** Precise evidence sources, time precision and eligibility implementation.

## V18-10 — Paid FQP leap-day anniversary

**Source:** [[academy-programme-calendar-boundary-decision-v1.0|Controlled or working design]]. **Status:** unexecuted.

- **Synthetic setup:** Synthetic paid FQP learner has verified payment and pathway eligibility; controlled initiation occurs 2028-02-29 10:00 Asia/Kolkata.
- **Action sequence:** Commit deliberate start, inspect expiry, retry same initiation, then attempt access just before and exactly at expiry.
- **Expected observations:** Original start persists; expiry is 2029-02-28 10:00 Asia/Kolkata; valid access is strictly before, not at, expiry.
- **Negative control:** A duplicate event cannot create a new year; complimentary FQP timing is not inferred.
- **Evidence to capture:** Capture original start, timezone, computed expiry, replay result and access decisions.
- **Open before future execution:** Trusted time, exact precision and actual zone-aware calculation.

## V18-11 — Suspension versus programme removal

**Source:** [[academy-commercial-operation-contracts-batch-v0.1|Controlled or working design]]. **Status:** unexecuted.

- **Synthetic setup:** One sponsored synthetic seat holds separate active AG and FDE entitlements; no credit exists initially.
- **Action sequence:** Suspend and restore AG inside its year, then formally remove AG while leaving the FDE entitlement valid.
- **Expected observations:** Suspension/restoration neither creates credit nor changes start. Formal removal is a separate event; seat remains while FDE entitlement remains.
- **Negative control:** No unrelated programme is removed and no cash refund is invented; credit remains subject to actual determination.
- **Evidence to capture:** Inspect both entitlement states, anchor, seat claim and removal/credit records.
- **Open before future execution:** Removal authority, cutoff, correction and support process.

## V18-12 — FDE credit threshold boundaries

**Source:** [[academy-commercial-operation-contracts-batch-v0.1|Controlled or working design]]. **Status:** unexecuted.

- **Synthetic setup:** Use separate eligible formal-removal FDE fixtures with verified paid-unit evidence and the approved equal-weight denominator 34.
- **Action sequence:** Determine standard credits for 6/34, 7/34, 17/34 and 18/34 completed paid units.
- **Expected observations:** 6/34 is full, 7/34 is half, exactly 17/34 is half, and 18/34 is none; retain exact fractions rather than rounded percentages.
- **Negative control:** Apply these only to eligible standard removal cases; do not substitute the D-604 special case or infer monetary value.
- **Evidence to capture:** Capture source unit references, exact numerator/denominator, rule version and separate determinations.
- **Open before future execution:** Progress cutoff, evidence mapping, rounding presentation and valuation.

## V18-13 — Sponsored pre-start credit exception

**Source:** [[academy-prestart-sponsored-credit-decision-v1.0|Controlled or working design]]. **Status:** unexecuted.

- **Synthetic setup:** Separate synthetic fixtures include paid sponsored FDE bundle and paid sponsored FQP, both formally removed before start with no paid unit completed.
- **Action sequence:** Determine entitlement for each and inspect same-programme/pathway restriction and removal time; inspect an excluded suspension fixture separately.
- **Expected observations:** Specified removals have full same-programme credit expiring one year after removal; FQP is restricted to original FQP/pathway. Precise calendar calculation is still open.
- **Negative control:** No fictional programme start or cash refund; suspension is not formal removal, and the exception is not automatically extended to direct or complimentary cases.
- **Evidence to capture:** Capture removal, paid-sponsorship and completion evidence, supported decision and pending precise expiry calculation.
- **Open before future execution:** D-604 calendar/leap calculation, actual offer and issuance procedure.

## V18-14 — Two credit halves and committed expiry

**Source:** [[academy-credit-redemption-boundary-decision-v1.0|Controlled or working design]]. **Status:** unexecuted.

- **Synthetic setup:** Two same-programme eligible unused synthetic halves A and B expire at 10:00 and 11:00 respectively on the same controlled date.
- **Action sequence:** Request redemption before 10:00 but force the proposed commit at exactly 10:00; inspect both fractions afterward.
- **Expected observations:** Redemption cannot commit using A because A is not valid strictly before its own expiry at commit; B remains unused with its own later expiry.
- **Negative control:** A request or reservation before expiry is not committed redemption; no partial consumption of B is permitted for the failed combined transaction.
- **Evidence to capture:** Record request/commit times, both fraction states and factual result.
- **Open before future execution:** Clock precision, reservation, locking and mixed-payment terms.

## V18-15 — Concurrent credit consumption

**Source:** [[academy-transaction-invariant-contracts-batch-v0.1|Controlled or working design]]. **Status:** unexecuted.

- **Synthetic setup:** Two eligible halves support one combination; two authorised requests concurrently attempt to use the same contributors before either expiry.
- **Action sequence:** Synchronise both at their commit boundary and allow contention; inspect each fraction and both outcomes.
- **Expected observations:** At most one redemption can consume the same contributors; a failed or uncertain request cannot appear as another committed redemption.
- **Negative control:** A changed payload with the same operation key conflicts; unknown commit is reconciled before retry.
- **Evidence to capture:** Capture commit ordering, source versions, contributor states and deduplication result.
- **Open before future execution:** Isolation strategy, idempotency horizon and authorised retry.

## V18-16 — Free preview and independent file access

**Source:** [[academy-learning-assessment-operation-contracts-batch-v0.1|Controlled or working design]]. **Status:** unexecuted.

- **Synthetic setup:** Synthetic learner has verified email and no paid entitlement; first two AG lessons are published with text and prepared audio.
- **Action sequence:** Read text and prepared audio of the first two lessons; request a third paid lesson and an AI teaching action; independently attempt direct file access.
- **Expected observations:** Approved preview text/audio may be served after current checks; no third paid lesson or AI teaching follows from preview alone; file access has its own checks.
- **Negative control:** An object key or cached link is not general authorisation; policy outage is unavailable, not a fake permission decision.
- **Evidence to capture:** Capture source publication, account eligibility, policy and file-boundary outcomes without lesson contents.
- **Open before future execution:** Preview representation, signed-link revocation and file policy.

## V18-17 — Progress save lost acknowledgement

**Source:** [[academy-learning-assessment-operation-contracts-batch-v0.1|Controlled or working design]]. **Status:** unexecuted.

- **Synthetic setup:** Synthetic learner has a qualifying unit event and valid entitlement; simulate a committed progress write with lost response.
- **Action sequence:** Submit once, lose the response, then retry with the same scoped identity; inspect authoritative progress and formal assessment state.
- **Expected observations:** Exactly one attributable progress event/effect is retained if the first commit is verified; progress does not create formal assessment completion.
- **Negative control:** If the original commit cannot be resolved, the result stays uncertain rather than assuming success or failure.
- **Evidence to capture:** Capture source write, retry identity, returned facts and assessment state.
- **Open before future execution:** Qualifying event definition, idempotency and persistence evidence.

## V18-18 — Assessment upload is not submission

**Source:** [[academy-human-assessment-intake-v0.1|Controlled or working design]]. **Status:** unexecuted.

- **Synthetic setup:** An eligible synthetic learner stages required evidence and the file service confirms upload; no submission receipt exists.
- **Action sequence:** Inspect assessment state; begin finalisation and simulate a lost acknowledgement; query the authoritative attempt.
- **Expected observations:** Upload alone is not acceptance; a confirmed submission requires actual finalisation evidence and receipt; if commit is unknown, report uncertainty.
- **Negative control:** Do not infer timeliness from upload time or automatically fail merely because an outcome is unresolved.
- **Evidence to capture:** Record file version, validation, attempt, actual commit and truthful receipt separately.
- **Open before future execution:** Cutoff semantics, integrity checks, retry and version binding.

## V18-19 — Independent FDE decision with matching evidence

**Source:** [[academy-human-assessment-rules-v0.1|Controlled or working design]]. **Status:** unexecuted.

- **Synthetic setup:** Synthetic FDE attempt has ZIP version Z1, recorded Professional Review R1 and relevant actual-run/test evidence; a properly assigned independent human is available.
- **Action sequence:** First omit R1 and attempt decision; then use a fresh complete fixture with Z1/R1 and the relevant run/test evidence for human review.
- **Expected observations:** Incomplete evidence cannot be presented as a completed FDE decision; the assigned independent human considers both artifacts and FC1–FC8 with the run/test evidence.
- **Negative control:** An AI recommendation or run alone is not a pass; a live demonstration or automatic average is not imposed.
- **Evidence to capture:** Capture evidence-version linkage, assignment, human decision and actual execution provenance in protected records.
- **Open before future execution:** Reviewer staffing, safe execution, permitted corrections and evidence storage.

## V18-20 — Credential issued but delivery uncertain

**Source:** [[academy-human-assessment-credential-v0.1|Controlled or working design]]. **Status:** unexecuted.

- **Synthetic setup:** Synthetic eligible completion has an authorised issued credential; its delivery attempt times out after possible provider acceptance.
- **Action sequence:** Inspect issuance; reconcile the original delivery attempt; repeat status query without issuing again.
- **Expected observations:** One credential remains issued; delivery is unknown until supported by provider evidence, and acceptance is not proof of delivery.
- **Negative control:** Credential verification does not disclose private assessment evidence; role assignment is not implied.
- **Evidence to capture:** Capture issuance reference, notice attempts, observations and authorised response fields.
- **Open before future execution:** Provider callback evidence, verification fields and identity recovery.

## V18-21 — Actual persona denials and routing outage

**Source:** [[academy-synthetic-acceptance-persona-v0.1|Controlled or working design]]. **Status:** unexecuted.

- **Synthetic setup:** Synthetic task causes three related and one unrelated actual denial; Nex routing is temporarily unavailable.
- **Action sequence:** Record all denials, group related attempts for presentation, withdraw one underlying request, then restore routing and inspect obligations.
- **Expected observations:** Four actual events and individual review obligations survive; all denied work stays blocked; withdrawal does not erase required review via Nex to Founder.
- **Negative control:** A policy timeout in a separate fixture is unavailable/indeterminate, not a fifth actual denial. Grouping cannot erase event identity.
- **Evidence to capture:** Capture protected denial events, grouping, route attempts and Founder review state without private prompts.
- **Open before future execution:** Routing durability, grouping criteria, review staffing and trace retention.

## V18-22 — Founder decision does not override consent

**Source:** [[academy-persona-denial-review-lifecycle-v1.0|Controlled or working design]]. **Status:** unexecuted.

- **Synthetic setup:** An actual denied synthetic request has a request-specific simulated Founder review decision; relevant learner permission changes before any follow-up.
- **Action sequence:** Apply the review decision, revoke permission, then attempt the formerly requested action and inspect the original review.
- **Expected observations:** Decision is distinct from execution; fresh checks block the action where consent or authority is absent, while review evidence remains.
- **Negative control:** A non-Founder Super Admin is not a substitute for the Founder on this denial-review decision.
- **Evidence to capture:** Capture decision scope, changed permission, fresh policy outcome and no-effect evidence.
- **Open before future execution:** Decision interface, privacy rules, evidence access and operator identity.

## V18-23 — Pause with uncertain remote action

**Source:** [[academy-persona-pause-restart-safety-lifecycle-v1.0|Controlled or working design]]. **Status:** unexecuted.

- **Synthetic setup:** Synthetic persona task has a remote tool action in flight; a scoped pause is authorised and the simulated provider response is lost.
- **Action sequence:** Pause the scope; attempt another action; inspect the in-flight result and attempt restart without Founder approval.
- **Expected observations:** New affected work is blocked; the in-flight effect remains unknown until reconciled; restart cannot proceed without Founder approval and fresh checks.
- **Negative control:** A pause is not proof that a completed or unstoppable action was undone; do not replay an unknown remote effect.
- **Evidence to capture:** Capture pause scope, remote attempt, status evidence and denied restart decision.
- **Open before future execution:** Provider cancellation, restart mechanism, human coverage and escalation.

## V18-24 — Privacy disposition with processor unknown

**Source:** [[academy-privacy-lifecycle-contract-batch-v0.1|Controlled or working design]]. **Status:** unexecuted.

- **Synthetic setup:** A verified synthetic request has an authorised record-specific disposition; no applicable hold blocks the primary action; processor acknowledgement is unavailable.
- **Action sequence:** Execute only a simulated primary disposition, query processor status, and inspect backup treatment and case response facts.
- **Expected observations:** Primary effect, external pending/unknown and backup handling remain distinct; no full deletion completion is claimed without required evidence.
- **Negative control:** In a separate hold fixture, affected disposal is blocked and authorised legal/privacy review handles applicable duties; request alone is not blanket authority.
- **Evidence to capture:** Capture decision scope, per-destination outcomes and hold state without exposing personal content.
- **Open before future execution:** Legal basis, retention, processor terms, deadlines and privacy staffing.

## V18-25 — Restore with revocation and withdrawal

**Source:** [[academy-runbook-backup-restore-and-service-recovery-v1.1|Controlled or working design]]. **Status:** unexecuted.

- **Synthetic setup:** A synthetic backup contains an old active grant and a published source; current authoritative records show that grant revoked and the source withdrawn.
- **Action sequence:** Restore to an isolated target; attempt protected access and retrieval before and after reconciling current controls.
- **Expected observations:** The restored copy remains quarantined until current controls are verified; neither the old grant nor withdrawn source becomes accessible merely because bytes were restored.
- **Negative control:** Old queued payments, messages or persona actions are not automatically replayed; missing current control evidence keeps affected scope quarantined.
- **Evidence to capture:** Capture source/target lineage, current control evidence, access attempts and outstanding reconciliation.
- **Open before future execution:** Backup plan, keys, restore mechanics, RPO/RTO, approver and drills.

## Decision and delivery boundary

D-603 governs the Asia/Kolkata programme-year anniversary and strict access-before-expiry boundary; invitations instead expire at or after 168 elapsed hours from Academy issue/queue. D-604 is restricted to its specified paid sponsored pre-start removal exception and does not settle its precise calendar calculation; D-605 applies at committed redemption. Existing human assessment, privacy, mandatory denial review and safety controls remain. Explicit Founder approval of the completed Tech PMO and a separate frontend/onboarding discussion precede development in another chat; release is a separate decision.
