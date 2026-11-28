---
title: "Academy — A11 Identity and Corpus Companion Clause Proposal"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-inherited-identity-and-corpus-controlled-amendment-proposal-v1.0]]", "[[academy-identity-corpus-amendment-application-readiness-v0.1]]", "[[Academy-Platform-Data-Model-and-RLS-v1.0]]", "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]", "[[academy-postgresql-enforcement-policy-design-v1.1]]", "[[academy-cross-system-service-contracts-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-a11-identity-corpus-companion-clause-proposal-v0.1.md"
tags: [academy, a11, identity, corpus, amendment, draft]
---

# Academy — A11 Identity and Corpus Companion Clause Proposal

> **Draft companion proposals, not applied or approved.** D-431 conditionally approves IC-01/02 in [[academy-inherited-identity-and-corpus-controlled-amendment-proposal-v1.0|the primary proposal]], not these additional changes. These candidates address selected dependencies identified in [[academy-identity-corpus-amendment-application-readiness-v0.1|application readiness]]; authority, co-authoring and other dependency conditions remain open. No legacy source is modified, technology selected or test executed.


> **D-435 correction:** [[academy-fresh-build-legacy-applicability-decision-v1.0|Old Academy legacy is void by default for the fresh build]]. This document is retained as historical authoring evidence; any statement below treating legacy-only constraints or amendments as necessary must be read subject to D-435. Approved fresh-baseline requirements remain applicable.

## 1. Why additional clauses matter

The same old identity and corpus assumptions appear beyond the two approved target clauses. Changing only the target text could leave an apparently mandatory old helper function, or an exception allowing an untagged document into an index. The following narrow companion edits are proposed to keep safeguards intact and avoid inconsistent instructions. They are **not** an exhaustive rewrite of legacy documents: other mentions, including Data/RLS §3/§6/§7, P002 architecture and provider choices, and P003, still need a clause-specific disposition before application.

## 2. Proposed exact replacements

### CC-01 — legacy identity helper mechanism

**Source:** [[Academy-Platform-Data-Model-and-RLS-v1.0|Data/RLS]] §4.1 heading: “Helper functions (STABLE, non-volatile; no external calls; no JWT parse beyond auth.uid)” and the following helper names `current_user_id()`, `my_tenants()`, `my_role(tenant_id)`, `is_admin(tenant_id)`, `is_trainer(tenant_id)`, `is_student(tenant_id)`, `current_student_id(tenant_id)` and `is_assessor(tenant_id)`.

**Proposed replacement for the heading and helper list:**

> The eventual authorised identity/context mechanism must give database policies independently verified, current actor and account/organisation context, and the facts needed to evaluate the requested operation, without trusting unverified client claims. The exact helper names, identity provider and token/context mechanism remain to be designed and separately authorised. A claimed role or capability is not enough to authorise a particular operation: apply assignment, scope, purpose and other required conditions independently. The implementation must not leak context across pooled, queued or subsequent requests, and must fail closed if required context cannot be established.

**Retain / impact:** IC-01's database enforcement and no retrieval-bypass controls; Data/RLS §4.2 ASSESSOR's assignment-scoped human access and current [[academy-postgresql-enforcement-policy-design-v1.1|Enforcement]] EP-01–05. The specific old helper API, physical design and JWT-specific restriction are not silently adopted as the new mechanism. Exact semantics, pooled connections and any function security require later design and review. This does not settle tenant-wide admin, ledger, G2 or G5.

### CC-02 — legacy vector policy class

**Source:** Data/RLS §4.2 VECTOR: “SELECT scoped by tenant_id (RLS on vector queries, P-002) AND agent_scope='tutor' (physical at index-build). Tutor read path = G1.”

**Proposed replacement for that class description:**

> Retrieval must enforce the approved content classification at admission and independently check current actor, account/organisation, purpose, programme and entitlement at use. For applicable protected data in PostgreSQL, database-enforced policy applies to retrieval as well as other reads; other stores and service boundaries require independent effective controls. Restrict to permitted content and prevent protected assessment disclosure; a tag or metadata alone is not an access grant. Missing, conflicting or unavailable required context or enforcement blocks affected retrieval. The physical mechanism and vector store remain open; do not permit a privileged bypass to replace these checks.

**Retain / impact:** Preserve Data/RLS §4.2 APPARATUS and never-pgvector rule, IC-02 and approved [[academy-ai-teaching-knowledge-detailed-specification-v1.4|TK-03]], [[academy-postgresql-enforcement-policy-design-v1.1|EP-04/05]] and [[academy-cross-system-service-contracts-v1.1|SC-01/02]]; P003 metadata and values are not changed. No query-time control substitutes for an unapproved ingestion exception. Index-building checks and point-of-use checks serve different purposes; both are required where applicable.

### CC-03 — P002 index-build admission exception

**Source:** [[Academy-Platform-ADR-P002-Vector-Store-v1.0|P002]] “Corpus boundary at index-build time (enforcement)” says a document can be indexed where `agent_scope: tutor` is explicit **OR** it is in a named historical curriculum path and `agent_scope` is absent, and states explicit `internal-exclude` is physically excluded. Its prohibited-path list includes the Academy parent while the exception names an Academy subpath; the source does not clearly resolve that overlap.

**Proposed replacement for the admission bullets and path-exception wording:**

> Admit material to a Tutor retrieval corpus only where its source, version, classification and intended use have been explicitly approved or otherwise permitted through the applicable content-governance process, and where applicable restrictions and assessment protections are met. A missing `agent_scope` value, historical path, named parent or metadata alone does not establish permission. Exclude `internal-exclude` material from Tutor indexing; prohibit operational vault material and protected assessment items from the Tutor corpus. Resolve unclear classifications before indexing; deny admission while uncertainty remains. Independently enforce the authorised learner, programme, account, purpose and entitlement at retrieval. The allowed catalogue and actual mechanisms require separate design and approval.

**Retain / impact:** The legacy prohibition of restricted operational content and Data/RLS APPARATUS never-pgvector safeguard remain. Review named-framework exceptions individually against current [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus Boundary]] and approved examples; do not automatically expose restricted internal IP or deny an explicitly permitted teaching example merely because its topic is sensitive. P002 status and umbrella co-authoring route remain open. P002's provider/index/reranker references and P003's numerical gates are outside this proposed change.

## 3. Current approved design mapping and checks

| Concern | Existing approved design | Candidate follow-on check — not run |
|---|---|---|
| Trusted identity and context | [[academy-identity-account-access-detailed-specification-v1.7|IA-01, IA-03, IA-15–17]], [[academy-cross-system-service-contracts-v1.1|SC-01/02]], [[academy-postgresql-enforcement-policy-design-v1.1|EP-01–03]] | Reject a forged context and stale pooled identity; independently validate each human, persona/service, account, organisation and action, and demonstrate DB policy cannot be bypassed. |
| Permitted content and assessment | [[academy-ai-teaching-knowledge-detailed-specification-v1.4|TK-03]], [[academy-content-learning-delivery-detailed-specification-v1.2|CD-05]], EP-04/05 and SC-02. | Untagged historical path alone cannot admit content; protected item/key remains unavailable to ordinary Tutor, while a genuinely approved teaching example is handled under its actual lesson permissions. |
| Trace and failure | SC-01/02 and approved persona/trace controls. | Failed required context, admission or trace check blocks the affected protected operation; capture expected/actual results and authorised human review without unnecessary content. |

These scenarios complement IC-T01–06, not supersede them. Their statements are proposed tests, not operational evidence; synthetic fixtures, detailed conditions, human review and separate execution authority remain necessary.

## 4. Scope and decision required

If accepted, the Founder approves only CC-01–03 as wording to be considered for a controlled application, still subject to the same unresolved source-authority, co-authoring, full dependency and preservation conditions as IC-01/02. No approval of this document alone validates any implementation or settles P004/G5, P003 thresholds, model/vendor choices or all remaining legacy clauses. Before application, produce exact proposed companion edits for any remaining conflicts and verify the approved instrument has the required authority; if not, return the specific blocker.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Proposed three selected companion clauses and mapped approved current controls; none applied or tested. |
| v0.1 | 2026-11-23 | Added D-435 applicability correction; historical content retained for trace. |
