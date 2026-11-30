---
title: "Academy Build Design — Assessment, review and qualification operations trace"
version: "0.1"
status: draft
---

# Assessment, review and qualification operations: operation, record, policy and verification trace

> **Working design — not runnable or complete.** The [[academy-contract-integrity-verification-batch-approval-v1.0|D-560 cohort]] is approved at its stated scope. These new operation traces are proposals; data names are logical, not DDL, and all checks below are unexecuted. Approved requirements and controlled amendments govern.

**Sources:** [[academy-build-human-assessment-qualification-detail-v0.1]], [[academy-data-design-assessment-qualification-v1.1]], [[academy-contract-design-learning-assessment-v1.1]].

| Operation | Trusted inputs / context | Candidate records read/written | Required guard and atomicity | Factual output | Candidate verification |
|---|---|---|---|---|---|
| Check readiness | authorised learner, programme/version and formal requirements | learning and assessment evidence scoped to purpose | practice/progress is not formal pass; absence or ambiguity reported honestly | factual readiness/needs human determination | Q-01 progress alone cannot mark passed |
| Submit evidence | learner, assessment/version, authorised object reference | submission version, protected asset reference and receipt | independent object security and eligible submission; permitted revision has attributable version | submission receipt or safe failure | Q-02 unrelated actor fetches submission via object ref |
| Assign reviewer | authorised assignment actor and appropriately qualified human | assignment, human identity and evidence scope | roles/qualifications and assignment separate; independent human review required | traceable reviewer assignment | Q-03 persona or unassigned reviewer tries formal decision |
| Record human outcome | authorised reviewer and applicable evidence | evidence version, human decision, required run/test where applicable | FDE human considers ZIP and recorded Professional Review together with actual relevant run/test; no automatic average or mandatory live demo | attributed human outcome, not automated model pass | Q-04 missing actual run/test |
| Record completion/certificate | verified outcome and approved programme conditions | formal completion and distinct credential state | certificate may follow completion; eligible FDE gate needs verified AG completion not certificate issuance | separate factual completion and certificate states | Q-05 AG complete, certificate pending |

## Open dependencies and implementation boundary

Review window, evidence retention, version correction rules, human staffing and precise workflow remain open. No automatic legal or review claim is implied.

Resolve exact field types, per-resource policy, error and transaction interfaces, test fixtures, approved packages and environment before authorising development. Do not infer execution, provider integrations, passed tests or release from this document.
