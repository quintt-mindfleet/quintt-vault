---
title: "Academy Source-to-Design Trace T01-01 — Account and tenant isolation"
version: "0.1"
status: draft
---

# T01-01 — Account and tenant isolation

**Controlled source:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §2.2–2.3]]. **Existing design evidence:** [[academy-auth-detail-batch-v0.1|Auth detail]]. This is a scoped clause-to-design working trace, not an exhaustive audit or permission to implement. Later controlled decisions prevail.

## Interface and owning responsibility
`ResolveAccountContext` obtains authenticated account ID, account kind and organisation relationship from Auth/Organisations; return a scoped context reference, never merge histories. Same person in two B2B organisations or B2C has different accounts and emails.

## Permission and data boundary
The receiving API, DB and every downstream source check the actor, account, organisation, resource and purpose independently; a role or client tenant ID is not a grant.

## Failure and recovery design
Unknown or conflicting relationship yields no protected data; no fallback to a personal or other organisation account. Keep safe error wording free of existence clues.

## Verification example — unexecuted
A user with an account in organisation A requests B’s account identifier: no B title, existence or content is disclosed.

## Remaining dependencies
Exact identity provider, tenant representation and direct database enforcement require selection and later verification.

The operation name is logical, not an approved API endpoint or physical schema. This trace narrows the specified design gap; it does not claim implementation, executed tests, legal compliance or final detailed-design approval.
