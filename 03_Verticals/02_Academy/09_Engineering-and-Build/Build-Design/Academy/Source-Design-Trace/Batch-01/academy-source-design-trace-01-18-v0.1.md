---
title: "Academy Source-to-Design Trace T01-18 — Approved corpus and protected exclusions"
version: "0.1"
status: draft
---

# T01-18 — Approved corpus and protected exclusions

**Controlled source:** [[academy-corpus-and-persona-knowledge-boundary-v1.2|Corpus v1.2 §1–2 admission and exclusion]]. **Existing design evidence:** [[academy-retrieval-design-admission-v0.1|Source admission]]. This is a scoped clause-to-design working trace, not an exhaustive audit or permission to implement. Later controlled decisions prevail.

## Interface and owning responsibility
`AdmitSourceVersion` requires authorised human approval for exact source/version and purpose, rights/provenance, classification and transformation lineage before creating an eligible representation.

## Permission and data boundary
Unknown approval/classification/access is denied. Ordinary teaching knowledge excludes protected assessment keys, private assessor guidance, internal governance, private chats and unrelated learner/organisation records.

## Failure and recovery design
Vault presence, path, model instruction or a search match cannot approve ingestion; a stale withdrawn source cannot be returned merely because indexed.

## Verification example — unexecuted
A protected answer key is highly ranked for a tutoring question: no title, snippet or content may enter the teaching context.

## Remaining dependencies
Source inventory, admission authority, inherited ADR reconciliation and provider/processing terms remain open.

The operation name is logical, not an approved API endpoint or physical schema. This trace narrows the specified design gap; it does not claim implementation, executed tests, legal compliance or final detailed-design approval.
