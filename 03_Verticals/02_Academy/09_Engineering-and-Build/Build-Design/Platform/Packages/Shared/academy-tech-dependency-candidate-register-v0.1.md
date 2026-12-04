---
title: "Academy Build Design — Dependency candidate register and observed registry metadata"
version: "0.1"
status: draft
---

# Dependency candidate register and observed registry metadata

> **Decision-preparation draft, not an approved stack, package selection or development authority.** Applies [[academy-record-integrity-design-packs-approval-v1.0|D-563]] at its stated scope. Previously approved Academy requirements and later controlled amendments remain authoritative.

## Purpose and status

This is a **candidate and verification register, not an approved manifest or version pin**. The Founder wants packages and versions planned before development; actual selections must be confirmed against the chosen stack, current support/security status, Mac Intel compatibility, provider terms, licence obligations, transitive dependencies and CI/deployment environments. Runtime versions and package lockfiles must be frozen only in the separately approved build design, then updated by the agreed change process. Installing packages now is not authorised.

The following `latest` values were read from the npm registry during this drafting session. They are point-in-time metadata, **not a recommendation to use the newest release**, proof of security or compatibility, and may change. The sandbox runtime is not the Founder's Mac. Engine ranges are package-declared Node requirements where present; their absence is not a compatibility guarantee.

| Candidate package | Registry latest observed | Declared Node engine | Registry-declared licence | Possible purpose, if selected |
|---|---|---|---|---|
| `three` | 0.187.0 | not declared in registry metadata | MIT | APPROVED 2026-12-03 for the QUINT and logo 3D mark (frontend only, exact pin, no runtime dependencies); see the brief `academy-tech-pmo-quint-logo-3d-brief-v0.1.md`. Unpacked size 21 MB is the package, not the shipped bundle. |
| `typescript` | 7.0.2 | >=16.20.0 | Apache-2.0 | App/type tooling |
| `react` | 19.3.1 | >=0.10.0 | MIT | UI library; experience design remains Founder-led |
| `vite` | 8.4.0 | ^20.19.0 or >=22.12.0 | MIT | Candidate frontend development/build tooling |
| `fastify` | 5.12.8 | not declared in returned metadata | MIT | Candidate API framework |
| `pg` | 8.23.1 | >=16.0.0 | MIT | Candidate PostgreSQL driver |
| `zod` | 4.6.7 | not declared in returned metadata | MIT | Candidate boundary validation; never authorisation |
| `vitest` | 5.1.2 | ^22.12.0 or ^24.0.0 or >=26.0.0 | MIT | Candidate module/contract tests |
| `@playwright/test` | 1.65.1 | >=20 | Apache-2.0 | Candidate browser tests |
| `pino` | 10.4.0 | not declared in returned metadata | MIT | Candidate structured logging, subject to minimisation |

Source: `https://registry.npmjs.org/<package>/latest` (scoped names URL-encoded as needed). This list is not a complete dependency inventory: worker/queue, migration, identity, model, retrieval, accessibility, security, file, build and infrastructure needs remain unresolved. Validate peer/transitive dependencies and supported Node/OS/browser binaries; licence identifiers are registry metadata, not legal review. Secret values and production data must never be committed. See [[academy-build-shared-utilities-dependency-boundaries-v0.1|shared utility boundaries]].
