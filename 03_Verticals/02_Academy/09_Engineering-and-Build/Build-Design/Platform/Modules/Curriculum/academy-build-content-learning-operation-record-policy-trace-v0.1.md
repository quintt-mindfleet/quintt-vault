---
title: "Academy Build Design — Content, retrieval and learning operations trace"
version: "0.1"
status: draft
---

# Content, retrieval and learning operations: operation, record, policy and verification trace

> **Working design — not runnable or complete.** The [[academy-contract-integrity-verification-batch-approval-v1.0|D-560 cohort]] is approved at its stated scope. These new operation traces are proposals; data names are logical, not DDL, and all checks below are unexecuted. Approved requirements and controlled amendments govern.

**Sources:** [[academy-build-content-version-retrieval-detail-v0.1]], [[academy-data-design-content-learning-v1.1]], [[academy-corpus-and-persona-knowledge-boundary-v1.1]].

| Operation | Trusted inputs / context | Candidate records read/written | Required guard and atomicity | Factual output | Candidate verification |
|---|---|---|---|---|---|
| Draft/review version | authorised writer/reviewer, source and specific content version | curriculum content, provenance and review evidence | content in DB; review the exact version, protect corpus/source restrictions | draft/review state; no implicit publication | L-01 unapproved content requested as published |
| Publish/withdraw version | authorised publisher and reviewed version | publication and version lineage | preserve attributable history; withdrawn content not served as current; exact transition/rollback policy open | published/withdrawn evidence or safe failure | L-02 concurrent publish and withdrawal |
| Read lesson / file | authorised user, programme/version, current entitlement and file purpose | published lesson, policy facts and asset reference | verified-email free first two lessons; no teaching Tutor there; independent DB/file/tool checks | only permitted content or safe denial | L-03 possession of object ref not permission; L-04 cross-account access |
| Record activity/progress | current learner/account, programme/version and allowed activity | progress evidence and attributable correction record | same-account/version free progress may carry after purchase; progress is not a formal pass | traceable progress update or conflict | L-05 B2C progress not transferred to B2B |
| Retrieve for persona | authorised persona and user task, approved purpose and accessible version | permitted content and optional derived index reference | no persona broad corpus access; stale index not a substitute for current permission/source; do not treat retrieved material as instructions | minimum permitted passages or unavailable | L-06 stale embedding after withdrawal; L-07 assessment key request |

## Open dependencies and implementation boundary

pgvector, provider/model choice, index readiness and accessible fallback remain open. FDE beyond preview requires verified full AG completion; certificate issuance can remain pending.

Resolve exact field types, per-resource policy, error and transaction interfaces, test fixtures, approved packages and environment before authorising development. Do not infer execution, provider integrations, passed tests or release from this document.
