---
title: "Academy — Technology and Delivery Decision Preparation Batch"
version: "0.1"
status: draft
---

# Technology and delivery decision preparation — connected batch

Following [[academy-record-integrity-design-packs-approval-v1.0|D-563]], this batch turns the working build design into **eight connected technology and delivery decision briefs**. They are proposals, not an approved stack, package manifest, infrastructure design or development authority. Actual work remains whole-scope; this is not permission to narrow Academy to a prototype or first slice.

| # | Decision area | Draft | Direction / key open dependency |
|---|---|---|---|
| 1 | API and primary language | [[academy-tech-choice-platform-api-v0.1|API runtime comparison]] | TypeScript + Fastify recommended for evaluation; Python/FastAPI alternative; not selected. |
| 2 | Frontend runtime | [[academy-tech-choice-frontend-runtime-v0.1|Frontend runtime and experience]] | React/Vite vs SSR-capable framework; Founder-led persona-centred design first. |
| 3 | PostgreSQL access | [[academy-tech-choice-postgres-data-access-v0.1|PostgreSQL and migrations]] | Compare reviewed SQL/driver with query builder/ORM; independently enforced boundaries. |
| 4 | Persona models / retrieval | [[academy-tech-choice-persona-model-retrieval-v0.1|Model and retrieval decision]] | Decide by purpose, data scope, India processing and provider evidence; no model or pgvector selected. |
| 5 | Background work | [[academy-tech-choice-background-work-v0.1|Worker/queue options]] | DB-backed vs managed queue after workload and reliability needs are clear; no infra selection. |
| 6 | Test tooling | [[academy-tech-choice-verification-tooling-v0.1|Verification tooling]] | Candidate module and browser tools; direct DB/file/tool, human review and accessibility still need evidence. |
| 7 | Packages and compatibility | [[academy-tech-dependency-candidate-register-v0.1|Dependency candidate register]] | Point-in-time registry metadata only; no versions pinned or packages installed. |
| 8 | ADR and developer handoff | [[academy-tech-pmo-adr-handoff-process-proposal-v0.1|ADR and handoff proposal]] | Proposed control process; exact authority, emergency handling and approved sequence remain open. |

## Dependencies and decision sequence

The approved Platform/Infra repositories and modular/one-PostgreSQL direction do not determine the app frameworks, worker deployment or AWS services. First define experience, operations, security and data needs; then compare compatible stack and package candidates, derive local/AWS infrastructure requirements, complete the dependency-aware Tech PMO and obtain Founder approval. Tech PMO authoring can run in parallel, but this document is not a competing final implementation sequence.

**Current status:** all eight briefs are working drafts and their tests have not run. React/Vite, Fastify, `pg`, Vitest, Playwright, pgvector and any AI provider are candidates only. Actual version compatibility on the Founder's Intel Mac, support/licences, security, India routing, permissions, operational costs and frontend experience remain to be assessed. No package has been installed, no environment or repository created, and no development or release authorised. [[academy-tech-pmo-authoring-and-delivery-register-v0.1|Tech PMO register]] and [[academy-tech-pmo-executive-dashboard-v0.1|dashboard]] track progress.
