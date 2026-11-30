---
title: "Academy Data Design — 06 — Curriculum, assets and learning evidence"
version: "0.1"
status: draft
---

# 06 — Curriculum, assets and learning evidence: record and integrity design

> **Working logical design, not DDL or implementation approval.** Builds on [[academy-cross-domain-contract-packs-approval-v1.0|D-562]] and authoritative sources. Record names/fields are candidate concepts; R means required for the stated record or state, C means conditional—not a database nullability decision. No tests have been executed.

**Source inputs:** [[academy-data-design-content-learning-v1.1]], [[academy-build-contract-content-learning-v0.1]], [[academy-corpus-and-persona-knowledge-boundary-v1.1]].

| Candidate record | Minimum logical facts | Scope and integrity |
|---|---|---|
| Curriculum content version | programme_ref R; lesson_ref R; version_ref R; source_ref R; lesson_content R; state R | Authoritative curriculum content stored in database, not code. Review and publication apply to exact version; source permissions remain independent. |
| Review and publication evidence | version_ref R; reviewer_ref C; approval_ref C; publication_ref C; published_at C | Only authorised reviewed version may be published under chosen workflow; preserve lineage. Exact author/reviewer roles and transitions remain open. |
| Object reference / optional index | asset_ref R; permitted storage reference R; content_class R; source_version_ref C; embedding_ref C if selected | Object possession or semantic index hit is not access. File/tool/database checks independently enforce actor, task and scope; stale or withdrawn index must not bypass policy. |
| Learning activity/progress | account_ref R; programme_version_ref R; activity_ref R; evidence_ref C; correction_ref C | Eligible free progress is retained on purchase only in same account/version; activity/progress does not itself establish formal pass or qualification. |

## Transaction, policy and lifecycle

Retrieval must establish user and persona purpose, programme, eligibility and access to the relevant source and asset. First two AG/FDE lessons require verified email, text and prepared audio without teaching Tutor. FDE later study requires verified full AG completion. When a content/index dependency is unavailable do not substitute unauthorised content; fallback policy remains open.

## Candidate checks and decisions

Test stale/withdrawn content, cross-account progress, direct S3 object access without permission, free teaching Tutor and protected assessment key leakage. Unexecuted. Open: pgvector, embedding provider, indexing readiness, transitions, object design and retention.

Apply the [[academy-build-postgres-ownership-enforcement-v0.1|cross-domain PostgreSQL ownership and enforcement draft]] and [[academy-build-policy-resource-boundary-matrix-v0.1|policy matrix]] with locked sources. Specific types, key design, SQL/RLS, physical isolation, deployment and release require separately approved design and verification.
