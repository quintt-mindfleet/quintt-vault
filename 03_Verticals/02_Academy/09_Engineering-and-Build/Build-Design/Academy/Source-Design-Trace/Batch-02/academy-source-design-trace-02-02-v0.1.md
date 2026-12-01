---
title: "Academy Source-to-Design Trace T02-02 — Operations administration and auditor read scope"
version: "0.1"
status: draft
---

# T02-02 — Operations administration and auditor read scope

**Controlled source:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §4.1–4.2]]. **Existing design evidence:** [[academy-enforcement-support-audit-v0.1|Support and audit design]]. Scoped working trace; approved source rules and later decisions prevail. Not an implemented endpoint, new entitlement or a completed detailed-design approval.

## Interface and owning responsibility
`AssignOperationsAdmin` checks the Founder or a Super Admin within approved delegation, records the assignment and reason, and links applicable policy/version. `ReadAuditEvidence` fetches only purpose-scoped audit records with an access event.

## Permission and data boundary
An Auditor is read-only on approved governance/reporting surfaces; audit visibility does not grant access to private content. No ordinary role modifies or deletes audit history.

## Failure and recovery design
A missing delegation, failed audit access record or ordinary attempt to change audit history fails closed. Retention and lawful deletion are separate controlled processes, not ordinary audit editing.

## Verification example — unexecuted
Operations Admin requests a privileged grant outside delegated limits; Auditor attempts to edit an event. Neither operation commits.

## Remaining dependencies
Audit storage, lawful retention/deletion, delegations and operating capacity require qualified review and selection.

The named logical operations and data are proposed interface requirements, not an approved physical schema or technology. Product tests, legal compliance, development and release are not claimed.
