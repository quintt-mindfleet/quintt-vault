---
title: "Academy Platform Ownership Map — Assessment and qualifications"
version: "0.1"
status: draft
---

# Assessment and qualifications

**Proposed responsibility map**, not a code tree creation instruction. Sources: [[academy-application-operations-assessment-communications-v0.1]]; [[academy-data-lifecycle-assessment-v0.1]]; [[academy-development-readiness-batch-approval-v1.0|D-587]] approves readiness components at working scope only. Approved logical repository structure and controlled decisions prevail.

| Approved location / boundary | Candidate responsibility | Must not infer | Open design or future verification |
|---|---|---|---|
| `modules/assessment` | Eligible submission, protected evidence, assigned independent human review and attributed decision. | AI recommendation or learning progress cannot become a formal pass or human decision. | FDE human considers ZIP and recorded Professional Review with actual relevant run/test; no automatic average or mandatory live demo. |
| `modules/qualifications` | Programme completion, FQP eligibility/qualification and certificate-related facts under applicable rules. | Completion, certificate, qualification and operational role assignment are not interchangeable. | A pending certificate does not negate verified full AG completion; role assignment remains separately authorised. |
| `modules/auth` / protected objects | Check reviewer assignment, purpose and independent file/data permissions. | Do not expose answer keys, reviewer guidance or another learner’s evidence through ordinary teaching or sponsor views. | Review assignment, object policy and evidence retention need final design. |
| `modules/communications` | Notify authorised learner or relevant actor of factual receipt, review/outcome or certificate state. | Do not send raw answers, private notes or promise an unapproved review deadline. | Submission before expiry may be reviewed later under applicable rules; notifications are not decisions. |

## Boundary

Locations are logical placements in the proposed Platform repository, not claims that code, services or folders currently exist. A folder is not a security boundary, separate deployment or standalone repository. Exact internal files, contracts, schema, versions, policies and test cases need approval; no development, test execution or data use is authorised.
