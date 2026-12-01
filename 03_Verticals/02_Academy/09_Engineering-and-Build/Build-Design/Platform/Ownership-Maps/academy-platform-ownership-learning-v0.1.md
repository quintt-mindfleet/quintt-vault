---
title: "Academy Platform Ownership Map — Curriculum and learning"
version: "0.1"
status: draft
---

# Curriculum and learning

**Proposed responsibility map**, not a code tree creation instruction. Sources: [[academy-logical-record-content-v0.1]]; [[academy-experience-requirements-learning-progress-v0.1]]; [[academy-development-readiness-batch-approval-v1.0|D-587]] approves readiness components at working scope only. Approved logical repository structure and controlled decisions prevail.

| Approved location / boundary | Candidate responsibility | Must not infer | Open design or future verification |
|---|---|---|---|
| `modules/curriculum` | Authoritative lesson source, version, human review, publication and correction/withdrawal lineage. | Draft or stale index must not appear as current approved curriculum; persona cannot silently rewrite lessons. | Curriculum-in-database direction stands; exact schema and source conversion remain open. |
| `modules/learning` | Learner-scoped activities, ordered progression and source-version-aware progress. | Progress does not itself constitute human assessment, certificate or qualification. | Preview and paid-learning conditions, account separation and version continuity require approved interfaces. |
| `modules/entitlements` | Supply current programme eligibility and independent clock facts for protected learning. | A content link, UI state or model response cannot replace verified entitlement. | Bundled FDE requires verified full AG completion and deliberate eligible start; certificate may be pending. |
| `database` and file boundary | Store governed content records and separately protect approved file assets. | A database permit or search match does not automatically allow direct object or tool access. | Free first-two AG/FDE lessons after email verification use written/prepared audio, no teaching Tutor. |

## Boundary

Locations are logical placements in the proposed Platform repository, not claims that code, services or folders currently exist. A folder is not a security boundary, separate deployment or standalone repository. Exact internal files, contracts, schema, versions, policies and test cases need approval; no development, test execution or data use is authorised.
