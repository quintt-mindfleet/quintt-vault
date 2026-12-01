---
title: "Academy Source-to-Design Trace T01-23 — Post-sponsorship earned certificate access"
version: "0.1"
status: draft
---

# T01-23 — Post-sponsorship earned certificate access

**Controlled source:** [[academy-assessment-and-certification-architecture-v1.2|Assessment architecture §9 certificate governance]]; [[academy-authorization-architecture-v1.6|Authorization v1.6 §2.5]]. **Existing design evidence:** [[academy-human-assessment-credential-v0.1|Credential access design]]. This is a scoped clause-to-design working trace, not an exhaustive audit or permission to implement. Later controlled decisions prevail.

## Interface and owning responsibility
Treat the learner’s earned certificate as independently retainable and verifiable after B2B sponsorship ends; verification returns only the separately approved minimum credential facts.

## Permission and data boundary
Independent subject identity verification is required; sponsorship loss does not entitle the former learner or organisation to unrelated private learning, evidence or chats.

## Failure and recovery design
If identity proof or delivery route is unavailable, route to an authorised process without bypassing account recovery or asserting the certificate was lost. Possession of a certificate ID is not account access.

## Verification example — unexecuted
Former sponsored learner requests their own earned certificate through a valid independently authorised route: allow appropriate certificate access without restoring organisation learning records.

## Remaining dependencies
Independent identity/retrieval method, verification fields, privacy basis and retention policy need approval.

The operation name is logical, not an approved API endpoint or physical schema. This trace narrows the specified design gap; it does not claim implementation, executed tests, legal compliance or final detailed-design approval.
