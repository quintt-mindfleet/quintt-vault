---
title: "Academy Completion Criteria — Data, tests, local tooling and protected files"
version: "0.1"
status: draft
---

# Data, tests, local tooling and protected files

**Register items covered:** BD-F01, BD-F02, BD-F03, BD-F04, BD-F05. These are proposed authoring/design-review completion criteria, not an assertion that the items are complete, approved or implemented. Sources: [[academy-logical-record-models-batch-v0.1]]; [[academy-synthetic-acceptance-batch-v0.1]]; [[academy-data-lifecycle-batch-v0.1]]. [[academy-synthetic-acceptance-batch-approval-v1.0|D-584]] approves synthetic specifications at working scope only.

## Proposed evidence needed for detailed design review

1. Complete logical ownership and safeguards before selecting physical schemas, migrations, roles and database/file/tool access mechanisms; define reviewable corrections and retention with qualified input.
2. Expand the test plan to applicable scope, environments, fixtures, accountable reviewers and evidence; preserve candidate scenarios as unexecuted and independent from design approval.
3. Design a reproducible synthetic-data local profile for the reported Intel Mac, OrbStack and pgAdmin without changing existing services or assuming the user’s path has been verified.
4. Resolve manifest/versions, publication and full-scope retrieval permissions, approved assets, model/embedding choice and lifecycle after necessary policy and source decisions; verify support and cost before selection.

## Current limits / remaining decisions

PostgreSQL is the approved initial database direction; physical schema, pgvector, exact storage, package pins, retention and local setup remain open.

## Counting rule

These criteria are not separate counted PMO items. The [[academy-tech-pmo-authoring-and-delivery-register-v0.1|34-item register]] remains the status source. A working-batch approval does not close a detailed-design item; development and test execution have separate statuses. This draft does not establish a percentage or authorise development.
