---
title: "Academy — A12 Current-Link Controlled Correction Proposal"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-a12-current-link-controlled-correction-proposal-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-a12-decision-and-adr-registry-v1.2]]", "[[academy-a12-current-source-legacy-consistency-controlled-proposal-v1.0]]", "[[academy-postgresql-enforcement-policy-design-v1.2]]", "[[academy-logical-data-lifecycle-specification-v1.2]]", "[[academy-cross-system-service-contracts-v1.2]]", "[[academy-test-and-readiness-gate-plan-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/03_Architecture-Reviews/academy-a12-current-link-controlled-correction-proposal-v1.0.md"
tags: [academy, a12, source-consistency, controlled-proposal, locked]
---

# Academy — A12 Current-Link Controlled Correction Proposal

> **Founder approved and the link-only correction was applied to [[academy-a12-decision-and-adr-registry-v1.3|registry v1.3]] (D-450).** The locked [[academy-a12-decision-and-adr-registry-v1.2|A12 registry v1.2]] is a current selected view, but three of its body rows still link to superseded versions when identifying current sources. The approved D-442 corrections produced [[academy-postgresql-enforcement-policy-design-v1.2|enforcement v1.2]], [[academy-logical-data-lifecycle-specification-v1.2|data lifecycle v1.2]], [[academy-cross-system-service-contracts-v1.2|service contracts v1.2]] and [[academy-test-and-readiness-gate-plan-v1.1|gate plan v1.1]]. Each explicitly supersedes the version linked in the affected registry row. This is a navigation/current-source ambiguity, not evidence of a runtime issue or permission to edit the locked registry.

## Exact proposed replacements

Each original row below was matched exactly once in registry v1.2. Only the indicated source-link targets change; the displayed labels and all explanatory wording are retained. Historical source links elsewhere and prior decision rows are not automatically rewritten. The byte-identical v1.2 predecessor was archived, these three replacements were applied to v1.3, and version/supersedes/path/changelog and living navigation updated; matches and links were checked. Any changed original means stop and re-review rather than guessing.

### A12-03

**Existing exact row:**

```text
| A12-03 — Identity and access | [[academy-authorization-architecture-v1.2|Authorization]], [[academy-identity-account-access-detailed-specification-v1.8|Identity]], [[academy-postgresql-enforcement-policy-design-v1.1|Enforcement]]. | Separate direct and organisation accounts and attributable humans/personas/services; independently enforce per operation. Use current approved identity and enforcement requirements; old G1 is historical by default (D-435). |
```

**Proposed exact row:**

```text
| A12-03 — Identity and access | [[academy-authorization-architecture-v1.2|Authorization]], [[academy-identity-account-access-detailed-specification-v1.8|Identity]], [[academy-postgresql-enforcement-policy-design-v1.2|Enforcement]]. | Separate direct and organisation accounts and attributable humans/personas/services; independently enforce per operation. Use current approved identity and enforcement requirements; old G1 is historical by default (D-435). |
```

### A12-06

**Existing exact row:**

```text
| A12-06 — Service and data contracts | [[academy-cross-system-service-contracts-v1.1|Service contracts]], [[academy-logical-data-lifecycle-specification-v1.1|Data lifecycle]], [[academy-postgresql-enforcement-policy-design-v1.1|Enforcement]], D-429. | Approved logical obligations and candidate checks; no implemented APIs, schema or executed tests claimed. |
```

**Proposed exact row:**

```text
| A12-06 — Service and data contracts | [[academy-cross-system-service-contracts-v1.2|Service contracts]], [[academy-logical-data-lifecycle-specification-v1.2|Data lifecycle]], [[academy-postgresql-enforcement-policy-design-v1.2|Enforcement]], D-429. | Approved logical obligations and candidate checks; no implemented APIs, schema or executed tests claimed. |
```

### A12-08

**Existing exact row:**

```text
| A12-08 — Tests and gates | [[academy-test-and-readiness-gate-plan-v1.0|Initial gate plan]]. | A12 authoring does not require operational tests. No implementation or release gate is declared passed by this registry. |
```

**Proposed exact row:**

```text
| A12-08 — Tests and gates | [[academy-test-and-readiness-gate-plan-v1.1|Initial gate plan]]. | A12 authoring does not require operational tests. No implementation or release gate is declared passed by this registry. |
```

## Scope, impacts and decision requested

- Five stale link occurrences across three rows are in scope. This does not establish that every link in the registry or other controlled files is current; related/frontmatter links may describe historical provenance and need separate contextual review.
- No requirement, decision, technical choice, gate outcome or historical version is changed by this proposal. The later sources themselves retain approved changes and unexecuted checks. No legacy Academy rule is revived by linking to a current document.
- **Outcome:** Founder approved the exact link-only controlled correction with the selected decision brief batch (D-450). Only the specified versioned documentation change was applied; no build, live access or release follows. The earlier [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG assessment controlled amendment]] remains a different pending proposal, not included.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Proposed three exact body-row updates to current source versions; no locked source changed. |
| v1.0 | 2026-11-23 | Founder approved selected briefs and exact link-only correction (D-450); no technical or operational decisions made. |
