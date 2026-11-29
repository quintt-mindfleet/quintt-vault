---
title: "Academy — Fresh Baseline Legacy-Reference Controlled Correction Proposal"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-fresh-baseline-legacy-reference-controlled-correction-proposal-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-fresh-build-legacy-applicability-decision-v1.0]]", "[[academy-system-and-component-architecture-v1.0]]", "[[academy-infrastructure-operations-detailed-specification-v1.0]]", "[[academy-ai-teaching-knowledge-detailed-specification-v1.4]]", "[[academy-a12-decision-and-adr-registry-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-fresh-baseline-legacy-reference-controlled-correction-proposal-v1.0.md"
tags: [academy, a11, a12, legacy, controlled-correction, locked]
---

# Academy — Fresh Baseline Legacy-Reference Controlled Correction Proposal

> **Founder-approved exact-text proposal, applied to three controlled next versions (D-437).** Founder approved the fresh-build clarification (D-435/D-436): old Academy legacy is void by default for the fresh build. This proposal identifies a focused set of outdated legacy-required statements in three *current approved* documents and proposes their controlled correction. It does not approve any new technical stack, remove current safety controls, change programme content or authorise building.

## 1. Decision in plain English

The Founder has already decided that old Academy legacy files are historical by default. The issue now is that some newer, approved Academy documents were written before that clarification and still tell readers to reconcile old rules as a prerequisite. **Recommendation:** update those specific sentences, not the underlying architecture or approved product rules. Keep old document versions byte-for-byte as history; no legacy amendment is needed to use the fresh baseline. Do not treat P003 numeric values as fresh requirements merely because an old ADR named them.

The batch also corrects A11's stale references to Assessment v1.7 and draft Persona Coordination: Assessment v1.8 and Persona Coordination v1.0 are already approved by D-427. This is a factual status correction, not fresh approval of their contents. Other current source references and additional legacy-dependent passages may still need controlled follow-up; this selected batch does not claim a complete audit.

## 2. Exact changes for review

Each block is copied from the named locked source followed by its complete proposed replacement. The Founder approved this batch; exact predecessors are preserved and the corrections applied to controlled A11 v1.1, Infrastructure v1.1 and AI Teaching v1.5. Prior requirements/checks were retained except the explicitly identified text. This is an authoring proposal, not a claim any tests are executed.

### FC-01 — [[academy-system-and-component-architecture-v1.0|academy-system-and-component-architecture-v1.0]]

**Original**

```text
> **Founder-approved initial A11 logical architecture (D-425).** The Founder approved the logical map and responsibility model with the conditions in the integrated review. Individual legacy ADRs must be reconciled before conflicting technical choices. This approval does not select products, settle historical ADRs, approve a schema or API, grant permissions, authorise a build or deployment, or establish working security. One logical component is not necessarily one service or database.
```

**Proposed replacement**

```text
> **Founder-approved initial A11 logical architecture (D-425); legacy applicability corrected by D-435.** The Founder approved the logical map and responsibility model. Old Academy legacy sources are historical by default for the fresh build; independently approved current Academy and applicable non-legacy canonical requirements remain. This approval does not select products, approve a schema or API, grant permissions, authorise a build or deployment, or establish working security. One logical component is not necessarily one service or database.
```

### FC-02 — [[academy-system-and-component-architecture-v1.0|academy-system-and-component-architecture-v1.0]]

**Original**

```text
## 5. Legacy ADRs and next-layer gates

- [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0|P001]]: individually reconcile gateway/hosting/model requirements and inconsistent status cues with current directions before any conflicting technical decision is finalised.
- [[Academy-Platform-ADR-P002-Vector-Store-v1.0|P002]]: individually reconcile vector-store and corpus rules with current boundaries; preserve data isolation and admission protections.
- [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0|P003]]: its accepted retrieval/evaluation choices are not silently superseded. Review and seek controlled amendment before finalising any incompatible design.
- [[Academy-Platform-Data-Model-and-RLS-v1.0|Historical data/RLS model]]: reconcile single-tenant first-phase assumptions with account, actor and organisation boundaries before data/schema implementation.

```

**Proposed replacement**

```text
## 5. Fresh-baseline authority and next-layer gates

Under [[academy-fresh-build-legacy-applicability-decision-v1.0|D-435]], old Academy legacy ADRs and the historical data/RLS model are historical references, not fresh-build requirements by default. Their former status does not automatically select a model, gateway, vector store, retrieval threshold, identity mechanism or privileged lane. A legacy idea may become a current requirement only through explicit appropriate fresh approval.

Use the current approved Academy foundations and specifications: independently enforce PostgreSQL policies on applicable protected data and independently protect other data and action boundaries; apply current identity, permission, assessment, corpus and privacy requirements. Applicable non-legacy canonical obligations continue to govern. No source link, charter or model output grants permission. Genuinely open technical choices and affected current obligations must be assessed and approved separately.
```

### FC-03 — [[academy-system-and-component-architecture-v1.0|academy-system-and-component-architecture-v1.0]]

**Original**

```text
| Infrastructure, inherited technical commitments and evidence | [[academy-architecture-reconciliation-register-v0.1|Reconciliation Register]]; [[academy-aws-infrastructure-and-credit-evidence-v0.1|AWS evidence]]; P001, P002, P003 and historical RLS linked in §5 | SYS-01, 06, 09, 11 | Individually establish status and reconcile conflicting commitments before choices. Credit report is not an inventory. |
```

**Proposed replacement**

```text
| Infrastructure, current technical decisions and evidence | [[academy-fresh-build-legacy-applicability-decision-v1.0|D-435 applicability]]; Infrastructure specification (next controlled version); [[academy-aws-infrastructure-and-credit-evidence-v0.1|AWS evidence]] | SYS-01, 06, 09, 11 | Trace current approved requirements and assess open choices against applicable privacy, location, security and cost obligations. Legacy-only reconciliation is not a prerequisite; credit report is not an inventory. |
```

### FC-04 — [[academy-system-and-component-architecture-v1.0|academy-system-and-component-architecture-v1.0]]

**Original**

```text
**Current detailed-source status:** The initial 75 approved gap IDs have been integrated into detailed specifications or crosswalked to existing coverage; see [[academy-gap-integration-progress-count-v0.1|scoped progress count]]. Current reference points include [[academy-identity-account-access-detailed-specification-v1.7|Identity v1.7]], [[academy-organisation-programme-entitlement-detailed-specification-v1.3|Organisation v1.3]], [[academy-content-learning-delivery-detailed-specification-v1.2|Content v1.2]], [[academy-ai-teaching-knowledge-detailed-specification-v1.4|AI Teaching v1.4]], [[academy-assessment-faculty-certificate-detailed-specification-v1.7|Assessment v1.7]], [[academy-support-governance-trace-safety-detailed-specification-v1.8|Support v1.8]] and [[academy-payments-communications-detailed-specification-v1.1|Payments v1.1]]. Those detailed-source approvals and the initial A11 approval do not prove full source coverage, working enforcement, executed tests or build readiness. [[academy-persona-workforce-coordination-detailed-specification-v0.1|Persona Workforce and Coordination]] remains a separate draft. The [[academy-fqp-qualification-source-clause-review-v0.1|AG/FDE FQP source review]] is a draft review with unresolved follow-up; review is not a source amendment.
```

**Proposed replacement**

```text
**Current detailed-source status:** The initial 75 approved gap IDs have been integrated into detailed specifications or crosswalked to existing coverage; see [[academy-gap-integration-progress-count-v0.1|scoped progress count]]. Current reference points include [[academy-identity-account-access-detailed-specification-v1.7|Identity v1.7]], [[academy-organisation-programme-entitlement-detailed-specification-v1.3|Organisation v1.3]], [[academy-content-learning-delivery-detailed-specification-v1.2|Content v1.2]], AI Teaching (next controlled version), [[academy-assessment-faculty-certificate-detailed-specification-v1.8|Assessment v1.8]], [[academy-support-governance-trace-safety-detailed-specification-v1.8|Support v1.8]], [[academy-payments-communications-detailed-specification-v1.1|Payments v1.1]] and [[academy-persona-workforce-coordination-detailed-specification-v1.0|Persona Coordination v1.0]] (D-427). Those approvals and the initial A11 approval do not prove full source coverage, working enforcement, executed tests or build readiness. The [[academy-fqp-qualification-source-clause-review-v0.1|AG/FDE FQP source review]] remains a draft review; its review is not a source amendment.
```

### FC-05 — [[academy-system-and-component-architecture-v1.0|academy-system-and-component-architecture-v1.0]]

**Original**

```text
**ADR treatment:** P001 and P002 have inconsistent legacy status cues; P003 contains accepted RAG evaluation gates; the historical RLS model has assumptions needing comparison with current accounts and actors. None is silently superseded by A11 or by available AWS credits. Produce individual reconciliation and, if a change is needed, a controlled amendment for Founder decision. Do not choose a contradictory stack merely to make the diagram look complete.
```

**Proposed replacement**

```text
**ADR treatment:** D-435 makes old Academy legacy files historical by default for the fresh build. Do not carry forward legacy P003 numerical gates or other legacy mandates merely because they appear in an old ADR. Independently approved current obligations remain; assess each genuinely open choice and any applicable non-legacy canonical requirement without selecting a stack merely to complete the diagram.
```

### FC-06 — [[academy-system-and-component-architecture-v1.0|academy-system-and-component-architecture-v1.0]]

**Original**

```text
- **Technology and data governance:** reconcile legacy ADRs and assess existing AWS resources read-only when separately authorised; assess model location and terms, data retention, operational recovery and costs. Qualified privacy/security review is needed before implementation decisions and release.
```

**Proposed replacement**

```text
- **Technology and data governance:** use current approved Academy requirements and assess existing AWS resources read-only when separately authorised; assess model location and terms, data retention, operational recovery and costs. Qualified privacy/security review is needed before implementation decisions and release.
```

### FC-07 — [[academy-infrastructure-operations-detailed-specification-v1.0|academy-infrastructure-operations-detailed-specification-v1.0]]

**Original**

```text
| IO-13 | Reconcile P001/P002/P003 and historical data/RLS individually; review P007/P010 for voice before incompatible technical decisions. Legacy status inconsistencies do not constitute automatic supersession. [[academy-architecture-reconciliation-register-v0.1|Reconciliation register]]; SYS-11. | CMP-24/25; IO-T13 | Authority/status review, controlled amendments and risk evidence; numerical RAG gates remain subject to reconciliation. |
```

**Proposed replacement**

```text
| IO-13 | Apply [[academy-fresh-build-legacy-applicability-decision-v1.0|D-435]]: old Academy legacy ADRs and historical data/RLS are reference, not fresh-build requirements by default. Assess technology choices against current approved Academy obligations and applicable non-legacy canonical governance; explicitly approve any legacy idea before fresh adoption. Preserve independent privacy, security, location and enforcement controls. | CMP-24/25; IO-T13 | Current-source trace, open model/storage decisions and qualified risk evidence; no legacy numerical gate adopted by this requirement. |
```

### FC-08 — [[academy-infrastructure-operations-detailed-specification-v1.0|academy-infrastructure-operations-detailed-specification-v1.0]]

**Original**

```text
| IO-T13 | Candidate retrieval stack conflicts with an accepted legacy gate: require individual reconciliation/controlled amendment before the conflicting choice. |
```

**Proposed replacement**

```text
| IO-T13 | A proposal treats a legacy numerical retrieval gate as mandatory solely because it appears in an old ADR: reject that inference; check current approved fresh requirements and applicable non-legacy canon, then obtain any required approval for a new choice. |
```

### FC-09 — [[academy-infrastructure-operations-detailed-specification-v1.0|academy-infrastructure-operations-detailed-specification-v1.0]]

**Original**

```text
**Plan → verify → approve → operate → review** is a proposed process, not a running environment. Before an infrastructure choice, document purpose, data categories and flows, actor/tenant boundaries, geography, security, cost and affected inherited decisions; verify actual evidence and obtain appropriate approvals. Local testing, read-only inventory, production access, migration, deployment, recovery tests and release are separate actions requiring their own scope and authority. A billing line cannot prove a resource exists or is safe to reuse.
```

**Proposed replacement**

```text
**Plan → verify → approve → operate → review** is a proposed process, not a running environment. Before an infrastructure choice, document purpose, data categories and flows, actor/tenant boundaries, geography, security, cost and affected current approved decisions and applicable non-legacy canonical obligations; verify actual evidence and obtain appropriate approvals. Local testing, read-only inventory, production access, migration, deployment, recovery tests and release are separate actions requiring their own scope and authority. A billing line cannot prove a resource exists or is safe to reuse.
```

### FC-10 — [[academy-infrastructure-operations-detailed-specification-v1.0|academy-infrastructure-operations-detailed-specification-v1.0]]

**Original**

```text
Perform authorised resource/credit evidence collection later; reconcile individual ADRs and data/RLS model; author environments, data classification, infrastructure contracts, threat model, backup/restore, incident and cost procedures with qualified review. Set measured recovery objectives, capacity and ownership based on evidence rather than inventing numbers. No infrastructure, AWS account, Supabase project, old code or learner record was inspected or changed here.
```

**Proposed replacement**

```text
Perform authorised resource/credit evidence collection later; assess current approved decisions and applicable non-legacy canonical obligations, and author environments, data classification, infrastructure contracts, threat model, backup/restore, incident and cost procedures with qualified review. Set measured recovery objectives, capacity and ownership based on evidence rather than inventing numbers. No infrastructure, AWS account, Supabase project, old code or learner record was inspected or changed here.
```

### FC-11 — [[academy-ai-teaching-knowledge-detailed-specification-v1.4|academy-ai-teaching-knowledge-detailed-specification-v1.4]]

**Original**

```text
| TK-03 | Only admit and retrieve content approved and permitted for the persona, user, programme and task. Protect keys, private assessor guidance, unpublished material, unrelated organisation records and restricted IP; visible metadata is not permission for lesson content. **D-253**, **D-331**, Corpus §§2–3. | CMP-03/09/14/15; TK-T03 | Reconcile legacy corpus and retrieval ADRs; exact filters/enforcement and catalogue needed. |
```

**Proposed replacement**

```text
| TK-03 | Only admit and retrieve content approved and permitted for the persona, user, programme and task. Protect keys, private assessor guidance, unpublished material, unrelated organisation records and restricted IP; visible metadata is not permission for lesson content. **D-253**, **D-331**, Corpus §§2–3. | CMP-03/09/14/15; TK-T03 | Apply current approved corpus and assessment boundaries; exact filters/enforcement and catalogue needed. |
```

### FC-12 — [[academy-ai-teaching-knowledge-detailed-specification-v1.4|academy-ai-teaching-knowledge-detailed-specification-v1.4]]

**Original**

```text
Reconcile P001/P002/P003 and existing corpus rules individually before conflicting choices; review approved AG/FDE teaching and protected IP at clause/artefact level. Define model evaluation, memory lifecycle, tool contracts, evidence, teacher capacity and privacy review. This draft is not proof that all teaching styles, decision rows or individual lessons have been traced, nor that the Tutor exists.
```

**Proposed replacement**

```text
Apply D-435: old Academy legacy ADRs are historical by default, not fresh-build requirements. Trace approved current corpus rules, AG/FDE teaching and protected IP at clause/artefact level. Define model evaluation, memory lifecycle, tool contracts, evidence, teacher capacity and privacy review. This specification is not proof that all teaching styles, decision rows or individual lessons have been traced, nor that the Tutor exists.
```

## 3. Scope, checks and remaining work

- **A11:** FC-01–06 correct the approval note, legacy section, dependency row, stale current-source status, ADR treatment and technology follow-up. The 11 systems, 26 component responsibilities, journeys and separately approved requirements are not removed or redesigned.
- **Infrastructure:** FC-07–10 correct IO-13, its candidate check IO-T13 and two legacy-dependent context sentences. Other IO requirements and candidate checks remain unchanged; provider selection, privacy/location assessment, independent enforcement and separate operational authority remain.
- **AI Teaching:** FC-11–12 change only TK-03's follow-up cell and the remaining-decisions paragraph; TK-03's protected-content requirement and TK-T03 remain unchanged. The other TK requirements and candidate checks remain unchanged.
- **Explicitly out of scope:** old Academy files, current programme/assessment/audio content, identity/corpus proposal application, current technical stack choices and all other current source corrections. D-435 is not a waiver of independently approved fresh security controls or applicable non-legacy canonical rules.
- **Validation after any approval:** compare each replacement with these exact originals, verify all untouched requirement and candidate-check rows, archives and mirrored decision records, validate links/navigation, and record proposed checks as unexecuted. Follow normal controlled versioning for any future changes to these locked documents.

Founder approved this selected batch and these exact changes were applied (D-437); remaining current-source consistency work and final A11 authoring closure continue. No additional Founder decision is needed to treat Academy legacy files as historical by default: D-435 already records that direction.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Proposed twelve exact corrections to three current approved sources to implement D-435, preserving current safeguards and historical versions. |
| v1.0 | 2026-11-23 | Founder approved FC-01–12; applied to A11 v1.1, Infrastructure v1.1 and AI Teaching v1.5. No tests executed. |
