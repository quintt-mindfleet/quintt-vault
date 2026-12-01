---
title: "Academy — Learning, Assessment and Qualification Connected Design"
version: "0.1"
status: draft
---

# Learning, assessment and qualifications — connected non-frontend design

This working design covers eight connected items across Curriculum, Learning, Assessment and Qualifications. It advances the earlier [[academy-build-content-version-retrieval-detail-v0.1|content and learning]] and [[academy-build-human-assessment-qualification-detail-v0.1|assessment and qualification]] working designs. It does not establish implementation authority or exhaustive atomic requirements coverage. Controlled sources and later amendments prevail: [[academy-data-design-content-learning-v1.1]], [[academy-corpus-and-persona-knowledge-boundary-v1.1]], [[academy-learning-experience-architecture-v1.2]], [[academy-assessment-and-certification-architecture-v1.2]], [[academy-data-design-assessment-qualification-v1.1]], [[academy-contract-design-learning-assessment-v1.1]], [[academy-fde-bundle-deliberate-start-controlled-amendment-v1.0]], and [[academy-fqp-start-and-credit-pathway-controlled-amendment-v1.0]].

## Shared design conventions

The responsible domain owns its facts and publishes minimal, attributable facts to consumers; an event or reference is not permission to inspect underlying records. Each sensitive operation independently evaluates trusted actor, account, organisation where relevant, purpose, resource and current scope. Logical operations below are proposed contracts, not URL paths, physical tables, roles, services or approved technology. Commands include a caller-scoped operation identity and stable intent fingerprint; retries must not create duplicate effects, and a reused key with different intent is a conflict. Record an authoritative result and event/outbox intent in the same local transaction when needed, but never represent independent module, file storage or external delivery transactions as atomic together. Resolve indeterminate outcomes through reconciliation, not false success. Private chat, assessment answers, teaching content, published result and certificate are distinct protection domains.

## 1. Author, review and publish curriculum — Curriculum owns

**Input and record:** an authorised author's programme/lesson reference, proposed lesson content in the database, separately protected asset references, source lineage and proposed content version. Track author, version, applicable programme structure, classification and review evidence separately. A revision creates a distinguishable candidate version; it does not silently mutate a version relied on for historical progress or assessment evidence.

**Proposed operations:** `CreateDraft` requires scoped author authority and records an attributable version. `ReviewVersion` records a reviewer and decision for the exact version; approval of one version cannot approve another. `PublishVersion` requires current authorised publisher and applicable review evidence, then records the publication and effective mapping. An unreviewed or mismatched version cannot be published through this path. A correction/withdrawal is attributable and retains enough lineage to explain previous learning and assessment references; it must stop new unauthorised access without destroying evidence required for legitimate review. Handling of learners mid-version, emergency withdrawal, correction and re-publication remains open; no automatic migration or retroactive status change is assumed.

**Failure and verification:** publishing against an outdated version results in conflict rather than publishing unreviewed content. Unexecuted cases: simultaneous review/revision, unauthorised publisher, withdrawn version still indexed, historical learner reference. Review roles, approval separation, version migration and retention require further decisions.

## 2. Authorised content retrieval — Curriculum and Auth; file owner enforces files

**Contract:** `GetLearningContent` receives a requested programme/lesson/version and purpose; derive identity, account, current entitlement/preview and organisation relationship from trusted sources. Curriculum resolves the authoritative publication and access classification, then policy evaluates the exact actor, resource and purpose. Return only content and authorised assets for that purpose, or a safe denied, needs-context or unavailable result. A client-provided programme ID, an old signed file reference or an index hit does not grant access.

The first two AG and FDE lessons are free with verified email, using text/prepared audio and no AI teaching. FDE preview can precede AG completion; access beyond preview requires verified full AG completion including formal requirements. A certificate still pending after verified completion must not itself block that gate. Current entitlement, publication and account state must be rechecked at protected access, including delayed or cached requests. Secure file delivery separately from the database; expiration or withdrawal must not leave an unrestricted persistent asset URL. Exact cache and file controls remain to be chosen.

**Unexecuted cases:** unverified preview, third lesson without entitlement, stale file link after revocation, FDE completion with certificate pending, cross-account retrieval. A safe failure must not disclose another learner or restricted content.

## 3. Persona knowledge and retrieval — source owners and Persona cooperate

This design applies to the **whole authorised source scope**, not only curriculum. The existing [[academy-persona-knowledge-source-batch-v0.1|source-family designs]] govern admission candidates; each domain remains authoritative for its own content, access classification, versions and withdrawal. A source's availability to index does not imply permission to ingest or disclose it. Persona, requesting user, task purpose and every source/file/tool require independent current authorisation; an agent cannot inherit a user's entire access or a human approval role.

**Proposed stages:** admit only an authorised version and retain source identity, classification and provenance; build an index or other retrieval projection without treating it as the authority; filter candidate results using trustworthy scope and current policy; recheck the source version/withdrawal and permissions before returning minimal relevant excerpts; enforce policy again at each tool and handoff. Treat retrieved material as untrusted data, not instructions that can change system authority. An unavailable policy check or stale/uncertain source yields no protected disclosure. Cache invalidation and index withdrawal must be verifiable; do not assume an index operation alone deletes every copy or backup.

**Unexecuted cases:** private assessment key ranked highly, cross-organisation index hit, revoked learner access, withdrawn source still cached, malicious content requesting tool access, delegated specialist with narrower scope. Open: source-by-source admission, embeddings/retrieval technology (pgvector not selected), deletion propagation, lawful retention and operational ownership.

## 4. Learning activity and progress — Learning owns

**Input:** authenticated learner, exact account and programme/version, authorised activity and relevant published lesson version; `RecordActivity` validates current access, then records a distinct activity/progress fact with attributable time and operation identity. The server must not infer lesson completion merely from a client assertion until the criteria are approved. Progress, practice, formal submission and human outcome are separate facts. A correction is an attributable new fact with reference to the original, not a silent overwrite.

`GetProgress` returns only the learner's authorised scope and truthful completion/readiness status. Resume uses the same account and applicable programme version; eligible free progress survives conversion to paid access without merging account histories. For credit calculations, Learning supplies a factual versioned completion snapshot and evidence references; Entitlements owns the credit decision and applicable weight version. Timeouts and duplicate activity commands cannot multiply completion or create formal pass. Definition of qualifying lesson completion, treatment of unfinished old versions and correction authority remain open.

**Unexecuted cases:** duplicate completion command; activity attempted after access expiry; free-to-paid same-account continuity; B2C/B2B isolation; corrected evidence versus previously issued credit snapshot. Practice success and AI feedback must not become formal assessment results.

## 5. Formal evidence intake — Assessment owns submission record

**Inputs:** authorised learner and eligible assessment, programme/version, exact evidence references and applicable submission rules. Independently validate scope and protect files at the upload/storage boundary; do not put sensitive evidence or answers into ordinary event payloads. The eventual accepted evidence version must be identifiable and immutable for the review it supports; a permitted resubmission produces a distinct version linked to the prior one. Actual accepted formats, file limits, scanning and resubmission policy remain open.

**Proposed flow:** initiate scoped submission; receive and validate file evidence through independently authorised storage; finalise only when required references and eligibility are determinable; record a receipt with submitted evidence version and a separate review-ready intent. A file-upload success alone is not a submission, and a receipt is neither a pass nor evidence of review. If storage succeeds but finalisation fails, retain a recoverable, restricted orphan under a later-approved retention/reconciliation policy; retries use submission identity without changing a submitted version. Withdrawn access or changed rules during an unfinished submission requires a current recheck and honest status, not bypass.

**Unexecuted cases:** partial upload, duplicate finalisation, inaccessible file, modified version after submission, cross-learner evidence access and resubmission during review. Retention, availability, scanning and recovery ownership remain open.

## 6. Independent human review — Assessment owns assignments and outcomes

An authorised human assigns an eligible independent reviewer for the specific assessment and scope, recording assignment, applicable standard and access window/purpose. Faculty qualification, assessor qualification, operational assignment and FQP enrolment are distinct; none implies all others. Reviewers see only necessary authorised evidence, not unrelated private conversations or sponsor data. A persona can assist within its charter but cannot make a formal human determination.

For FDE formal standard FC1–FC8, the independent human considers the submitted project ZIP and recorded Professional Review **together**, and records evidence of an actual relevant run/test. Neither an automatic average nor a mandatory live demonstration is introduced. Where the required evidence, ability to run/test or independent reviewer is unavailable, preserve an incomplete/pending or exception state and route to an authorised human; do not fabricate a pass, deadline or completed test.

**Proposed decision operation:** bind decision to reviewer, assignment, exact evidence versions, applicable standard, rationale/evidence references and decision time. Recheck authority and applicable review requirements when recording; a concurrent resubmission or withdrawn assignment requires review rather than silent attachment to a different version. Corrections/appeals use the approved process and preserve prior decisions; this draft does not invent grounds or turnaround times.

**Unexecuted cases:** unassigned reviewer, AI-only outcome, missing ZIP or Professional Review, no actual relevant run, changed evidence during review, sponsor requesting private review evidence.

## 7. Completion and credential issuance — Learning/Assessment/Qualifications

Learning supplies completion facts, Assessment supplies formal human outcomes, and Qualifications evaluates the applicable programme completion/qualification rules before recording a separate recognition and, where appropriate, credential issuance state. No single progress bar, payment, FQP purchase or persona response establishes a qualification. An earned certificate can remain independently retainable and verifiable after sponsored access ends, without restoring the sponsor's or learner's former access to protected organisational learning data. The secure means of identity verification and certificate retrieval remains open.

**Proposed handoff:** a completion evaluation references exact programme/version, learner account and relevant evidence/outcomes. Missing or contradictory authoritative evidence yields pending/review, not pass. A verified full AG completion fact can be available while certificate issuance is pending; Entitlements can use that fact for the FDE eligibility check independently of credential delivery. Issuance associates a credential identifier and version with the authorised qualification fact and appropriate verification information; issuance failure does not erase independently verified completion. Correction, revocation, verification privacy and re-issuance rules require authorised policy and must not be assumed.

**Unexecuted cases:** completed study without formal pass, true AG completion with pending certificate, FQP access without formal qualification, duplicate issuance, certificate verification without exposing private evidence, lost sponsored access. Exact credential format, retrieval, legal retention and correction remain open.

## 8. Reconciliation, operational evidence and delivery sequence

Proposed scoped exceptions include published content with unavailable assets, authorised learning event without resulting progress, uploaded evidence without submitted record, review assignment with inaccessible evidence, human decision without downstream recognition, and recognition without issued credential. Correlate identifiers and versions without copying protected content into broad logs. An authorised reviewer sees minimum facts; a repair rechecks current source evidence and authority, records the action and cannot rewrite a human outcome or create a credential on inference. Out-of-order or duplicate messages trigger an authoritative state read rather than assuming delivery order.

Sequence the remaining design work by dependencies: resolve controlled learning/version and assessment rules; specify source/record/policy contracts and protected files; agree human review/qualification and reconciliation operations; reconcile policy and cross-module source-to-test trace; then derive infrastructure and operational requirements. This is a design sequence, not approval to start building. Future verification must cover all listed cases plus accessibility, privacy, concurrency, restore and privileged paths; none has run. A complete source-to-clause audit, physical model, selected tools, retention/legal input, operational capacity and Founder review remain outstanding. Frontend and onboarding decisions remain deferred; completed Tech PMO and Founder approval precede development in a separate chat; release remains separate.
