---
title: "Academy Source-to-Design Trace T02-13 — Free progress carries to paid access"
version: "0.1"
status: draft
---

# T02-13 — Free progress carries to paid access

**Controlled source:** [[academy-learning-experience-architecture-v1.2|Learning experience v1.2 §12 first-release boundary]]. **Existing design evidence:** [[academy-record-contract-content-progress-v0.1|Content and progress record contract]]. Scoped working trace; approved source rules and later decisions prevail. Not an implemented endpoint, new entitlement or a completed detailed-design approval.

## Interface and owning responsibility
`ResolveProgress` links free-preview progress to the same learner account and programme version; after independently verified purchase and entitlement, the same eligible progress remains visible without a new learner history.

## Permission and data boundary
Account isolation, programme-version and current access checks remain in force; separate B2C/B2B or other-organisation accounts are not merged merely because the person is the same.

## Failure and recovery design
A delayed payment or unknown save result stays pending/reconciles; do not duplicate completion or fabricate saved progress. Version transition uses separately approved rules.

## Verification example — unexecuted
Learner completes preview on account A then purchases on A for the same programme/version: preserve actual saved preview progress; a separate sponsored account B does not inherit it.

## Remaining dependencies
What constitutes lesson completion, version migration, save conflict and storage implementation remain open.

The named logical operations and data are proposed interface requirements, not an approved physical schema or technology. Product tests, legal compliance, development and release are not claimed.
