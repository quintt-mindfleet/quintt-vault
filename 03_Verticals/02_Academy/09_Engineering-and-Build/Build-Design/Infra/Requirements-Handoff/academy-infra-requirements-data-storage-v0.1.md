---
title: "Academy Infrastructure Requirements Handoff — PostgreSQL and protected file requirements"
version: "0.1"
status: draft
---

# PostgreSQL and protected file requirements

**Early requirements input for BD-I03.** Sources: [[academy-logical-record-models-batch-v0.1]]; [[academy-data-lifecycle-batch-v0.1]]; [[academy-platform-ownership-batch-approval-v1.0|D-588]] approves Platform maps at working scope only. This is not a detailed infrastructure design or service selection.

| Concern | Build-derived requirement or question | Guardrail / undecided detail |
|---|---|---|
| Database direction | Support the initial single PostgreSQL database with module ownership and independently enforced restrictions. | No managed database product, version, physical schema, migration mechanism or pgvector selection follows. |
| File assets | Provide protected file/object handling suitable for approved material and separately enforce access from database policy. | S3 is the direction for suitable cloud files, not a deployed bucket or permission to store any class of data. |
| Data location and lifecycle | Verify current India learner-data storage and AI-processing target, limited fictional-project exception, classification and applicable rights. | Exact regions, processors, retention, legal hold and transfers require explicit current review; do not infer legal compliance. |
| Open design evidence | Compare durability, encryption, restore, capacity, controlled access, cost and source/asset lineage after requirements are fixed. | No provider or storage topology, test environment, backup policy or retention period is selected. |

**Handoff boundary:** Link a later actual requirement to its source, owner, decision, environment and verification evidence. Complete build design before detailed infrastructure selection. No cloud account/resource, data use, repository, configuration or test is authorised or claimed here. Existing legal duties and independent human assessment remain.
