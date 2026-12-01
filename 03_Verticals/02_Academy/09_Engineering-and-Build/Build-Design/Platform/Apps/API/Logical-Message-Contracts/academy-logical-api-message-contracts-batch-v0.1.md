---
title: "Academy — Logical API Message Contracts"
version: "0.1"
status: draft
---

# Logical API message contracts — 25 field-level designs

**Working approval:** [[academy-logical-api-message-contracts-approval-v1.0|D-637]] approves this batch at its stated working scope; wire protocol, implementation and verification remain open.

Following [[academy-reconciliation-playbooks-approval-v1.0|D-636]], these message designs refine the approved-scope [[academy-api-interaction-contracts-batch-v0.1|X17 interactions]], [[academy-record-integrity-specifications-batch-v0.1|D22 integrity]], [[academy-record-access-enforcement-contracts-batch-v0.1|P23 access]], [[academy-commit-boundary-specifications-batch-v0.1|T24 commits]] and [[academy-reconciliation-playbooks-batch-v0.1|Q27 reconciliation]]. They specify proposed logical data shape and field handling—not routes, a wire schema, database tables, selected protocol, framework, provider, permission or implementation. Controlled sources and later decisions prevail; D-606 keeps the API in Platform `apps/api` initially.

## Field and outcome semantics

`R` means required for the operation as described; `C` is conditional and its condition is described in that operation or its authorised outcome. Unmarked response fields are permitted only when the stated factual outcome is established **and** current disclosure is authorised; absence is not zero, success or proof of nonexistence. `ref` is an opaque, scoped logical reference; `ref-list` is a non-empty list of such references; `version` is an opaque concurrency revision; `instant` is a server-evidenced time with precision unresolved; `integer` is a bounded non-negative whole number where applicable; `text` and `sensitive-text` require purpose and length limits; `secret` requires confidential handling and must not enter routine logs; `category` and `state` are symbolic concepts, not approved exhaustive enums; `affirmation` means an explicit affirmative act, not a default. Actual wire types, nullability, validation limits, encoding and endpoint conventions remain to be decided.

For mutations, the common proposed envelope includes a caller-provided `operation_key` scoped and bound server-side to trusted actor, operation, resource scope and canonical request intent. The protected `proof` or bearer capability must not be logged or indiscriminately copied into fingerprint material; exact secure fingerprint technique, key retention and concurrency remain open. Same key and same intent resolve the original authorised outcome; changed intent conflicts. Current permission is required even to disclose a previously stored result. `correlation_ref` is for tracing, not identity, idempotency or authority. An authenticated actor, selected context, actual current roles and relationship are server-resolved, never trusted from client claims. Reads need not carry an idempotency key.

The result has a logical outcome (`confirmed`, `pending`, `denied`, `needs_context`, `unavailable`, `uncertain` or `conflict` as applicable) and only authorised evidence fields. These are illustrative categories, not a final public error taxonomy or wire codes; avoid enumeration. A local confirmation never proves a distinct remote effect. Resolve unknown commits or provider effects before unsafe repeat. Missing mandatory policy/trace blocks affected work but is not an actual denial; each actual persona denial remains individually routed through Nex to Founder. All examples below are **synthetic and unexecuted**. Exact error design, accessibility, retention and legal/privacy review remain open.

## L28-01 — Select account context

**Trace:** [[academy-api-interaction-contracts-batch-v0.1#X17-01 — Select account context|X17-01]].

- **Request fields:** `account_ref:ref R; purpose:text R`.
- **Permitted result fields:** `context_ref:ref; account_category:category`.
- **Validation and authority:** Resolve current actor-to-account relationship and account category independently; no account merge or role follows selection.
- **Disclosure / effect boundary:** context_ref is scoped server state, never a bearer grant; current relationship is rechecked at every use.
- **Synthetic probe — unexecuted:** Revoked sponsored relationship invalidates further protected use of old context; personal history remains separate.
- **Open before implementation:** Session binding, purpose vocabulary and context expiry.

## L28-02 — Start address verification

**Trace:** [[academy-api-interaction-contracts-batch-v0.1#X17-02 — Start address verification|X17-02]].

- **Request fields:** `account_ref:ref R; proposed_address:sensitive-text R; address_role:category R`.
- **Permitted result fields:** `flow_ref:ref; verification_state:state`.
- **Validation and authority:** Resolve actor/account; A-first rule, association limit and cross-account uniqueness apply; dispatch is not proof.
- **Disclosure / effect boundary:** Protect address and flow reference; do not disclose whether another account holds the address. No code in routine logs.
- **Synthetic probe — unexecuted:** Provider accepts a message but no valid B proof exists: association is not verified.
- **Open before implementation:** Address canonicalisation, pending reservation and proof/dispatch timing.

## L28-03 — Complete address proof

**Trace:** [[academy-api-interaction-contracts-batch-v0.1#X17-03 — Complete address proof|X17-03]].

- **Request fields:** `flow_ref:ref R; proof:secret R`.
- **Permitted result fields:** `association_ref:ref; verification_state:state`.
- **Validation and authority:** Bind proof to exact flow, account, association and action; require B’s own proof and applicable current B2B approval.
- **Disclosure / effect boundary:** Do not echo or retain proof in generic logs; generic invalid outcomes must not reveal another account.
- **Synthetic probe — unexecuted:** Valid A proof cannot verify B even if B’s message was delivered.
- **Open before implementation:** Proof mechanism, expiry, attempt limits and idempotent lookup.

## L28-04 — Assign scoped role

**Trace:** [[academy-api-interaction-contracts-batch-v0.1#X17-04 — Assign scoped role|X17-04]].

- **Request fields:** `subject_ref:ref R; template_version_ref:ref R; scope_ref:ref R`.
- **Permitted result fields:** `assignment_ref:ref; assignment_state:state`.
- **Validation and authority:** An independently authorised human may assign only an approved template in current delegable scope; recheck at commit.
- **Disclosure / effect boundary:** Persona suggestion, claimed role and reporting relationship are not grants; return scoped assignment only to an authorised viewer.
- **Synthetic probe — unexecuted:** Revoked administrator or persona suggestion cannot produce a new role assignment.
- **Open before implementation:** Delegation model, overlapping grants and assignment correction.

## L28-05 — Read organisation review state

**Trace:** [[academy-api-interaction-contracts-batch-v0.1#X17-05 — Read organisation review state|X17-05]].

- **Request fields:** `organisation_ref:ref R; purpose:text R`.
- **Permitted result fields:** `review_state:state; next_step_category:category C`.
- **Validation and authority:** Check current relationship, actor and permitted view for this exact organisation; a pending decision is not verified.
- **Disclosure / effect boundary:** Exclude reviewer evidence and other-organisation data; avoid enumeration through differing errors or response fields.
- **Synthetic probe — unexecuted:** A sponsor from organisation A cannot discover organisation B’s confidential review.
- **Open before implementation:** Viewer field policy and review-status taxonomy.

## L28-06 — Create purchase intent

**Trace:** [[academy-api-interaction-contracts-batch-v0.1#X17-06 — Create purchase intent|X17-06]].

- **Request fields:** `selection_ref:ref R; buyer_context_ref:ref R; offer_ref:ref C; quantity:integer C`.
- **Permitted result fields:** `order_ref:ref; offer_terms_ref:ref C; order_state:state`.
- **Validation and authority:** Server derives authorised buyer, approved offer, price, currency and scope; quantity applies only when permitted for seat purchases.
- **Disclosure / effect boundary:** Client price, total or sponsor claim is not authoritative and is not accepted as a charge fact; creation is not payment.
- **Synthetic probe — unexecuted:** Same operation identity with changed programme or quantity conflicts; a submitted lower price cannot establish the charge.
- **Open before implementation:** Approved catalogue, pricing, tax, terms, currency and quantity bounds.

## L28-07 — Reconcile payment status

**Trace:** [[academy-api-interaction-contracts-batch-v0.1#X17-07 — Reconcile payment status|X17-07]].

- **Request fields:** `order_ref:ref C; attempt_ref:ref C`.
- **Permitted result fields:** `payment_state:state; fulfilment_state:state`.
- **Validation and authority:** At least one authorised order or attempt reference is required; correlate authenticated provider evidence to merchant, amount, currency and exact attempt.
- **Disclosure / effect boundary:** No raw card credentials or provider payload; keep verified payment and fulfilment independently represented.
- **Synthetic probe — unexecuted:** A provider timeout remains unknown; paid status cannot be inferred from a browser claim or trigger another charge.
- **Open before implementation:** Provider observation mapping, status disclosure and reconciliation authority.

## L28-08 — Issue sponsored invitation

**Trace:** [[academy-api-interaction-contracts-batch-v0.1#X17-08 — Issue sponsored invitation|X17-08]].

- **Request fields:** `organisation_ref:ref R; pool_ref:ref R; recipient_address:sensitive-text R; programme_scope_ref:ref R`.
- **Permitted result fields:** `invitation_ref:ref; invitation_state:state; issue_at:instant C`.
- **Validation and authority:** Verify authorised sponsor, organisation review, paid scope and capacity; issue/queue and reservation require a coherent owning boundary.
- **Disclosure / effect boundary:** Recipient and invitation are protected; provider acceptance or delivery is separate from the 168-hour issue/queue clock.
- **Synthetic probe — unexecuted:** Two requests for the final seat cannot both reserve it; failed email does not reset issue_at.
- **Open before implementation:** Recipient proof, pool strategy, notification policy and trusted time.

## L28-09 — Accept sponsored invitation

**Trace:** [[academy-api-interaction-contracts-batch-v0.1#X17-09 — Accept sponsored invitation|X17-09]].

- **Request fields:** `invitation_ref:ref R; recipient_proof:secret C`.
- **Permitted result fields:** `invitation_state:state; claim_ref:ref C; sponsored_ag_start_at:instant C`.
- **Validation and authority:** Authenticate and prove intended claimant as required; conditionally accept strictly before issue/queue plus 168 elapsed hours with valid seat and current eligibility.
- **Disclosure / effect boundary:** Return claim/start only after the owning facts cohere and viewer is authorised; secret proof is not echoed.
- **Synthetic probe — unexecuted:** Acceptance at the expiry instant fails; a stale expiry job cannot release a previously accepted claim.
- **Open before implementation:** Claimant proof, concurrent transition mechanism and result visibility.

## L28-10 — Check entitlement and programme eligibility

**Trace:** [[academy-api-interaction-contracts-batch-v0.1#X17-10 — Check entitlement and programme eligibility|X17-10]].

- **Request fields:** `account_ref:ref R; programme_ref:ref R; purpose:text R; pathway_ref:ref C`.
- **Permitted result fields:** `eligibility_state:state; reason_category:category C`.
- **Validation and authority:** Resolve current account, programme, applicable pathway, entitlements, restrictions and prerequisite evidence independently.
- **Disclosure / effect boundary:** Return only permitted coarse reason; an eligibility result is not a programme start or transferable grant.
- **Synthetic probe — unexecuted:** An FDE bundle learner without verified full AG completion does not receive a confirmed eligible start.
- **Open before implementation:** Eligible reason taxonomy, preview rules and cache freshness.

## L28-11 — Initiate bundle FDE

**Trace:** [[academy-api-interaction-contracts-batch-v0.1#X17-11 — Initiate bundle FDE|X17-11]].

- **Request fields:** `account_ref:ref R; programme_ref:ref R; initiation_intent:affirmation R`.
- **Permitted result fields:** `start_at:instant; expiry_at:instant`.
- **Validation and authority:** Require explicit learner initiation and verified full AG completion, current entitlement and authority; anchor the year only on committed start.
- **Disclosure / effect boundary:** Return actual recorded times, not client time or invitation date; apply Asia/Kolkata same-date/time anniversary, Feb 29 to Feb 28.
- **Synthetic probe — unexecuted:** Accepting an AG invitation without deliberate FDE initiation does not start the FDE year.
- **Open before implementation:** Initiation confirmation, time precision and correction authority.

## L28-12 — Initiate paid FQP

**Trace:** [[academy-api-interaction-contracts-batch-v0.1#X17-12 — Initiate paid FQP|X17-12]].

- **Request fields:** `account_ref:ref R; programme_ref:ref R; original_pathway_ref:ref R; initiation_intent:affirmation R`.
- **Permitted result fields:** `start_at:instant; expiry_at:instant`.
- **Validation and authority:** Require current paid FQP eligibility, original faculty/assessor/combined pathway and deliberate eligible learner initiation; experienced FDE pre-check remains distinct.
- **Disclosure / effect boundary:** A qualification is not an operational role. Do not infer complimentary FQP terms or timing from paid rules.
- **Synthetic probe — unexecuted:** A paid or invited learner who has not initiated has no FQP start; replay returns the original authorised result.
- **Open before implementation:** Pathway evidence, pre-check procedure and complimentary policy.

## L28-13 — Record formal removal and credit decision

**Trace:** [[academy-api-interaction-contracts-batch-v0.1#X17-13 — Record formal removal and credit decision|X17-13]].

- **Request fields:** `account_ref:ref R; programme_ref:ref R; expected_revision:version C; reason_ref:ref C`.
- **Permitted result fields:** `removal_ref:ref; removal_state:state; credit_determination_state:state`.
- **Validation and authority:** An authorised human decision and current programme state are required; derive progress evidence and distinguish suspension. Ordinary bands are full at ≤20%, half at >20–50%, none at >50%.
- **Disclosure / effect boundary:** D-604 separately covers specified paid sponsored FDE bundle or paid sponsored FQP removal before start with no paid unit completed: full same-programme credit for one year; FQP original pathway applies. Do not infer cash refund or invent start.
- **Synthetic probe — unexecuted:** Qualifying pre-start sponsored removal creates no fictional start; the precise credit-expiry calendar calculation remains open.
- **Open before implementation:** Decision authority, cutoff, correction, credit value and D-604 calendar calculation.

## L28-14 — Commit credit redemption

**Trace:** [[academy-api-interaction-contracts-batch-v0.1#X17-14 — Commit credit redemption|X17-14]].

- **Request fields:** `programme_ref:ref R; fraction_refs:ref-list R; original_pathway_ref:ref C; purchase_context_ref:ref R`.
- **Permitted result fields:** `redemption_ref:ref; consumption_state:state; consumed_fraction_refs:ref-list C`.
- **Validation and authority:** A full credit or two qualifying halves must match same programme and original FQP pathway if applicable; each must be valid strictly before its own expiry and unconsumed at commit.
- **Disclosure / effect boundary:** Request, preflight or reservation is not consumption; an unknown commit must be reconciled before retry.
- **Synthetic probe — unexecuted:** At one half’s expiry combined redemption cannot commit; the later unused half remains valid until its own expiry.
- **Open before implementation:** Fraction representation, reservation, valuation, settlement and atomicity.

## L28-15 — Read authorised lesson

**Trace:** [[academy-api-interaction-contracts-batch-v0.1#X17-15 — Read authorised lesson|X17-15]].

- **Request fields:** `account_ref:ref R; lesson_version_ref:ref R; content_kind:category R; purpose:text R`.
- **Permitted result fields:** `content_ref:ref C; access_state:state`.
- **Validation and authority:** Check current account, publication, entitlement or approved preview, source state and independent file access.
- **Disclosure / effect boundary:** Free AG/FDE preview is first two lessons for verified email with text/prepared audio, not AI teaching; a content ref is not a grant.
- **Synthetic probe — unexecuted:** A preview learner without entitlement cannot read a third paid lesson.
- **Open before implementation:** Permitted content formats, link lifetime, cache and disclosure policy.

## L28-16 — Record learning progress

**Trace:** [[academy-api-interaction-contracts-batch-v0.1#X17-16 — Record learning progress|X17-16]].

- **Request fields:** `account_ref:ref R; programme_version_ref:ref R; unit_version_ref:ref R; activity_evidence_ref:ref R`.
- **Permitted result fields:** `progress_event_ref:ref; progress_state:state`.
- **Validation and authority:** Verify actor/account, applicable current unit/version and qualifying activity independently; never treat a client percentage as authoritative.
- **Disclosure / effect boundary:** Confirmed progress is not formal assessment pass; return minimum authorised status and protect activity evidence.
- **Synthetic probe — unexecuted:** Retry after lost response cannot apply the same qualifying activity twice.
- **Open before implementation:** Qualifying event definitions, correction and version transition.

## L28-17 — Create bounded evidence upload

**Trace:** [[academy-api-interaction-contracts-batch-v0.1#X17-17 — Create bounded evidence upload|X17-17]].

- **Request fields:** `attempt_ref:ref R; evidence_purpose:category R; declared_media_type:text R; declared_size:integer R`.
- **Permitted result fields:** `staging_ref:ref; upload_capability:secret C; staging_state:state`.
- **Validation and authority:** Check current learner/attempt and permitted purpose; actual bytes are untrusted and must pass applicable size/type, validation and ownership checks.
- **Disclosure / effect boundary:** Capability is scoped and sensitive; successful staging is not final submission. Do not claim immediate revocation of already issued bearer links.
- **Synthetic probe — unexecuted:** Upload completes but formal submission has not committed: no accepted-submission claim.
- **Open before implementation:** Size/type limits, scanning, upload capability lifetime and revocation.

## L28-18 — Finalise assessment submission

**Trace:** [[academy-api-interaction-contracts-batch-v0.1#X17-18 — Finalise assessment submission|X17-18]].

- **Request fields:** `attempt_ref:ref R; evidence_version_refs:ref-list R; expected_revision:version C`.
- **Permitted result fields:** `submission_ref:ref; receipt_ref:ref C; submission_state:state`.
- **Validation and authority:** Validate exact owned ready evidence versions, current learner/attempt and applicable rules at protected commit; required evidence is determined by assessment type.
- **Disclosure / effect boundary:** Upload completion is not a final receipt; return receipt only when supported and never echo private files.
- **Synthetic probe — unexecuted:** A cutoff-bound upload exists but finalisation is unknown: no fabricated timely receipt.
- **Open before implementation:** Cutoff precision, readiness checks, resubmission and correction.

## L28-19 — Record independent human assessment

**Trace:** [[academy-api-interaction-contracts-batch-v0.1#X17-19 — Record independent human assessment|X17-19]].

- **Request fields:** `submission_ref:ref R; standard_version_ref:ref R; evidence_version_refs:ref-list R; decision:category R; rationale_ref:ref R`.
- **Permitted result fields:** `decision_ref:ref; decision_state:state; decision_revision:version C`.
- **Validation and authority:** Verify current assigned independent human and evidence. For formal FDE FC1–FC8, consider project ZIP and recorded Professional Review together with a relevant actual run/test.
- **Disclosure / effect boundary:** A model recommendation or automatic average is not the human decision; disclosure of rationale follows separate permissions.
- **Synthetic probe — unexecuted:** Synthetic AI pass without independent human decision cannot create a confirmed human pass.
- **Open before implementation:** Reviewer capacity, decision correction, rationale visibility and test evidence.

## L28-20 — Read credential status

**Trace:** [[academy-api-interaction-contracts-batch-v0.1#X17-20 — Read credential status|X17-20]].

- **Request fields:** `credential_ref:ref C; completion_ref:ref C; purpose:text R`.
- **Permitted result fields:** `completion_state:state C; issuance_state:state C; delivery_state:state C`.
- **Validation and authority:** Require an authorised scoped credential or completion reference and current disclosure/verification purpose.
- **Disclosure / effect boundary:** Do not return project files, recording, private assessment details or unrelated learner data by default; issue and delivery remain distinct.
- **Synthetic probe — unexecuted:** Issued credential with uncertain delivery does not justify duplicate issuance.
- **Open before implementation:** Verification audience, safe public fields, correction and revocation.

## L28-21 — Start persona task

**Trace:** [[academy-api-interaction-contracts-batch-v0.1#X17-21 — Start persona task|X17-21]].

- **Request fields:** `capability_ref:ref R; purpose:text R; scoped_task_ref:ref R; input_ref:ref C`.
- **Permitted result fields:** `task_ref:ref; task_state:state`.
- **Validation and authority:** Resolve human, persona, task scope, source, consent and each downstream tool/recipient independently; required policy and trace must be available.
- **Disclosure / effect boundary:** Accepted task is not a completed external action. Actual persona denial remains denied and creates an individual Nex-to-Founder review; indeterminate is not actual denial.
- **Synthetic probe — unexecuted:** A policy timeout prevents protected work without creating a false actual-denial event.
- **Open before implementation:** Actor inventory, consent design, task-state vocabulary and trace.

## L28-22 — Inspect persona task or tool outcome

**Trace:** [[academy-api-interaction-contracts-batch-v0.1#X17-22 — Inspect persona task or tool outcome|X17-22]].

- **Request fields:** `task_ref:ref R; purpose:text R`.
- **Permitted result fields:** `task_state:state; effect_state:state C; permitted_output_ref:ref C`.
- **Validation and authority:** Recheck current recipient and task scope, purpose, source and output classification; determine remote effect from its own evidence.
- **Disclosure / effect boundary:** Do not expose internal denial details or private source by default; model output is not proof that a tool executed.
- **Synthetic probe — unexecuted:** A remote action times out after dispatch: effect remains unknown until evidence resolves it.
- **Open before implementation:** Tool-status model, provider evidence and output filtering.

## L28-23 — Withdraw persona request

**Trace:** [[academy-api-interaction-contracts-batch-v0.1#X17-23 — Withdraw persona request|X17-23]].

- **Request fields:** `task_ref:ref R; withdrawal_intent:affirmation R`.
- **Permitted result fields:** `withdrawal_state:state; effect_state:state C`.
- **Validation and authority:** Verify authorised requester and current task; stop stoppable future work and independently track effects already completed or unknown.
- **Disclosure / effect boundary:** Withdrawal is not rollback and cannot erase any actual persona-denial review obligation; restart after scoped pause needs Founder approval and fresh checks.
- **Synthetic probe — unexecuted:** Withdraw after actual denial: underlying work stops but the individual review obligation remains.
- **Open before implementation:** Remote cancellation semantics, audit retention and pause scope.

## L28-24 — Request support handoff

**Trace:** [[academy-api-interaction-contracts-batch-v0.1#X17-24 — Request support handoff|X17-24]].

- **Request fields:** `case_purpose:text R; limited_context_ref:ref C; approval_or_exception_ref:ref C`.
- **Permitted result fields:** `handoff_ref:ref; handoff_state:state`.
- **Validation and authority:** Verify case relationship and permitted scope; learner approval by default or applicable controlled human exception is required for private conversation access.
- **Disclosure / effect boundary:** A case reference alone grants no private recording or transcript; human exception does not automatically extend to persona.
- **Synthetic probe — unexecuted:** A support actor with a case reference but no authority cannot receive private review content.
- **Open before implementation:** Consent/exception policy, human staffing and destination permissions.

## L28-25 — Request privacy action

**Trace:** [[academy-api-interaction-contracts-batch-v0.1#X17-25 — Request privacy action|X17-25]].

- **Request fields:** `asserted_account_ref:ref C; action:category R; requested_scope:text R; representation_ref:ref C`.
- **Permitted result fields:** `case_ref:ref; case_state:state`.
- **Validation and authority:** Verify identity or authorised representation, resolve actual account scope and refer legal basis, exemptions and holds to qualified reviewers.
- **Disclosure / effect boundary:** Acknowledgement is not identity verification, legal determination or completed deletion; processor and backup status remain separate.
- **Synthetic probe — unexecuted:** A deletion request under a hold cannot be reported as blanket deletion complete.
- **Open before implementation:** Proof/representation, legal review, deadlines, processors and staffing.

## Decision and delivery boundary

The 25 shapes do not imply 25 endpoints, a finished API or project-completion percentage. India remains the learner-data storage and AI-processing target, with the narrow fictional-project exception. D-603/604/605, the invitation 168-hour rule and mandatory privacy, independent human assessment and persona review rules retain their stated scopes. Technology/version selection, detailed infrastructure, staffing, actual verification and Tech PMO completion remain open. Explicit Founder approval of completed Tech PMO precedes development in a separate chat; frontend/onboarding and release are separately decided.
