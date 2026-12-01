---
title: "Academy Source-to-Design Trace T02-19 — Learner copy of submitted assessment"
version: "0.1"
status: draft
---

# T02-19 — Learner copy of submitted assessment

**Controlled source:** [[academy-assessment-and-certification-architecture-v1.2|Assessment architecture §8 learner evidence copy]]. **Existing design evidence:** [[academy-human-assessment-fairness-v0.1|Fairness and evidence copy]]. Scoped working trace; approved source rules and later decisions prevail. Not an implemented endpoint, new entitlement or a completed detailed-design approval.

## Interface and owning responsibility
`RequestOwnSubmissionCopy` binds a proven learner to their exact submitted work, requested version and purpose; authorised handling checks third-party rights and prepares only the permissible copy through a protected delivery path.

## Permission and data boundary
A learner may obtain their own submitted assessment work through an authorised process, subject to privacy/security/third-party rights; this does not automatically release protected answer keys, private assessor notes or another person’s data.

## Failure and recovery design
If identity, redaction, applicable rights or correct evidence version are uncertain, hold for authorised human handling rather than disclose a broad assessment package or assert denial is final.

## Verification example — unexecuted
A submission contains a third party’s confidential data and an assessor’s private note: the ordinary copy must not automatically expose either.

## Remaining dependencies
Identity verification, format, third-party review, delivery, retention and lawful basis remain open.

The named logical operations and data are proposed interface requirements, not an approved physical schema or technology. Product tests, legal compliance, development and release are not claimed.
