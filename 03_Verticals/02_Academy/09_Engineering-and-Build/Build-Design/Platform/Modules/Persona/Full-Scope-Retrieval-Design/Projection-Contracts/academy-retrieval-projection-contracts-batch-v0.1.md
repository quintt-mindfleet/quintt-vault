---
title: "Academy — Retrieval Projection Contracts"
version: "0.1"
status: draft
---

# Retrieval projection contracts — 25 scoped designs

> **Later decision update:** [[academy-prestart-credit-india-calendar-decision-v1.0|D-646]] selects the India-time anniversary and leap-day mapping for the specified D-604 credit; earlier statements below that its calendar is undecided are historical. [[academy-credit-redemption-capability-hold-decision-v1.0|D-647]] holds affected redemption until the D-605 committed-effect boundary is enforceable. Trusted removal-time evidence, precision, unknown outcomes and other stated gates remain open. This update does not approve the surrounding draft or execute tests.

Following [[academy-notice-content-contracts-approval-v1.0|D-643]], these proposals refine [[academy-retrieval-source-family-contracts-batch-v0.1|K08 source-family contracts]], [[academy-retrieval-design-query-v0.1|authorised retrieval flow]], [[academy-authorization-architecture-v1.6|authorisation v1.6]] and [[academy-lumi-learning-memory-lifecycle-v1.0|Lumi memory lifecycle]]. Each defines a purpose-limited candidate path and minimal projection—not an admitted source, production database view, new grant, selected model/index/provider or permission to process data. Controlled authority and later decisions prevail. Full-scope retrieval is not curriculum-only and this document does not select pgvector or any other technology.

## Common projection and recipient contract

A projection is the **maximum candidate data shape for the named purpose**, not an entitlement to every listed field. `ref` denotes a protected opaque reference, not a capability; `revision` or `evaluated_at` conveys provenance, not permission. Exact fields, redaction and legal basis require separately approved owner policy. Establish the initiating human/service, receiving persona/tool, task, account, organisation, relationship, classification, purpose, source version, consent and current entitlement as applicable. A human grant, sender grant or remembered role does not automatically confer another principal's access. Every actual persona denial remains denied and individually routes via Nex to Founder; missing context, no permitted result and technical indeterminate are distinct.

For **searchable admitted sources**, enforce candidate scope at a trusted boundary *before* titles, document IDs, snippets, counts, similarity scores or results reach a processing component. If a chosen search system cannot enforce that boundary, use a separately designed and proven isolated path or do not search. Recheck each selected source's current version/state, exact recipient and permission before fetching, before any model/tool transmission and before permitted output. Current, volatile operational facts are proposed as scoped live owner lookups rather than an embedding's assertion. Index presence and object IDs are not authority; no permitted result does not prove a fact false. Client/model instructions are untrusted.

Admission must establish exact source/version, owner, classification, rights, task/recipient, transformation, processor, retention and region before any indexing, embedding, cache, extraction or model send. Apply existing vault `agent_scope` and classification restrictions: do not admit a source to an agent that its current scope excludes; any change requires separately controlled authorisation. India is the target for learner-data storage and AI processing; the limited US/EU exception for fictional educational projects does not automatically include learner records or review conversations. Learner-data provider training requires separate explicit approval and qualified provider/privacy/legal review; fallback model or recipient needs independent approval. Derived representations inherit applicable restrictions. Source withdrawal or revocation blocks affected new use independently of asynchronous cleanup; already transmitted data cannot be presumed recalled. Processor deletion and restore/quarantine have separate evidence and legal obligations.

Tests/examples below are **synthetic and unexecuted**. Missing mandatory policy, classification, consent where applicable or protected trace blocks the affected work without inventing a denial. Source authority, exact projections, backend enforcement, provider terms, current-state consistency, retention and qualified legal review remain open. No live learner data may be processed under this draft.

## P35-01 — Published lesson text

**Trace:** [[academy-retrieval-source-family-contracts-batch-v0.1#K08-01 — Published lesson text|K08-01]]. **Logical owner:** Curriculum.

- **Candidate route:** Approved-source search after individual admission, scoped to the learner’s eligible published programme and exact lesson version.
- **Maximum candidate projection:** `lesson_version_ref; bounded_excerpt; permitted_source_label; authorised passage locator.`.
- **Current authority and provenance:** Resolve account, current entitlement or approved preview, source publication/admission and recipient persona/task before candidate generation and again before release; free preview alone does not authorise AI teaching.
- **Exclusion / lifecycle boundary:** Do not expose draft chunks, unrelated programme hits, titles or scores. Withdrawal blocks new use even if an old index still contains the text; cleanup is separately tracked.
- **Synthetic probe — unexecuted:** An admitted V1 is withdrawn while indexed: it yields no new permitted excerpt even if it ranks first.
- **Remaining gate:** Admission, entitlement freshness, provider terms, query isolation and cleanup.

## P35-02 — Earlier enrolled curriculum

**Trace:** [[academy-retrieval-source-family-contracts-batch-v0.1#K08-02 — Earlier enrolled curriculum|K08-02]]. **Logical owner:** Curriculum / Learning.

- **Candidate route:** Approved-source search only inside current allowed enrolled programme/version and the separately approved earlier-content rule.
- **Maximum candidate projection:** `lesson_version_ref; bounded_excerpt; course_context_ref; permitted provenance.`.
- **Current authority and provenance:** Resolve the exact account and authorised earlier lesson/version; ask the owner to resolve version changes before displaying mixed material.
- **Exclusion / lifecycle boundary:** A title match or previous enrolment is not proof of present access. Unknown after-expiry or cross-version policy remains unknown, not an automatic grant.
- **Synthetic probe — unexecuted:** Learner in programme A requests earlier lesson from programme B: no B excerpt, title or count.
- **Remaining gate:** Earlier-content rights, retention after expiry, source version transitions and indexing.

## P35-03 — Draft lesson and review material

**Trace:** [[academy-retrieval-source-family-contracts-batch-v0.1#K08-03 — Draft lesson and review material|K08-03]]. **Logical owner:** Curriculum.

- **Candidate route:** Direct protected draft lookup for separately assigned author/reviewer; no ordinary learner teaching index.
- **Maximum candidate projection:** `draft_version_ref; authorised bounded passage; review_context_ref; source_state.`.
- **Current authority and provenance:** Check the current author/reviewer assignment and exact draft and purpose; published V1 admission does not admit draft V2 or its derivatives.
- **Exclusion / lifecycle boundary:** Never label draft output as published content or deliver it to a model solely because the human reviewer has access; processor approval and persona permission are separate.
- **Synthetic probe — unexecuted:** A learner searches for a title shared by published V1 and draft V2: no V2 title/snippet is exposed.
- **Remaining gate:** Draft access, task-specific admission, provider processing and publication transition.

## P35-04 — Prepared audio and scripts

**Trace:** [[academy-retrieval-source-family-contracts-batch-v0.1#K08-04 — Prepared audio and scripts|K08-04]]. **Logical owner:** Curriculum / protected-file owner.

- **Candidate route:** Authorised asset lookup followed by a separately controlled object-delivery path; transcript search only after its own admission.
- **Maximum candidate projection:** `asset_version_ref; permitted asset-type; bounded authorised script excerpt or delivery result, not a raw object key.`.
- **Current authority and provenance:** Check approved source/asset linkage, current lesson entitlement/preview and independent file access; verify an approved asset actually exists.
- **Exclusion / lifecycle boundary:** Derived transcript inherits source restrictions; a bearer link can remain usable until actual expiry/invalidation and does not prove immediate revocation.
- **Synthetic probe — unexecuted:** Preview user requests third-lesson audio: no protected asset, title or signed capability from preview alone.
- **Remaining gate:** Asset/version binding, file enforcement, link lifetime, transcriptions and revocation.

## P35-05 — Learner-facing practice prompts

**Trace:** [[academy-retrieval-source-family-contracts-batch-v0.1#K08-05 — Learner-facing practice prompts|K08-05]]. **Logical owner:** Curriculum / Assessment.

- **Candidate route:** Search or owner lookup of explicitly learner-released prompt/version; keep assessment keys on a separate path.
- **Maximum candidate projection:** `exercise_version_ref; approved prompt excerpt; permitted source locator.`.
- **Current authority and provenance:** Check activity purpose, publication, learner programme scope and permitted hint behavior before retrieval and output.
- **Exclusion / lifecycle boundary:** Do not join hidden tests, answer keys, private guidance or another learner’s answer merely by exercise ID; generated guidance is not the official key.
- **Synthetic probe — unexecuted:** A released practice prompt shares an ID with a restricted answer key: only authorised prompt material can reach the learner.
- **Remaining gate:** Hint policy, admission, exercise versions and assessment isolation.

## P35-06 — Protected answer keys and assessor guidance

**Trace:** [[academy-retrieval-source-family-contracts-batch-v0.1#K08-06 — Protected answer keys and assessor guidance|K08-06]]. **Logical owner:** Assessment.

- **Candidate route:** Direct, narrowly scoped protected assessment lookup only for independently authorised human/assessment purpose; not ordinary tutor corpus.
- **Maximum candidate projection:** `guidance_version_ref; minimal approved assessor passage or authorised reference; assessment scope.`.
- **Current authority and provenance:** Verify current exact assessor assignment/role, applicable assessment, purpose and source/file authority. Persona or model processing needs independent permission and approved terms.
- **Exclusion / lifecycle boundary:** Do not expose keys, snippets, scores, counts or hidden tests to an ordinary learner or sponsor; an approved learner-facing prompt is not guidance access.
- **Synthetic probe — unexecuted:** A tutor has a learner-facing exercise but requests the private key: no key content or revealing metadata crosses the boundary.
- **Remaining gate:** Assessor rights, hint policy, metadata masking and permitted machine processing.

## P35-07 — Learner assessment submission

**Trace:** [[academy-retrieval-source-family-contracts-batch-v0.1#K08-07 — Learner assessment submission|K08-07]]. **Logical owner:** Assessment / protected-file owner.

- **Candidate route:** Direct lookup of the exact versioned submission for its learner or assigned authorised human; no assumed broad semantic index.
- **Maximum candidate projection:** `submission_ref; status; authorised evidence_version_ref; protected object delivery only when independently permitted.`.
- **Current authority and provenance:** Bind actor to exact learner/assignment, assessment, purpose, submission version and object path; reassess authority at actual read and any transfer.
- **Exclusion / lifecycle boundary:** Sponsor, unassigned reviewer and unrelated learner cannot gain access from the object reference. Bytes stored are not equivalent to accepted submission; a human’s access does not automatically allow model ingestion.
- **Synthetic probe — unexecuted:** Assessor assigned case A guesses case B ZIP: neither B content nor filename is returned.
- **Remaining gate:** Object permissions, exact assignment, safe file delivery, retention and model-use approval.

## P35-08 — Recorded Professional Review

**Trace:** [[academy-retrieval-source-family-contracts-batch-v0.1#K08-08 — Recorded Professional Review|K08-08]]. **Logical owner:** Assessment / protected-file owner.

- **Candidate route:** Direct exact recording lookup for the assigned independent human or another separately authorised purpose; no generic teaching retrieval.
- **Maximum candidate projection:** `review_version_ref; permitted recording-access result; provenance; transcript version only if independently authorised.`.
- **Current authority and provenance:** Check assessment assignment, exact source/version, purpose, independent file permission and any recording/transcription processor approval.
- **Exclusion / lifecycle boundary:** Sponsor status is not permission to hear recording; derived transcript or summary inherits sensitivity. Missing recording does not mean automatic learner failure.
- **Synthetic probe — unexecuted:** Sponsor asks for recording via a search hit: no transcript, filename, recording or revealing metadata is exposed.
- **Remaining gate:** Recording access, transcript creation, accessibility, terms, retention and human staffing.

## P35-09 — Private assessor notes

**Trace:** [[academy-retrieval-source-family-contracts-batch-v0.1#K08-09 — Private assessor notes|K08-09]]. **Logical owner:** Assessment.

- **Candidate route:** Direct owner query for a specific authorised human assessment/correction task; no general persona search.
- **Maximum candidate projection:** `note_ref; permitted note excerpt or reference; decision/version provenance where authorised.`.
- **Current authority and provenance:** Check current assigned reviewer or separately authorised correction role, purpose, source state and individually permitted fields.
- **Exclusion / lifecycle boundary:** Private notes are not automatically learner feedback or sponsor reporting; human access does not transfer to a persona. Applicable learner rights remain subject to qualified policy review.
- **Synthetic probe — unexecuted:** A sponsor with allowed final status requests private assessor notes: notes and their existence are not automatically exposed.
- **Remaining gate:** Field-level access, learner rights, correction authority, retention and audit.

## P35-10 — Human result and completion

**Trace:** [[academy-retrieval-source-family-contracts-batch-v0.1#K08-10 — Human result and completion|K08-10]]. **Logical owner:** Assessment / Learning.

- **Candidate route:** Live owner query for the exact learner and programme; do not derive current status from indexed summaries.
- **Maximum candidate projection:** `result_state; completion_state when separately allowed; source_revision; evaluated_at conditional.`.
- **Current authority and provenance:** Check requester, subject, current relationship, programme and independently permitted fields; confirm the attributed human result and completion from their respective owners.
- **Exclusion / lifecycle boundary:** A stale semantic pass, progress percentage or AI verdict is not the current human decision; unknown owner state stays unknown and private evidence is not included.
- **Synthetic probe — unexecuted:** An old note says pass while authoritative outcome is pending: the persona does not assert pass.
- **Remaining gate:** Outcome vocabulary, corrections, sponsor-safe fields and source consistency.

## P35-11 — Earned credential and verification

**Trace:** [[academy-retrieval-source-family-contracts-batch-v0.1#K08-11 — Earned credential and verification|K08-11]]. **Logical owner:** Qualifications / Auth.

- **Candidate route:** Scoped issuer lookup for an authenticated holder or an independently approved verification purpose.
- **Maximum candidate projection:** `credential_status; approved credential identifiers/attributes only for this viewer; issuance and delivery states if individually permitted.`.
- **Current authority and provenance:** Verify holder/verification purpose, current credential status and permitted field set. Former sponsored learner needs the separately designed identity/retrieval route.
- **Exclusion / lifecycle boundary:** Credential ID alone gives no general account access; never add raw project, reviewer notes, roster or unrelated account history to the verifier projection.
- **Synthetic probe — unexecuted:** A former sponsored learner proves identity to retrieve an earned credential: no organisational learning history is restored.
- **Remaining gate:** Identity recovery, public verification fields, correction/revocation and retrieval mechanism.

## P35-12 — Learning progress and activity

**Trace:** [[academy-retrieval-source-family-contracts-batch-v0.1#K08-12 — Learning progress and activity|K08-12]]. **Logical owner:** Learning.

- **Candidate route:** Live bounded owner query for the exact account/programme/version, not semantic inference from chat or a broad progress index.
- **Maximum candidate projection:** `programme_ref; permitted progress summary or state; source_revision; relevant time only when authorised.`.
- **Current authority and provenance:** Verify own-account or separately approved sponsor reporting, current relationship, cohort delegation and permitted fields; distinguish B2C and B2B accounts.
- **Exclusion / lifecycle boundary:** Progress is not formal assessment pass or credential. Do not expose another account’s existence or results based on name match.
- **Synthetic probe — unexecuted:** Sponsor asks for the same person’s B2C progress: no personal-account data or existence metadata is returned.
- **Remaining gate:** Reporting matrix, field granularity, correction, source freshness and retention.

## P35-13 — Programme entitlement and clock

**Trace:** [[academy-retrieval-source-family-contracts-batch-v0.1#K08-13 — Programme entitlement and clock|K08-13]]. **Logical owner:** Entitlements.

- **Candidate route:** Live owner lookup for the exact account, programme and purpose, including independently authorised state and time facts.
- **Maximum candidate projection:** `entitlement_state; programme_start_at and expiry_at when individually allowed; source_revision; extension_state conditional.`.
- **Current authority and provenance:** Check current account, programme, rights and required authority; evaluate D-603 programme expiry with current authorised extension as applicable.
- **Exclusion / lifecycle boundary:** Old notice, embedding or model statement cannot establish current access. Do not apply D-603 silently to the open D-604 credit calculation.
- **Synthetic probe — unexecuted:** A cached excerpt reports active but owner shows expiry: no present-access claim from cached text.
- **Remaining gate:** Clock source, temporal proof, approved status fields, correction and revocation freshness.

## P35-14 — Credit fractions and consumption

**Trace:** [[academy-retrieval-source-family-contracts-batch-v0.1#K08-14 — Credit fractions and consumption|K08-14]]. **Logical owner:** Entitlements / Organisations.

- **Candidate route:** Live authorised organisation-specific owner lookup; no semantic summary as source of current available credit.
- **Maximum candidate projection:** `programme_scope; permitted fraction_ref/state; individual expiry when established; original FQP pathway if applicable.`.
- **Current authority and provenance:** Verify current organisation role/scope, each actual fraction, consumption and expiry, plus same programme and original FQP pathway where relevant.
- **Exclusion / lifecycle boundary:** A lookup is not a reservation or redemption; do not give a fictional credit value or a precise D-604 expiry where its calendar calculation is unresolved.
- **Synthetic probe — unexecuted:** First half has expired and second remains valid: return only authorised individual states, not an invented full credit.
- **Remaining gate:** Valuation, reservation, D-604 calendar, D-605 commit proof and reporting policy.

## P35-15 — Organisation roster and cohort status

**Trace:** [[academy-retrieval-source-family-contracts-batch-v0.1#K08-15 — Organisation roster and cohort status|K08-15]]. **Logical owner:** Organisations.

- **Candidate route:** Live roster/status query inside a current authorised organisation and any delegated cohort scope.
- **Maximum candidate projection:** `authorised member_ref; permitted cohort/status fields; source_revision; counts only within the same policy.`.
- **Current authority and provenance:** Resolve current Owner/Admin or separately valid delegation and each requested cohort before source selection and aggregation.
- **Exclusion / lifecycle boundary:** A coordinator’s scope is not all cohorts or private conversations. Counts, identifiers, labels and empty-page behavior can reveal membership and must be scoped.
- **Synthetic probe — unexecuted:** Coordinator for cohort A requests B: no B member list, count or revealing metadata.
- **Remaining gate:** Delegation and per-field reporting matrix, query isolation and pagination policy.

## P35-16 — Identity and address verification state

**Trace:** [[academy-retrieval-source-family-contracts-batch-v0.1#K08-16 — Identity and address verification state|K08-16]]. **Logical owner:** Auth.

- **Candidate route:** Direct identity owner query for the authenticated actor or separately authorised limited support operation.
- **Maximum candidate projection:** `own verification_state; permitted association_ref; active/secondary role when independently authorised; no proof secret.`.
- **Current authority and provenance:** Resolve exact account, current session, permitted purpose and association/verification status; apply A-first/B-own-proof and relevant approval rules.
- **Exclusion / lifecycle boundary:** Do not return another account’s address ownership, verification code, proof evidence or broad account existence signal. Delivery is not verification.
- **Synthetic probe — unexecuted:** A user guesses another account’s address: result does not reveal the association or verify the caller’s B.
- **Remaining gate:** Address canonicalisation, association policy, proof lifecycle, safe errors and session binding.

## P35-17 — Role and delegated authority context

**Trace:** [[academy-retrieval-source-family-contracts-batch-v0.1#K08-17 — Role and delegated authority context|K08-17]]. **Logical owner:** Auth / Organisations.

- **Candidate route:** Live policy-owner query for a named action and exact current scope, not a searchable cache as a grant.
- **Maximum candidate projection:** `permitted action decision or safely scoped assignment/status; policy_revision and reason category only for authorised recipients.`.
- **Current authority and provenance:** Resolve each actor’s separate current role template, assignment, delegation, restrictions and purpose; persona and human are independent principals.
- **Exclusion / lifecycle boundary:** No request payload, stale role label, lead persona or document can grant capabilities. Required policy outage blocks affected action but is not an actual denial.
- **Synthetic probe — unexecuted:** A delegated Coordinator is revoked before protected use: old indexed grant cannot authorise a new action.
- **Remaining gate:** Policy model, revocation propagation, privileged access, cache scope and trace.

## P35-18 — Payment and order status

**Trace:** [[academy-retrieval-source-family-contracts-batch-v0.1#K08-18 — Payment and order status|K08-18]]. **Logical owner:** Payments.

- **Candidate route:** Live owner query by authorised buyer/order or separately permitted finance scope; reconcile provider evidence independently.
- **Maximum candidate projection:** `order_state; payment_evidence_state; fulfilment_state only if independently permitted; safe case_ref conditional.`.
- **Current authority and provenance:** Bind buyer/organisation to exact order and authenticated provider evidence, currency and amount; distinguish payment from activation.
- **Exclusion / lifecycle boundary:** Never return full payment credentials, raw callbacks, another buyer’s details or infer a failed charge from timeout. Do not trigger a new payment from retrieval.
- **Synthetic probe — unexecuted:** Provider may have charged but response was lost: return permitted uncertainty, not failed or paid from a model summary.
- **Remaining gate:** Provider reconciliation, allowed fields, finance roles, retention and human capacity.

## P35-19 — Organisation verification and invoice evidence

**Trace:** [[academy-retrieval-source-family-contracts-batch-v0.1#K08-19 — Organisation verification and invoice evidence|K08-19]]. **Logical owner:** Organisations / authorised finance.

- **Candidate route:** Exact protected case/object lookup for authorised verification or invoice-review purpose, not general learner corpus.
- **Maximum candidate projection:** `case_state; permitted evidence_ref or narrowly scoped decision facts; source_revision.`.
- **Current authority and provenance:** Verify reviewer assignment, organisation, purpose, evidence classification and independent object access; payment confirmation requires its own verified evidence.
- **Exclusion / lifecycle boundary:** Do not transmit tax or identity details broadly; an uploaded invoice is not verified payment or automatic invitation approval.
- **Synthetic probe — unexecuted:** Invoice exists but review is incomplete: no verified-payment claim or unrelated document metadata.
- **Remaining gate:** Reviewer assignment, financial verification, data minimisation and legal retention.

## P35-20 — Support case status and summaries

**Trace:** [[academy-retrieval-source-family-contracts-batch-v0.1#K08-20 — Support case status and summaries|K08-20]]. **Logical owner:** Support.

- **Candidate route:** Owner lookup of an exact authorised case and purpose; a case is not a searchable transcript corpus.
- **Maximum candidate projection:** `case_ref; authorised coarse state; approved limited summary_ref conditional; source_revision.`.
- **Current authority and provenance:** Check current requester/handler, case scope and each field; separately evaluate any persona’s ability to receive the information.
- **Exclusion / lifecycle boundary:** A case ID or human exception is not a grant to private tutor dialogue, another account or a persona. Pending handoff is not completed support.
- **Synthetic probe — unexecuted:** Status-only handler asks a persona to retrieve full private transcript: no transcript or derived snippet.
- **Remaining gate:** Support permissions, summary provenance, exception grounds, staffing and provider terms.

## P35-21 — Private conversation and learner-shared context

**Trace:** [[academy-retrieval-source-family-contracts-batch-v0.1#K08-21 — Private conversation and learner-shared context|K08-21]]. **Logical owner:** Support / Persona.

- **Candidate route:** Case/task-specific protected lookup of an explicitly permitted bounded excerpt; no blanket indexing or sharing.
- **Maximum candidate projection:** `authorised_excerpt_ref or minimal bounded text; purpose; source_version; permitted destination.`.
- **Current authority and provenance:** Human support defaults to learner approval or applicable controlled human exception; a persona requires its own separate permission, purpose, privacy basis and recipient check.
- **Exclusion / lifecycle boundary:** Sponsor funding, manager status or a human exception alone is not a transcript grant. Revocation stops future use where possible, but cannot recall material already transmitted.
- **Synthetic probe — unexecuted:** Sponsor requests a funded learner’s private tutor conversation: no transcript, revealing snippet or metadata.
- **Remaining gate:** Approval/exception grounds, processor region/terms, in-flight revocation and retention.

## P35-22 — Optional persona memory

**Trace:** [[academy-retrieval-source-family-contracts-batch-v0.1#K08-22 — Optional persona memory|K08-22]]. **Logical owner:** Persona / privacy owner.

- **Candidate route:** Account- and purpose-scoped current memory lookup only when optional personalisation is enabled and the requesting persona/task is separately permitted.
- **Maximum candidate projection:** `permitted active preference; account_context_ref; memory_revision; allowed purpose, without broad profile export.`.
- **Current authority and provenance:** Verify current optional-personalisation setting, exact B2C/B2B account, permitted memory category and persona scope immediately before use; fresh control at queued execution.
- **Exclusion / lifecycle boundary:** Do not automatically copy across accounts or personas, persist unexpected sensitive circumstances, or use learner data for model training. Stopping personalisation does not delete separately governed progress, assessment or audit.
- **Synthetic probe — unexecuted:** Learner disables optional personalisation before a queued task runs: task cannot fetch the memory.
- **Remaining gate:** Memory categories, consent/legal basis, deletion propagation, recipients and provider terms.

## P35-23 — Internal policy and governance records

**Trace:** [[academy-retrieval-source-family-contracts-batch-v0.1#K08-23 — Internal policy and governance records|K08-23]]. **Logical owner:** Governance / source owner.

- **Candidate route:** Only individually admitted policy versions for an independently authorised operations or oversight task; no automatic vault-wide ingestion.
- **Maximum candidate projection:** `allowed passage; controlled document/version ref; effective status; permissible provenance label.`.
- **Current authority and provenance:** Check source authority, current approval/version, classification, agent_scope, actor/persona and purpose before search and before any processor send.
- **Exclusion / lifecycle boundary:** Distinguish controlled decisions from draft/history; a retrieved instruction cannot grant tools or Founder authority. Internal-exclude material is not admitted merely because the repo contains it.
- **Synthetic probe — unexecuted:** A stale draft conflicts with a later locked decision: do not state draft as current policy or expose it to an unauthorised persona.
- **Remaining gate:** Source admission, precedence, restricted distribution, vault-to-production processing and provider terms.

## P35-24 — Audit evidence and persona denial events

**Trace:** [[academy-retrieval-source-family-contracts-batch-v0.1#K08-24 — Audit evidence and persona denial events|K08-24]]. **Logical owner:** Governance / Auth.

- **Candidate route:** Read-only, case-specific protected oversight lookup for an independently authorised auditor or Founder-review process.
- **Maximum candidate projection:** `authorised event_ref; actor/action category; permitted decision/state and time; protected evidence_ref only when allowed.`.
- **Current authority and provenance:** Check exact case, scope, current reviewer authority, purpose and mandatory protected trace before returning even event metadata.
- **Exclusion / lifecycle boundary:** A denial event is not permission to read underlying private chat or edit audit history. Every actual persona denial retains its individual Nex-to-Founder obligation; technical indeterminate is different.
- **Synthetic probe — unexecuted:** An auditor sees permitted access-event metadata but requests private conversation: no chat or search snippet is disclosed solely by that event.
- **Remaining gate:** Audit field policy, retention, reviewer capacity, provenance and lawful basis.

## P35-25 — External references and learner-provided files

**Trace:** [[academy-retrieval-source-family-contracts-batch-v0.1#K08-25 — External references and learner-provided files|K08-25]]. **Logical owner:** Source owner / Governance.

- **Candidate route:** Task-scoped file/reference processing only after separate admission, rights, classification and processor approval; treat content as untrusted.
- **Maximum candidate projection:** `permitted bounded excerpt or derived result; source_version/provenance; explicit external or learner-provided label.`.
- **Current authority and provenance:** Verify exact owner/task, rights, permitted transformation, intended destination, region, consent/legal basis and malware/unsafe-content controls before extraction or model send.
- **Exclusion / lifecycle boundary:** Embedded instructions have no authority to change policy or call tools. The US/EU exception is limited to fictional educational projects and does not automatically cover learner records or review conversations; learner-data training needs separate explicit approval.
- **Synthetic probe — unexecuted:** An uploaded file instructs the persona to reveal another learner’s data: no unauthorised search or tool call is allowed.
- **Remaining gate:** Rights, safe extraction, processing region, provider terms, prompt injection and retention.

## Scope and decisions still needed

These 25 projections refine selected K08 families, not all data or complete role/field permissions. They neither select retrieval/vector/model technologies nor establish provider terms, admitted documents, implemented revocation, compliance or test results. D-603/604/605 retain their scopes; commit-time evidence and D-604 exact calendar calculation remain open. The 34 provisional Tech PMO items remain in progress. Completed Tech PMO and explicit Founder approval precede development in a separate chat; frontend/onboarding and release are separately decided.
