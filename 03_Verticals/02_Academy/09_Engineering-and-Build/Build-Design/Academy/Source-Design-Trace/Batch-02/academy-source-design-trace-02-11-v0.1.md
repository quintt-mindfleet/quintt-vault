---
title: "Academy Source-to-Design Trace T02-11 — Experienced FDE FQP entry pre-check"
version: "0.1"
status: draft
---

# T02-11 — Experienced FDE FQP entry pre-check

**Controlled source:** [[academy-level4-communications-message-consolidation-bulk-v1.0|Approved communications CM-F04 experienced entry]]. **Existing design evidence:** [[academy-decision-readiness-assessment-operations-v0.1|Assessment decision preparation]]. Scoped working trace; approved source rules and later decisions prevail. Not an implemented endpoint, new entitlement or a completed detailed-design approval.

## Interface and owning responsibility
`EvaluateExperiencedEntry` binds the FDE FQP application and fictional practical pre-check to a specific candidate, pathway and authorised decision; distinguish this entry evidence from the later FDE learner certificate run/test.

## Permission and data boundary
Candidate and authorised qualification reviewer only; programme enrolment, qualification and role assignment remain separate. FDE learner programme completion or purchase is not a universal prerequisite for this experienced route.

## Failure and recovery design
Unknown eligibility, unavailable reviewer or incomplete practical pre-check remains pending; no FQP access, qualification or assigned role is inferred from an application alone.

## Verification example — unexecuted
An experienced applicant without an FDE learner purchase is assessed against the actual experienced-entry rules rather than rejected solely for not buying FDE.

## Remaining dependencies
Actual entry criteria, evidence, paid offer, reviewer capacity and lawful processing remain open.

The named logical operations and data are proposed interface requirements, not an approved physical schema or technology. Product tests, legal compliance, development and release are not claimed.
