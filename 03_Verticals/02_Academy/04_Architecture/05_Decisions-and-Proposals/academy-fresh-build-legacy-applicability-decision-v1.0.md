---
title: "Academy — Fresh-Build Legacy Applicability Decision"
type: vertical-kb
status: locked
version: v1.0
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-pmo-master-index-v0.1]]", "[[academy-a12-decision-and-adr-registry-v1.1]]", "[[academy-system-and-component-architecture-v1.0]]", "[[academy-assessment-faculty-certificate-detailed-specification-v1.8]]", "[[academy-authorization-architecture-v1.2]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/academy-fresh-build-legacy-applicability-decision-v1.0.md"
tags: [academy, fresh-build, legacy, authority, decision, locked]
---

# Academy — Fresh-Build Legacy Applicability Decision

> **Founder direction D-435.** For the fresh Academy build, old Academy legacy files are void **by default** as requirements. Keep them as historical reference; their former `locked` or `accepted` labels do not automatically make them fresh-build authority. This is a change of applicability, not deletion or secure erasure of historical files.

## 1. What applies now

- The explicitly approved **fresh Academy** product directions, foundations, architecture, specifications, programmes, assessments, FQP and scripts remain the authoring baseline. Applicable non-legacy vault/canonical governance is not silently revoked by this Academy-specific clarification. Review the current approved source and later decisions in context.
- Legacy material may be consulted as history or to identify a potentially useful idea. A historical idea becomes a fresh-build requirement **only through explicit approval** in the appropriate current source; a legacy citation or old status label alone is not approval. Do not assume every old item is adopted or that every useful new requirement came from an old file.
- No general authorisation to edit/delete frozen sources, rewrite learner records, appoint assessors, select technology, access external systems, build, deploy, produce audio or release follows from this decision.

## 2. Immediate corrections

1. **Assessment:** the old capstone/viva model and old 95% progression/completion rules are not current requirements by default. Use the approved [[ag-assessment-complete-content-proposal-v0.1|AG assessment content]] and [[fde-assessment-and-certification-blueprint-v0.1|FDE assessment content]], and [[academy-assessment-faculty-certificate-detailed-specification-v1.8|current assessment requirements]]. The approved AG formal standard is non-numeric; do not invent a new universal threshold or assume FDE has the same standard. The draft P005 amendment is not required to reject legacy defaults.
2. **Technical decisions:** old Academy P001–P010 and historical Data/RLS decisions, including P003 numeric retrieval/RAGAS values and the old G1/G2/G5 mechanisms, are not binding merely because they appeared in a legacy source. Check whether a specific current approved fresh requirement independently adopts an obligation before treating it as current. No automatic adoption of old thresholds, no-reranker mandate, provider, identity mechanism or privileged lane follows.
3. **Safety and access:** continue the current approved independent PostgreSQL and other enforcement, protected assessment/content, privacy, no-self-grant, permission checks, tracing, denial handling, human decisions and kill-switch rules. These obligations stand because they are in the approved fresh baseline, not because an old file happens to include a similar rule.
4. **A11/A12:** continue current-source component and journey trace and authoring. Clause-by-clause amendment or co-authoring of old Academy ADRs is not a prerequisite merely to disregard legacy defaults. Earlier selected reviews and conditional proposals remain historical records of what was approved at that time; review their applicability under D-435 rather than presenting their former carry-forward language as the current direction.

## 3. Controlled follow-through

The [[academy-a12-decision-and-adr-registry-v1.1|A12 registry v1.1]] applies this scope to its selected inherited entries. Identify current locked fresh Academy documents that explicitly treat legacy constraints as binding and prepare controlled, version-preserving corrections; do not silently rewrite them. Until corrected, this later Founder direction governs the **default applicability of Academy legacy** while the independently approved fresh controls remain intact. Escalate any genuine conflict with applicable non-legacy canonical governance rather than assuming this Academy decision changes it.

## 4. Selected current-source consistency work

These currently approved fresh documents remain valid at their approved scope. Their listed legacy-dependent statements need controlled follow-up; D-435 changes the default applicability now, but does not silently rewrite their preserved text.

| Current source | Earlier legacy-dependent statement | Fresh authoring action |
|---|---|---|
| [[academy-system-and-component-architecture-v1.0|A11 map]] §§5/9 | Calls for individual legacy ADR/RLS reconciliation and carries P003 historical values. | Maintain approved 11-system map, journeys and current safeguards; propose a focused next version correcting only legacy-applicability language. |
| [[academy-infrastructure-operations-detailed-specification-v1.0|Infrastructure specification]] IO-13 | Requires legacy P001–P003 and RLS review before incompatible technical decisions. | Prepare a controlled correction to remove the legacy-only prerequisite while preserving privacy, location, cost and safety obligations from current approved sources. |
| [[academy-ai-teaching-knowledge-detailed-specification-v1.4|AI teaching specification]] §6 | Carries P001–P003 reconciliation before conflicting choices. | Prepare a controlled correction; preserve approved content, protected assessments, learner choice and human escalation. |
| [[academy-inherited-identity-and-corpus-controlled-amendment-proposal-v1.0|IC-01/02 proposal]] | Approved conditionally to amend inherited clauses. | Do not pursue legacy-only source amendments as a prerequisite. Current [[academy-authorization-architecture-v1.2|Authorization]] and [[academy-postgresql-enforcement-policy-design-v1.1|Enforcement]] remain the approved fresh controls; separately assess any useful approved wording before new integration. |
| [[academy-test-and-readiness-gate-plan-v1.0|Gate plan]] and [[academy-system-specification-batch-index-v0.1|system specification index]] | Preserve historical gate/legacy review phrasing. | Prepare any necessary versioned current-source correction; no gate is automatically passed and no build is required to continue authoring. |

## Changelog

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Recorded Founder clarification D-435: historical Academy legacy is void by default for the fresh build; preserve approved fresh baseline and historical evidence. |
