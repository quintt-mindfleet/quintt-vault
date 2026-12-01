---
title: "Academy Source-to-Design Trace T02-20 — Assessment correction and certificate error"
version: "0.1"
status: draft
---

# T02-20 — Assessment correction and certificate error

**Controlled source:** [[academy-assessment-and-certification-architecture-v1.2|Assessment architecture §9 certificate governance]]; [[academy-authorization-architecture-v1.6|Authorization v1.6 §4.5]]. **Existing design evidence:** [[academy-human-assessment-credential-v0.1|Credential lifecycle]]. Scoped working trace; approved source rules and later decisions prevail. Not an implemented endpoint, new entitlement or a completed detailed-design approval.

## Interface and owning responsibility
`ReviewCertifiedOutcomeError` records a specific issue, affected outcome/credential, evidence and an authorised human review. The human may consider a justified correction or revocation under the eventual approved procedure; record reason and appropriate learner notice.

## Permission and data boundary
No model flag, faculty role alone or sponsor request automatically revokes a certificate. Issuance and revocation require the separately authorised Quintuple process; assessor correction retains original evidence.

## Failure and recovery design
Unreviewed concern remains a concern, not a proved breach or revoked credential. If a downstream state is uncertain, preserve prior factual record and route to the human case owner.

## Verification example — unexecuted
An AI flags an inconsistency after issuance: no automatic revocation; an authorised human reviews the actual evidence and records any justified decision.

## Remaining dependencies
Issuing/revoking authorities, grounds, challenge, notice, legal retention and downstream propagation remain open.

The named logical operations and data are proposed interface requirements, not an approved physical schema or technology. Product tests, legal compliance, development and release are not claimed.
