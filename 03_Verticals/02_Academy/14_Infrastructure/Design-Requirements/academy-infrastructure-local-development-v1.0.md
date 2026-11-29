---
title: "Academy — Local development environment design"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-infrastructure-local-development-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-infrastructure-design-batch-v1.0]]", "[[academy-infrastructure-operations-detailed-specification-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/14_Infrastructure/Design-Requirements/academy-infrastructure-local-development-v1.0.md"
tags: [academy, infrastructure, design-requirements, locked]
---

# Local development environment design

> **Founder-approved design requirements at stated scope (D-469); not authority to implement.** Existing approved sources govern. Candidate checks are unexecuted. No AWS/Supabase or other external resource was inspected or changed, and no service, infrastructure, database, repository, credentials, test, migration or deployment was created.

**Sources:** [[academy-infrastructure-operations-detailed-specification-v1.1]] IO-01/14; [[academy-developer-design-shared-conventions-v1.1]].

**Required design:** document prerequisites and selected versions, reproducible isolated startup, fresh local PostgreSQL instance, independently enforced protected-data policy and test roles, synthetic fixtures, teardown and a repeatable verification command. Separate a developer runtime role from migration/admin roles. Provide configuration examples with no credentials; no real learner data, cloud call, paid service, production database or provider credential by default. Runtime, framework, container/installation method, local identity simulator and RLS trust mechanism are not selected.

| Failure / condition | Required behaviour |
|---|---|
| DB or policy service unavailable | Report failure and block affected protected operation; do not treat missing policy as allow. |
| Pooled connection reused | Clear context on success, rollback and error; prove a previous request cannot leak into a later one once a trust design is approved. |
| Test fixture missing | Fail clearly rather than fetch production data or silently skip required checks. |
| Developer runs test twice | Teardown/reseed must not duplicate irreversible external effects; external boundaries simulated until authorised. |

**Candidate evidence:** clean synthetic setup, versions, configuration without secrets, positive and negative isolation cases, actual commands/output and limitations. Setup, package installation and test execution each require applicable development/environment authority.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded infrastructure design requirements; decisions and execution remain separate. |
| v1.0 | 2026-11-23 | Founder approved the selected design requirements at stated scope (D-469); open choices and unexecuted checks remain. |
