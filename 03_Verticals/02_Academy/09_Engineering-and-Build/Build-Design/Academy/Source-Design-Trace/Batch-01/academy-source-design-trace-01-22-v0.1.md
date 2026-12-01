---
title: "Academy Source-to-Design Trace T01-22 — Completion versus certificate issuance"
version: "0.1"
status: draft
---

# T01-22 — Completion versus certificate issuance

**Controlled source:** [[academy-assessment-and-certification-architecture-v1.2|Assessment architecture §9 certificate governance]]. **Existing design evidence:** [[academy-human-assessment-completion-v0.1|Completion handoff]]. This is a scoped clause-to-design working trace, not an exhaustive audit or permission to implement. Later controlled decisions prevail.

## Interface and owning responsibility
`EvaluateCompletion` uses authoritative programme requirements and human assessment fact; `IssueCredential` is a separate authorised act with its own issue and delivery status.

## Permission and data boundary
An AI decision or progress percentage cannot grant a certificate or faculty/assessor role. FDE gate can use verified full AG completion while certificate is pending.

## Failure and recovery design
Missing assessment or contradictory evidence remains pending; delivery failure does not erase completion or prove certificate issuance. Idempotent retry cannot issue duplicates.

## Verification example — unexecuted
Verified full AG completion and pending certificate: Entitlements may apply the FDE gate without claiming the certificate was issued.

## Remaining dependencies
Issuance authority, credential format, correction and verification policy remain open.

The operation name is logical, not an approved API endpoint or physical schema. This trace narrows the specified design gap; it does not claim implementation, executed tests, legal compliance or final detailed-design approval.
