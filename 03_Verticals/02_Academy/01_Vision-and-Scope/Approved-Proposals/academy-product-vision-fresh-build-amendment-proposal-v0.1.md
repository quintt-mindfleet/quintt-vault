---
title: "Quintuple Academy — Product Vision Fresh-Build Amendment Proposal"
type: vertical-kb
status: archived
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, pmopod]
related:
  - "[[academy-product-definition-and-vision-v0.1-superseded-2026-11-23]]"
  - "[[academy-product-scope-and-first-release-boundary-v0.1-superseded-2026-11-23]]"
  - "[[academy-architecture-reconciliation-register-v0.1]]"
  - "[[academy-programme-and-content-architecture-v1.1-superseded-2026-11-23]]"
  - "[[academy-pmo-master-index-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/01_Vision-and-Scope/Approved-Proposals/academy-product-vision-fresh-build-amendment-proposal-v0.1.md"
tags: [academy, product-vision, fresh-build, amendment, draft]
---

# Academy — Product Vision Fresh-Build Amendment Proposal

> **Founder-approved proposal, archived after incorporation into [[academy-product-definition-and-vision-v0.2]].** This proposed a narrow controlled wording revision to [[academy-product-definition-and-vision-v0.1-superseded-2026-11-23|the locked Product Definition and Vision]] to reconcile AR-04 in the [[academy-architecture-reconciliation-register-v0.1|approved starting register]]. The approved wording is incorporated in v0.2; this proposal does not change the MVP, delete repositories, approve development or production, or supersede other approved content.

## 1. What needs reconciliation

The Founder reported that an Academy MVP was launched and substantial components exist. The vision currently says existing capabilities must be assessed as retain, improve, replace, build new or unknown, and its next-step wording calls for mapping MVP capabilities. That reflected an earlier assess/reuse-first direction. The Founder later chose **fresh requirements authoring and fresh development**, with old code, audits and implementation documents available as historical lessons rather than the default build blueprint. The MVP report is preserved as Founder-provided historical context, not independently verified live deployment or readiness.

The starting register describes this as AR-04 and refers to vision §8; in the current document the affected wording is in **§7 and §9**. Register approval identified the issue but did not approve the actual vision amendment.

## 2. Proposed exact wording

Replace the first bullet in **§7 Product boundaries and future direction** with:

> **Historical MVP and fresh-build direction:** The Founder reports that Academy launched an MVP and substantial components existed. This report is historical context, not independent verification of current deployment or readiness. The Founder has selected fresh requirements authoring and fresh development for the redesigned Academy. Old repositories, implementation documents and audits are preserved as potential lessons and evidence, not the default blueprint or proof that an existing capability can be reused. No deletion, modification or blanket retirement of the old MVP follows from this vision; the later disposition of old repositories requires a separate decision.

Replace the final paragraph of **§9 Relationship to approved material and open work** with:

> Approved product scope and first-release boundaries are recorded in [[academy-product-scope-and-first-release-boundary-v0.1-superseded-2026-11-23]]. Continue controlled review of existing locked architectures and affected sources, then identify any additional architectures and complete the Academy requirements before separately authorised local development. Author detailed specifications, data, contracts and build guidance against approved decisions; consult historical evidence where useful without assuming implementation reuse. The [[academy-pmo-master-index-v0.1|PMO master index]] tracks this work. Product definition is not permission to alter old repositories, begin development, deploy or release.

## 3. What remains unchanged

- Product definition, educational purpose, governance-first IaaGS, learner and faculty boundaries, distinct Academy/Campus direction and approved AG/FDE programme content remain intact.
- Previously approved architectures, lessons, scripts and decisions are **not** blanket-superseded. Reconcile each source under its own controls; the starting register is not approval of all amendments.
- Local development is future separately authorised work. The selected direction is a fresh local PostgreSQL database; production database, migration, user/enrolment continuity and cutover require separate decisions. Do not infer live Cognito, entitlement or database state.
- Preserve old repositories until a later decision after the appropriate local-build and prerequisite gates. No deletion, deployment, infrastructure, external-system action, data change or learner release is authorised here.
- Legal, security, provider, recovery and release evidence remain separate requirements. Synthetic or historical evidence does not establish production readiness or learner outcomes.

## 4. Decision requested

Approve this precise wording, request changes, or reject it. If approved, publish a controlled new locked vision version, preserve v0.1 and this approved proposal, and update affected links. Other outstanding reconciliation items remain open.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Proposed controlled wording to reconcile the locked product vision with the Founder's fresh-build direction while retaining historical MVP context. |
| v0.1 | 2026-11-23 | Founder approved the scoped fresh-build wording; incorporated in controlled locked vision v0.2. |
