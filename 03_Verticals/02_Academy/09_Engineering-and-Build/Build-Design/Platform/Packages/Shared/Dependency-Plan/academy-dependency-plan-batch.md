---
title: "Academy — Technical Recommendation and Dependency Plan"
version: "0.1"
status: draft
---

# Technical recommendations and dependency plan

Following [[academy-retrieval-design-approval-v1.0|D-600]], these nine connected decision-preparation specifications turn earlier options into an evaluation baseline, package metadata, dependency boundaries and decision sequence. The recommendations are **not stack selections** and do not establish an approved manifest, legal compliance, tested compatibility, installation or development authority. Frontend selection and onboarding stay with their separate Founder-led discussion.

| Specification | Main result |
|---|---|
| [[academy-dependency-plan-baseline|Runtime and API recommendation]] | Node 26 / TypeScript / Fastify comparison baseline |
| [[academy-dependency-plan-data|Database access and migrations recommendation]] | Reviewed SQL and constrained PostgreSQL driver baseline |
| [[academy-dependency-plan-workers|Workers, event delivery and scheduling]] | Durable local intent and worker comparison |
| [[academy-dependency-plan-identity|Identity, policy and secrets dependencies]] | Identity distinct from contextual authorisation |
| [[academy-dependency-plan-metadata|Observed package metadata and compatibility gates]] | Observed candidate versions and engine/peer evidence |
| [[academy-dependency-plan-supply-chain|Workspace, package ownership and release hygiene]] | Workspace, dependency ownership and review |
| [[academy-dependency-plan-retrieval-adr|Retrieval and legacy ADR reconciliation preparation]] | Specific P001–P003 conflicts for controlled reconciliation |
| [[academy-dependency-plan-verification|Compatibility, security and test toolchain plan]] | Compatibility, security and human evidence gates |
| [[academy-dependency-plan-sequence|Decision order and integration handoff]] | Dependency graph, approval sequence and inventory |

All product scenarios are unexecuted. Published package metadata and release schedules are dated observations, not security assessments or compatibility tests. Required approvals, source admission, technology choices and detailed designs remain open.
