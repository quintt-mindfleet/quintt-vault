---
title: "Academy Data Design — 01 — Identity, account and assignment"
version: "0.1"
status: draft
---

# 01 — Identity, account and assignment: record and integrity design

> **Working logical design, not DDL or implementation approval.** Builds on [[academy-cross-domain-contract-packs-approval-v1.0|D-562]] and authoritative sources. Record names/fields are candidate concepts; R means required for the stated record or state, C means conditional—not a database nullability decision. No tests have been executed.

**Source inputs:** [[academy-data-design-identity-organisation-v1.1]], [[academy-build-contract-identity-role-context-v0.1]], [[academy-role-template-reporting-and-persona-recommendation-decision-v1.0]].

| Candidate record | Minimum logical facts | Scope and integrity |
|---|---|---|
| Actor | actor_ref R; kind R; lifecycle R; source_ref C | Distinguish human, persona and service; model is not an actor credential. Identity alone grants no account or resource access. |
| Account and actor link | account_ref R; kind R; actor_ref R; organisation_ref C; lifecycle R | Sponsored account requires organisation; personal/direct account does not reference one. No global person link transfers history across accounts. |
| Address association / proof | account_ref R; address_ref R; verification status R; active flag R; proof_ref C; expiry C | At most two associated addresses and one active; active must be verified/eligible. Verify A before adding/sending B proof; global uniqueness and safe concurrency per existing source. Never store plaintext verification code in trace. |
| Role template / assignment | template_version_ref R; actor_ref R; account_scope C; organisation_scope C; granted_by R; effective_at R; ended_at C | Existing approved role plus scoped authorised assignment activates standard policies; verified relationship, purpose and restrictions still apply. Reporting does not transfer private communications or complete permissions. |

## Transaction, policy and lifecycle

Safely establish server-trusted context before policy evaluation. Guard simultaneous address claims and the two-address limit within an appropriate transaction. Re-evaluate after assignment/relationship changes, with independently enforced database, file and tool checks; do not rely on supplied session variables or assume connection pool reset. Persona recommendation is not assignment; an authorised human confirms. Proposed evidence: minimum assignment actor, scope, version and outcome, with separately authorised correction and lawful disposal.

## Candidate checks and decisions

Test spoofed account/role; two parallel address associations; owner/manager private communication access by reportee; persona-only role assignment; stale pooled context. Unexecuted. Open: pending-address reservation and canonicalisation, template change rollout, session invalidation, retention and physical enforcement.

Apply the [[academy-build-postgres-ownership-enforcement-v0.1|cross-domain PostgreSQL ownership and enforcement draft]] and [[academy-build-policy-resource-boundary-matrix-v0.1|policy matrix]] with locked sources. Specific types, key design, SQL/RLS, physical isolation, deployment and release require separately approved design and verification.
