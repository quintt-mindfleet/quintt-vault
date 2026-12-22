---
title: "Academy — Level 4 assessment evidence and handoffs bulk batch"
version: "1.0"
status: locked
supersedes: "[[academy-level4-assessment-evidence-handoffs-bulk]]"
---

# Level 4 bulk batch: assessment, evidence and human handoffs

> **Founder-approved working design (D-543), at stated scope.** Operations and structures remain candidates; scenarios are unexecuted. No outstanding option, implementation, test or release is approved.

## Purpose and boundaries

This approved working design extracts connected design obligations from [[academy-assessment-faculty-certificate-detailed-specification|assessment specification]], [[academy-data-design-assessment-qualification|assessment data design]], [[academy-contract-design-learning-assessment|learning/assessment contracts]], [[fde-independent-human-decision-standards|FDE human decision standard]], [[academy-level4-data-rights-and-evidence-controls-bulk|approved data-rights working design]] and [[academy-programme-and-invitation-clock-controlled-amendment-v1.0|D-541 clock amendment]]. This is a cross-domain working design, not a new pass standard, role grant, legal decision, executable contract or approval to develop. Existing AG standards remain authoritative and any pending AG amendment remains pending. FDE FC1–FC8 apply at their approved scope. Onboarding is deferred.

## 1. Connected lifecycle and evidence ownership

| Stage | Source facts and conditions | Handoff / durable evidence to design | Boundary and open question |
|---|---|---|---|
| Learning and practice | Correct learner/account and authorised programme/version. Preview and paid study have different access rules; FDE later study requires verified full AG completion. | Scoped learning/progress fact and applicable version; preserve same-account/version free progress after purchase. | Practice or progress is not formal completion. Version-binding details and authorised transitions remain open. |
| Assessment eligibility | Apply approved programme standard, relevant entitlement, submission and access rules to that learner/case. | Eligibility decision or truthful pending/blocked status with reason appropriate to recipient. | Purchase, invitation, role title and AI score are not formal eligibility proof. Exact deadline/boundary must not be invented. |
| Evidence preparation | Learner prepares evidence in the relevant case and version. FDE includes project ZIP and recorded Professional Review. | Case-to-evidence relationship, evidence kind, candidate revision and attributable submitted/received times. | A file key, draft or attempted upload is not proof of receipt. Protect files independently of database permissions. |
| Submission and receipt | Eligible learner initiates submission; authoritative evidence receipt and time must be established. | Associate actual accepted evidence and receipt with the case and applicable standard/version. | Unknown upload outcome is not accepted or failed until reconciled; no automatic failure for interruption. Actual deadline edge and storage mechanism are open. |
| Reviewer assignment | Specifically authorised independent human assessor, current case assignment, applicable scope and conflict checks. | Attributable assignment, status and relevant conflict handling, distinct from faculty qualification. | Faculty title or qualification alone does not authorise a case. Selection, replacement and conflict procedure require detailed design. |
| Human evidence review | Assigned reviewer considers applicable evidence under the applicable programme standard. For FDE, ZIP and recorded review are considered together and an actual relevant run/test is required. | Separate protected evidence, human observations, applicable standard and reasoned decision support. | AI advice and scores cannot decide. No automatic average or mandatory live demo under the FDE standard. Technical interruptions are not automatic failure. |
| Decision and completion | Current authorised human makes and records a decision against the applicable standard. | Attribution, outcome, rationale and version/assignment evidence; completion verification is separate and minimum necessary. | Neither submission nor an AI observation is a decision; preserve original decision on authorised correction. |
| Certificate | Applicable verified completion and separately authorised issuance. | Link certificate to subject, programme/version and relevant decision/issuer; retain factual issue status. | Completion can be verified while certificate is pending. Issuance, correction and challenge are distinct, not automatically triggered by progress. |
| Challenge / correction | Eligible subject and case, applicable human review route; different approved assessor where available, otherwise conflict-managed escalation. | Record request, review authority, decision/reason and links to original and any authorised correction. | No automatic reversal, unlimited attempts, invented deadline or audit deletion. Disclose only authorised information. |
| After expiry or sponsorship ends | Eligible submission received before programme expiry may be assessed later; earned certificates remain independently retainable under applicable rules. | Preserve actual receipt, decision and certificate access path consistent with applicable rights and retention. | Later assessment is not automatic extension of course access; certificate retention is not continued sponsor access to learning records. |
| Faculty qualification demonstration | Separate candidate, role, eligibility, evidence and authorised reviewer. A real learner case requires a bounded case, current supervisor and learner safeguards. | Distinguish candidate demonstration, supervisor, learner case and learner formal decision evidence. | Candidate qualification does not grant case authority; fictional FDE FQP pre-check is not the learner-certificate actual test. |

## 2. Candidate operations and information flows

Every operation re-establishes actual actor, purpose, account/organisation, current assignment and applicable data and object/file permissions. The items below refine existing logical proposals; names, fields and mechanics are not selected API, schema or permission grants.

| Logical action | Candidate inputs / checks | Candidate result / error boundary | Evidence and separate authorisation |
|---|---|---|---|
| Establish assessment case | Learner account, programme/version, assessment context and eligibility evidence. | Case reference and accurate eligibility or pending status; reject cross-account or unverified scope. | Scope to learner and programme/version; creation alone does not accept evidence or grant a reviewer access. |
| Submit evidence | Case, evidence reference/revision, authenticated learner, applicable eligibility and submission rule. | Attributable actual receipt when confirmed; otherwise an honest uncertain/pending result. | Verify object receipt separately; retries must not duplicate submission or claim a file exists. |
| Assign / withdraw reviewer | Case, human actor, assignment scope, authorising actor, conflict checks and effective state. | Attributed current assignment or truthful rejection/review status. | A withdrawn or expired assignment must be checked again before each protected action, including decision. |
| Access evidence | Case and specific evidence object, actual learner or specifically authorised current reviewer, purpose and current scope. | Minimum authorised content or refusal/unavailable as appropriate. | An opaque object reference or database row is not file permission; no blanket sponsor access. |
| Record review observation | Case/evidence/standard, current human assignment, scoped observation and attribution. | Attributed observation, separate from any AI suggestion and final decision. | Protect private notes and learner evidence; disclosed facts depend on authorised purpose. |
| Record decision | Case and version, actual assigned authorised human, current evidence, outcome and reason. | Attributed human decision and evidence link; completion verification separately determined. | Do not infer a decision from an AI average, upload, run/test log alone or stale assignment. |
| Verify completion for FDE | Learner account and source AG outcome, current scope and applicable verified completion. | Minimum necessary completion status to authorised consumer, distinct from certificate status. | Do not disclose raw AG answers/private notes simply to establish eligibility. |
| Issue certificate | Completion and applicable issuance authority, recipient, programme/version and decision. | Separately attributed issuance and certificate reference; pending if issuance not confirmed. | Preserve independent learner access; no general sponsor history access follows. |
| Challenge / correct | Eligible subject, exact case or certificate, grounds/evidence, authorised independent reviewer and appropriate conflict route. | Attributed request, decision and linked correction where authorised. | Preserve original evidence; no automatic deletion, outcome reversal, refund or new entitlement. |
| Route supervised FQP demonstration | Candidate role/path, independently authorised real case, supervisor and applicable safeguard evidence. | A bounded authorised route, or defer when a required condition is absent. | Candidate and learner outcomes remain separate; reassess authority if supervision changes. |

## 3. Cross-domain access and disclosure matrix

| Actor / consumer | Scoped need | Not implied by that need |
|---|---|---|
| Learner | Their own authorised submission, applicable progress, outcome and earned certificate, subject to applicable review and disclosure rules. | Access to private assessor notes, another account or another learner's evidence. |
| Assigned human assessor | Relevant case, specific authorised evidence and standard while assignment remains current. | Access to all learners, faculty cases, unrelated private chats or continuing access after authority ends. |
| Organisation owner/admin | Existing scoped organisation status and permitted reports. | Raw submissions, ZIP, recorded review, private chats or faculty notes merely from sponsorship or status. Export is a separate action. |
| Delegated coordinator | Only specifically delegated action and current organisation scope under existing role rules. | Owner-equivalent permission or a grant based solely on a title. |
| Completion-checking service / authorised consumer | Minimum separately authorised AG completion fact needed for FDE eligibility. | Full assessment evidence, identity across separate accounts or a certificate requirement. |
| FQP candidate / supervisor | Only the separately authorised bounded demonstration and required supervision. | Candidate status as general learner-evidence permission or authority to decide the learner's assessment. |
| Support / governance human | Specific authorised support, challenge, correction or safety purpose and necessary limited context. | Universal access, untraceable rewriting or privilege from a support request alone. |
| AI / persona / tool | Only independently authorised minimal information for the particular task and boundary, with current context. | Being the final assessor, unrestricted evidence transfer, ordinary audit deletion or authority inherited from a handoff. |

## 4. Failure, race and recovery design

| Situation | Required safe design outcome | Still open |
|---|---|---|
| Upload times out after an external effect may have occurred | Preserve uncertainty; reconcile object and receipt before unsafe retry or promising acceptance. | Storage/provider mechanics, authoritative receipt and exact boundary. |
| Submission is near programme expiry | Preserve actual received time and evaluate the applicable rule; eligible pre-expiry submission may be reviewed later. | Time zone, exact inclusivity, outage and exception policy. D-541 governs programme anchors; do not manufacture expiry values. |
| Assignment revoked while evidence is open | Recheck current permission before subsequent access or decision; block affected action without rewriting earlier legitimate history. | Session revocation and already-downloaded-object containment need qualified security design. |
| Version changes while assessment is underway | Retain applicable enrolled version by default; explicit governed transition or correction if authorised, with historical evidence preserved. | Transition eligibility, mapping, notice and exceptional remediation. |
| Evidence incomplete or actual relevant FDE run/test absent | Do not infer missing evidence or an actual run from an AI report or fictional pre-check; route under the applicable standard and human procedure. | Specific clarification/retry window and operational route remain unselected. |
| Concurrent decision or repeated callback | Design for a consistent attributed decision/receipt and traceable reconciliation; do not silently create conflicting outcomes. | Specific transaction, idempotency scope, human escalation and implementation. |
| Authorised correction after completion or certificate issue | Preserve original and authorised correction; separately review completion, certificate, notice and other downstream effects. | Correction authority, remedies and lawful retention details. |
| Learner challenges outcome or requests disposal | Route through individually authorised human and applicable legal/privacy review; retain only on applicable basis. | Rights response time, legal bases, disclosure and retention by category. |
| Assessment occurs after course expiry | Permit assessment of eligible pre-expiry evidence under source rule without automatically restoring general programme access. | Evidence access duration and operational review window remain open. |
| Sponsored account ends after certificate earned | Design an independently authorised learner certificate route without restoring sponsor access to learner evidence. | Recovery proof, contact and storage/retention policy. |

## 5. Candidate checks — not executed

1. A learner submits a ZIP but the upload times out: no confirmed receipt until independent evidence reconciles the outcome.
2. A submitted case belongs to another account with the same human identity: no cross-account access merely because of matching identity.
3. Pre-expiry evidence is genuinely received and assessed after expiry: assessment remains possible without general course-access extension.
4. An assessor's assignment is withdrawn between evidence view and decision: decision must fail current-authority check; earlier action is not silently erased.
5. FDE ZIP and recorded review exist, but no relevant actual run/test occurred: do not treat AI score or fictional pre-check as proof of the required test.
6. FDE human assessor considers both project and review under FC1–FC8: the decision is attributable to the human, without automatic averaging or mandatory live demonstration.
7. AG completion is verified but certificate is pending: check applicable FDE access without inventing a certificate-issued prerequisite.
8. A sponsor can view authorised progress status but requests a ZIP and faculty notes: separately deny or review the file request under applicable authority; status is not object permission.
9. A qualified faculty candidate is assigned no case: qualification alone does not grant learner evidence or formal decision authority.
10. A real learner demonstration loses its supervisor: defer affected activity and protect learner evidence; do not assert candidate qualification or learner outcome.
11. Programme version is updated during assessment: retain the enrolled version unless a governed transition or correction is authorised.
12. A challenge results in an authorised correction: preserve original, decision and trace; don't automatically recalculate credit or erase audit history.
13. A learner leaves a sponsoring organisation after earning a certificate: independently assess learner certificate access without retaining sponsor access to learning records.
14. A retried decision request races with another: avoid duplicate or conflicting effect; record only confirmed outcomes and route uncertainty for review.

## 6. Open dependencies and status

The exact assessment review window is not established; route for human determination rather than inventing one. Also open: receipt evidence, assignment/conflict workflow, detailed data retention and lawful basis, object storage security, accessibility, operational coverage, message copy, clock boundary and correction/appeal mechanics. The working design is approved at its stated scope; outstanding choices and independent specialist review remain. No implementation, legal clearance, testing or release is implied.


## Filename consolidation record

This canonical file retains the latest locked revision and its approved in-file version metadata. Earlier working-tree revisions in this topic family were removed after comparison; their prior contents remain available in Git history. Filename consolidation does not change the recorded decision, approval scope, or authority.
