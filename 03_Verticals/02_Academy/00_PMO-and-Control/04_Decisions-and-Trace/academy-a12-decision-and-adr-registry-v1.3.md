---
title: "Academy — A12 Decision and ADR Registry"
type: vertical-kb
status: locked
version: v1.3
supersedes: "[[academy-a12-decision-and-adr-registry-v1.2]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-pmo-master-index-v0.1]]", "[[academy-pmo-decision-register-v0.1]]", "[[academy-decision-topic-map-v0.1]]", "[[academy-system-and-component-architecture-v1.0]]", "[[academy-a11-to-a12-authoring-handoff-v1.0]]", "[[academy-inherited-technical-decision-review-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/04_Decisions-and-Trace/academy-a12-decision-and-adr-registry-v1.3.md"
tags: [academy, a12, decisions, adr, registry, locked]
---

# Academy — A12 Decision and ADR Registry

> **Founder-approved registry; D-435 corrects legacy applicability for the fresh build.** The Founder requested an authoring-only transition from A11 (D-432). The [[academy-pmo-master-index-v0.1|PMO master index]] is authoritative for its decision rows; the [[academy-pmo-decision-register-v0.1|decision register]] mirrors those rows. This initial A12 view links material architecture decisions, inherited sources, their current known treatment and follow-on work. It is not exhaustive or a replacement for full source review; it does not resolve conflicts by listing them.

## 1. How to use this registry

- Follow each source and later decisions before relying on a summary. An approved review is not automatically an amendment to the source it reviews; conditional proposed wording is not applied wording.
- **Approved logical direction** is distinct from an implementation decision. **Unresolved** means a fresh-build decision remains open; do not infer a legacy rule is binding merely because it is locked, accepted or cited. **Draft** means no Founder approval is inferred.
- Record future decisions in the master index and mirror, maintain relevant topic maps, and add source links here. Approved changes to locked authorities require their applicable amendment, version and preservation process.

## 2. Current material Academy architecture decisions

| Registry item | Source / state | Boundary / next authoring action |
|---|---|---|
| A12-01 — Initial whole architecture | [[academy-system-and-component-architecture-v1.1|A11 map]], D-425: approved initial logical architecture with conditions. | 11 systems and 26 logical responsibilities; current-source/exception trace continues. No 11-service deployment is mandated. |
| A12-02 — Operating and persona foundations | [[academy-operating-architecture-v1.1|Operating Architecture]], [[academy-persona-foundation-architecture-v1.0|Persona Foundation]], D-376. | Academy is first proof; future Masterpod/Nex coordination is not an operating fact. Names and charters are not authority. |
| A12-03 — Identity and access | [[academy-authorization-architecture-v1.2|Authorization]], [[academy-identity-account-access-detailed-specification-v1.8|Identity]], [[academy-postgresql-enforcement-policy-design-v1.2|Enforcement]]. | Separate direct and organisation accounts and attributable humans/personas/services; independently enforce per operation. Use current approved identity and enforcement requirements; old G1 is historical by default (D-435). |
| A12-04 — Persona coordination and tools | [[academy-persona-workforce-coordination-detailed-specification-v1.1|Coordination]], [[academy-persona-tool-contract-batch-v1.0|Tool contracts]], D-427 and D-395. | Handoffs require independent checks. Actual denied persona requests route to Founder; a request-specific approval does not bypass execution checks. No live access follows from a charter. |
| A12-05 — Learning, corpus and protected assessment | [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus boundary]], [[academy-ai-teaching-knowledge-detailed-specification-v1.5|Teaching requirements]], [[academy-assessment-faculty-certificate-detailed-specification-v1.8|Assessment]]. | Permitted teaching content only, protected assessment and independent human formal decisions. Use current approved content and protected-assessment requirements; old P002 is historical by default (D-435). |
| A12-06 — Service and data contracts | [[academy-cross-system-service-contracts-v1.2|Service contracts]], [[academy-logical-data-lifecycle-specification-v1.2|Data lifecycle]], [[academy-postgresql-enforcement-policy-design-v1.2|Enforcement]], D-429. | Approved logical obligations and candidate checks; no implemented APIs, schema or executed tests claimed. |
| A12-07 — Technical and infrastructure direction | [[academy-infrastructure-operations-detailed-specification-v1.1|Infrastructure specification]] and [[academy-aws-infrastructure-and-credit-evidence-v0.1|credit evidence]]. | AWS-first, fresh local PostgreSQL direction, S3 intended for files; production choices and migration remain open. Credit report is not live inventory or a spending cap. |
| A12-08 — Tests and gates | [[academy-test-and-readiness-gate-plan-v1.1|Initial gate plan]]. | A12 authoring does not require operational tests. No implementation or release gate is declared passed by this registry. |

## 3. Legacy references — historical, not the fresh-build baseline

**D-435:** old Academy legacy files are void by default for the fresh Academy build, even if their historical frontmatter says accepted or locked. Preserve them for evidence, not as current authority. A useful idea is not adopted until explicitly approved for the fresh baseline. This is a change in applicability, not deletion of history. Current approved Academy foundations, specifications, programme content and applicable non-legacy canonical obligations continue to apply; this decision does not automatically approve every legacy item found in a current link.

| Historical source | Fresh-build treatment and next action |
|---|---|
| [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0|P001]] | Old model, gateway and hosting choices are not requirements by default. Use current approved privacy, location, model evaluation and authorisation directions; production provider remains open. |
| [[Academy-Platform-ADR-P002-Vector-Store-v1.0|P002]] and [[Academy-Platform-Data-Model-and-RLS-v1.0|old Data/RLS]] | Historical vector provider, `auth.uid()`/G1 and G2/G5 designs are not requirements or grants by default. Current approved PostgreSQL and other boundary controls still apply. No live bypass or access is authorised. |
| [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0|P003]] | Old numeric chunking, retrieval/RAGAS thresholds, no-reranker rule and every-build gate are not binding **solely because the legacy ADR states them**. Evaluate any independently adopted fresh requirement separately; choose no replacement here. |
| [[Academy-Platform-ADR-P004-Repo-Topology-v1.0|P004]] and [[Academy-Platform-ADR-P006-OpenAPI-First-Contracts-v1.0|P006]] | Legacy repository topology and OpenAPI tooling are not mandatory by default. Repository creation/rename and concrete APIs remain separately decided. |
| [[Academy-Platform-ADR-P005-Assessment-Integrity-Model-v1.0|P005]] and [[Academy-Platform-Assessment-Engine-v1.0|old Assessment Engine]] | Old capstone/viva and 95% rules are not the fresh Academy assessment requirements. Use approved AG and FDE content; no new percentage is selected. |
| [[Academy-Platform-ADR-P007-Indic-Speak-Voice-TTS-v1.0|P007]], P008/P009 and [[Academy-Platform-ADR-P010-Lesson-Voiceover-Model-v1.0|P010]] | Old interactive voice, name-recording, language and GPU decisions are not current by default. Current approved prepared-audio requirements remain; no provider terms or new live voice feature are established. |
| [[ADR-ENG-002-AWS-Demo-Hosting-v1.0|Historical ENG-002]] / [[Vertical-Core-Docs-Linkage-Registry-v1.0|linkage registry]] | Prior delivery/migration claims are evidence of an old programme, not a current deployment instruction. Verify independently applicable non-legacy governance without assuming historical infrastructure exists. |

## 4. Maintenance and A11 follow-through

Maintain the master decision index and mirror, trace **current approved** Academy sources into systems, components and journeys, and finish current-baseline A11 authoring. Historical ADR inventories and amendment drafts are context, not a prerequisite to A11/A12 completion merely because the old source existed. Review current locked Academy documents that carried legacy constraints and prepare focused controlled corrections under applicable versioning; do not edit locked files silently. No legacy content, learner records or useful approved programme/script material is deleted. This registry remains an initial selected view rather than an exhaustive source audit.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted initial A12 architecture decision and inherited ADR registry with explicit carry-forwards. |
| v1.0 | 2026-11-23 | Founder approved initial handoff and registry at their stated scopes (D-433); A11 closure and inherited source changes remain open. |
| v1.1 | 2026-11-23 | Applied Founder clarification D-435: Academy legacy records are historical by default; current fresh baseline and applicable non-legacy canon remain. |
| v1.2 | 2026-11-23 | Applied approved AC current-source consistency corrections under [[academy-a12-current-source-legacy-consistency-controlled-proposal-v1.0|controlled proposal]] (D-442); other requirements and unexecuted checks retained. |
| v1.3 | 2026-11-23 | Applied three approved link-only row corrections under [[academy-a12-current-link-controlled-correction-proposal-v1.0|controlled proposal]] (D-450); no requirement or gate status changed. |
