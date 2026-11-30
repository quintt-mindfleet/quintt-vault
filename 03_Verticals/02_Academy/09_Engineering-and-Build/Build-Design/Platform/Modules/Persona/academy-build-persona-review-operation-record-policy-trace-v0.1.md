---
title: "Academy Build Design — Persona orchestration and Founder review operations trace"
version: "0.1"
status: draft
---

# Persona orchestration and Founder review operations: operation, record, policy and verification trace

> **Working design — not runnable or complete.** The [[academy-contract-integrity-verification-batch-approval-v1.0|D-560 cohort]] is approved at its stated scope. These new operation traces are proposals; data names are logical, not DDL, and all checks below are unexecuted. Approved requirements and controlled amendments govern.

**Sources:** [[academy-build-persona-task-policy-review-detail-v0.1]], [[academy-persona-denial-review-lifecycle-v1.0]], [[academy-pre-product-experience-and-quint-oversight-decision-v1.0]].

| Operation | Trusted inputs / context | Candidate records read/written | Required guard and atomicity | Factual output | Candidate verification |
|---|---|---|---|---|---|
| Create scoped task | human request, actual persona, purpose and permitted context | task, actor and authorised references | persona converts intent to proposed work; do not infer missing permissions or log complete private conversations by default | accepted task or needs context | A-01 prompt claims Super Admin permission |
| Dispatch bounded work | task and proposed lead/specialist/tool | recipient identity, current permission and minimum context | each recipient and resource independently authorised; agents do not inherit user/persona privileges | permitted work or actual denial / unavailable | A-02 tool tries unrelated organisation record |
| Record actual persona denial | actual policy denial and minimally needed facts | individual denial event and relevant task reference | remain denied, preserve each event even if related retries grouped, route via Nex to Founder | pending Founder review, not self-approved | A-03 repeated attempts remain separate trace events |
| Founder request-specific decision | authenticated Founder and limited evidence | review decision, current policy and privacy restrictions | decision may not override independent privacy/consent; after approval independently recheck before execution | attributed approve/reject/more-information decision; no automatic action grant | A-04 other Super Admin attempts Founder decision; A-05 revoked consent |
| Return factual result | task status, authorised evidence and recipient context | verified outcome references | distinguish pending/failed/uncertain/confirmed; a timeout after remote action is not success | human-readable, scoped result | A-06 external timeout is not falsely shown done |

## Open dependencies and implementation boundary

Definition of check failure versus actual denial, review queue, agent count, provider and retention remain open. Withdrawn request stops underlying work while preserving required denial review. QUINT is not a human approver.

Resolve exact field types, per-resource policy, error and transaction interfaces, test fixtures, approved packages and environment before authorising development. Do not infer execution, provider integrations, passed tests or release from this document.
