---
title: "Academy Source-to-Design Trace T02-04 — Coordinator delegation and report export"
version: "0.1"
status: draft
---

# T02-04 — Coordinator delegation and report export

**Controlled source:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §4.3–4.4]]. **Existing design evidence:** [[academy-enforcement-delegation-v0.1|Delegation enforcement]]. Scoped working trace; approved source rules and later decisions prevail. Not an implemented endpoint, new entitlement or a completed detailed-design approval.

## Interface and owning responsibility
`ExportSponsoredReport` resolves the caller’s current organisation/cohort delegation, report purpose, approved fields and sponsored-programme scope; record export request, policy decision and resulting approved dataset reference.

## Permission and data boundary
Coordinator access is limited to explicit delegated cohort/report scope. An organisation cannot export B2C records or another organisation’s learner data, raw answers or private tutor conversations by funding a seat.

## Failure and recovery design
Unknown report policy or revoked delegation blocks export. Filter sensitive counts and identifiers as well as row content; failure returns no partial unauthorised file.

## Verification example — unexecuted
Coordinator delegated only cohort A requests cohort B or B2C data: neither records nor protected existence details are included.

## Remaining dependencies
Report schema, export delivery, retention and qualified contract/privacy review remain open.

The named logical operations and data are proposed interface requirements, not an approved physical schema or technology. Product tests, legal compliance, development and release are not claimed.
