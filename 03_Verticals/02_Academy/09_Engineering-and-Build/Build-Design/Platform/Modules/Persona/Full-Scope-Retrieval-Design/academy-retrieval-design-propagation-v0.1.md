---
title: "Academy Full-Scope Retrieval — Change, withdrawal and derived-copy recovery"
version: "0.1"
status: draft
---

# Change, withdrawal and derived-copy recovery

**Working design, not implementation authority.** [[academy-corpus-and-persona-knowledge-boundary-v1.2|Locked corpus v1.2]], [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0|L2 admission and retrieval]], [[academy-authorization-architecture-v1.6|authorisation architecture]] and later controlled amendments prevail. Source families below are candidates for individually approved purposes, not blanket ingestion or new permission. Unknown approval, classification, policy or access fails closed. No provider, embedding model, index, package, deployment or development is selected. Scenarios are unexecuted.

## Sequence and recovery
The source owner commits an authorised change or withdrawal with a monotonic version or equivalent ordering evidence. Record affected source/version, reason category and scope. The independently enforced eligibility check must recognise withdrawal before any affected representation can be returned; asynchronous index removal is cleanup, not the sole access barrier. A source-status or policy lookup failure blocks affected uses rather than treating the stale index as current.

Queue durable, idempotent work to invalidate or retire affected fragments, embeddings, caches and external representations, and record each destination and acknowledgement. A correction is a new governed version and must be reviewed/admitted before use. Retire stale material without silently changing the version assigned to an enrolled learner; continuity and necessary correction policies remain open. Source owner assesses affected scripts, audio, exercises, assessments and users; a persona suggestion is not publication approval.

If propagation or destination deletion is unknown, maintain a restricted unresolved state, retry only safely and escalate to an accountable owner. An already transmitted provider input or user disclosure cannot be undone by deleting an index; assess contractual and incident duties separately. Legal hold and applicable retention may require preservation with access restrictions, not ordinary deletion. Backup expiry, immutable storage and third-party data require an approved schedule and verified contractual capabilities; do not promise immediate physical erasure.

Restore or reindex starts quarantined: reconcile each restored version against current approvals, withdrawals, access policy and holds before activating any result. Duplicate, delayed and out-of-order events require source version checks; a delayed publish must not resurrect a later-withdrawn version. Different organisation access changes do not automatically withdraw the underlying source for all users.

**Unexecuted probes:** withdrawal while indexing is lagging; delete acknowledgement lost; restored backup contains a withdrawn fragment; corrected source approved for one purpose only; legal hold collides with deletion. No stale copy becomes searchable as authority.

**Open:** consistency mechanism and measurable propagation target, deletion acknowledgements, backup schedule, holds and ownership; no recovery objective or legal conclusion is set here.
