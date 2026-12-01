---
title: "Academy Logical Record and Operation Contract — Submission, review and credential facts"
version: "0.1"
status: draft
---

# Submission, review and credential facts

**Items:** BD-M08, BD-M09, BD-F01. Source: [[academy-logical-record-assessment-support-v0.1]], related controlled authorities and later amendments. These are candidate logical data/operation requirements, not physical schema, wire protocol, access grants or development authority. Retention, nullability, field types and exact representations remain open.

## Record families and invariants

| Fact | Minimum logical information | Owner / rule |
|---|---|---|
| Submission/version | learner, assessment/programme/version, exact evidence references, receipt and status | Assessment; an upload alone is not a final submission. |
| Human review assignment | reviewer, assessment scope, eligibility/independence evidence and active/revoked status | Assessment; FQP access, qualification and assignment are distinct. |
| Outcome | human reviewer, evidence versions, standard, decision, rationale/evidence reference and time | Assessment; AI feedback is not formal determination. |
| Completion fact | programme, learner, formal requirement evidence and evaluation result | Relevant owner verifies facts; completion is distinct from certificate issuance. |
| Credential | completion/qualification reference, credential identifier, issue/status and verification reference | Qualifications; verification must not disclose protected evidence. |

## Operations and recovery

**Submit and review.** Independently authorise and secure each file; bind an accepted submission to immutable evidence version references and record receipt. A permissible resubmission is separately versioned; rules remain open. The assigned independent human records decision against actual submitted evidence and current assignment. FDE FC1–FC8 requires consideration of project ZIP and recorded Professional Review together and evidence of an actual relevant run/test; no automatic average or mandatory live demo. Missing required evidence or unavailable reviewer means pending/review, not invented pass.

**Recognise.** Qualifications consumes attributable completion and assessment facts, handles duplicate requests without duplicate credential issuance and treats pending issuance separately from verified AG completion used for FDE eligibility. Certificate retainability after sponsorship ends does not restore organisational data access; secure independent identity/retrieval design remains open. Unexecuted: evidence version race, unauthorised reviewer, absent run evidence, issuance retry and verification without private disclosure. Open: formats, appeal, retention, credential correction and capacity.
