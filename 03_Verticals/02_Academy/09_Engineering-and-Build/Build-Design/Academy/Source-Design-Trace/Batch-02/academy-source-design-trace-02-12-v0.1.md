---
title: "Academy Source-to-Design Trace T02-12 — FQP supervised real-learner demonstration"
version: "0.1"
status: draft
---

# T02-12 — FQP supervised real-learner demonstration

**Controlled source:** [[academy-level4-assessment-persona-safety-bulk-batch-v1.0|Approved L4 supervised-demo relationship]]. **Existing design evidence:** [[academy-human-assessment-completion-v0.1|Qualification and assignment handoff]]. Scoped working trace; approved source rules and later decisions prevail. Not an implemented endpoint, new entitlement or a completed detailed-design approval.

## Interface and owning responsibility
`StartSupervisedDemonstration` resolves the candidate path, precise learner case, supervisor, purpose and required safeguards before opening a bounded demonstration; an eligible fictional task is separately classified from a real-learner case.

## Permission and data boundary
Candidate, supervisor, case access, relevant approvals and required safeguards are independently authorised; FQP qualification or trainee status alone gives no general access to learner records or human decision authority.

## Failure and recovery design
If required supervisor or safeguard is unavailable or withdrawn, defer or stop the protected demonstration and keep its status pending; do not invent an alternate supervisor or use an unapproved real case.

## Verification example — unexecuted
Candidate is qualified for a pathway but no authorised supervisor is available: no protected real-learner evidence is disclosed or demonstration started.

## Remaining dependencies
Supervision model, learner approval/basis, reassignment and in-flight revocation mechanics remain open.

The named logical operations and data are proposed interface requirements, not an approved physical schema or technology. Product tests, legal compliance, development and release are not claimed.
