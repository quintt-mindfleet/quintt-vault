---
title: "Academy PostgreSQL Physical Design Proposal — Assessment, completion and credentials"
version: "0.1"
status: draft
---

# Assessment, completion and credentials

**Working design proposal, not approved SQL or authority to build.** Derived from [[academy-record-contract-assessment-v0.1]] and its controlled sources. Names and groupings are illustrative candidates, not approved schema or independent services.

## Candidate entities and constraints

| Candidate entity | Key facts (types and nullability open) | Required semantic invariant |
|---|---|---|
| `submission` / `submission_version` | learner, assessment and exact programme/version; evidence refs; receipt | File upload success is not final submission; preserve review-bound version. |
| `review_assignment` | assessment, human reviewer, eligibility/independence, status | Qualification, faculty/assessor role and assignment are separate. |
| `review_outcome` | assignment, evidence versions, standard, human decision, rationale and time | FDE FC1–FC8 requires project ZIP plus recorded Professional Review together and an actual relevant run/test. |
| `completion_evaluation` | learner/programme/version, required formal facts and result | Factual completion is separate from credential issuance. |
| `credential` | completion/qualification ref, credential identifier, issue and status evidence | Duplicate issue requests must not create duplicate credentials; verification minimises disclosure. |

## Transactions and enforcement

**Submission/review:** authorise and validate each upload independently, then finalise a specific evidence version and receipt. An orphan upload is not an assessment; resubmission and scanning rules remain open. Review is accepted only from currently authorised independent human against its assigned versions and applicable standard. A missing human, run/test or required evidence must not yield a fabricated pass. Retain corrections as attributable events under approved appeal/correction policy.

**Qualification:** verify the actual programme and formal outcomes; certificate pending after full AG completion alone cannot block otherwise eligible FDE. Qualification from FQP does not automatically confer operational role assignment. Independently retainable certificates must not give former sponsored learners access to organisation data; certificate identity/retrieval remains open. Unexecuted: version changes during review, missing run/test, FQP without assignment, duplicate issue, private evidence through verification.
