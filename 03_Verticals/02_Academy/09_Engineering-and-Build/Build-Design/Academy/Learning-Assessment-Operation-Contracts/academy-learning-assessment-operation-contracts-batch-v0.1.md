---
title: "Academy — Learning, Assessment and Qualification Operation Contracts"
version: "0.1"
status: draft
---

# Learning, human assessment and qualifications — 25 operation contracts

**Working approval:** [[academy-learning-assessment-operation-contract-approval-v1.0|D-619]] approves this batch at its stated working scope; assessment rules, staffing and verification remain separately governed.

Following [[academy-commercial-operation-contract-approval-v1.0|D-618]], these 25 logical operations refine [[academy-human-assessment-batch-v0.1|the nine human-assessment working specifications]] and the [[academy-application-operations-batch-v0.1|application operation candidates]]. Controlled [[academy-assessment-and-certification-architecture-v1.2|assessment architecture]], [[ag-assessment-complete-content-proposal-v0.1|AG standard]], [[fde-independent-human-decision-standards-v1.0|FDE standard]], authorisation and later decisions prevail. They are proposed interfaces and evidence needs, not implemented endpoints, physical schema, new assessment rules, selected tools or executed tests.

## Shared operation boundary

Inputs identify a programme/activity and version, subject and exact evidence or decision references; the server independently resolves authenticated human/service/persona, current role, relationship, assignment, purpose, entitlement and trusted time where applicable. A client claim, file URL, AI output, title or operation reference is not authority. Evaluate every database, file and tool boundary independently and preserve minimal protected evidence; no raw answers, recording or private notes in broad operational logs or sponsor status.

Use factual completed, pending, denied, conflict, unavailable or unknown outcomes as appropriate, not a selected wire enum. Same authorised operation/scope/fingerprint can resolve the recorded result; changed payload conflicts. Recheck current authority and exact version at a protected commit. A local transaction is not atomic with remote object storage, model calls or message delivery; reconcile unknown outcomes before a potentially unsafe retry. Individual valid pre-expiry submissions may be reviewed after expiry without extending general study access. Precise submission acceptance, reassessment windows, provider terms and operational staffing remain open; no deadline, assessment score, compulsory live demonstration or legal basis is invented.

Formal AG and FDE outcomes are independently made by an assigned authorised human, not a persona. A reviewer cannot assess their own work. AG’s project and recorded Professional Review are considered together across six non-numeric dimensions; FDE’s project ZIP and recorded Professional Review are considered together across FC1–FC8 with at least one relevant actual run/test. The run/test itself is evidence for human judgement, not an automatic pass or fail. Practice, progress, qualification, assignment, completion, certificate issue and delivery remain separate facts.

## L10-01 — `PublishReviewedLesson`

**Working source:** [[academy-record-contract-content-progress-v0.1|Domain design]]; [[academy-human-assessment-batch-v0.1|assessment working batch]]. **Logical owner:** Curriculum.

- **Request facts:** Programme, lesson and exact candidate version, authorisation/review evidence and operation identity.
- **Trusted guard:** Check authorised publisher, applicable human review for that exact version, source rights/classification and independent asset state.
- **Result and evidence:** Conditionally record the publication decision, version and recoverable propagation intent; published lesson content and associated audio/files remain separately governed.
- **Conflict, failure and recovery:** A review of V1 cannot approve an edited V2; unknown policy or stale source stops publication, and indexing is not in the local commit.
- **Synthetic probe — unexecuted:** After V1 is reviewed, the content changes to V2: V2 cannot use V1 review as its own approval.
- **Remaining gate:** Reviewer assignment, source conversion, content continuity and physical publication remain open.

## L10-02 — `WithdrawPublishedLesson`

**Working source:** [[academy-retrieval-design-propagation-v0.1|Domain design]]; [[academy-human-assessment-batch-v0.1|assessment working batch]]. **Logical owner:** Curriculum / source owner.

- **Request facts:** Exact source/version, authorised human withdrawal decision, affected scope/reason category and operation identity.
- **Trusted guard:** Verify current authority and publication state; distinguish scoped withdrawal from a normal new draft or automatic content rewrite.
- **Result and evidence:** Record withdrawal and deny affected new use against the authoritative state, with traceable derivative cleanup and downstream impact review.
- **Conflict, failure and recovery:** A stale index, cache or delayed publish event cannot re-authorise the withdrawn version; already sent or downloaded content cannot be recalled.
- **Synthetic probe — unexecuted:** An index still holds withdrawn V1: affected new retrieval is blocked while cleanup remains pending.
- **Remaining gate:** Enrolled-version continuity, propagation guarantees, notification and provider handling remain open.

## L10-03 — `ResolveLearnerLesson`

**Working source:** [[academy-application-operations-content-v0.1|Domain design]]; [[academy-human-assessment-batch-v0.1|assessment working batch]]. **Logical owner:** Curriculum / Learning / Entitlements.

- **Request facts:** Authenticated learner/account, programme, lesson, applicable version and requested text or prepared-audio purpose.
- **Trusted guard:** Check verified email, published version, current account/programme conditions and independent object permission. First two AG/FDE lessons are previewable under approved rules; preview alone does not grant AI teaching.
- **Result and evidence:** Return only an authorised content/asset reference or permitted unavailable/pending state; distinguish published source from illustrative general explanation.
- **Conflict, failure and recovery:** A draft, direct object key or search hit is not permission; FDE beyond preview requires verified full AG completion and applicable entitlement.
- **Synthetic probe — unexecuted:** Verified learner requests third FDE lesson with only preview access: no protected lesson is returned.
- **Remaining gate:** Asset delivery, accessibility, version migration and exact errors remain open.

## L10-04 — `RecordLearningProgress`

**Working source:** [[academy-record-contract-content-progress-v0.1|Domain design]]; [[academy-human-assessment-batch-v0.1|assessment working batch]]. **Logical owner:** Learning.

- **Request facts:** Own authenticated learner account, programme/version, authorised activity event, applicable source/evidence and operation identity.
- **Trusted guard:** Verify current access and approved criteria for the specific learning event; a client flag or AI statement alone is not formal completion.
- **Result and evidence:** Record attributable progress once with its source/version; free-to-paid continuity applies only to the appropriate same account under approved rules.
- **Conflict, failure and recovery:** Lost acknowledgement is reconciled before retry; another B2C or B2B account does not inherit progress, and progress is not an assessment pass.
- **Synthetic probe — unexecuted:** Duplicate activity event does not create two qualifying completions or change formal assessment status.
- **Remaining gate:** Unit completion criteria, progress versioning and trusted evidence remain open.

## L10-05 — `CorrectLearningProgress`

**Working source:** [[academy-enforcement-support-audit-v0.1|Domain design]]; [[academy-human-assessment-batch-v0.1|assessment working batch]]. **Logical owner:** Learning / authorised Quintuple operator.

- **Request facts:** Exact account, programme/version, disputed progress fact, evidence reference, reason and operation identity.
- **Trusted guard:** Check specifically authorised human operator, scope, evidence and required audit; learner, organisation or persona suggestion alone does not grant correction.
- **Result and evidence:** Record an attributable linked correction and identify dependent credit/completion determinations for separate review; do not erase historical decision evidence by default.
- **Conflict, failure and recovery:** Stale record version or missing required evidence/trace stops correction; no automatic retroactive credit or assessment outcome is invented.
- **Synthetic probe — unexecuted:** Organisation Admin requests a direct completion override without separate authority: no correction commits.
- **Remaining gate:** Evidence standards, correction authority, historical access and downstream impact policy remain open.

## L10-06 — `ResolveAssessmentStandard`

**Working source:** [[academy-human-assessment-rules-v0.1|Domain design]]; [[academy-human-assessment-batch-v0.1|assessment working batch]]. **Logical owner:** Assessment.

- **Request facts:** Programme/version, activity, intended practice or formal purpose and requesting scope.
- **Trusted guard:** Resolve exact human-approved applicable standard/version, permitted assistance and required evidence/disclosures; a draft or identifier alone is not approval.
- **Result and evidence:** Return the authorised rule reference and factual applicable status, separating AG, FDE and FQP pathways.
- **Conflict, failure and recovery:** Missing or withdrawn rule means hold/review; do not silently migrate an existing submission to a later standard.
- **Synthetic probe — unexecuted:** A practice activity is later relabelled formal without the applicable advance conditions: no formal status is inferred.
- **Remaining gate:** Standard approval, withdrawal transition and outcome taxonomy remain open.

## L10-07 — `CheckAssessmentReadiness`

**Working source:** [[academy-human-assessment-intake-v0.1|Domain design]]; [[academy-human-assessment-batch-v0.1|assessment working batch]]. **Logical owner:** Assessment / Entitlements.

- **Request facts:** Authenticated learner, exact programme and activity/version, and requested readiness purpose.
- **Trusted guard:** Check applicable rule, current entitlement and independently owned prerequisite/evidence facts. Completion, payment and access are separate.
- **Result and evidence:** Return only supported ready, outstanding or unknown/pending facts and an authorised next step; no result or certificate is implied.
- **Conflict, failure and recovery:** Unavailable prerequisites, revoked entitlement or unknown standard cannot produce a ready decision.
- **Synthetic probe — unexecuted:** A prerequisite was withdrawn after an earlier readiness check: current readiness is not reported as ready.
- **Remaining gate:** Full prerequisite mapping, freshness and precise cutoff rules remain open.

## L10-08 — `DesignateFormalSession`

**Working source:** [[academy-human-assessment-rules-v0.1|Domain design]]; [[academy-human-assessment-batch-v0.1|assessment working batch]]. **Logical owner:** Assessment / authorised human coordinator.

- **Request facts:** Session/activity identity, learner, applicable rule/version, designated purpose and assignment/disclosure references.
- **Trusted guard:** Before a session can count as formal, verify applicable programme rules, advance disclosure, explicitly assigned approved assessor and required feedback/challenge conditions.
- **Result and evidence:** Record formal designation and links to the exact evidence and rule, without converting unrelated ordinary tutoring into assessment.
- **Conflict, failure and recovery:** If assignment or advance disclosure is missing, the session cannot be retroactively labelled formal merely because it contains a relevant conversation.
- **Synthetic probe — unexecuted:** Ordinary private tutoring happened without advance formal notice: it is not silently promoted to a formal assessment.
- **Remaining gate:** Session rules, disclosure delivery, assessor availability and recording process remain open.

## L10-09 — `CreateAssessmentUploadIntent`

**Working source:** [[academy-human-assessment-intake-v0.1|Domain design]]; [[academy-human-assessment-batch-v0.1|assessment working batch]]. **Logical owner:** Assessment / protected-file owner.

- **Request facts:** Learner, exact assessment/activity and desired evidence type/version; operation identity.
- **Trusted guard:** Check current actor, applicable rule, submission scope and independent file-upload permissions; apply later-approved file validation and safety policy.
- **Result and evidence:** Create a bounded upload intent and attributable reference; successful byte upload is separate from an accepted assessment submission.
- **Conflict, failure and recovery:** Unknown permission, unsafe/unverified object or unavailable storage stays pending or blocked; no formal receipt is created.
- **Synthetic probe — unexecuted:** ZIP upload completes but formal finalisation is not requested: no accepted submission is recorded.
- **Remaining gate:** File sizes, formats, scanning, storage and retention remain open.

## L10-10 — `FinaliseAssessmentSubmission`

**Working source:** [[academy-human-assessment-intake-v0.1|Domain design]]; [[academy-human-assessment-batch-v0.1|assessment working batch]]. **Logical owner:** Assessment / protected-file owner.

- **Request facts:** Submission identity, learner, exact programme/rule, required protected evidence-version references and operation identity.
- **Trusted guard:** Verify current eligibility, required evidence and file access, applicable activity rules and trusted submission-time evidence; check the current submission/version.
- **Result and evidence:** Commit a factual accepted submission/receipt and recoverable review intent only when the authorised prerequisites are met; return pending or unknown if unresolved.
- **Conflict, failure and recovery:** Concurrent expiry, missing evidence or lost commit acknowledgement requires reconciliation, not a false receipt. A timely valid submission may be reviewed after expiry without general study extension.
- **Synthetic probe — unexecuted:** Evidence store reports bytes uploaded but submission commit response is lost: reconcile before stating acceptance.
- **Remaining gate:** Exact submission cutoff, permitted evidence, validity, resubmission and storage semantics remain open.

## L10-11 — `AssignIndependentAssessor`

**Working source:** [[academy-human-assessment-assignment-v0.1|Domain design]]; [[academy-human-assessment-batch-v0.1|assessment working batch]]. **Logical owner:** Assessment / authorised Quintuple assignment actor.

- **Request facts:** Exact learner, assessment/standard and evidence scope, proposed human assessor and operation identity.
- **Trusted guard:** Check authorised assigning human, assessor qualification, explicit work scope, independence and applicable conflict rules; sponsor nomination is not a Quintuple assignment.
- **Result and evidence:** Record attributable assignment, reviewer and evidence/standard versions; independently enforce database and file access for the assigned work.
- **Conflict, failure and recovery:** No one assesses their own work. Unknown eligibility/conflict or unavailable reviewer stays pending; a persona cannot supply a human assessment decision.
- **Synthetic probe — unexecuted:** A learner who is also an assessor is proposed to review their own work: assignment is rejected.
- **Remaining gate:** Conflict criteria, reviewer capacity, assignment authority and access enforcement remain open.

## L10-12 — `RevokeOrReassignAssessor`

**Working source:** [[academy-human-assessment-assignment-v0.1|Domain design]]; [[academy-human-assessment-batch-v0.1|assessment working batch]]. **Logical owner:** Assessment / authorised assignment actor.

- **Request facts:** Assessment, current assignment/version, reason category and, if appropriate, independently proposed replacement.
- **Trusted guard:** Verify assignment authority and current state; separately check replacement eligibility, independence and conflict before new assignment.
- **Result and evidence:** Record revoked/reassigned state and attributable reason without erasing prior decisions or implying that evidence already downloaded was recalled.
- **Conflict, failure and recovery:** A stale assignment or unresolved conflict blocks affected decision/access; if no suitable alternative is available, escalate rather than inventing another independent reviewer.
- **Synthetic probe — unexecuted:** Assessor is revoked before decision commit: the old assignment cannot authorise that decision.
- **Remaining gate:** Revocation propagation, solo-Founder fallback, reviewer capacity and notice remain open.

## L10-13 — `RecordReviewDisclosure`

**Working source:** [[academy-human-assessment-professional-review-v0.1|Domain design]]; [[academy-human-assessment-batch-v0.1|assessment working batch]]. **Logical owner:** Assessment / authorised reviewer.

- **Request facts:** Learner, review activity and exact applicable disclosure/rule version, with acknowledgement reference if obtained.
- **Trusted guard:** Before formal evidence collection, provide applicable purpose, AI involvement, recording, evidence handling, assistance rules and independent human review; check applicable assignment conditions.
- **Result and evidence:** Record factual disclosure/acknowledgement reference and timing; a disclosure is not a completed review or human decision.
- **Conflict, failure and recovery:** Acknowledgement alone is not legal consent or provider-processing permission. Missing required disclosure or processing authority blocks affected formal collection.
- **Synthetic probe — unexecuted:** Disclosure version is unavailable before formal collection: do not treat the resulting interaction as a completed formal review.
- **Remaining gate:** Notice delivery, applicable consent/basis, accommodation and providers remain open.

## L10-14 — `CaptureProfessionalReview`

**Working source:** [[academy-human-assessment-professional-review-v0.1|Domain design]]; [[academy-human-assessment-batch-v0.1|assessment working batch]]. **Logical owner:** Assessment / authorised persona and file owners.

- **Request facts:** Learner, activity/rule and disclosed project version, assignment evidence and separately approved recording context.
- **Trusted guard:** Check authorised scope, required human assignment, advance disclosure, permitted AI/tool/provider processing and trace. Preserve programme-specific assistance restrictions.
- **Result and evidence:** Bind authorised recorded interaction and actual learner responses to the correct project/version; any AI summary is navigational assistance, not underlying evidence or verdict.
- **Conflict, failure and recovery:** An interrupted or incomplete recording stays factual pending and goes to fair human handling; do not auto-fail, pretend it completed or import unrelated private tutoring.
- **Synthetic probe — unexecuted:** Recording interrupts mid-session: do not assert a completed Professional Review or automatically fail the learner.
- **Remaining gate:** Recording integrity, accessible alternatives, continuation policy and provider/location controls remain open.

## L10-15 — `RecordFDEExecutionEvidence`

**Working source:** [[academy-human-assessment-decision-v0.1|Domain design]]; [[academy-human-assessment-batch-v0.1|assessment working batch]]. **Logical owner:** Assessment / authorised human reviewer.

- **Request facts:** Exact FDE project ZIP/version, relevant actual run/test evidence, reviewer and permitted evidence references.
- **Trusted guard:** Verify the real run/test pertains to the submitted work, assignment and evidence scope; inspection/execution must use a separately approved safe environment and authority.
- **Result and evidence:** Record factual execution/run evidence and any observed limitations for the independent human’s FC1–FC8 review.
- **Conflict, failure and recovery:** A failed/limited run alone is neither automatic pass nor automatic failure; no mandatory live demo or automatic average is added.
- **Synthetic probe — unexecuted:** Run evidence belongs to another ZIP version: it cannot establish the required run for this submission.
- **Remaining gate:** Execution environment, permitted commands, reviewer guidance and evidence integrity remain open.

## L10-16 — `RecordAGHumanDecision`

**Working source:** [[academy-human-assessment-decision-v0.1|Domain design]]; [[academy-human-assessment-batch-v0.1|assessment working batch]]. **Logical owner:** Assessment / assigned independent human assessor.

- **Request facts:** AG assessment, applicable standard, Applied Project and actual recorded Professional Review versions, six-dimension evidence and human decision reference.
- **Trusted guard:** Verify current approved human assignment, independence, exact relevant project/review and all six non-numeric dimensions, including unresolved material gaps.
- **Result and evidence:** Commit the human decision and attributable rationale/evidence references against the exact versions; outcome, programme completion and certificate issuance remain separate.
- **Conflict, failure and recovery:** Missing a component, required dimension or current authority means pending/unable to assess, not a fabricated result or numeric average.
- **Synthetic probe — unexecuted:** Decision covers only five of the six dimensions: no completed formal AG decision is committed as compliant.
- **Remaining gate:** Outcome vocabulary, rationale format, corrections and assessor capacity remain open.

## L10-17 — `RecordFDEHumanDecision`

**Working source:** [[academy-human-assessment-decision-v0.1|Domain design]]; [[academy-human-assessment-batch-v0.1|assessment working batch]]. **Logical owner:** Assessment / assigned independent human assessor.

- **Request facts:** FDE assessment and standard, project ZIP, recorded Professional Review, actual relevant run/test evidence and human decision.
- **Trusted guard:** Verify current independent human assignment, exact evidence versions and consideration of FC1–FC8; assess the evidence together under the approved standard.
- **Result and evidence:** Record actual human determination, rationale and limits with attributable versioned evidence; AI observations are advisory and do not create a formal result.
- **Conflict, failure and recovery:** Missing required evidence, changed assignment or stale version prevents unsupported decision; technical run outcome alone does not automatically pass/fail.
- **Synthetic probe — unexecuted:** FDE recording and ZIP exist but there is no relevant actual run/test evidence: do not record a completed compliant decision.
- **Remaining gate:** Outcome taxonomy, review standards, capacity and secure execution remain open.

## L10-18 — `PublishAssessmentFeedback`

**Working source:** [[academy-human-assessment-fairness-v0.1|Domain design]]; [[academy-human-assessment-batch-v0.1|assessment working batch]]. **Logical owner:** Assessment / Communications.

- **Request facts:** Committed human decision, learner, applicable feedback and permitted challenge/reassessment route references.
- **Trusted guard:** Check current result, authorised publication and learner scope. Ensure meaningful reasons and improvement guidance are based on the actual human assessment.
- **Result and evidence:** Provide authorised outcome, reasons and known route separately from certificate status; protect keys, private notes and other people’s information.
- **Conflict, failure and recovery:** No pending AI suggestion is presented as a human verdict; do not invent deadlines, attempt count or delivery success.
- **Synthetic probe — unexecuted:** Human decision exists but certificate is pending: feedback does not state that a certificate was issued.
- **Remaining gate:** Feedback format, delivery, timing, rights and protected-note boundaries remain open.

## L10-19 — `SubmitOutcomeChallenge`

**Working source:** [[academy-human-assessment-fairness-v0.1|Domain design]]; [[academy-human-assessment-batch-v0.1|assessment working batch]]. **Logical owner:** Assessment / authorised human reviewer.

- **Request facts:** Authenticated learner, exact human decision/version, challenge grounds/evidence references and operation identity.
- **Trusted guard:** Verify own case and applicable challenge route; assign a different approved assessor where available, otherwise escalate for conflict-managed human review.
- **Result and evidence:** Record challenge as distinct from prior outcome, preserve original evidence and communicate known progress without implying reversal.
- **Conflict, failure and recovery:** No different assessor is invented when unavailable; duplicate or lost acknowledgement is reconciled and unresolved case stays visible.
- **Synthetic probe — unexecuted:** Only original assessor is available: escalate for an authorised conflict-managed route rather than automatically rejecting or pretending independence.
- **Remaining gate:** Review authority, fallback, timelines, admissible evidence and operating capacity remain open.

## L10-20 — `RequestAssessmentAccommodation`

**Working source:** [[academy-human-assessment-fairness-v0.1|Domain design]]; [[academy-human-assessment-batch-v0.1|assessment working batch]]. **Logical owner:** Assessment / authorised human reviewer.

- **Request facts:** Learner, assessment scope, requested accommodation and restricted supporting context as needed.
- **Trusted guard:** Authenticate the requester; restrict sensitive facts and route to the authorised human process while preserving essential standards and applicable legal obligations.
- **Result and evidence:** Record request and the actual separately authorised decision; share only the permitted implementation scope with relevant participants.
- **Conflict, failure and recovery:** A request is not automatic approval, waiver or failure; unknown decision remains pending without exposing sensitive details to a sponsor.
- **Synthetic probe — unexecuted:** An accommodation request is pending: no unapproved outcome or sensitive diagnosis is sent to the organisation.
- **Remaining gate:** Qualified legal review, decision maker, alternatives and accessible delivery remain open.

## L10-21 — `ReportAssessmentIntegrityConcern`

**Working source:** [[academy-human-assessment-fairness-v0.1|Domain design]]; [[academy-human-assessment-batch-v0.1|assessment working batch]]. **Logical owner:** Assessment / authorised human investigator.

- **Request facts:** Assessment, specific allegation/evidence reference, reporter and scope, excluding unnecessary private material from broad alerts.
- **Trusted guard:** Check reporter and investigation authority; keep a model flag, technical interruption and established misconduct as distinct facts.
- **Result and evidence:** Record a restricted allegation and route for human review, including an opportunity for the learner to respond under applicable process.
- **Conflict, failure and recovery:** No automated penalty, invalidation or claim of guilt based solely on AI output or system failure. Preserve evidence and a separate factual outcome.
- **Synthetic probe — unexecuted:** A network interruption is flagged as suspicious: no automatic misconduct finding or failure.
- **Remaining gate:** Investigation standards, consequences, privacy and challenge process remain open.

## L10-22 — `EvaluateProgrammeCompletion`

**Working source:** [[academy-human-assessment-completion-v0.1|Domain design]]; [[academy-human-assessment-batch-v0.1|assessment working batch]]. **Logical owner:** Learning / Assessment / Qualifications.

- **Request facts:** Learner, programme/version, applicable learning and practice facts plus the exact independently decided formal assessment evidence.
- **Trusted guard:** Resolve authoritative current prerequisites and human outcome; completion may require more than the assessment result and cannot be inferred from a progress percentage.
- **Result and evidence:** Record an attributable completion evaluation and status; feed permitted minimum references to downstream eligibility without issuing a certificate or assignment.
- **Conflict, failure and recovery:** Unknown, conflicting or corrected source facts require re-evaluation under approved policy; certificate pending does not negate verified full AG completion.
- **Synthetic probe — unexecuted:** Full AG completion verified while certificate issuance is pending: FDE eligibility may use the completion fact subject to other checks.
- **Remaining gate:** Exact condition mapping, evaluator authority and correction policy remain open.

## L10-23 — `DetermineFQPQualification`

**Working source:** [[academy-human-assessment-completion-v0.1|Domain design]]; [[academy-human-assessment-batch-v0.1|assessment working batch]]. **Logical owner:** Qualifications / authorised independent human.

- **Request facts:** Candidate, exact AG or FDE FQP pathway, required verified evidence and attributable human decision reference.
- **Trusted guard:** Apply only the relevant pathway’s approved criteria; experienced FDE entry uses its distinct application/practical pre-check, not a universal FDE learner programme prerequisite.
- **Result and evidence:** Record factual qualification or pending decision separately from operational appointment and certificate state; retain required human oversight.
- **Conflict, failure and recovery:** Do not infer qualification from payment, enrolment, AI feedback or an unapproved offer. Defer any required real-learner demonstration if necessary supervision is absent.
- **Synthetic probe — unexecuted:** Candidate completes FQP-related learning but has no required supervised demonstration: do not invent a qualification or assign real learners.
- **Remaining gate:** Actual FQP offer, qualification criteria, supervisor capacity and evidential process remain open.

## L10-24 — `AssignQualifiedFacultyOrAssessor`

**Working source:** [[academy-human-assessment-assignment-v0.1|Domain design]]; [[academy-human-assessment-batch-v0.1|assessment working batch]]. **Logical owner:** Auth / Qualifications / authorised Quintuple assignment actor.

- **Request facts:** Qualified person, approved role template/version, programme/cohort or specific assessment scope and attributable human assignment decision.
- **Trusted guard:** Verify current authority to assign, relevant qualification, specific task scope and any independence/relationship safeguards. Organisation sponsorship and qualification alone do not assign.
- **Result and evidence:** Commit the scoped authorised role/work assignment with its approved standard policies; faculty and assessor roles remain distinct and no one may assess their own work.
- **Conflict, failure and recovery:** Missing qualification, supervision where required, assignment authority or conflict evidence means no operative assignment; revoke and recheck queued work when authority changes.
- **Synthetic probe — unexecuted:** Qualified candidate has no authorised assignment: they cannot access a learner submission as assessor.
- **Remaining gate:** Delegation, role templates, cohort mapping and reassignment controls remain open.

## L10-25 — `IssueCompletionCredential`

**Working source:** [[academy-human-assessment-credential-v0.1|Domain design]]; [[academy-human-assessment-batch-v0.1|assessment working batch]]. **Logical owner:** Qualifications / authorised human-controlled issuance.

- **Request facts:** Verified learner, programme/version, completion and independently assessed outcome references, issuance authority and operation identity.
- **Trusted guard:** Check all applicable completion/certification requirements and separately authorised issuance; identity, assessment result and role assignment are independent facts.
- **Result and evidence:** Record the credential issuance once with versioned evidence. Delivery and verification are separate operations; earned certificate access after sponsorship requires independent identity proof.
- **Conflict, failure and recovery:** Reconcile a lost issuance response before retry; a pending delivery does not negate issuance and a flag/AI suggestion cannot automatically revoke it.
- **Synthetic probe — unexecuted:** Issuance commits but response is lost: retry resolves the same credential instead of creating a duplicate.
- **Remaining gate:** Issuing authority, credential format, verification and correction procedures remain open.

## Scope and remaining decisions

The 25 operations are refinements of existing requirements, not a complete coverage count, approved data model, selected provider, staffed assessment team or proof of compliance. An individually authorised learner copy of their submitted work, independently protected credential verification and sponsor-safe status reporting remain separate operations even where not expanded as standalone entries here. Exact standards and release-version mappings, disclosure and legal basis, review staffing, assessment cutoff/resubmission, safe execution environment, conflict/appeal and FQP offers require further work. Optional external assurance remains deferred under D-550; mandatory duties and independent human assessment are not waived. [[academy-tech-pmo-authoring-and-delivery-register-v0.1|The 34 provisional items]] remain the status authority. Founder-led screen-by-screen frontend/onboarding and explicit approval of the completed Tech PMO precede development in a separate chat; release is independent.
