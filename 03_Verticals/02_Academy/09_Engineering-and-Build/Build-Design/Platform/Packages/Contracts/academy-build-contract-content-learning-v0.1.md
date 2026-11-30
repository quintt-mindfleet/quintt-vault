---
title: "Academy Contract Pack — 06 — Curriculum, learning and authorised retrieval contract pack"
version: "0.1"
status: draft
---

# 06 — Curriculum, learning and authorised retrieval contract pack

> **Working contract pack, not a final protocol or permission to build.** Applies [[academy-operation-record-policy-evidence-batch-approval-v1.0|D-561]] at its stated scope. Fields are logical references, not a selected schema; candidate checks are unexecuted. Approved source requirements and later controlled decisions govern.

**Source anchors:** [[academy-build-content-learning-operation-record-policy-trace-v0.1]], [[academy-corpus-and-persona-knowledge-boundary-v1.1]], [[academy-user-experience-and-journeys-v0.5]].

| Candidate operation | Request facts (untrusted until checked) | Trusted facts and owner checks | Proposed factual result | Guard / atomicity |
|---|---|---|---|---|
| Publish reviewed lesson | programme, lesson version and review evidence references | authorised publisher, approved source/version and applicable publication policy | published version reference and attributable publication evidence | lesson content is authoritative in DB; review exact version; version-transition/rollback details open |
| Read lesson or asset | account, programme, lesson/version and desired access purpose | current account, applicable verification, entitlement, allowed source/version and independent object permission | only permitted content or safe denial/unavailable | first two AG/FDE lessons require verified email, text/prepared audio and no teaching Tutor; FDE beyond preview requires verified full AG completion |
| Record activity | authorised learner, programme/version and activity evidence | current learning context and accepted activity event | account/version-scoped progress event or conflict | carry eligible free progress only within same account/version; progress is not a formal pass |
| Retrieve for persona | persona, learner task, authorised source/version and purpose | human and persona identity, independent tool permission, current content classification and entitlement | minimum authorised passages or unavailable | embeddings if selected never grant permission; stale/withdrawn content cannot bypass current source policy |

## Cross-boundary and verification notes

No blanket general vault access, cross-account progress transfer, protected assessment disclosure or conversation sharing follows. Candidate cases: stale index, unverified learner, direct asset access and revoked entitlement. pgvector, index fallback and embedding/provider choices remain open.

The contract is transport-neutral; authentication context is constructed server-side and each downstream data, file, tool and action boundary is separately enforced. Local transactions cannot guarantee external effects. Trace correlation does not provide idempotency. No package, physical schema, provider, developer sequence, test result or release is selected here.
