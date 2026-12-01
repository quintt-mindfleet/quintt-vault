---
title: "Academy — Human Assessment Decision Evidence Design"
version: "0.1"
status: draft
---

# Human assessment decision evidence — 25 design contracts

**Working approval:** [[academy-human-assessment-decision-evidence-approval-v1.0|D-642]] approves this batch at its stated working scope; staffing, live use and verification remain open.

Following [[academy-temporal-decision-evidence-contracts-approval-v1.0|D-641]], this batch makes [[academy-human-assessment-batch-v0.1|working human assessment design]] more concrete: seven intake/assignment requirements, six AG dimensions, eight FDE capability areas and four outcome/qualification handoffs. The controlled [[academy-assessment-and-certification-architecture-v1.2|assessment architecture]], [[ag-assessment-complete-content-proposal-v0.1|AG standard]], [[fde-independent-human-decision-standards-v1.0|FDE standard]] and later decisions prevail. This is a proposed evidence and service design, not a new rubric, threshold, permission, selected provider, implemented workflow, live assessment or completed detailed design.

## Shared evidence record and decision semantics

For each attempt bind the exact account, programme/activity and approved standard version, disclosure and applicable permitted assistance; formal evidence is limited to the authorised project and relevant recorded review, never an automatic copy of private tutor chats. Use opaque protected references with exact version/provenance and timestamps where supported. A structured per-area finding is a proposal for organising the **human's** assessment: area/standard reference, project and/or review evidence locators as relevant, human interpretation, supported/unresolved/indeterminate assessment, limitation, authorised clarification and rationale. This structure does **not** require each component separately to prove each dimension, create a mechanical score, replace the underlying evidence or establish a result from populated fields.

The assigned, independently authorised approved human evaluates both required components **together**, with sufficient evidence across all applicable AG dimensions or FDE FC1–FC8 and no unresolved material gap after fair consideration and authorised clarification. FDE additionally requires a reviewable record of at least one relevant actual run/test; its outcome is human-interpreted, not automatic pass/fail. OpenCode 0–4 ratings are advisory where approved for applicable technical areas; calibration and disclosure remain open, and no automatic average, pass, certificate or mandatory live demonstration follows. AI output and summary remain distinct from source evidence and human decision. A human outcome, verified programme completion, credential issuance, delivery and operational role are separate attributable facts.

Each operation rechecks current actor, assignment, evidence version, scope, purpose, relevant consent/privacy and required trace at the protected boundary. Keep restricted evidence and rationale outside broad logs, sponsor views and unrelated personas. An approved human exception does not transfer to a persona; an actual persona denial retains its individual Nex-to-Founder review obligation. Unknown authority, missing essential evidence, an interrupted review or unavailable safeguards must not be converted into a learner failure or fabricated pass. No actual assessment, safe-execution test or learner release has been performed. All examples below are **synthetic and unexecuted**.

## H33-01 — Disclose the formal activity

**Source:** [[academy-human-assessment-professional-review-v0.1|Controlled or working assessment source]].

- **Proposed evidence fields:** `programme_version_ref; standard_version_ref; activity_purpose; disclosure_version_ref; acknowledged_at; accommodation_ref conditional.`.
- **Operation and human assessment:** Resolve the approved programme/activity and tell the learner before work counts about formal purpose, recording, AI and human roles, standards, permitted assistance, evidence handling and support; retain the disclosed version and acknowledgement as evidence.
- **Safeguard / exception:** Do not treat acknowledgement as legal consent or authority for external processing; missing disclosure or approved processing terms prevents protected formal collection. A specifically designated tutor-led session requires an assessor assigned before it counts.
- **Synthetic probe — unexecuted:** A private tutor conversation is later labelled formal without advance disclosure: no formal assessment result follows from the relabelling.
- **Remaining gate:** Disclosure content, consent/legal basis, accessible format, provider and review staffing.

## H33-02 — Bind an assessment attempt

**Source:** [[academy-human-assessment-rules-v0.1|Controlled or working assessment source]].

- **Proposed evidence fields:** `attempt_ref; account_ref; programme_version_ref; activity_type; applicable_standard_version_ref; purpose; state; revision.`.
- **Operation and human assessment:** Resolve the current learner account, programme, approved activity and versioned standard; distinguish AG formal, FDE formal, FQP and practice rather than reusing one standard universally.
- **Safeguard / exception:** A draft/unknown standard or current entitlement failure yields an unavailable or pending assessment path, not a default pass; changing standards cannot silently rewrite already bound work.
- **Synthetic probe — unexecuted:** An FQP qualification request cannot acquire AG or FDE formal requirements merely because both are Academy programmes.
- **Remaining gate:** Rule publication/version transition, eligibility and FQP-specific standards.

## H33-03 — Stage and validate the project

**Source:** [[academy-human-assessment-intake-v0.1|Controlled or working assessment source]].

- **Proposed evidence fields:** `attempt_ref; project_file_version_ref; evidence_purpose; validation_state; integrity_evidence_ref; owner_scope.`.
- **Operation and human assessment:** Authorise the learner and intended activity, create a bounded upload, and retain a protected immutable project version reference. Check the actual required validation/readiness before linking it to a final submission.
- **Safeguard / exception:** Storage or scan failure is not assessment failure; an uploaded or staged file is neither a complete formal submission nor an access grant. An unsafe ZIP is held for approved handling.
- **Synthetic probe — unexecuted:** A project uploads successfully but finalisation is never committed: no accepted-submission receipt is produced.
- **Remaining gate:** File format/size, safe inspection, object versioning, validation and retention.

## H33-04 — Capture Professional Review evidence

**Source:** [[academy-human-assessment-professional-review-v0.1|Controlled or working assessment source]].

- **Proposed evidence fields:** `attempt_ref; disclosed_rule_ref; project_version_ref; recording_version_ref; provenance_ref; review_state.`.
- **Operation and human assessment:** For AG/FDE use the disclosed asynchronous recorded AI-conducted Professional Review; distinguish learner responses, AI prompts, observations and uncertainty. Bind the exact project and recording to the attempt.
- **Safeguard / exception:** An AI summary is navigational, not a replacement for relevant underlying evidence or a verdict; interruption and provider/trace failure remain pending, not automatic learner failure.
- **Synthetic probe — unexecuted:** A summary states the learner answered correctly but the recording contradicts it: the human can inspect actual evidence and no automatic pass is produced.
- **Remaining gate:** Recording provider, India processing, accessibility, integrity, interruption and legal basis.

## H33-05 — Finalise the formal submission

**Source:** [[academy-human-assessment-intake-v0.1|Controlled or working assessment source]].

- **Proposed evidence fields:** `submission_ref; attempt_ref; project_version_ref; review_recording_version_ref; rule_version_ref; receipt_ref; decision_instant; revision.`.
- **Operation and human assessment:** Recheck authority, current attempt, exact required evidence versions, applicable programme rules and trusted submission time; commit the formal submission, attributable receipt and recoverable review-ready intent together or through a proven equivalent.
- **Safeguard / exception:** A staged file or provider upload acknowledgement cannot establish formal acceptance or an invented timely receipt; reconcile unknown commits before repeat. Exact cutoff and resubmission rules remain open.
- **Synthetic probe — unexecuted:** Two identical finalisation commands or a lost response produce at most one confirmed submission for the same approved identity.
- **Remaining gate:** Cutoff, evidence readiness, resubmission, concurrency and receipt precision.

## H33-06 — Assign an independent human

**Source:** [[academy-human-assessment-assignment-v0.1|Controlled or working assessment source]].

- **Proposed evidence fields:** `assignment_ref; submission_ref; reviewer_ref; approval_ref; conflict_check_ref; scope; assignment_version; status.`.
- **Operation and human assessment:** Quintuple assigns an approved human for the exact work; check independence, relevant conflict, current assignment, programme standard and current file access. A sponsor or persona does not appoint the assessor.
- **Safeguard / exception:** No self-assessment or unresolved conflict; reviewer revocation blocks new evidence access and decision. Already downloaded information cannot be recalled by assertion.
- **Synthetic probe — unexecuted:** An approved faculty member without an explicit current assessor assignment cannot commit a formal result.
- **Remaining gate:** Assessor qualification, conflict process, staffing, handoff rights and reassignments.

## H33-07 — Establish FDE actual-run evidence

**Source:** [[fde-independent-human-decision-standards-v1.0|Controlled or working assessment source]].

- **Proposed evidence fields:** `submission_ref; project_version_ref; run_evidence_ref; method_ref; expected_observation; observed_outcome; limitations; reviewer_verification_ref.`.
- **Operation and human assessment:** For FDE require a reviewable record of at least one relevant actual application run or test, tied to the relevant project snapshot, fictional input, method, expected and observed results and limitations.
- **Safeguard / exception:** A failed real run is evidence of execution for human interpretation, not automatic pass/fail; an agent assertion or predicted output is not an actual run. If safe execution or accommodation is unavailable, defer rather than fail.
- **Synthetic probe — unexecuted:** A mock execution labelled honestly can evidence an actual mock run but cannot prove a production system or real model ran.
- **Remaining gate:** Safe execution environment, verification, accessibility, approved mock handling and assessor capacity.

## H33-08 — AG context and system

**Source:** [[ag-assessment-complete-content-proposal-v0.1|Controlled or working assessment source]].

- **Proposed evidence fields:** `dimension_ref; applicable_standard_version_ref; project_evidence_refs; review_evidence_refs; assessor_reasoning_ref; assessment_state.`.
- **Operation and human assessment:** The human looks across the submitted project and review for the bounded use and affected people, difference between tool suggestion, staff decision and possible action, and distinction among facts, assumptions and unknowns.
- **Safeguard / exception:** A defensible differing recommendation or an initial error corrected through authorised clarification is not automatically a material gap; missing project or review cannot be replaced by a polished answer.
- **Synthetic probe — unexecuted:** The learner explicitly distinguishes the tool's suggestion from staff's queue decision while acknowledging unknown deployment facts: record the actual supporting references, not an automated grade.
- **Remaining gate:** Evidence locator granularity, authorised clarification, standard transition and protected rationale.

## H33-09 — AG accountability and oversight

**Source:** [[ag-assessment-complete-content-proposal-v0.1|Controlled or working assessment source]].

- **Proposed evidence fields:** `dimension_ref; evidence_refs; authorisation_actor_ref conditional; oversight_reasoning_ref; unresolved_gap_ref conditional.`.
- **Operation and human assessment:** The human considers who authorises and reviews, the authority and information needed for meaningful intervention, and escalation of unresolved concerns, including any unconfirmed authority.
- **Safeguard / exception:** An approval click by itself is not proof of meaningful human control. No invented universal escalation chain or automatic result follows from a missing field.
- **Synthetic probe — unexecuted:** A learner identifies who can intervene but says their real authority is unknown: the human evaluates that uncertainty against the actual case.
- **Remaining gate:** Case-specific authority, evidence, clarification and human review.

## H33-10 — AG risk and data

**Source:** [[ag-assessment-complete-content-proposal-v0.1|Controlled or working assessment source]].

- **Proposed evidence fields:** `dimension_ref; evidence_refs; named_risk_refs; cause_consequence_ref; data_unknowns_ref; human_reasoning_ref.`.
- **Operation and human assessment:** The human looks for at least two relevant named risks in the project, explained with plausible cause, consequence and affected people, plus meaningful data, access, quality and privacy unknowns.
- **Safeguard / exception:** A list of risk names without reasoning is not sufficient by itself; do not manufacture a fixed numeric score or require disclosure of real personal data.
- **Synthetic probe — unexecuted:** Two relevant named risks are present but one is unrelated to the case: human reviews actual causes and impact rather than counting labels alone.
- **Remaining gate:** Risk definitions, accessible evidence format and human calibration.

## H33-11 — AG governance design

**Source:** [[ag-assessment-complete-content-proposal-v0.1|Controlled or working assessment source]].

- **Proposed evidence fields:** `dimension_ref; evidence_refs; control_risk_link_ref; actor_trigger_action_ref; limitation_tradeoff_ref.`.
- **Operation and human assessment:** The human assesses a proposed proportionate control connected to a risk and decision, including actor, trigger/action, relevant evidence, fallback or limitation and trade-off.
- **Safeguard / exception:** Separate a proposed safeguard from an established operational fact. A harmless wording difference or different defensible control is not automatically a gap.
- **Synthetic probe — unexecuted:** A learner states a proposed alert is already operating without evidence, then fairly clarifies it is hypothetical: the human judges the corrected reasoning.
- **Remaining gate:** Case-specific controls, clarification and assessor calibration.

## H33-12 — AG sources and boundaries

**Source:** [[ag-assessment-complete-content-proposal-v0.1|Controlled or working assessment source]].

- **Proposed evidence fields:** `dimension_ref; evidence_refs; source_type_ref; applicability_question_ref; uncertainty_ref.`.
- **Operation and human assessment:** The human evaluates whether the learner distinguishes relevant source types and identifies an applicability or specialist question needing current verification, without claiming legal conclusions from missing facts.
- **Safeguard / exception:** A source identifier alone does not prove support; do not make the learner assert compliance or breach when source applicability and material facts are unknown.
- **Synthetic probe — unexecuted:** A learner identifies a current specialist question and refuses an unsupported legal conclusion: the actual reasoning and cited source are inspectable.
- **Remaining gate:** Current-source review, source accessibility and authorised specialist input.

## H33-13 — AG reflection and adaptation

**Source:** [[ag-assessment-complete-content-proposal-v0.1|Controlled or working assessment source]].

- **Proposed evidence fields:** `dimension_ref; project_choice_ref; changed_fact_ref; review_response_ref; uncertainty_ref; assessor_reasoning_ref.`.
- **Operation and human assessment:** The human considers the explanation of a significant choice and uncertainty, response to the approved relevant changed fact, what to revisit and the reason for the resulting position.
- **Safeguard / exception:** Eloquence, accent, disability or assessor preference is not the standard; a neutral clarification may resolve an initial uncertainty without automatic pass.
- **Synthetic probe — unexecuted:** The learner changes a proposed action after the disclosed changed fact and gives a defensible reason; the human records references to the actual project and response.
- **Remaining gate:** Changed-fact prompt validation, accessible accommodation and fair comparison.

## H33-14 — FDE FC1 problem and boundaries

**Source:** [[fde-independent-human-decision-standards-v1.0|Controlled or working assessment source]].

- **Proposed evidence fields:** `capability_ref=FC1; project_evidence_refs; review_evidence_refs; human_reasoning_ref; gap_ref conditional.`.
- **Operation and human assessment:** Assess fictional user/problem, intended outcome, human decision and at least one relevant excluded action, distinguishing key facts, assumptions and unknowns across the submission.
- **Safeguard / exception:** An invented company authority or prohibited action is not accepted as an established fact merely because an AI says so; possible gaps are judged fairly after authorised clarification.
- **Synthetic probe — unexecuted:** A learner identifies an excluded write and a human approval boundary for the fictional case: record the actual evidence and reasoning.
- **Remaining gate:** Case-specific boundaries, evidence access and clarification.

## H33-15 — FDE FC2 technical foundations

**Source:** [[fde-independent-human-decision-standards-v1.0|Controlled or working assessment source]].

- **Proposed evidence fields:** `capability_ref=FC2; project_version_ref; trace_evidence_refs; actual_run_ref; invalid_input_ref; human_reasoning_ref.`.
- **Operation and human assessment:** The human traces a representative fictional record through submitted code or clearly identified design, its contract, invalid-input handling and relevant technology choice, with a reviewable relevant actual run/test required overall.
- **Safeguard / exception:** A wholly unexecuted design, agent prediction or repository existence cannot satisfy the actual-run requirement; a failed run alone is not an automatic verdict.
- **Synthetic probe — unexecuted:** The learner explains a missing-ID response and shows an actual relevant test result with limitations; the reviewer inspects the referenced snapshot.
- **Remaining gate:** Safe execution, run provenance, validation, accessibility and human interpretation.

## H33-16 — FDE FC3 coding-agent work

**Source:** [[fde-independent-human-decision-standards-v1.0|Controlled or working assessment source]].

- **Proposed evidence fields:** `capability_ref=FC3; assistance_disclosure_ref; significant_change_ref; inspection_or_check_ref; review_response_ref.`.
- **Operation and human assessment:** The human considers how relevant assistance was used and how the learner inspected, understood, changed or checked a meaningful suggestion, including acknowledgement of limits and responsibility.
- **Safeguard / exception:** Using an agent is not itself misconduct or a material gap; an unverified agent claim cannot be recorded as an observed result.
- **Synthetic probe — unexecuted:** A learner identifies an agent-produced change, explains how it was checked and identifies an unrun check without claiming it passed.
- **Remaining gate:** Assistance disclosure, source evidence and programme-specific integrity procedure.

## H33-17 — FDE FC4 applied AI

**Source:** [[fde-independent-human-decision-standards-v1.0|Controlled or working assessment source]].

- **Proposed evidence fields:** `capability_ref=FC4; task_or_mock_ref; source_version_ref; supported_claim_ref; no_evidence_response_ref.`.
- **Operation and human assessment:** The human reviews a bounded task or mock, supplied source/version, one supported claim and suitable no-evidence response; a source must actually support the claim, not just have an ID.
- **Safeguard / exception:** A fictional or mock model result is not proof of a real deployed model or system; do not assume a selected vector store or provider.
- **Synthetic probe — unexecuted:** A citation ID exists but its passage does not support the claim: the assessor records that distinction rather than accepting the ID automatically.
- **Remaining gate:** Source access, actual support, model/provider restrictions and calibration.

## H33-18 — FDE FC5 integration and authority

**Source:** [[fde-independent-human-decision-standards-v1.0|Controlled or working assessment source]].

- **Proposed evidence fields:** `capability_ref=FC5; flow_or_mock_contract_ref; read_boundary_ref; role_assumption_ref; failure_ref.`.
- **Operation and human assessment:** The human evaluates proposed/simulated data flow, mock contract, read boundary, role assumptions and a relevant failure, including what actual authentication needs beyond a mock role.
- **Safeguard / exception:** A known ID or simulated role is not real authentication or authority to write; never expose real learner data to make the example realistic.
- **Synthetic probe — unexecuted:** The learner explains a mock read and refuses a prohibited write despite a known ID; the human cites the actual explanation.
- **Remaining gate:** Actual authentication design, fictional-data isolation and fair assessment.

## H33-19 — FDE FC6 evaluation and safety

**Source:** [[fde-independent-human-decision-standards-v1.0|Controlled or working assessment source]].

- **Proposed evidence fields:** `capability_ref=FC6; expected_checks_ref; observed_or_unrun_status_ref; safety_limitation_ref; diagnostic_ref.`.
- **Operation and human assessment:** The human evaluates expected and observed or honestly unrun checks, a source/safety limitation and proportionate failure response, preserving actual evidence status.
- **Safeguard / exception:** Do not represent unrun checks as passed. A failed run is considered in context rather than mechanically converted to pass or fail.
- **Synthetic probe — unexecuted:** A learner labels one check unrun and explains a failed test and safe next step; the human considers both the project and review.
- **Remaining gate:** Test provenance, safe execution, error classification and assessor guidance.

## H33-20 — FDE FC7 value and adoption

**Source:** [[fde-independent-human-decision-standards-v1.0|Controlled or working assessment source]].

- **Proposed evidence fields:** `capability_ref=FC7; fictional_stakeholder_ref; proposed_value_ref; cost_risk_ref; assumption_ref; decision_evidence_needed_ref.`.
- **Operation and human assessment:** The human considers the fictional stakeholder, proposed value, a meaningful cost or risk, assumptions and evidence needed for the next decision.
- **Safeguard / exception:** Invented savings, revenue, price, compliance or a real sale are not verified facts; a hypothetical estimate is acceptable only as such under the actual standard.
- **Synthetic probe — unexecuted:** A learner labels a savings estimate hypothetical and identifies evidence needed before a decision; no verified ROI is fabricated.
- **Remaining gate:** Case context, source support, legal/commercial boundaries and calibration.

## H33-21 — FDE FC8 communication and reflection

**Source:** [[fde-independent-human-decision-standards-v1.0|Controlled or working assessment source]].

- **Proposed evidence fields:** `capability_ref=FC8; submission_route_ref; decision_and_limits_ref; changed_fact_response_ref; next_step_ref.`.
- **Operation and human assessment:** The human considers an intelligible route through the submission, important decisions and limits, engagement with a relevant changed fact and an appropriate next step.
- **Safeguard / exception:** Evaluate reasoning and access rather than style, background or accent; missing required evidence is handled under formal rules and authorised clarification.
- **Synthetic probe — unexecuted:** A learner explains a meaningful design choice, responds to a changed fact and identifies a limitation; evidence is linked to the actual snapshot and recording.
- **Remaining gate:** Accessible evidence, changed-fact handling, clarification and calibration.

## H33-22 — Commit the human decision

**Source:** [[academy-human-assessment-decision-v0.1|Controlled or working assessment source]].

- **Proposed evidence fields:** `decision_ref; assigned_human_ref; standard_version_ref; submission_version_ref; per_area_evidence_refs; rationale_ref; outcome; decision_at; revision.`.
- **Operation and human assessment:** Verify current assignment/independence, exact submitted versions, all applicable areas, required components and FDE actual run/test. Commit attributable human outcome and protected rationale together or via a proven equivalent.
- **Safeguard / exception:** For AG six dimensions and FDE FC1–FC8, both components are considered together, sufficient evidence across all applicable areas and no unresolved material gap after fair consideration. AI scores or averages cannot decide.
- **Synthetic probe — unexecuted:** A valid human decision races assignment revocation or evidence replacement: stale assignment/version cannot silently commit against different evidence.
- **Remaining gate:** Outcome taxonomy, protected rationale, transaction design, correction and reviewer availability.

## H33-23 — Feedback challenge and reassessment

**Source:** [[academy-human-assessment-fairness-v0.1|Controlled or working assessment source]].

- **Proposed evidence fields:** `decision_ref; learner_feedback_ref; strengths_ref; gap_refs conditional; challenge_ref conditional; later_decision_ref conditional.`.
- **Operation and human assessment:** Communicate permitted meaningful reasons and improvement guidance. Record a challenge against the exact earlier decision; refer to an authorised human, preferably a different assessor when feasible, with a disclosed conflict-managed route if unavailable.
- **Safeguard / exception:** Do not expose private faculty notes or unrelated records by default; no guaranteed reversal, fixed fee, attempt limit, deadline or penalty is invented. Suspected misconduct requires specific evidence and learner response.
- **Synthetic probe — unexecuted:** System interruption is not automatically misconduct or learner failure; a challenge about omitted evidence reaches authorised human review.
- **Remaining gate:** Feedback scope, challenge authority, accommodation, timetable, retention and staffing.

## H33-24 — Evaluate verified completion

**Source:** [[academy-human-assessment-completion-v0.1|Controlled or working assessment source]].

- **Proposed evidence fields:** `account_ref; programme_version_ref; learning_practice_refs; human_decision_ref; evaluation_ref; evaluation_state.`.
- **Operation and human assessment:** An authorised programme owner checks actual learning/practice conditions and applicable formal human outcome; keep verification distinct from content progress, FQP qualification and operational role assignment.
- **Safeguard / exception:** AG FDE-bundle eligibility uses verified full AG completion even if its certificate is pending. Missing or conflicting completion evidence remains pending and never becomes a pass from an AI summary.
- **Synthetic probe — unexecuted:** Required AG learning and human assessment are complete but certificate is pending: an otherwise eligible learner is not blocked solely by issuance.
- **Remaining gate:** Completion-condition mapping, evaluator authority, correction and event consistency.

## H33-25 — Issue and deliver credential

**Source:** [[academy-human-assessment-credential-v0.1|Controlled or working assessment source]].

- **Proposed evidence fields:** `completion_ref; issuance_identity; credential_ref; issue_state; delivery_attempt_ref conditional; verification_scope conditional.`.
- **Operation and human assessment:** An authorised human-controlled issuance verifies current completion and issues an attributable credential; delivery, learner access and verification are separately recorded and independently authorised.
- **Safeguard / exception:** A retry cannot duplicate the same authorised issue; delivery failure does not undo issue. A B2B learner may retain an earned certificate independently after sponsorship, without restoring organisation records or bypassing identity proof.
- **Synthetic probe — unexecuted:** Issued credential and failed delivery remain separate; a verifier cannot fetch project or private review evidence from a certificate reference.
- **Remaining gate:** Issuance/reissue identity, delivery, identity recovery, verification fields, revocation and privacy.

## Scope and release boundary

The AG dimensions and FDE FC1–FC8 above preserve their controlled wording and are not numeric or automatic rubrics. Programme-specific FQP standards, formal outcome vocabulary, appeals, assistance, role assignment, operational policies, qualified staffing, privacy/legal review, provider selection and safe execution remain open. D-603/604/605 and other controlled rules are unchanged. The 34 provisional Tech PMO items remain in progress; completed Tech PMO and explicit Founder approval precede development in a separate chat, with frontend/onboarding and release separately decided.
