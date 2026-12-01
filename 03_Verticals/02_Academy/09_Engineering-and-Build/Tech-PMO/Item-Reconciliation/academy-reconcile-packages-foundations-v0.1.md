---
title: "Academy — Contracts, shared utilities and foundations Item Reconciliation"
version: "0.1"
status: draft
---

# Contracts, shared utilities and foundations — item reconciliation

This is an evidence-based **gap assessment**, not a completion claim or an exhaustive clause audit. Completion criterion: [[academy-completion-criteria-foundations-v0.1]]. Working-batch approvals do not satisfy every criterion. Existing source-to-design links below are starting evidence; each stated gap must be reconciled against controlled sources and authorised where needed before the respective item is submitted for detailed review.

| Existing item | Current design evidence | Specific outstanding completion work |
|---|---|---|
| BD-P01 Contracts | [[academy-integration-api-contracts-v0.1|Working design]] | Produce versioned payload and error contracts per operation, provenance, schema evolution and consumer policy; validate source trace. |
| BD-P02 Shared utilities | [[academy-integration-database-integrity-v0.1|Working design]] | Define and verify dependency boundaries, shared library responsibilities and no implicit cross-module privilege. |
| BD-F01 Database | [[academy-integration-database-integrity-v0.1|Working design]] | Produce physical schema, transaction and concurrent invariant design, restricted roles and migration/restore plan. |
| BD-F02 Verification | [[academy-integration-verification-v0.1|Working design]] | Trace each applicable clause to test/fixture/environment, authorise execution later and record actual evidence independently. |
| BD-F03 Local tooling | [[academy-integration-local-delivery-v0.1|Working design]] | Verify Intel/macOS compatibility, intended path and isolated synthetic-only setup; document reproducible installation without altering existing DB. |
| BD-F04 Dependencies | [[academy-integration-local-delivery-v0.1|Working design]] | Select and validate runtime, package versions, licence, security, compatibility and lockfile through approved decision process. |
| BD-F05 Files and retrieval | [[academy-integration-files-lifecycle-v0.1|Working design]] | Specify protected uploads/downloads, current policy, source admission, index withdrawal, restore and retention per classification. |

All listed register items remain **in progress**; their links are not approval or proof of verified coverage. Scenario specifications are unexecuted; development and release are not authorised. Current status is governed by [[academy-tech-pmo-authoring-and-delivery-register-v0.1]].
