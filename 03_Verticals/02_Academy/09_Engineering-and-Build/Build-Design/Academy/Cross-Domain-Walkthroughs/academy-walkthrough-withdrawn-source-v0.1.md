---
title: "Academy Cross-Domain Walkthrough — Withdrawn content and stale retrieval"
version: "0.1"
status: draft
---

# Withdrawn content and stale retrieval

**Illustrative design walkthrough, not an executed test.** Names, dates and events are synthetic assumptions, not real users or transactions. Sources: [[academy-persona-source-curriculum-v0.1]]; [[academy-persona-source-policy-governance-v0.1]]; [[academy-persona-knowledge-source-batch-approval-v1.0|D-570]] approves source-family drafts at working scope only. Existing controlled decisions prevail.

**Fictional setup:** An approved lesson version is found materially wrong. An authorised human approves a correction and withdraws the old version for future use; an old search index still contains a chunk from it.

| Step | Expected result under existing rules | Evidence / boundary |
|---|---|---|
| Correction | Attribute the human-approved correction, source version and publication or withdrawal decision. | A persona suggestion or learner report does not silently rewrite curriculum. |
| Retrieval | A search match to the withdrawn version is not sufficient permission or proof of currency. | Check current approved source/version and requester/task permissions before use; independently protect assets. |
| Propagation | Assess affected learner versions, scripts, prepared audio and representations. | Exact enrolled-version continuity, notification and invalidation/reindex procedure remain to be decided. |
| Failure | If source version or required permission cannot be verified, do not supply protected material as an approved current source. | Explain unavailability honestly; general model knowledge must not be represented as Academy policy. |

**Design questions:** publication and reindex strategy, fallback, source trace and correction communications remain open; no indexing tool selected. **Affected tasks:** DT-09, DT-10, DT-12.

## Boundary

This selected example does not establish full-scope or atomic-clause coverage, approve open decisions, choose technology or authorise data ingestion, development, test execution or release. Actual test fixtures, expected outcomes, ownership and evidence must be separately completed and approved.
