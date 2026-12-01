---
title: "Academy Source-to-Design Trace T02-14 — Authorised progress correction"
version: "0.1"
status: draft
---

# T02-14 — Authorised progress correction

**Controlled source:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §4.2 and §5 item 6]]. **Existing design evidence:** [[academy-build-learning-progress-experience-v0.1|Learning progress design]]. Scoped working trace; approved source rules and later decisions prevail. Not an implemented endpoint, new entitlement or a completed detailed-design approval.

## Interface and owning responsibility
`RequestProgressCorrection` records exact learner/programme/version, prior fact, proposed correction and supporting evidence; a specifically authorised Quintuple actor records reason and an attributable correction linked to the prior fact.

## Permission and data boundary
Learners and organisations cannot directly change completion by default. Access to evidence and authority to correct are independently scoped; an AI observation or support ticket is not a correction grant.

## Failure and recovery design
Unverified evidence or unavailable authority leaves the correction pending. Corrections affecting previous credit/assessment outcomes trigger review rather than silently rewriting historical decisions.

## Verification example — unexecuted
Organisation Admin claims an extra completed lesson and submits a direct correction: no change without specifically authorised Quintuple review and evidence.

## Remaining dependencies
Correction authority matrix, cutoff and retroactive credit impact, audit and retention require decisions.

The named logical operations and data are proposed interface requirements, not an approved physical schema or technology. Product tests, legal compliance, development and release are not claimed.
