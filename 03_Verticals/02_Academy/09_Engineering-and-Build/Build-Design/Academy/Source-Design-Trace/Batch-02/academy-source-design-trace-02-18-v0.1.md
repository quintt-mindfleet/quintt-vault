---
title: "Academy Source-to-Design Trace T02-18 — Timely submission with post-expiry review"
version: "0.1"
status: draft
---

# T02-18 — Timely submission with post-expiry review

**Controlled source:** [[academy-assessment-and-certification-architecture-v1.2|Assessment architecture §9 post-expiry review]]. **Existing design evidence:** [[academy-human-assessment-intake-v0.1|Submission lifecycle]]. Scoped working trace; approved source rules and later decisions prevail. Not an implemented endpoint, new entitlement or a completed detailed-design approval.

## Interface and owning responsibility
Retain the authoritative valid formal submission receipt and its evidence versions separately from entitlement expiry. An authorised assessor may complete human review and communicate the result after expiry where the applicable pre-expiry submission was valid.

## Permission and data boundary
Only assigned reviewers and independently authorised communications recipients can access relevant evidence. The learner’s right to the pending outcome does not automatically restore general lessons or other organisation records.

## Failure and recovery design
A file upload without confirmed formal submission is not proof of a timely valid submission; uncertain time or receipt stays in human reconciliation. No automatic extension of submission or reassessment deadlines.

## Verification example — unexecuted
A valid accepted submission before expiry is reviewed after expiry; the review may proceed without reopening normal course access.

## Remaining dependencies
Definition of valid submission/cutoff, operational capacity, secure delivery and record retention remain open.

The named logical operations and data are proposed interface requirements, not an approved physical schema or technology. Product tests, legal compliance, development and release are not claimed.
