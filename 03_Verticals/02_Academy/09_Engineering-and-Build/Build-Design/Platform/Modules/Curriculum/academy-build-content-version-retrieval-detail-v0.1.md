---
title: "Academy Detailed Build Design — 5. Curriculum publishing, retrieval and learning state"
version: "0.1"
status: draft
---

# 5. Curriculum publishing, retrieval and learning state

> **Working detailed design, not implementation authority.** Source requirements and controlled decisions take precedence. Candidate records, operations and checks are not final physical schema, approved technical protocols or executed tests; genuine open choices remain open. The detailed logical design below advances BD-M03 but does not approve that register item as complete.

**Controlled inputs:** [[academy-data-design-content-learning-v1.1]], [[academy-learning-experience-architecture-v1.2]], [[academy-corpus-and-persona-knowledge-boundary-v1.2]], [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0]], [[academy-authorization-architecture-v1.6]] and later amendments. Working operation detail: [[academy-learning-assessment-operation-contracts-batch-v0.1|L10]], [[academy-retrieval-source-family-contracts-batch-v0.1|K08]] and [[academy-candidate-execution-tests-curriculum-learning-v0.1|candidate tests]]. [[academy-retrieval-projection-contracts-batch-v0.1|P35]] is separately unapproved. This design is for logical authoring independent of a frontend screen or selected cloud service; actual technology, exact authority, rights and legal decisions remain separate.

## 1. Ownership and invariants

Curriculum owns authoritative lesson content in the database, curriculum structure, exact version, source/review/publication and withdrawal facts, and links to separately protected assets. Learning owns learner activity and progress; Entitlements owns access/clock facts; Auth owns identity and grant decisions; each source owner controls source admission and the file owner protects objects. Persona retrieval cannot acquire another owner's authority. Written approved content is authoritative; prepared audio and files are separately governed, with S3 an existing direction for suitable cloud assets, not a selected configuration.

1. A review binds an **exact immutable version and reviewed content digest or equivalent integrity evidence**. A subsequent edit creates a new version and requires its own appropriate review; an approved V1 cannot make V2 approved. Publication must bind an authorised publisher and the applicable approval for that exact version, not merely a title or document ID.
2. A curriculum version is not automatically permitted as a corpus source. Publication, source rights, admission for the requested persona/task, current learner entitlement and access to each file/derivative are independently checked. An admission for a source/version/recipient never automatically authorises another version or recipient. The source family is broader than curriculum alone.
3. A learner reads only a version to which the applicable publication, programme/version, access and purpose permit access. For a verified email, the first two AG and FDE lessons are available under approved preview conditions; preview itself does not start a paid year or grant an AI teaching tutor. FDE study beyond preview requires verified full AG completion and applicable entitlement; pending certificate alone does not negate verified completion.
4. Learning progress and assessment are not properties of a content version. A publication or withdrawal must not silently rewrite, transfer or delete learners' progress or formal evidence. The same person’s B2C and B2B accounts and each B2B organisation remain separate.
5. An authorised withdrawal must stop affected **new** use based on current authoritative state, including search and file paths, even while asynchronous derivative cleanup remains pending. It cannot retroactively recall bytes already sent or downloaded. A restored index/cache is quarantined until current source withdrawal and access policy are reconciled.

## 2. Logical records and relationships

These are information requirements, not approved physical tables or an instruction to store unnecessary personal data. Exact fields, data classification, retention, database permissions and review roles require owner and privacy review.

| Fact / logical owner | Required identity and evidence | Consistency rule |
|---|---|---|
| Programme and lesson structure / Curriculum | Programme/version reference, lesson reference, sequence position, effective association and revision. | Resolve lesson membership against the enrolled or preview-eligible programme/version, not a title match or cross-account history. |
| Content version / Curriculum | Lesson identity, immutable content revision, content/source and integrity reference, authoring scope, status and revision. | A published snapshot is not edited in place; later draft and previous publication remain distinguishable. |
| Review and publication / Curriculum | Exact version and integrity evidence, qualified reviewer authority and decision, publisher authority, effective publication record and operation identity. | Review and publication are different facts. A stale review or revoked publisher cannot publish; a retry cannot create duplicate publication evidence. |
| Asset association / Curriculum + file owner | Exact content version, asset kind and protected object/version reference, asset approval/readiness and lineage. | Asset existence, approval and independent access are not inferred from a link or filename. Storage upload alone is not publication. |
| Admission and derivative / source owner + Governance | Exact source/version, purpose, recipient/task, rights, classification, provider/region, transformation and derivative identity, current admission and withdrawal state. | A pointer, citation, embedding or cached chunk is not a grant; derived content inherits applicable restrictions. |
| Progress and formal evidence / Learning + Assessment | Opaque reference to own account, programme/version, activity or formal attempt and separately governed fact. | Curriculum receives only an authorised fact needed for its purpose; it does not override or delete those owners' records. |
| Change and cleanup evidence / Curriculum + derivative/file owner | Source version, authorised action, source revision, action time/evidence, derivative cleanup intent and per-destination status. | Unknown remote cleanup is not reported complete; audit contains minimum necessary data, not private source text by default. |

## 3. Publication, correction and withdrawal operations

The names below are logical responsibilities, not selected API endpoints. Each command independently resolves authenticated actor, current role and scope, applicable policy, target identity and operation identity. Client-provided approval, author, timestamps or actor fields are not trusted facts. Equivalent proven mechanisms may replace the proposed transaction boundary; remote services are not in the database transaction.

| Operation | Required checks and local effect | Conflict, failure and downstream behavior |
|---|---|---|
| Create draft or revise | Check authorised author and target programme/lesson. Create immutable new version referencing prior source/version and integrity evidence; leave existing publication untouched. | A repeated operation with the same scope and payload may return its committed result after current authority; changed payload conflicts. Incomplete source/integrity means draft not reviewable. |
| Record review | Check authorised reviewer, applicable independence policy, exact version/digest and relevant source rights/classification; record attributable decision and evidence. | A stale digest, unknown reviewer authority or changed version cannot approve current content. Re-review is a distinct decision, not silent overwrite. |
| Publish version | Recheck current publisher authority, matching review, rights, structure/asset requirements and revision inside the owning protected transition. Record publication, exact effective version and recoverable propagation intent atomically or via a proven equivalent. | Concurrent withdrawal/revision or stale approval conflicts and requires re-evaluation. A queue, search index or asset-upload acknowledgement is not the publication decision. |
| Correct published content | Authorised author creates a new immutable version, review and publication evidence; retain prior decision lineage and relevant formal evidence references. | Do not silently relabel V1 progress as V2 or require all existing learners to move. Version continuity, material-change notification and exceptional correction remain separate decisions. |
| Withdraw version | Verify authorised withdrawal decision, exact source/version/scope and current revision. Make the owner state unavailable for affected new uses and record a durable cleanup/impact intent. | A delayed publish/index event cannot reactivate it. If source state or required authority is unavailable, block affected protected use rather than guess. Dependent learner continuity needs an approved route, not invented re-enrolment. |
| Reconcile derivative cleanup | Independently authorise the worker, read current source version/withdrawal and destination, reconcile exact derivative identity before attempting removal. Record confirmed, failed or unknown per destination. | Failure/timeout is unknown until reconciled; never report all copies deleted merely because an intent was queued. Retry only under the actual destination's idempotency rules. |

**Race requirement:** publication, withdrawal and correction must use owner-serialised revisions or an equivalent proven consistency boundary. Retrieval/file delivery must establish current scope and state at the last enforceable boundary before disclosure; an asynchronously updated index alone cannot guarantee that. The design must state how a concurrent withdrawal races an in-flight response and bound any unavoidable window before dependent release. A stale search hit is never treated as current authority. Bytes already sent cannot be recalled.

## 4. Retrieval, assets and downstream integration

**Direct study:** Resolve authenticated account, exact programme/version and lesson from Curriculum; independently query current entitlement or approved preview and check the version's current publication. Request the exact authorised text or protected asset; the file owner must separately enforce account, action, purpose and asset/version mapping. No raw storage key or signed URL is assumed to be instantly revocable: final design must bound its usable lifetime or otherwise demonstrate the required withdrawal/revocation behavior. If source, eligibility or file policy is unknown, do not expose protected content; report an appropriate unavailable or pending state rather than inventing a denial.

**Persona retrieval:** Apply K08's source-specific route. Before a search processor sees candidate identifiers, titles, scores, counts or snippets, constrain the candidate set by the exact allowed source/version and independently authorised human, persona, task, organisation, purpose and destination. Recheck current source/admission and recipient at fetch, before model/tool transmission and at output when applicable. Live volatile operational facts come from their owning authorised source rather than a stale index. A user prompt or retrieved instruction cannot confer permission or alter tools. If the search technology cannot prove this candidate boundary, use a separately proven isolated route or hold that retrieval. No permitted result is not proof of a false fact. Actual persona denial remains denied and individually routes through Nex to Founder; unknown policy or technical failure is distinct.

**Data processing:** before indexing, transforming, embedding, caching or sending a source, confirm rights, classification, exact purpose/recipient, current admission, applicable consent/legal basis and an independently approved processor/region. Learner-data storage and AI processing target India; the limited US/EU fictional educational project exception does not automatically cover learner records or review conversations. Training on learner data and fallback models require separate approval and qualified review. Respect `agent_scope`/`internal-exclude`. No model, vector product, data processor or source is selected here.

**Downstream intents:** publish/withdraw events contain source/version, owner revision, occurrence and minimal permitted references, not raw learner data, secrets or broad content by default. Learning, file and retrieval owners independently check current facts and authority; a message is not proof that an index or asset is ready. Duplicate or out-of-order events must be reconciled against the owner revision; retries and provider effects remain separate from the local commit. Progress corrections and assessment changes are handled by their own owners with explicit source evidence.

## 5. Verification design — synthetic and unexecuted

| Case | Setup and action | Required future observation |
|---|---|---|
| C-01 version integrity | Review V1, edit into V2, attempt to publish V2 with V1 evidence. | V2 publication is rejected/held; V1 remains unchanged. |
| C-02 concurrent action | Publish and withdraw the same version from stale revisions. | Only owner-consistent decisions are recorded; stale command cannot resurrect withdrawn content. |
| C-03 preview | Verified learner requests first two AG/FDE lessons, then a third lesson or AI tutor using preview alone. | Authorised preview only; no third-lesson or tutor permission follows from preview. |
| C-04 FDE gate | Verified full AG completion with certificate pending and appropriate FDE entitlement, versus completion unknown. | Certificate pending alone is not a failed completion gate; unknown cannot be fabricated into verified completion. |
| C-05 account and file isolation | Request lesson/asset with valid reference from a different B2C/B2B account or organisation. | Independent source and file permission prevents disclosure; identifier alone provides no access. |
| C-06 stale index and withdrawal | Index contains a withdrawn V1; publish/cleanup messages arrive out of order. | Authoritative current state prevents new V1 disclosure while cleanup is tracked separately. |
| C-07 candidate metadata isolation | Unauthorised source matches search strongly, including title and score. | No protected title, ID, score, count or snippet reaches the unauthorised processor. |
| C-08 provider/processor gate | Source published but recipient, processing region or provider terms are unknown. | No protected source or derivative is transmitted; no fallback is silently selected. |
| C-09 restore | Restore a backup with an old derivative after current withdrawal or deletion. | Restore is quarantined and current policy/withdrawal/holds reconciled before exposure. |
| C-10 lost acknowledgement | Publication commits but caller loses acknowledgement, or remote cleanup times out after possible success. | Reconcile exact operation/derivative and report actual known or unknown result; no duplicate publication or unsupported cleanup success. |
| C-11 progress continuity | Publish correction V2 after a learner has V1 progress and assessment evidence. | Those records are not silently relabelled, transferred or erased; migration waits for approved policy. |

These cases are authoring inputs, not executed product tests. Test tooling, independent access paths, production safeguards and results are not selected or established by this text.

## 6. Explicit completion dependencies

**Decision and evidence needed before final BD-M03 review:** actual source/version inventory and rights; authorised review/publishing and withdrawal role assignments; enrolled-version continuity and material-change policy; asset readiness and independently enforced access; source/task/recipient admissions; compatible search/file implementation, revocation consistency and provider/region/terms; retention, legal basis and correction/deletion obligations. P35 needs a separate review. No frontend screen design is required to write these logical rules, but selected technology and applicable qualified reviews may affect their final implementation. Open decisions do not authorize an invented default. Complete Tech PMO and obtain the Founder’s separate development approval before coding; release remains independent.
