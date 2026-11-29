---
title: "Academy — A12 Current-Source Legacy Consistency Controlled Proposal"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-a12-current-source-legacy-consistency-controlled-proposal-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-fresh-build-legacy-applicability-decision-v1.0]]", "[[academy-a12-decision-and-adr-registry-v1.1]]", "[[academy-logical-data-lifecycle-specification-v1.1]]", "[[academy-postgresql-enforcement-policy-design-v1.1]]", "[[academy-cross-system-service-contracts-v1.1]]", "[[academy-test-and-readiness-gate-plan-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-a12-current-source-legacy-consistency-controlled-proposal-v1.0.md"
tags: [academy, a12, fresh-build, controlled-correction, locked]
---

# Academy — A12 Current-Source Legacy Consistency Controlled Proposal

> **Founder-approved exact-text proposal, applied under D-442.** Five currently approved logical documents still contain legacy reconciliation prerequisites, stale current-source links or old P003 numerical-gate language. D-435 already makes old Academy legacy historical by default; independently approved fresh controls and applicable non-legacy canonical obligations remain. This proposal does not remove safeguards, select replacement retrieval numbers, waive tests or authorise build/release.

## Scope and application

The five targets are A12 Registry v1.1, Data Lifecycle v1.1, Enforcement Policy v1.1, Service Contracts v1.1 and Gate Plan v1.0. Each original is the entire exact line/paragraph, followed by its proposed replacement; two edits to one line are combined in the same block. Founder approved this batch; predecessors and this proposal are preserved byte-for-byte and controlled next versions v1.2, v1.2, v1.2, v1.2 and v1.1 respectively issued, while preserving historical approved decisions. Verify all other requirements/checks unchanged except metadata/changelog, unique matches, archive bytes and updated status. This is not an exhaustive audit.

## Exact proposed corrections

### AC-01 — [[academy-a12-decision-and-adr-registry-v1.1|academy-a12-decision-and-adr-registry-v1.1]]

**Original**

```text
| A12-01 — Initial whole architecture | [[academy-system-and-component-architecture-v1.0|A11 map]], D-425: approved initial logical architecture with conditions. | 11 systems and 26 logical responsibilities; source/exception trace and inherited reconciliation continue. No 11-service deployment is mandated. |
```

**Proposed replacement**

```text
| A12-01 — Initial whole architecture | [[academy-system-and-component-architecture-v1.1|A11 map]], D-425: approved initial logical architecture with conditions. | 11 systems and 26 logical responsibilities; current-source/exception trace continues. No 11-service deployment is mandated. |
```

### AC-02 — [[academy-a12-decision-and-adr-registry-v1.1|academy-a12-decision-and-adr-registry-v1.1]]

**Original**

```text
| A12-03 — Identity and access | [[academy-authorization-architecture-v1.2|Authorization]], [[academy-identity-account-access-detailed-specification-v1.7|Identity]], [[academy-postgresql-enforcement-policy-design-v1.1|Enforcement]]. | Separate direct and organisation accounts and attributable humans/personas/services; independently enforce per operation. Use current approved identity and enforcement requirements; old G1 is historical by default (D-435). |
```

**Proposed replacement**

```text
| A12-03 — Identity and access | [[academy-authorization-architecture-v1.2|Authorization]], [[academy-identity-account-access-detailed-specification-v1.8|Identity]], [[academy-postgresql-enforcement-policy-design-v1.1|Enforcement]]. | Separate direct and organisation accounts and attributable humans/personas/services; independently enforce per operation. Use current approved identity and enforcement requirements; old G1 is historical by default (D-435). |
```

### AC-03 — [[academy-a12-decision-and-adr-registry-v1.1|academy-a12-decision-and-adr-registry-v1.1]]

**Original**

```text
| A12-04 — Persona coordination and tools | [[academy-persona-workforce-coordination-detailed-specification-v1.0|Coordination]], [[academy-persona-tool-contract-batch-v1.0|Tool contracts]], D-427 and D-395. | Handoffs require independent checks. Actual denied persona requests route to Founder; a request-specific approval does not bypass execution checks. No live access follows from a charter. |
```

**Proposed replacement**

```text
| A12-04 — Persona coordination and tools | [[academy-persona-workforce-coordination-detailed-specification-v1.1|Coordination]], [[academy-persona-tool-contract-batch-v1.0|Tool contracts]], D-427 and D-395. | Handoffs require independent checks. Actual denied persona requests route to Founder; a request-specific approval does not bypass execution checks. No live access follows from a charter. |
```

### AC-04 — [[academy-a12-decision-and-adr-registry-v1.1|academy-a12-decision-and-adr-registry-v1.1]]

**Original**

```text
| A12-05 — Learning, corpus and protected assessment | [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus boundary]], [[academy-ai-teaching-knowledge-detailed-specification-v1.4|Teaching requirements]], [[academy-assessment-faculty-certificate-detailed-specification-v1.8|Assessment]]. | Permitted teaching content only, protected assessment and independent human formal decisions. Use current approved content and protected-assessment requirements; old P002 is historical by default (D-435). |
```

**Proposed replacement**

```text
| A12-05 — Learning, corpus and protected assessment | [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus boundary]], [[academy-ai-teaching-knowledge-detailed-specification-v1.5|Teaching requirements]], [[academy-assessment-faculty-certificate-detailed-specification-v1.8|Assessment]]. | Permitted teaching content only, protected assessment and independent human formal decisions. Use current approved content and protected-assessment requirements; old P002 is historical by default (D-435). |
```

### AC-05 — [[academy-a12-decision-and-adr-registry-v1.1|academy-a12-decision-and-adr-registry-v1.1]]

**Original**

```text
| A12-07 — Technical and infrastructure direction | [[academy-infrastructure-operations-detailed-specification-v1.0|Infrastructure specification]] and [[academy-aws-infrastructure-and-credit-evidence-v0.1|credit evidence]]. | AWS-first, fresh local PostgreSQL direction, S3 intended for files; production choices and migration remain open. Credit report is not live inventory or a spending cap. |
```

**Proposed replacement**

```text
| A12-07 — Technical and infrastructure direction | [[academy-infrastructure-operations-detailed-specification-v1.1|Infrastructure specification]] and [[academy-aws-infrastructure-and-credit-evidence-v0.1|credit evidence]]. | AWS-first, fresh local PostgreSQL direction, S3 intended for files; production choices and migration remain open. Credit report is not live inventory or a spending cap. |
```

### AC-06 — [[academy-logical-data-lifecycle-specification-v1.1|academy-logical-data-lifecycle-specification-v1.1]]

**Original**

```text
> **Founder-approved initial logical design, not an approved physical schema, SQL, migration or implementation authorisation.** Develops the [[academy-data-boundaries-and-interface-contracts-draft-v1.0|approved conceptual data boundaries]] into candidate record definitions and invariants. Locked sources, including [[academy-authorization-architecture-v1.2|Authorization]], govern. [[academy-inherited-technical-decision-review-v1.0|Inherited technical review]] is approved at its stated review scope but does **not** amend legacy RLS or P001–P003. This is selected-source trace, not an audit of every decision; candidate checks are unexecuted.
```

**Proposed replacement**

```text
> **Founder-approved initial logical design, not an approved physical schema, SQL, migration or implementation authorisation.** Develops the [[academy-data-boundaries-and-interface-contracts-draft-v1.0|approved conceptual data boundaries]] into candidate record definitions and invariants. Locked sources, including [[academy-authorization-architecture-v1.2|Authorization]], govern. Under [[academy-fresh-build-legacy-applicability-decision-v1.0|D-435]], old Academy legacy RLS and P001–P003 are historical by default; current approved fresh Academy and applicable non-legacy canonical requirements remain. This is selected-source trace, not an audit of every decision; candidate checks are unexecuted.
```

### AC-07 — [[academy-logical-data-lifecycle-specification-v1.1|academy-logical-data-lifecycle-specification-v1.1]]

**Original**

```text
A **logical record** is a fact needed to meet an obligation; it is not necessarily a table, one row, a public identifier or a database choice. Categories are provisional handling descriptions, **not** final legal classifications. The minimum facts listed are functional needs, not permission to collect personal information without necessity, lawful basis, retention and safeguards. Relationships may be represented differently after the legacy RLS reconciliation; each protected data and action boundary must enforce current authority independently.
```

**Proposed replacement**

```text
A **logical record** is a fact needed to meet an obligation; it is not necessarily a table, one row, a public identifier or a database choice. Categories are provisional handling descriptions, **not** final legal classifications. The minimum facts listed are functional needs, not permission to collect personal information without necessity, lawful basis, retention and safeguards. Relationships and their representation remain subject to fresh design and approval; each protected data and action boundary must enforce current authority independently.
```

### AC-08 — [[academy-postgresql-enforcement-policy-design-v1.1|academy-postgresql-enforcement-policy-design-v1.1]]

**Original**

```text
> **Founder-approved initial policy design, not SQL, a deployed security control or approval to build.** This defines verifiable enforcement obligations and candidate policy classes for the logical data in [[academy-logical-data-lifecycle-specification-v1.1|Logical Data and Lifecycle]]. [[academy-authorization-architecture-v1.2|Authorization]] and [[academy-persona-foundation-architecture-v1.0|Persona Foundation]] remain governing sources. [[Academy-Platform-Data-Model-and-RLS-v1.0|Legacy RLS]] remains individually subject to reconciliation; [[academy-inherited-technical-decision-review-v1.0|approved review]] did not amend it. Exact policy mechanisms, database roles, trusted context, legal rules and implementation need further approval and testing.
```

**Proposed replacement**

```text
> **Founder-approved initial policy design, not SQL, a deployed security control or approval to build.** This defines verifiable enforcement obligations and candidate policy classes for the logical data in [[academy-logical-data-lifecycle-specification-v1.1|Logical Data and Lifecycle]]. [[academy-authorization-architecture-v1.2|Authorization]] and [[academy-persona-foundation-architecture-v1.0|Persona Foundation]] remain governing sources. Under [[academy-fresh-build-legacy-applicability-decision-v1.0|D-435]], old Academy legacy RLS is historical by default, not a prerequisite; independently approved fresh Academy and applicable non-legacy canonical requirements remain. Exact policy mechanisms, database roles, trusted context, legal rules and implementation need further approval and testing.
```

### AC-09 — [[academy-postgresql-enforcement-policy-design-v1.1|academy-postgresql-enforcement-policy-design-v1.1]]

**Original**

```text
## 4. Inherited RLS reconciliation checkpoints
```

**Proposed replacement**

```text
## 4. Fresh-baseline policy checkpoints
```

### AC-10 — [[academy-postgresql-enforcement-policy-design-v1.1|academy-postgresql-enforcement-policy-design-v1.1]]

**Original**

```text
The historical data/RLS source describes `auth.uid()`-derived human identity, a single-tenant first phase, tenant-wide admin patterns, assignment-based assessor rules and write-before-response. Current Academy requires separate direct/organisation accounts, multiple scoped humans, separately attributable personas/services and restrictions on privileged sensitive access. Review each applicable legacy policy and implementation-path claim against current sources; confirm version/status inconsistencies. Carry forward deny-by-default, data isolation, assessor assignment, protected assessment and trace protections unless changed through controlled process. Resolve apparent conflicts, including broad tenant-admin access versus scoped sensitive data and append-only semantics versus lawful traceable corrections/disposal. This draft makes **no controlled amendment** and no new database choice.
```

**Proposed replacement**

```text
Old Academy legacy data/RLS is historical by default under D-435, not a required reconciliation before fresh design. Current Academy requires separate direct/organisation accounts, multiple scoped humans, separately attributable personas/services and restrictions on privileged sensitive access. Preserve independently approved deny-by-default, data isolation, assessor assignment, protected assessment and trace protections unless changed through controlled process. Resolve conflicts in current requirements, including scoped sensitive data and lawful traceable corrections/disposal. No legacy policy is adopted solely by this text; no new database choice is made.
```

### AC-11 — [[academy-postgresql-enforcement-policy-design-v1.1|academy-postgresql-enforcement-policy-design-v1.1]]

**Original**

```text
A future implementation packet must include resource-by-resource policy/operation matrix linked to approved actors and source clauses, proposed role/context design and exact SQL/migration review, independent non-PostgreSQL enforcement, synthetic fixtures and automated/manual negative tests, result and human review evidence, legal/privacy retention decisions, incident/recovery procedures, and a controlled reconciliation of inherited authorities. The Founder must separately authorise development, database operations, external inventory and release. No SQL was executed and no security claim is established here.
```

**Proposed replacement**

```text
A future implementation packet must include resource-by-resource policy/operation matrix linked to approved actors and source clauses, proposed role/context design and exact SQL/migration review, independent non-PostgreSQL enforcement, synthetic fixtures and automated/manual negative tests, result and human review evidence, legal/privacy retention decisions, incident/recovery procedures, and review of applicable current Academy and non-legacy canonical authorities. The Founder must separately authorise development, database operations, external inventory and release. No SQL was executed and no security claim is established here.
```

### AC-12 — [[academy-cross-system-service-contracts-v1.1|academy-cross-system-service-contracts-v1.1]]

**Original**

```text
> **Founder-approved initial logical contracts, not a deployable API or build approval.** These logical operation contracts build on approved [[academy-data-boundaries-and-interface-contracts-draft-v1.0|data boundaries]], [[academy-logical-data-lifecycle-specification-v1.1|logical data]], [[academy-postgresql-enforcement-policy-design-v1.1|policy design]] and [[academy-persona-tool-contract-batch-v1.0|persona tool contracts]]. Approved source policies govern; [[academy-inherited-technical-decision-review-v1.0|inherited ADR and RLS reconciliation]] remains necessary. Names and message facts below are conceptual, not selected endpoints, schemas, technologies or permissions. Tests are proposed, not executed; coverage is not exhaustive.
```

**Proposed replacement**

```text
> **Founder-approved initial logical contracts, not a deployable API or build approval.** These logical operation contracts build on approved [[academy-data-boundaries-and-interface-contracts-draft-v1.0|data boundaries]], [[academy-logical-data-lifecycle-specification-v1.1|logical data]], [[academy-postgresql-enforcement-policy-design-v1.1|policy design]] and [[academy-persona-tool-contract-batch-v1.0|persona tool contracts]]. Approved fresh source policies and applicable non-legacy canonical requirements govern; old Academy legacy ADRs and RLS are historical by default under [[academy-fresh-build-legacy-applicability-decision-v1.0|D-435]]. Names and message facts below are conceptual, not selected endpoints, schemas, technologies or permissions. Tests are proposed, not executed; coverage is not exhaustive.
```

### AC-13 — [[academy-cross-system-service-contracts-v1.1|academy-cross-system-service-contracts-v1.1]]

**Original**

```text
Define actual endpoint/message schemas, operation ownership, authentication and trusted context, transactional boundaries, idempotency keys, concurrency and delivery guarantees, retention, exact error/notice behaviour and test fixtures. Do not settle unidentified clocks, payment terms, provider locations or lawful bases by naming a contract. Reconcile old ADR/RLS and obtain human security/privacy review before incompatible implementation choices. Individual persona tool contracts and detailed source-to-decision tracing remain separate. No application, database, payment, notification or external service has been executed.
```

**Proposed replacement**

```text
Define actual endpoint/message schemas, operation ownership, authentication and trusted context, transactional boundaries, idempotency keys, concurrency and delivery guarantees, retention, exact error/notice behaviour and test fixtures. Do not settle unidentified clocks, payment terms, provider locations or lawful bases by naming a contract. Apply approved current Academy requirements and applicable non-legacy canon, and obtain human security/privacy review before implementation choices. Individual persona tool contracts and detailed source-to-decision tracing remain separate. No application, database, payment, notification or external service has been executed.
```

### AC-14 — [[academy-test-and-readiness-gate-plan-v1.0|academy-test-and-readiness-gate-plan-v1.0]]

**Original**

```text
| G-A — Authoring coverage | Confirm applicable Founder decisions and locked-source clauses traced to precise requirements and acceptance cases; reconcile conflicts, individual legacy ADRs and A11, programme sources, charters, data, operation contracts and open policies. Show excluded/superseded decisions with rationale, not merely counts. | Founder reviews/accepts the agreed authoring scope. **Not passed**: trace is selective, A11 and persona coordination remain in review, data/contracts and reconciliations incomplete. |
```

**Proposed replacement**

```text
| G-A — Authoring coverage | Confirm applicable Founder decisions and locked-source clauses traced to precise requirements and acceptance cases; reconcile current-source conflicts across A11, programme sources, charters, data, operation contracts and open policies; old Academy legacy is historical by default (D-435). Show excluded/superseded decisions with rationale, not merely counts. | Founder reviews/accepts the agreed authoring scope. **Not passed**: trace is selective, the initial A11 map and persona coordination are approved with conditions, and wider source, data and contract detail remains incomplete. |
```

### AC-15 — [[academy-test-and-readiness-gate-plan-v1.0|academy-test-and-readiness-gate-plan-v1.0]]

**Original**

```text
## 3. Inherited retrieval and evaluation constraints
```

**Proposed replacement**

```text
## 3. Fresh-baseline retrieval and evaluation
```

### AC-16 — [[academy-test-and-readiness-gate-plan-v1.0|academy-test-and-readiness-gate-plan-v1.0]]

**Original**

```text
[[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0|Accepted P003]] states heading-aware target **512 tokens**, **15% overlap**, **768 maximum**; top-k **8 per path**, similarity floor **0.70**, minimum **2** chunks; RRF **k=60** equal weights and no Phase-1 reranker. It requires each-build pre-deploy RAGAS thresholds ≥ **0.90 faithfulness**, **0.85 answer relevancy**, **0.80 context precision**, **0.80 context recall**, with all-module and abstention golden questions. [[academy-inherited-technical-decision-review-v1.0|Approved initial review]] identifies these as inherited, not a validated test result or newly selected stack. Preserve them until the applicable controlled reconciliation/amendment; determine actual metrics, dataset, scope, calibration, evidence and feasibility before claiming a pass. Founder prefers proportionate minimal Tutor tests (D-122/126); that preference does not silently waive inherited thresholds or critical safety gates. If full scenario testing is pursued, investigate automation rather than assuming a selected tool.
```

**Proposed replacement**

```text
Under [[academy-fresh-build-legacy-applicability-decision-v1.0|D-435]], old Academy P003 is historical by default: its numeric chunking, retrieval and evaluation thresholds, no-reranker rule and every-build gate are not fresh requirements solely because that legacy source states them. Assess any independently adopted current requirement separately; no replacement values are selected here. Preserve independently approved fresh permission, privacy, protected-assessment, trace and critical safety controls. Determine actual evaluation scope, fixtures, calibration and human review before claiming a pass; investigate automation if full scenario testing is pursued.
```

### AC-17 — [[academy-test-and-readiness-gate-plan-v1.0|academy-test-and-readiness-gate-plan-v1.0]]

**Original**

```text
- Reconcile P001/P002/P003, legacy data/RLS, assessment and voice sources individually; preserve locked material until controlled amendments are explicitly approved.
```

**Proposed replacement**

```text
- Trace current approved Academy requirements and applicable non-legacy canonical obligations; old Academy legacy sources are historical by default (D-435). Preserve historical records and use controlled amendments for changes to locked fresh sources.
```

## Retained obligations and remaining work

Current default-deny, database and independent file/tool controls, account separation, protected assessment, trace, privacy, location, human decision and kill-switch requirements remain. A required safety failure still blocks the affected capability until fixed, retested and separately approved. Synthetic testing and actual expected/observed evidence remain prerequisites to relevant future release gates; no gate is passed here. Where a current source independently adopts a requirement, evaluate that source on its own authority. No automatic heritage bypass or production provider/model choice is approved.

The earlier [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG assessment controlled proposal]] remains a separate pending decision. Exact programme source trace and all current source/contract exceptions remain incomplete. Any real data, database operations, deployment or release needs separate authority.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Proposed a selected exact-text update of current A12, logical data, enforcement, contract and gate sources to reflect D-435 and current document versions. |
| v1.0 | 2026-11-23 | Founder approved AC-01–17; applied to five controlled next versions (D-442). Candidate checks unexecuted. |
