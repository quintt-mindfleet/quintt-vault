---
title: "Academy — A12 Decision and ADR Registry"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-a12-decision-and-adr-registry-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-pmo-master-index-v0.1]]", "[[academy-pmo-decision-register-v0.1]]", "[[academy-decision-topic-map-v0.1]]", "[[academy-system-and-component-architecture-v1.0]]", "[[academy-a11-to-a12-authoring-handoff-v1.0]]", "[[academy-inherited-technical-decision-review-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/04_Decisions-and-Trace/academy-a12-decision-and-adr-registry-v1.0.md"
tags: [academy, a12, decisions, adr, registry, locked]
---

# Academy — A12 Decision and ADR Registry

> **Founder-approved initial authoring registry (D-433), not a new source amendment.** The Founder requested an authoring-only transition from A11 (D-432). The [[academy-pmo-master-index-v0.1|PMO master index]] is authoritative for its decision rows; the [[academy-pmo-decision-register-v0.1|decision register]] mirrors those rows. This initial A12 view links material architecture decisions, inherited sources, their current known treatment and follow-on work. It is not exhaustive or a replacement for full source review; it does not resolve conflicts by listing them.

## 1. How to use this registry

- Follow each source and later decisions before relying on a summary. An approved review is not automatically an amendment to the source it reviews; conditional proposed wording is not applied wording.
- **Approved logical direction** is distinct from an implementation decision. **Unresolved** means preserve relevant constraints and do not make an incompatible choice until authority and controlled change are resolved. **Draft** means no Founder approval is inferred.
- Record future decisions in the master index and mirror, maintain relevant topic maps, and add source links here. Approved changes to locked authorities require their applicable amendment, version and preservation process.

## 2. Current material Academy architecture decisions

| Registry item | Source / state | Boundary / next authoring action |
|---|---|---|
| A12-01 — Initial whole architecture | [[academy-system-and-component-architecture-v1.0|A11 map]], D-425: approved initial logical architecture with conditions. | 11 systems and 26 logical responsibilities; source/exception trace and inherited reconciliation continue. No 11-service deployment is mandated. |
| A12-02 — Operating and persona foundations | [[academy-operating-architecture-v1.1|Operating Architecture]], [[academy-persona-foundation-architecture-v1.0|Persona Foundation]], D-376. | Academy is first proof; future Masterpod/Nex coordination is not an operating fact. Names and charters are not authority. |
| A12-03 — Identity and access | [[academy-authorization-architecture-v1.2|Authorization]], [[academy-identity-account-access-detailed-specification-v1.7|Identity]], [[academy-postgresql-enforcement-policy-design-v1.1|Enforcement]]. | Separate direct and organisation accounts and attributable humans/personas/services; independently enforce per operation. IC-01 is conditionally approved but not applied to the inherited G1 source. |
| A12-04 — Persona coordination and tools | [[academy-persona-workforce-coordination-detailed-specification-v1.0|Coordination]], [[academy-persona-tool-contract-batch-v1.0|Tool contracts]], D-427 and D-395. | Handoffs require independent checks. Actual denied persona requests route to Founder; a request-specific approval does not bypass execution checks. No live access follows from a charter. |
| A12-05 — Learning, corpus and protected assessment | [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus boundary]], [[academy-ai-teaching-knowledge-detailed-specification-v1.4|Teaching requirements]], [[academy-assessment-faculty-certificate-detailed-specification-v1.8|Assessment]]. | Permitted teaching content only, protected assessment and independent human formal decisions. IC-02 is conditionally approved but not applied to P002; resolve its index admission exception separately. |
| A12-06 — Service and data contracts | [[academy-cross-system-service-contracts-v1.1|Service contracts]], [[academy-logical-data-lifecycle-specification-v1.1|Data lifecycle]], [[academy-postgresql-enforcement-policy-design-v1.1|Enforcement]], D-429. | Approved logical obligations and candidate checks; no implemented APIs, schema or executed tests claimed. |
| A12-07 — Technical and infrastructure direction | [[academy-infrastructure-operations-detailed-specification-v1.0|Infrastructure specification]] and [[academy-aws-infrastructure-and-credit-evidence-v0.1|credit evidence]]. | AWS-first, fresh local PostgreSQL direction, S3 intended for files; production choices and migration remain open. Credit report is not live inventory or a spending cap. |
| A12-08 — Tests and gates | [[academy-test-and-readiness-gate-plan-v1.0|Initial gate plan]]. | A12 authoring does not require operational tests. No implementation or release gate is declared passed by this registry. |

## 3. Inherited decision register — selected items

| Item / source | Documented position and current treatment | Safe authoring carry-forward / next decision |
|---|---|---|
| ADR-01 [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0|P001]] | Body says draft; frontmatter locked. It names production model, gateway and embedding. [[academy-inherited-technical-provenance-and-resolution-batch-v1.0|Provenance review]] approved as a direction, not a source amendment. | Preserve portability, location/privacy and evaluation safeguards. Confirm authority and resolve specific provider, hosting, embedding and logging clauses; no production model or provider chosen. |
| ADR-02 [[Academy-Platform-ADR-P002-Vector-Store-v1.0|P002]] | Locked frontmatter/draft banner and changelog conflict; store and assessment-bank corpus named. IC-02 wording conditionally approved, not applied. | Retain no exposure of protected assessment and no unauthorised content; confirm source authority and co-authoring and review related path/admission clauses before controlled application. No Supabase production decision follows. |
| ADR-03 [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0|P003]] | Accepted; D-A1–D-C2 specify chunking, retrieval, no Phase-1 reranker and evaluation thresholds. Explicit supersession of P002 is limited to reranker depiction. | Carry the accepted constraints; propose specific approved amendment before an incompatible choice. Evaluation is not executed and not required to draft A12. |
| ADR-04 [[Academy-Platform-Data-Model-and-RLS-v1.0|Data/RLS]] | §1/G1/G2/G5 describe Founder decisions; version labels differ. IC-01 conditionally approved, not applied. | Preserve DB enforcement, no retrieval bypass, assignment protection and historical G2/G5 safeguards. Reconcile authority and dependent clauses; do not choose identity mechanism or privileged lane. |
| ADR-05 [[Academy-Platform-ADR-P004-Repo-Topology-v1.0|P004]] | Historical repo topology and binding controlled/audited cross-tenant lane for Data/RLS. | Individually review topology, G5 and authority; no repository creation, rename or permission follows. Do not treat a cross-tenant lane as general access. |
| ADR-06 [[ADR-ENG-002-AWS-Demo-Hosting-v1.0|ENG-002]] and [[Vertical-Core-Docs-Linkage-Registry-v1.0|linkage registry]] | Historical AWS migration decisions and changing body/changelog references. | Historical claims are not proof of current infrastructure or migration. Reconcile applicable clauses before conflicting implementation choices; fresh development remains paused. |

## 4. Draft maintenance and remaining coverage

A12 next work: (1) inventory other applicable inherited ADRs and their authority; (2) connect approved material decision rows and affected A11 responsibilities to each item; (3) document exact open conflicts, next authoring actions and safe constraints; (4) propose specific controlled amendments when required. Continue the [[academy-a11-closure-work-plan-v0.1|A11 closeout work]] in parallel. Review the provisional [[academy-decision-topic-map-v0.1|topic map]] as navigation only. This initial registry makes no claim that every ADR, decision, programme source or component exception has been reviewed.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted initial A12 architecture decision and inherited ADR registry with explicit carry-forwards. |
| v1.0 | 2026-11-23 | Founder approved initial handoff and registry at their stated scopes (D-433); A11 closure and inherited source changes remain open. |
