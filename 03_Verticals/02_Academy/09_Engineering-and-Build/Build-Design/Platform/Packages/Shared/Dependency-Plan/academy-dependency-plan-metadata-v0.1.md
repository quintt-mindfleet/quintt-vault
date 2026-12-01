---
title: "Academy Dependency Plan — Observed package metadata and compatibility gates"
version: "0.1"
status: draft
---

# Observed package metadata and compatibility gates

**Decision preparation only.** [[academy-technical-options-batch-v0.1|Existing options]], [[academy-tech-dependency-candidate-register-v0.1|candidate metadata]], [[academy-retrieval-design-batch-v0.1|retrieval design]] and controlled requirements apply. Recommendations are comparison baselines, not approved technology, a version pin, a deployment, an installed dependency or authorisation to develop. No product tests or benchmarks have run. Verify compatibility, current support, security, legal terms and actual operating cost before selection.

## Observation, not lockfile
Registry `latest` metadata below was retrieved **2026-11-23** from `https://registry.npmjs.org/<package>/latest` (encode the slash for scoped names). It is point-in-time metadata, not an endorsement, complete dependency list, compatibility proof or a vulnerability/licence assessment. A later selected version might deliberately be different.

| Package | Observed latest | Declared Node engine | Registry licence | Candidate purpose / qualifying evidence |
|---|---|---|---|---|
| `typescript` | 7.0.2 | >=16.20.0 | Apache-2.0 | Shared typed development; verify Fastify/plugin and tooling compatibility. |
| `fastify` | 5.12.8 | Not declared in returned manifest | MIT | Candidate API; check own documented support and plugin peers. |
| `pg` | 8.23.1 | >=16.0.0 | MIT | Parameterised Postgres driver; inspect optional `pg-native` and pool behaviour. |
| `node-pg-migrate` | 9.0.0 | >=20.11.0 | MIT | Migration candidate; `pg` peer >=4.3.0 <9.0.0, `@types/pg` >=6.0.0 <9.0.0. |
| `kysely` | 0.29.9 | >=22.0.0 | MIT | Optional query builder alternative; not assumed required. |
| `zod` | 4.6.7 | Not declared | MIT | Input schema candidate; validation is not permission. |
| `pino` | 10.4.0 | Not declared | MIT | Structured logs candidate; redaction and retention require design. |
| `vitest` | 5.1.2 | ^22.12.0 or ^24.0.0 or >=26.0.0 | MIT | Candidate tests; Vite peer ^6.4.0, ^7.0.0 or ^8.0.0, with other optional/selected peers to review. |
| `@playwright/test` | 1.65.1 | >=20 | Apache-2.0 | Browser checks only if suitable; verify browser binaries and Intel support. |
| `eslint` | 10.16.0 | ^20.19.0 or ^22.13.0 or >=24 | MIT | Candidate static checks; plugin peer versions need review. |
| `prettier` | 3.10.1 | >=14 | MIT | Candidate formatter; not a security control. |
| `npm` | 12.2.3 | ^22.22.2 or ^24.15.0 or >=26.0.0 | Artistic-2.0 | Candidate workspace package manager; review licence and lockfile semantics. |

For completeness, `react` 19.3.1 and `vite` 8.4.0 were observed; frontend architecture is deferred. Node release schedule was retrieved from https://api.github.com/repos/nodejs/Release/contents/schedule.json, Git blob SHA `63ec0e3eb9894168dac7b7dc55163f99cc3a520f` on 2026-11-23; this is a **blob** SHA, not necessarily a commit revision. Canonical human-readable source: https://github.com/nodejs/Release/blob/main/schedule.json. Recheck schedule and actual release at decision time.

## Compatibility gate
Select exact Node and package versions as a tested set, not by engine intersection alone. Capture direct and transitive dependencies, optional/peer dependencies, native binaries, supported Mac Intel/Tahoe and Linux CI targets, maintenance schedule, licences/obligations and current vulnerabilities. A compatible engine range is necessary evidence where declared but not proof that a package or all its peers work. Resolve missing engine/optional status using authoritative documentation and test evidence. Store a reviewed lockfile only after authorised repository setup; no such lockfile exists yet.
