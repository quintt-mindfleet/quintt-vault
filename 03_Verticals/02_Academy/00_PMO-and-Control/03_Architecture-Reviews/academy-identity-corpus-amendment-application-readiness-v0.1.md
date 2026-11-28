---
title: "Academy — Identity and Corpus Amendment Application Readiness"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-inherited-identity-and-corpus-controlled-amendment-proposal-v1.0]]", "[[academy-inherited-technical-provenance-and-resolution-batch-v1.0]]", "[[Academy-Platform-Data-Model-and-RLS-v1.0]]", "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]", "[[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]]", "[[Academy-Platform-ADR-P004-Repo-Topology-v1.0]]", "[[Platform-Architecture-ADR-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/03_Architecture-Reviews/academy-identity-corpus-amendment-application-readiness-v0.1.md"
tags: [academy, architecture, identity, corpus, dependencies, draft]
---

# Academy — Identity and Corpus Amendment Application Readiness

> **Draft dependency and authority check; application is blocked pending unresolved conditions.** D-431 approves [[academy-inherited-identity-and-corpus-controlled-amendment-proposal-v1.0|IC-01 and IC-02 wording]] subject to authority and dependency checks. This record investigates selected dependencies; it does not perform the amendment, approve additional wording, determine all legacy canon, run tests or authorise development.


> **D-435 correction:** [[academy-fresh-build-legacy-applicability-decision-v1.0|Old Academy legacy is void by default for the fresh build]]. This document is retained as historical authoring evidence; any statement below treating legacy-only constraints or amendments as necessary must be read subject to D-435. Approved fresh-baseline requirements remain applicable.

## Founder summary

Your approved direction is recorded. We **have not yet replaced the inherited clauses** because the agreed conditions are not fully met. P002 describes a particular co-authoring route and has contradictory status labels; we have not verified that route was fulfilled or waived. The older documents also repeat related assumptions elsewhere. Replacing only the two visible rows without a controlled dependency plan could leave contradictory instructions in force.

**Recommendation:** retain the approved wording as the intended narrow change, complete the authority check and draft targeted companion changes before application. This takes more authoring work but avoids weakening isolation or accidentally exposing protected assessments. No new provider or database is chosen.

## 1. Authority and source preservation

| Check | Evidence / current result | Action before application |
|---|---|---|
| AR-01 — Founder direction | D-431 records approval of IC-01/02, expressly conditional on authority and dependencies. | Satisfied for the stated proposal only; not a blanket amendment or operational authority. |
| AR-02 — P002 co-authoring and authority | [[Academy-Platform-ADR-P002-Vector-Store-v1.0|P002]] banner says draft and names Mano co-review and Founder approval; frontmatter says locked. [[Platform-Architecture-ADR-v1.0|Platform umbrella]] §4.3 calls for Mano co-authoring and Founder approval for governed sub-ADRs, and §4.5 requires controlled version/changelog. | **Open.** Confirm applicability and fulfilment of the required co-authoring/amendment route with the accountable human; no co-authoring or waiver is evidenced here. Resolve the conflicting historical status indicators, or establish a valid controlling instrument without guessing. |
| AR-03 — Data/RLS decision | [[Academy-Platform-Data-Model-and-RLS-v1.0|Data/RLS]] §1 and G1 record Founder decision; frontmatter version v1.2.1 differs from body v1.0. | **Open.** Identify the operative version and amendment route and whether higher/cross-cutting authorities constrain the change. Preserve the accepted no-bypass and isolation outcomes in the meantime. |
| AR-04 — evidence and versioning | [[Vault-Master-Architecture-v1.2|Vault Master Architecture]] §4 principle 4 and §18 require versioned, audit-trailed changes and preservation of superseded versions; umbrella §4.5 specifies ADR amendment and changelog. | Record the exact target instrument, version and location after route confirmation; archive prior bytes and link historic records. A separate new instrument cannot be presumed to override locked sources without an authorised precedence decision. |

## 2. Dependency inventory — selected source clauses

| ID | Source and clause | Impact / proposed resolution work | State |
|---|---|---|---|
| DEP-01 | Data/RLS §2 tenant and role derivation and §8 G1 scoped JWT decision, targeted by IC-01. | Approved replacement moves mechanism choice to a later approved design while preserving independently validated context and DB enforcement. Specify how existing G1 no-bypass rule is retained; do not infer a service-role exemption. | Target approved conditionally; not applied. |
| DEP-02 | Data/RLS §§3.1, 4.1–4.2 and 6 describe `auth.uid()` mapping, helper functions, tenant predicates and vector row shape. §7 sequences migrations around them. | Prepare clause-by-clause compatibility map, rather than changing physical schema or prescribing a new mechanism. Identify which old constructs remain historical and which need separate explicit amendment. Check pooling, account transitions and failure handling. | Open; not a schema or migration plan. |
| DEP-03 | [[Academy-Platform-ADR-P004-Repo-Topology-v1.0|P004]] “Binding constraint on 3.3.C” describes a controlled, audited Quintuple-only service-role cross-tenant lane designed into the first migration, inaccessible from customer surfaces. Data/RLS §10 G5 adds view-only/no Tutor constraints. | IC-01 grants no bypass and does not alter G5 or P004. Separately reconcile whether the legacy privileged lane and repo/migration assumptions apply to the fresh architecture; preserve its isolation, audit and no-Tutor restrictions while authority is unresolved. No cross-tenant role is granted. | Separate G5/P004 review open; not silently superseded. |
| DEP-04 | P002 Decision / Corpus content, targeted by IC-02, includes the 810-question assessment bank. Historical Data/RLS §§3.2 and 4.2 explicitly exclude `assessment_items` from pgvector. | Approved IC-02 prohibits ordinary Tutor retrieval of protected items and retains the never-pgvector rule unless independently changed. Classify items and purposes before any ingest; no live bank inspection or ingest occurred. | Target approved conditionally; not applied. |
| DEP-05 | P002 Context, Architecture and “Corpus boundary at index-build time” repeat corpus assumptions. Its index-build paragraph allows untagged documents in a legacy curriculum path despite describing absent `agent_scope` as fail-safe, and excludes `internal-exclude`. | This is a separate potential ambiguity, not resolved merely by replacing the Decision row. Review its relationship to [[academy-corpus-and-persona-knowledge-boundary-v1.1|current Corpus Boundary]] and the governing vault rule; prepare exact separate change/authority proposal if needed. Do not treat an absent tag or a path as an automatic grant. | Open; no additional clause has been approved for replacement. |
| DEP-06 | [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0|P003]] D-A1 specifies chunk metadata including `tenant_id` and `agent_scope: tutor`; D-A2, D-B1–B3 and D-C1/C2 set numerical retrieval and evaluation rules. | Trace current-purpose/actor checks alongside historical metadata; any incompatibility or replacement of P003 values requires its own controlled proposal. Retain Phase-1 no-reranker and evaluation gates; no change to metrics or scores is implied. | Open for compatibility; thresholds unchanged and untested. |
| DEP-07 | [[academy-authorization-architecture-v1.2|Authorization]], [[academy-postgresql-enforcement-policy-design-v1.1|Enforcement]] EP-01–08, [[academy-cross-system-service-contracts-v1.1|Service Contracts]] and approved corpus boundary express current logical controls. | Map specific source rows and the candidate IC-T01–06 scenarios to a coherent design before application. Detect any conflicting or incomplete clause and bring exact edits through appropriate controlled approval. These documents are not silently amended. | Open; no implementation/test claim. |

This inventory is deliberately selected: P001 provider/embedding, Data/RLS admin/ledger and G2/G5, the broader A11 source trace and remaining P002 text are not fully reconciled. The prior [[academy-inherited-technical-provenance-and-resolution-batch-v1.0|provenance batch]] remains the approved recommended direction, not proof of source-level application.

## 3. Next controlled work

1. Obtain and document the applicable co-authoring/approval route and resolve source status/version for AR-02 and AR-03; if authority cannot be established, keep application blocked and escalate to Founder. Do not assume an unavailable reviewer has participated or been waived.
2. Prepare an exact companion-clause change matrix for DEP-02, DEP-05 and DEP-07 with original text, proposed text and impact; separately review P004/G5 rather than widening IC-01/02. Present material additional amendments for approval.
3. Only after conditions are met, publish a controlled amendment with explicit narrow precedence and preserved originals. Keep IC-T01–06, P003 evaluation and safety checks unexecuted until separately authorised; record expected/actual and required human review if eventually run.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Mapped selected authority and dependency blockers for the approved conditional identity/corpus proposal. |
| v0.1 | 2026-11-23 | Added D-435 applicability correction; historical content retained for trace. |
