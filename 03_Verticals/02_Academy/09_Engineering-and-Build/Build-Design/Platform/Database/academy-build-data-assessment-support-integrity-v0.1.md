---
title: "Academy Data Design — 08 — Assessment, support and protected evidence"
version: "0.1"
status: draft
---

# 08 — Assessment, support and protected evidence: record and integrity design

> **Working logical design, not DDL or implementation approval.** Builds on [[academy-cross-domain-contract-packs-approval-v1.0|D-562]] and authoritative sources. Record names/fields are candidate concepts; R means required for the stated record or state, C means conditional—not a database nullability decision. No tests have been executed.

**Source inputs:** [[academy-data-design-assessment-qualification-v1.1]], [[academy-build-contract-assessment-support-v0.1]], [[academy-support-governance-trace-safety-detailed-specification-v2.1]].

| Candidate record | Minimum logical facts | Scope and integrity |
|---|---|---|
| Assessment case / submission | case_ref R; account_ref R; programme_version_ref R; submission_version R; evidence_ref R; submitted_at R | Formal submission and practice differ; each evidence version has separately authorised file access. Preserve factual timing; interruption is not an automatic fail. |
| Human review and outcome | case_ref R; review_assignment_ref R; human_reviewer_ref R; evidence_refs R; outcome_ref C | Independent authorised assigned human decides; AI observation is not formal pass. FDE requires human consideration of ZIP and recorded Professional Review with actual relevant run/test. |
| Completion / credential | account_ref R; programme/version R; completion_decision_ref C; certificate_ref C; state R | Completion, qualification, role assignment and certificate issuance are separate. Verified full AG completion can satisfy FDE gate while certificate is pending. |
| Support case / sensitive approval | case_ref R; requesting_account R; purpose R; approval_or_exception_ref C; outcome_ref C | Learner approval is default for sensitive support with existing limited exceptions. Human exception does not grant persona access; no automatic sponsor access to private chats, raw answers or faculty notes. |

## Transaction, policy and lifecycle

Authorise actual reviewer assignment, evidence access and decision at time of use; assessment file/object access is independent of database record access. Preserve traceable correction and applicable certificate retention; do not infer indefinite storage. If the review window is unknown, say so and route to human determination rather than invent a deadline.

## Candidate checks and decisions

Test unassigned reviewer, absent FDE run/test, certificate pending, unauthorised evidence access, human-only support exception and audit modification. Unexecuted. Open: review capacity/deadline, evidence retention, supervision and physical store.

Apply the [[academy-build-postgres-ownership-enforcement-v0.1|cross-domain PostgreSQL ownership and enforcement draft]] and [[academy-build-policy-resource-boundary-matrix-v0.1|policy matrix]] with locked sources. Specific types, key design, SQL/RLS, physical isolation, deployment and release require separately approved design and verification.
