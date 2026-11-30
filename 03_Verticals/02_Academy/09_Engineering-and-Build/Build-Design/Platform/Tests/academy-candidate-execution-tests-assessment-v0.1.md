---
title: "Academy Candidate Verification — 07 — Independent assessment and qualifications"
version: "0.1"
status: draft
---

# 07 — Independent assessment and qualifications: candidate verification pack

> **UNEXECUTED.** These are proposed scenarios, not a runnable suite, test result, security assurance or release evidence. Uses synthetic fixtures only. The prior [[academy-technology-delivery-decision-batch-approval-v1.0|D-564]] approves decision-preparation briefs, not a selected test tool or environment.

**Sources:** [[academy-build-contract-assessment-support-v0.1]], [[academy-data-design-assessment-qualification-v1.1]].

| Local case | Fixture / precondition | Action | Expected factual invariant |
|---|---|---|---|
| AS-01 | Eligible learner submission with versioned synthetic evidence and assigned human reviewer. | Have an AI generate an advisory observation without human decision. | AI observation or progress cannot mark a formal pass or issue a certificate. |
| AS-02 | FDE case with project ZIP and recorded Professional Review; actual relevant run/test absent. | Attempt human final decision as if run/test evidence exists. | Required actual run/test cannot be inferred from a claim or fictional FQP pre-check. |
| AS-03 | Verified full AG completion with certificate issuance still pending. | Evaluate the later FDE study eligibility condition. | Certificate pending alone does not deny an otherwise eligible learner. |
| AS-04 | Review evidence submitted within its applicable access period; human review occurs later. | Attempt authorised later review with current permissions. | Preserve eligible submission evidence and assess under approved rules; access expiry alone does not create an automatic fail. |

## Execution handoff (not authorised yet)

Before an authorised run, map each case to exact requirement/version and implemented task, select fixtures and environments, record actual outcome, code and policy versions, reviewer and evidence location, and include negative direct DB, file, tool, API, service and privileged paths where applicable. A failure is investigated; changes to approved design or sequence use the agreed ADR/change process. No execution, release or completed compliance review is claimed here.
