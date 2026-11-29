---
title: "Academy — Fresh-Baseline Legacy-Reference Correction Batch 2"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-a11-fresh-baseline-legacy-reference-correction-batch-2-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-fresh-build-legacy-applicability-decision-v1.0]]", "[[academy-identity-account-access-detailed-specification-v1.7]]", "[[academy-content-learning-delivery-detailed-specification-v1.2]]", "[[academy-persona-workforce-coordination-detailed-specification-v1.0]]", "[[academy-ai-teaching-knowledge-detailed-specification-v1.5]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-a11-fresh-baseline-legacy-reference-correction-batch-2-v1.0.md"
tags: [academy, fresh-build, controlled-correction, locked]
---

# Academy — Fresh-Baseline Legacy-Reference Correction Batch 2

> **Founder-approved exact-text proposal, applied under D-441.** D-435 already makes old Academy legacy historical by default. The selected current-source exception traces found five stale legacy-reconciliation instructions in three locked fresh documents and one stale current-source link. This proposal keeps all independently approved fresh and applicable non-legacy controls, including identity, corpus, protection, provider and trace requirements. It does not reopen D-435 or authorise implementation.

## 1. Review and application boundary

Each original below is an entire line copied exactly from the named target; the replacement changes only the identified wording or link. The old source version stays a historical record, not silently rewritten. The Founder approved this batch; each predecessor and this proposal are archived byte-for-byte and Identity v1.8, Content v1.3 and Persona Coordination v1.1 issued with only these exact changes plus version, supersession, path and changelog metadata. Update living navigation, not historical approved decisions. Verify all original requirement/check rows otherwise unchanged, unique source matches and archives. No tests or reviews are claimed complete.

The separate [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG assessment controlled proposal]] is still awaiting its own approval; it is not included or approved by this batch. Cross-source reviews remain selected, not exhaustive.

## 2. Exact proposed replacements

### LC2-01 — [[academy-identity-account-access-detailed-specification-v1.7|academy-identity-account-access-detailed-specification-v1.7]]

**Original**

```text
5. Check legacy identity/data/RLS and technical ADRs individually, and inspect existing resources only with separately authorised read-only access. Product/provider choices and production architecture remain open.
```

**Proposed replacement**

```text
5. Old Academy legacy identity/data/RLS and technical ADRs are historical by default (D-435); preserve independently approved fresh Academy and applicable non-legacy canonical requirements. Inspect existing resources only with separately authorised read-only access. Product/provider choices and production architecture remain open.
```

### LC2-02 — [[academy-content-learning-delivery-detailed-specification-v1.2|academy-content-learning-delivery-detailed-specification-v1.2]]

**Original**

```text
| CD-17 | Admit and supply only authorised approved content for the requesting persona, learner, task and programme context; protect assessment keys, unpublished material and restricted IP. General model knowledge for teaching examples is not itself approved lesson content or an access grant. **D-123**, **D-253**, **D-316**, Corpus Boundary §§1–3. | CMP-09/14/15; CD-T17 | Retrieval design, per-content permissions, provenance, evaluation and legacy ADR reconciliation remain separate SYS-06 work. |
```

**Proposed replacement**

```text
| CD-17 | Admit and supply only authorised approved content for the requesting persona, learner, task and programme context; protect assessment keys, unpublished material and restricted IP. General model knowledge for teaching examples is not itself approved lesson content or an access grant. **D-123**, **D-253**, **D-316**, Corpus Boundary §§1–3. | CMP-09/14/15; CD-T17 | Retrieval design, per-content permissions, provenance and evaluation against approved fresh requirements remain separate SYS-06 work; old Academy legacy is historical by default (D-435). |
```

### LC2-03 — [[academy-content-learning-delivery-detailed-specification-v1.2|academy-content-learning-delivery-detailed-specification-v1.2]]

**Original**

```text
| CD-18 | Before using audio provider verify exact operator, terms, commercial rights, processing geography and suitability; do not send learner personal data for pre-generation. Edge-TTS.com is selected direction, not proof of provider terms. **D-040**, Programme and Content §6. | CMP-09/24; CD-T18 | Verify facts and reconcile legacy voice ADR P007/P010 individually; no provider qualification is claimed. |
```

**Proposed replacement**

```text
| CD-18 | Before using audio provider verify exact operator, terms, commercial rights, processing geography and suitability; do not send learner personal data for pre-generation. Edge-TTS.com is selected direction, not proof of provider terms. **D-040**, Programme and Content §6. | CMP-09/24; CD-T18 | Verify the provider facts and applicable current requirements; old Academy legacy voice ADRs are historical by default (D-435). No provider qualification is claimed. |
```

### LC2-04 — [[academy-persona-workforce-coordination-detailed-specification-v1.0|academy-persona-workforce-coordination-detailed-specification-v1.0]]

**Original**

```text
| PW-16 | Assess models and any fallback independently for authorised persona/task, privacy, location, suitability and cost; send minimal permitted context. No production model/provider is selected and no learner-data training without explicit approval. Persona Foundation §6; [[academy-governance-ethics-privacy-security-requirements-v0.3|Governance Requirements]]. | SYS-06/11; PW-T16 | Provider terms, geography and technical ADR reconciliation need evidence and approval. |
```

**Proposed replacement**

```text
| PW-16 | Assess models and any fallback independently for authorised persona/task, privacy, location, suitability and cost; send minimal permitted context. No production model/provider is selected and no learner-data training without explicit approval. Persona Foundation §6; [[academy-governance-ethics-privacy-security-requirements-v0.3|Governance Requirements]]. | SYS-06/11; PW-T16 | Provider terms, geography and applicable current requirements need evidence and approval; old Academy legacy is historical by default (D-435). |
```

### LC2-05 — [[academy-persona-workforce-coordination-detailed-specification-v1.0|academy-persona-workforce-coordination-detailed-specification-v1.0]]

**Original**

```text
No choice is required merely to continue drafting. Before implementation, resolve denial classification and reliable review under outages; human review/urgent support capacity and sampling; tool inventory and individually scoped charters; trace fields, privacy, lawful basis and retention; model/provider selection; service and PostgreSQL policy enforcement; and concrete pause/restart recovery. These must not be guessed from this draft. Reconcile inherited technical ADRs before incompatible choices; existing resources require separately authorised inspection. [[academy-authoring-completeness-and-readiness-register-v0.1|Completeness Register]] tracks the broader work.
```

**Proposed replacement**

```text
No choice is required merely to continue drafting. Before implementation, resolve denial classification and reliable review under outages; human review/urgent support capacity and sampling; tool inventory and individually scoped charters; trace fields, privacy, lawful basis and retention; model/provider selection; service and PostgreSQL policy enforcement; and concrete pause/restart recovery. These must not be guessed from this draft. Old Academy legacy technical ADRs are historical by default (D-435); retain independently approved fresh Academy and applicable non-legacy canonical requirements. Existing resources require separately authorised inspection. [[academy-authoring-completeness-and-readiness-register-v0.1|Completeness Register]] tracks the broader work.
```

### LC2-06 — [[academy-persona-workforce-coordination-detailed-specification-v1.0|academy-persona-workforce-coordination-detailed-specification-v1.0]]

**Original**

```text
| PW-16–17 / T16–17 | [[academy-ai-teaching-knowledge-detailed-specification-v1.4|TK-12/15]]; SG-13/35 | Provider/fallback assessment and independent evidence review are not executed tests or product selection. |
```

**Proposed replacement**

```text
| PW-16–17 / T16–17 | [[academy-ai-teaching-knowledge-detailed-specification-v1.5|TK-12/15]]; SG-13/35 | Provider/fallback assessment and independent evidence review are not executed tests or product selection. |
```

## 3. What remains unchanged

- Identity verification, independent default-deny permission checks, current context, denial review and qualified retention/privacy review stay in force. Resource inspection remains separately authorised.
- Approved content/task scope, protection of assessment keys and unpublished material, source lineage, provider terms, processing geography, rights and no learner personal data for pre-generation remain required. Edge-TTS.com direction is not proof of provider qualification.
- Persona model/fallback evaluation, no unapproved training on learner data, human-controlled changes, independently enforced policy, safety tests and authorised restart remain in force. Correcting an obsolete link identifies current AI Teaching v1.5 without altering the linked source.
- No production stack/provider, release criterion, alternative safe bypass or legacy-only amendment is selected. Review current requirements and applicable non-legacy canon before implementation; wider source audit remains open.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Proposed six exact current-source corrections across identity, content and persona documents under D-435. |
| v1.0 | 2026-11-23 | Founder approved LC2-01–06; applied to three controlled next versions (D-441). Checks remain unexecuted. |
